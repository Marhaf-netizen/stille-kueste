@ Salzhöft – Salzwerk-Stadt nördlich des Irrlichtmoors (v1.8), Akt 1 Szene 6
@ VAR_UNUSED_0x404E: 25 = in Salzhöft angekommen, 26 = mit TELSE gesprochen (Kisten an „Abnehmer aus dem
@                    Norden“, KNUT steht am Lagerhaus), 27 = im Lagerhaus Taucherhelme und Ketten gesehen.
@ FLAG_UNUSED_0x03C = KNUT versteckt (vor Stand 26 und nach seiner Niederlage). Das Lagertor (5,13) ist ein
@ Warp; bis Stand 26 legt ON_LOAD Kollision darauf. Die Siedehaustür (17,13) bleibt bis v1.9 zu.
@ v1.9: Bei Stand 27 klopft der Spieler am Siedehaus, BERTOLD macht auf (28, Tür (17,13) = Warp 3
@ ins Siedehaus; bis Stand 28 legt ON_LOAD Kollision darauf). 29 = BERTOLD besiegt (Orden 3), danach
@ ON_FRAME: Szene „Siedefeuer brennt“ am Abend (30). Siedefeuer (aus gen_salzhoeft.py):
@ setmetatile 11, 2, 0x3B5 und 12, 2, 0x3B6. FLAG_UNUSED_0x040 = BERTOLD draußen versteckt (bis 29).
@ v2.0 (Akt-1-Finale): Bei Stand 30 fragt BERTOLD, ob der Spieler die Neumondnacht bleibt; dann
@ Nacht (23 Uhr), Feuer aus (0x3A2/0x3A3), Kutten am Gradierwerk (31). Trigger auf Zeile 8:
@ Marin-Kampf 3 (-> 32), sofort danach GRETE (-> 33: Funkgerät, Feuer wieder an, Ende von Akt 1).
@ FLAG_UNUSED_0x041 = TELSE, Sieder, Kind und Alte versteckt (nachts, 31-32),
@ FLAG_UNUSED_0x042 = GRETE, MARIN und zwei Kutten versteckt (außer 31-32).
@ v2.2: oben (x 21-22) mit der Windheide verbunden, vor Stand 33 gesperrt.

Salzhoeft_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Salzhoeft_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Salzhoeft_OnResume
	map_script MAP_SCRIPT_ON_LOAD, Salzhoeft_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Salzhoeft_OnFrame
	.byte 0

Salzhoeft_OnFrame:
	map_script_2 VAR_UNUSED_0x404E, 29, Salzhoeft_EventScript_Siedefeuer
	.2byte 0

Salzhoeft_OnTransition:
	special Vermisst_Figuren   @ v2.3.7: Figuren der Vermisstenaufträge
	call Grauwasser_EventScript_SetTime
	setflag FLAG_VISITED_VERDANTURF_TOWN
	setflag FLAG_UNUSED_0x03C
	setflag FLAG_UNUSED_0x040
	call_if_ge VAR_UNUSED_0x404E, 30, Salzhoeft_EventScript_BertoldDraussen
	call_if_eq VAR_UNUSED_0x404E, 29, Salzhoeft_EventScript_Abend
	call Salzhoeft_EventScript_NachtFlags
	goto_if_lt VAR_UNUSED_0x404E, 26, Salzhoeft_OnTransition_Ende
	goto_if_defeated TRAINER_GRUNT_AQUA_HIDEOUT_3, Salzhoeft_OnTransition_Ende
	clearflag FLAG_UNUSED_0x03C
Salzhoeft_OnTransition_Ende:
	end

Salzhoeft_OnResume:
	call Grauwasser_EventScript_SetTime
	call_if_eq VAR_UNUSED_0x404E, 29, Salzhoeft_EventScript_Abend
	end

Salzhoeft_OnLoad:
	call_if_lt VAR_UNUSED_0x404E, 26, Salzhoeft_EventScript_TorZu
	call_if_lt VAR_UNUSED_0x404E, 28, Salzhoeft_EventScript_SiedehausZu
	call_if_eq VAR_UNUSED_0x404E, 30, Salzhoeft_EventScript_FeuerAn
	call_if_ge VAR_UNUSED_0x404E, 33, Salzhoeft_EventScript_FeuerAn
	end

Salzhoeft_EventScript_SiedehausZu::
	setmetatile 17, 13, 0x3DF, TRUE
	return

Salzhoeft_EventScript_FeuerAn::
	setmetatile 11, 2, 0x3B5, TRUE
	setmetatile 12, 2, 0x3B6, TRUE
	return

Salzhoeft_EventScript_BertoldDraussen::
	clearflag FLAG_UNUSED_0x040
	return

@ v2.0: In der Neumondnacht (31-32) sind die Leute im Haus, die Kutten am Gradierwerk
Salzhoeft_EventScript_NachtFlags::
	clearflag FLAG_UNUSED_0x041
	setflag FLAG_UNUSED_0x042
	goto_if_lt VAR_UNUSED_0x404E, 31, Salzhoeft_EventScript_NachtFlagsEnde
	goto_if_ge VAR_UNUSED_0x404E, 33, Salzhoeft_EventScript_NachtFlagsEnde
	setflag FLAG_UNUSED_0x041
	setflag FLAG_UNUSED_0x040
	clearflag FLAG_UNUSED_0x042
Salzhoeft_EventScript_NachtFlagsEnde:
	return

Salzhoeft_EventScript_FeuerAus::
	setmetatile 11, 2, 0x3A2, TRUE
	setmetatile 12, 2, 0x3A3, TRUE
	return

@ Das Siedefeuer wird am Abend angezündet
Salzhoeft_EventScript_Abend::
	setvar VAR_0x8004, 20
	special SetStoryHoursOverride
	return

Salzhoeft_EventScript_TorZu::
	setmetatile 5, 13, 0x3C6, TRUE
	return

@ ---------------------------------------------------------------
@ Ankunft: das Gradierwerk, der kalte Feuerkorb
Salzhoeft_EventScript_Ankunft::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	delay 30
	msgbox Salzhoeft_Text_Ankunft, MSGBOX_DEFAULT
	closemessage
	special VaterMon_Puffern
	playmoncry VAR_0x8009, CRY_MODE_NORMAL
	msgbox Salzhoeft_Text_AnkunftKrabby, MSGBOX_DEFAULT
	waitmoncry
	setrespawn HEAL_LOCATION_VERDANTURF_TOWN
	setvar VAR_UNUSED_0x404E, 25
	releaseall
	end

@ ---------------------------------------------------------------
@ TELSE, Vorarbeiterin am Gradierwerk
Salzhoeft_EventScript_Telse::
	lock
	faceplayer
	goto_if_eq VAR_AUFTRAG_JORK, 2, Vermisst_EventScript_TelseLohn   @ v2.3.7
	goto_if_ge VAR_UNUSED_0x404E, 27, Zufall_EventScript_Telse
	goto_if_eq VAR_UNUSED_0x404E, 26, Salzhoeft_EventScript_TelseHinweis
	msgbox Salzhoeft_Text_Telse1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_TELSE, Common_Movement_FaceUp
	waitmovement 0
	delay 30
	msgbox Salzhoeft_Text_Telse2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_TELSE, Salzhoeft_Movement_TelseSiehtLager
	waitmovement 0
	msgbox Salzhoeft_Text_Telse3, MSGBOX_DEFAULT
	closemessage
	clearflag FLAG_UNUSED_0x03C
	addobject LOCALID_SALZ_KNUT
	setmetatile 5, 13, 0x3C6, FALSE
	special DrawWholeMapView
	faceplayer
	msgbox Salzhoeft_Text_Telse4, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 26
	release
	end

Salzhoeft_EventScript_TelseHinweis::
	msgbox Salzhoeft_Text_TelseHinweis, MSGBOX_DEFAULT
	release
	end

Salzhoeft_Movement_TelseSiehtLager:
	face_left
	step_end

@ ---------------------------------------------------------------
@ KNUT vor dem Lagerhaus (Trainer); nach dem Sieg geht er
Salzhoeft_EventScript_Knut::
	trainerbattle_single TRAINER_GRUNT_AQUA_HIDEOUT_3, Salzhoeft_Text_KnutIntro, Salzhoeft_Text_KnutDefeat, Salzhoeft_EventScript_KnutGeht
	end

Salzhoeft_EventScript_KnutGeht::
	lock
	msgbox Salzhoeft_Text_KnutDanach, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_KNUT, Salzhoeft_Movement_KnutGeht
	waitmovement 0
	removeobject LOCALID_SALZ_KNUT
	setflag FLAG_UNUSED_0x03C
	release
	end

Salzhoeft_Movement_KnutGeht:
	walk_left
	walk_left
	walk_left
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

@ ---------------------------------------------------------------
@ Schilder und Dinge
Salzhoeft_EventScript_Ortsschild::
	msgbox Salzhoeft_Text_Ortsschild, MSGBOX_SIGN
	end

Salzhoeft_EventScript_SiedehausSchild::
	msgbox Salzhoeft_Text_SiedehausSchild, MSGBOX_SIGN
	end

Salzhoeft_EventScript_SiedehausTuer::
	goto_if_ge VAR_UNUSED_0x404E, 28, Salzhoeft_EventScript_SiedehausOffen
	goto_if_eq VAR_UNUSED_0x404E, 27, Salzhoeft_EventScript_Klopfen
	goto_if_eq VAR_UNUSED_0x404E, 26, Salzhoeft_EventScript_SiedehausHinweis   @ v2.5.6
	msgbox Salzhoeft_Text_SiedehausTuer, MSGBOX_SIGN
	end

Salzhoeft_EventScript_SiedehausHinweis::
	msgbox Salzhoeft_Text_SiedehausHinweis, MSGBOX_SIGN
	end

Salzhoeft_EventScript_SiedehausOffen::
	end

@ v1.9: Der Spieler klopft und erzählt BERTOLD durch die Tür vom Lagerhaus
Salzhoeft_EventScript_Klopfen::
	lockall
	msgbox Salzhoeft_Text_Klopfen1, MSGBOX_DEFAULT
	closemessage
	playse SE_DOOR
	waitse
	delay 20
	msgbox Salzhoeft_Text_Klopfen2, MSGBOX_DEFAULT
	closemessage
	delay 40
	msgbox Salzhoeft_Text_Klopfen3, MSGBOX_DEFAULT
	closemessage
	delay 30
	playse SE_UNLOCK
	waitse
	setmetatile 17, 13, 0x3DF, FALSE
	special DrawWholeMapView
	msgbox Salzhoeft_Text_Klopfen4, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 28
	releaseall
	end

@ ---------------------------------------------------------------
@ v1.9: Szene „Siedefeuer brennt“ (Stand 29, abends, nach dem Sieg im Siedehaus)
Salzhoeft_EventScript_Siedefeuer::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	clearflag FLAG_UNUSED_0x040
	addobject LOCALID_SALZ_BERTOLD
	setobjectxy LOCALID_SALZ_BERTOLD, 17, 13
	playse SE_EXIT
	applymovement LOCALID_SALZ_BERTOLD, Salzhoeft_Movement_BertoldRaus
	waitmovement 0
	msgbox Salzhoeft_Text_Feuer1, MSGBOX_DEFAULT
	closemessage
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Salzhoeft_Movement_KameraHin
	waitmovement 0
	delay 30
	msgbox Salzhoeft_Text_Feuer2, MSGBOX_DEFAULT
	closemessage
	delay 30
	playse SE_M_EMBER
	waitse
	call Salzhoeft_EventScript_FeuerAn
	special DrawWholeMapView
	setvar VAR_0x8005, 2
	call Leuchtfeuer_EventScript_Entzuendet
	msgbox Salzhoeft_Text_Feuer3, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CAMERA, Salzhoeft_Movement_KameraZurueck
	waitmovement 0
	special RemoveCameraObject
	applymovement LOCALID_SALZ_BERTOLD, Common_Movement_FaceLeft
	waitmovement 0
	msgbox Salzhoeft_Text_Feuer4, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_BERTOLD, Common_Movement_FaceDown
	waitmovement 0
	setobjectxyperm LOCALID_SALZ_BERTOLD, 18, 14
	setvar VAR_UNUSED_0x404E, 30
	releaseall
	end

Salzhoeft_Movement_BertoldRaus:
	walk_down
	walk_right
	walk_down
	face_left
	step_end

Salzhoeft_Movement_KameraHin:
	walk_slow_up
	walk_slow_up
	walk_slow_up
	walk_slow_up
	walk_slow_up
	walk_slow_left
	walk_slow_left
	walk_slow_left
	walk_slow_left
	walk_slow_left
	walk_slow_up
	walk_slow_up
	walk_slow_up
	walk_slow_up
	walk_slow_up
	walk_slow_up
	step_end

Salzhoeft_Movement_KameraZurueck:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end


@ ---------------------------------------------------------------
@ v2.0: Akt-1-Finale. BERTOLD fragt nach der Neumondnacht (Stand 30)
Salzhoeft_EventScript_Bertold::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 33, VM_EventScript_Bertold     @ v2.3.12: STÄRKE
	goto_if_ne VAR_UNUSED_0x404E, 30, Zufall_EventScript_Bertold
	msgbox Salzhoeft_Text_BertoldNacht1, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Salzhoeft_EventScript_BertoldNochNicht
	msgbox Salzhoeft_Text_BertoldNacht2, MSGBOX_DEFAULT
	closemessage
	fadeoutbgm 1
	fadescreen FADE_TO_BLACK
	special HealPlayerParty
	setvar VAR_UNUSED_0x404E, 31
	msgbox Salzhoeft_Text_Nacht1, MSGBOX_DEFAULT
	closemessage
	fadedefaultbgm
	warpsilent MAP_SALZHOEFT, 4, 19
	waitstate
	release
	end

Salzhoeft_EventScript_BertoldNochNicht::
	msgbox Salzhoeft_Text_BertoldNochNicht, MSGBOX_DEFAULT
	release
	end

Salzhoeft_EventScript_KuttenAnsprechen::
	msgbox Salzhoeft_Text_Kutten, MSGBOX_NPC
	end

@ Trigger auf Zeile 8 (Stand 31): GRETE und MARIN am Gradierwerk, Rivalenkampf 3
Salzhoeft_EventScript_Ueberfall::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	msgbox Salzhoeft_Text_Kutten1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_GRETE, Common_Movement_FacePlayer
	waitmovement 0
	playse SE_PIN
	applymovement LOCALID_SALZ_GRETE, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Salzhoeft_Text_Grete1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_MARIN, Common_Movement_FacePlayer
	waitmovement 0
	playbgm MUS_ENCOUNTER_BRENDAN, FALSE
	msgbox Salzhoeft_Text_Marin1, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_WALLY_VR_3, Salzhoeft_Text_MarinNiederlage
	setvar VAR_UNUSED_0x404E, 32
	msgbox Salzhoeft_Text_Marin2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_GRETE, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Salzhoeft_Text_Grete2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_MARIN, Salzhoeft_Movement_MarinZurSeite
	waitmovement 0
	@ TELSE kommt von hinten und heilt das Team
	clearflag FLAG_UNUSED_0x041
	setobjectxyperm LOCALID_SALZ_TELSE, 8, 10
	addobject LOCALID_SALZ_TELSE
	applymovement LOCALID_SALZ_TELSE, Salzhoeft_Movement_TelseHer
	waitmovement 0
	msgbox Salzhoeft_Text_HeilTelse1, MSGBOX_DEFAULT
	closemessage
	playfanfare MUS_HEAL
	special HealPlayerParty
	waitfanfare
	msgbox Salzhoeft_Text_HeilTelse2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_TELSE, Common_Movement_FaceUp
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	msgbox Salzhoeft_Text_Grete3, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SHELLY_WEATHER_INSTITUTE, Salzhoeft_Text_GreteNiederlage
	goto Salzhoeft_EventScript_Finale

@ Stand 32 (nach einer Niederlage gegen GRETE): nur der Kampf
Salzhoeft_EventScript_GreteNochmal::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	applymovement LOCALID_SALZ_GRETE, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Salzhoeft_Text_GreteNochmal, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SHELLY_WEATHER_INSTITUTE, Salzhoeft_Text_GreteNiederlage
	goto Salzhoeft_EventScript_Finale

@ GRETE besiegt: Rückzug, das Funkgerät, MARIN erkennt die Stimme, BERTOLD zündet das Feuer neu an
Salzhoeft_EventScript_Finale::
	msgbox Salzhoeft_Text_Grete4, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_KUTTE2, Common_Movement_FaceLeft
	waitmovement 0
	msgbox Salzhoeft_Text_Kutte1, MSGBOX_DEFAULT
	closemessage
	msgbox Salzhoeft_Text_Grete5, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_GRETE, Common_Movement_FaceUp
	waitmovement 0
	playse SE_BALL_BOUNCE_1
	waitse
	msgbox Salzhoeft_Text_Faellt, MSGBOX_DEFAULT
	closemessage
	@ ohne fadescreen: das Einblenden färbt die Nachttönung ein zweites Mal ein
	playse SE_FLEE
	removeobject LOCALID_SALZ_KUTTE1
	delay 8
	removeobject LOCALID_SALZ_GRETE
	delay 8
	removeobject LOCALID_SALZ_KUTTE2
	delay 30
	msgbox Salzhoeft_Text_Weg, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_MARIN, Common_Movement_FacePlayer
	waitmovement 0
	savebgm MUS_DUMMY
	fadeoutbgm 2
	playse SE_PIN
	msgbox Salzhoeft_Text_Funk, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	applymovement LOCALID_SALZ_MARIN, Common_Movement_ExclamationMark
	waitmovement 0
	delay 30
	msgbox Salzhoeft_Text_Marin3, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SALZ_MARIN, Salzhoeft_Movement_MarinWeg
	waitmovement 0
	removeobject LOCALID_SALZ_MARIN
	msgbox Salzhoeft_Text_MarinWeg, MSGBOX_DEFAULT
	closemessage
	msgbox Salzhoeft_Text_Aufheben, MSGBOX_DEFAULT
	giveitem ITEM_SCANNER
	fadedefaultbgm
	@ BERTOLD kommt und zündet das Siedefeuer wieder an
	clearflag FLAG_UNUSED_0x040
	setobjectxyperm LOCALID_SALZ_BERTOLD, 13, 10
	addobject LOCALID_SALZ_BERTOLD
	applymovement LOCALID_SALZ_BERTOLD, Common_Movement_WalkUp
	waitmovement 0
	msgbox Salzhoeft_Text_Bertold1, MSGBOX_DEFAULT
	closemessage
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Salzhoeft_Movement_KameraFeuer
	waitmovement 0
	msgbox Salzhoeft_Text_Bertold2, MSGBOX_DEFAULT
	closemessage
	delay 30
	playse SE_M_EMBER
	waitse
	call Salzhoeft_EventScript_FeuerAn
	special DrawWholeMapView
	setvar VAR_0x8005, 2
	call Leuchtfeuer_EventScript_Entzuendet
	applymovement LOCALID_CAMERA, Salzhoeft_Movement_KameraFeuerZurueck
	waitmovement 0
	special RemoveCameraObject
	msgbox Salzhoeft_Text_Bertold3, MSGBOX_DEFAULT
	closemessage
	fadeoutbgm 1
	fadescreen FADE_TO_BLACK
	setobjectxyperm LOCALID_SALZ_TELSE, 16, 7
	setobjectxyperm LOCALID_SALZ_BERTOLD, 18, 14
	setvar VAR_UNUSED_0x404E, 33
	special HealPlayerParty
	delay 60
	msgbox Salzhoeft_Text_Ende, MSGBOX_DEFAULT
	closemessage
	delay 60
	msgbox Salzhoeft_Text_Morgen, MSGBOX_DEFAULT
	closemessage
	fadedefaultbgm
	warpsilent MAP_SALZHOEFT, 10, 9
	waitstate
	releaseall
	end

Salzhoeft_Movement_MarinZurSeite:
	walk_left
	face_right
	step_end

Salzhoeft_Movement_TelseHer:
	walk_up
	face_up
	step_end

Salzhoeft_Movement_MarinWeg:
	face_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

Salzhoeft_Movement_KameraFeuer:
	walk_slow_up
	walk_slow_up
	walk_slow_up
	walk_slow_up
	step_end

Salzhoeft_Movement_KameraFeuerZurueck:
	walk_down
	walk_down
	walk_down
	walk_down
	step_end

Salzhoeft_EventScript_Lagertor::
	goto_if_ge VAR_UNUSED_0x404E, 26, Salzhoeft_EventScript_LagertorOffen
	msgbox Salzhoeft_Text_Lagertor, MSGBOX_SIGN
	end

Salzhoeft_EventScript_LagertorOffen::
	end

Salzhoeft_EventScript_Gradierwerk::
	msgbox Salzhoeft_Text_Gradierwerk, MSGBOX_SIGN
	end

Salzhoeft_EventScript_Kisten::
	msgbox Salzhoeft_Text_Kisten, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------
Salzhoeft_Text_Ankunft:
	.string "SALZHÖFT.\p"
	.string "Ein langes Gerüst aus Holz und\n"
	.string "Dornen, nass und weiß bekrustet\p"
	.string "Ganz oben hängt ein eiserner\n"
	.string "Feuerkorb. Schwarz und kalt.\p"
	.string "Hier sollte das Siedefeuer\n"
	.string "brennen. Feuer Nummer drei.$"

Salzhoeft_Text_AnkunftKrabby:
	.string "{STR_VAR_1} schnappt nach der Luft.\n"
	.string "Salzig. Es sieht fast froh aus.$"

Salzhoeft_Text_Telse1:
	.string "Durchs Moor gekommen? Respekt.\n"
	.string "Oder Dummheit. Meist beides.\p"
	.string "Ich bin TELSE, Vorarbeiterin\n"
	.string "hier am Gradierwerk.$"

Salzhoeft_Text_Telse2:
	.string "Das Siedefeuer da oben ist aus,\n"
	.string "seit draußen das grüne Licht\l"
	.string "brennt. Keiner zündet es an.\p"
	.string "BERTOLD, unser Siedemeister, hat\n"
	.string "sich im Siedehaus eingesperrt.\l"
	.string "Er redet mit keinem.$"

Salzhoeft_Text_Telse3:
	.string "Die grauen Kutten? Die kaufen\n"
	.string "unser Salz. Kistenweise.\p"
	.string "Auf den Lieferscheinen steht:\n"
	.string "“Abnehmer aus dem Norden”.\p"
	.string "Sie zahlen bar, fragen nichts.\n"
	.string "Und wir fragen auch nichts.\l"
	.string "BERTOLD zuletzt.\p"
	.string "Abgeholt wird nachts, aus dem\n"
	.string "alten Lagerhaus da drüben.\p"
	.string "Und da steht er wieder. So ein\n"
	.string "Kuttenkerl, direkt vorm Tor.$"

Salzhoeft_Text_Telse4:
	.string "Willst du wissen, was die noch\n"
	.string "da drin haben außer Salz?\p"
	.string "Ich auch. Aber von mir hast du\n"
	.string "das nicht.$"

Salzhoeft_Text_TelseHinweis:
	.string "TELSE: Das Lagerhaus. Gleich\n"
	.string "links vom Weg.\p"
	.string "Und nein, wir zwei haben nie\n"
	.string "miteinander geredet.$"

Salzhoeft_Text_KnutIntro:
	.string "He! Verpiss dich, Kleiner.\n"
	.string "Das Lager gehört der TIEFE.\p"
	.string "Oder willst du wissen, wie\n"
	.string "tief das Becken am Kai ist?\l"
	.string "Mit 'nem Stein am Bein?$"

Salzhoeft_Text_KnutDefeat:
	.string "Scheiße…\n"
	.string "Du verdammter Hurensohn.$"

Salzhoeft_Text_KnutDanach:
	.string "KNUT: Mach doch, was du willst.\n"
	.string "Drinnen ist SÜNJE.\p"
	.string "Die ist nicht so nett wie ich.\p"
	.string "Der Letzte, der ihr dumm kam,\n"
	.string "liegt jetzt im Becken. Der\l"
	.string "kam nicht wieder hoch.$"

Salzhoeft_Text_Ortsschild:
	.string "SALZHÖFT\n"
	.string "Salz von der Stillen Küste$"

Salzhoeft_Text_SiedehausSchild:
	.string "SIEDEHAUS SALZHÖFT\n"
	.string "Siedemeister: BERTOLD\p"
	.string "Darunter, mit Kreide:\n"
	.string "“GESCHLOSSEN”$"

Salzhoeft_Text_SiedehausTuer:
	.string "Die Tür ist innen verriegelt.\n"
	.string "Drinnen zischt und brodelt es.$"

Salzhoeft_Text_SiedehausHinweis:
	.string "Die Tür ist innen verriegelt.\n"
	.string "Drinnen zischt und brodelt es.\p"
	.string "Erst mal herausfinden, was\n"
	.string "im LAGERHAUS steckt.$"

Salzhoeft_Text_Klopfen1:
	.string "Die Tür ist innen verriegelt.\n"
	.string "Du klopfst.$"

Salzhoeft_Text_Klopfen2:
	.string "Eine raue Stimme von drinnen:\p"
	.string "“Hau ab. Ich verkauf nichts\n"
	.string "mehr. An keinen.”\p"
	.string "Du erzählst ihm durch die Tür\n"
	.string "vom Lagerhaus.\p"
	.string "Von den Taucherhelmen. Von den\n"
	.string "Ketten mit Fußschellen.\p"
	.string "Und vom Zettel: “30 Sack Salz.\n"
	.string "Abholung bei Neumond. - G.”$"

Salzhoeft_Text_Klopfen3:
	.string "Drinnen ist es lange still.\p"
	.string "“…Fußschellen.\n"
	.string "Und mein Salz dabei.”$"

Salzhoeft_Text_Klopfen4:
	.string "Der Riegel ist offen.\p"
	.string "“Komm rein. Wenn du dich traust.\n"
	.string "Unten ist es heiß.”$"

Salzhoeft_Text_Feuer1:
	.string "BERTOLD: Hilf mir mit der\n"
	.string "Leiter. Ich bin keine zwanzig\l"
	.string "mehr.$"

Salzhoeft_Text_Feuer2:
	.string "BERTOLD klettert das Gerüst\n"
	.string "hinauf, Kohle im Eimer, Fackel\l"
	.string "in der Faust.\p"
	.string "Oben hängt der eiserne Korb.\n"
	.string "Schwarz und kalt. Noch.$"

Salzhoeft_Text_Feuer3:
	.string "Über dem Gradierwerk lodert\n"
	.string "das Siedefeuer.\p"
	.string "Die weiße Salzkruste glüht\n"
	.string "rot im Widerschein.\p"
	.string "Weit im Süden blinkt die\n"
	.string "Moorlaterne. Dann Ankerbrück.\l"
	.string "Als würden sie antworten.$"

Salzhoeft_Text_Feuer4:
	.string "BERTOLD: Abholung bei Neumond.\n"
	.string "Und G., wer immer das ist.\p"
	.string "Neumond ist bald. Die kommen\n"
	.string "wieder, und diesmal brennt hier\l"
	.string "Licht.\p"
	.string "Das wird denen nicht gefallen.\n"
	.string "Bleib in der Nähe, ja?$"

Salzhoeft_Text_Lagertor:
	.string "Das Tor ist mit einer Kette\n"
	.string "verschlossen.\p"
	.string "Durch die Ritzen riecht es nach\n"
	.string "Teer und nassem Salz.$"

Salzhoeft_Text_Gradierwerk:
	.string "Das GRADIERWERK.\p"
	.string "Sole rinnt durch die Dornen, der\n"
	.string "Wind macht daraus Salz.\p"
	.string "Oben hängt der Feuerkorb. Kalt.$"

Salzhoeft_Text_Kisten:
	.string "Kisten und Säcke voller Salz.\n"
	.string "Auf jeder steht: “NORDEN”.$"

Salzhoeft_Text_BertoldNacht1:
	.string "BERTOLD: Riechst du das? Der\n"
	.string "Wind steht still.\p"
	.string "Heute Nacht ist Neumond. Kein\n"
	.string "Mond, kein Licht. Außer\l"
	.string "unserem.\p"
	.string "Die kommen heute. Das spür ich\n"
	.string "in den Knochen.\p"
	.string "Bleibst du hier? Ich halt\n"
	.string "Wache, du schläfst im CENTER.$"

Salzhoeft_Text_BertoldNochNicht:
	.string "BERTOLD: Dann mach dich\n"
	.string "fertig. Lange warten die\l"
	.string "nicht.\p"
	.string "Sag Bescheid, wenn du so weit\n"
	.string "bist.$"

Salzhoeft_Text_BertoldNacht2:
	.string "BERTOLD: Gut. Schlaf ein\n"
	.string "bisschen. Wenn was ist, weckt\l"
	.string "dich TELSE.$"

Salzhoeft_Text_Nacht1:
	.string "Du schläfst im CENTER ein.\p"
	.string "…\p"
	.string "Mitten in der Nacht reißt dich\n"
	.string "jemand an der Schulter.\p"
	.string "TELSE: Wach auf! Die Kutten!\n"
	.string "Sie sind am Gradierwerk!\p"
	.string "Das Siedefeuer ist aus!$"

Salzhoeft_Text_Kutten1:
	.string "Graue Kutten am Gradierwerk.\p"
	.string "Aus dem Feuerkorb tropft Sole.\n"
	.string "Er dampft und zischt. Das\l"
	.string "Siedefeuer ist aus.$"

Salzhoeft_Text_Grete1:
	.string "Eine Frau in einer dunklen\n"
	.string "Kutte dreht sich um.\p"
	.string "Ihre Stimme ist kalt und\n"
	.string "ruhig. Du kennst sie. Aus dem\l"
	.string "Funkgerät im Moor.\p"
	.string "???: Sieh an. Der Kleine aus\n"
	.string "GRAUWASSER.\p"
	.string "Ich bin GRETE. Das G. auf dem\n"
	.string "Zettel, falls du dich das\l"
	.string "gefragt hast.\p"
	.string "Das Feuer war ein Fehler. Wir\n"
	.string "haben ihn behoben.$"

Salzhoeft_Text_Marin1:
	.string "MARIN: Lass ihn, GRETE. Das\n"
	.string "mach ich.\p"
	.string "Verdammt, {PLAYER}! Ich hab\n"
	.string "dir gesagt, du sollst nach\l"
	.string "Hause gehen!\p"
	.string "Jedes Feuer an der Küste ist\n"
	.string "eine Lüge, sagt ER.\p"
	.string "Das Meer soll nur ein Licht\n"
	.string "sehen. Das grüne. Sonst findet\l"
	.string "es den Weg nicht.\p"
	.string "…Guck nicht so.\p"
	.string "Du hast keine Ahnung, wie das\n"
	.string "ist, wenn keiner zurückkommt.\p"
	.string "Ach ja. Hast du doch.\p"
	.string "Dann kämpf. Wie immer.$"

Salzhoeft_Text_MarinNiederlage:
	.string "MARIN: Verdammt…\p"
	.string "Schon wieder.$"

Salzhoeft_Text_Marin2:
	.string "MARIN: Das ändert nichts. Gar\n"
	.string "nichts.\p"
	.string "Hör auf, mich zu retten.\n"
	.string "Ich bin nicht dein\l"
	.string "Scheißprojekt.$"

Salzhoeft_Text_Grete2:
	.string "GRETE: Erbärmlich, MARIN.\p"
	.string "Heul woanders. Geh mir aus\n"
	.string "dem Weg, du Rotzlöffel.$"

Salzhoeft_Text_HeilTelse1:
	.string "TELSE: Hier, fang! Sole-\n"
	.string "Bonbons, die alten Sieder\l"
	.string "schwören drauf!$"

Salzhoeft_Text_HeilTelse2:
	.string "Deine POKéMON sind wieder fit.$"

Salzhoeft_Text_Grete3:
	.string "GRETE: Ich glaube nicht an\n"
	.string "Fische, die singen. Und nicht\l"
	.string "an Feuer.\p"
	.string "Ich glaube an das, was\n"
	.string "funktioniert.\p"
	.string "Und du funktionierst nicht\n"
	.string "mehr lange.\p"
	.string "Leute wie dich hab ich schon\n"
	.string "ins Wasser gestoßen. Die\l"
	.string "singen jetzt auch nicht mehr.$"

Salzhoeft_Text_GreteNiederlage:
	.string "GRETE: …Interessant.$"

Salzhoeft_Text_GreteNochmal:
	.string "GRETE: Schon wieder du.\p"
	.string "Manche lernen es nur auf die\n"
	.string "harte Tour.$"

Salzhoeft_Text_Grete4:
	.string "GRETE: Du kleiner Wichser.\p"
	.string "Glaubst du, ein Feuer hält das\n"
	.string "Meer auf?$"

Salzhoeft_Text_Kutte1:
	.string "KUTTE: GRETE! Da kommen Leute!\n"
	.string "Mit Mistgabeln!$"

Salzhoeft_Text_Grete5:
	.string "GRETE: Rückzug.\p"
	.string "Das Feuer holen wir uns ein\n"
	.string "andermal.$"

Salzhoeft_Text_Faellt:
	.string "Etwas fällt von ihrem Gürtel\n"
	.string "in den Sand.$"

Salzhoeft_Text_Weg:
	.string "Die Kutten sind in der\n"
	.string "Dunkelheit verschwunden.\p"
	.string "Nur MARIN steht noch da.$"

Salzhoeft_Text_Funk:
	.string "Im Sand liegt ein Funkgerät.\n"
	.string "Es knackt.\p"
	.string "Rauschen. Dann eine\n"
	.string "Männerstimme. Ruhig, fast\l"
	.string "freundlich.\p"
	.string "“GRETE. Melde dich. Brennt das\n"
	.string "Feuer noch?\p"
	.string "Das Meer zählt mit.\n"
	.string "Dreiundvierzig. Immer\l"
	.string "dreiundvierzig.\p"
	.string "Wind kommt, Wind geht. Ende.”\p"
	.string "Es rauscht wieder.$"

Salzhoeft_Text_Marin3:
	.string "MARIN: …Die Stimme.\p"
	.string "Die kenn ich.\p"
	.string "Nicht von der Versammlung. Da\n"
	.string "war Nebel, alles hat gehallt.\p"
	.string "Von früher. “Wind kommt, Wind\n"
	.string "geht.” Das hat einer immer\l"
	.string "gesagt. Am Steg, glaub ich.\p"
	.string "Scheiße. Ich komm nicht drauf.\p"
	.string "…Behalt das Ding. Ich will das\n"
	.string "nicht mehr hören.$"

Salzhoeft_Text_MarinWeg:
	.string "MARIN rennt davon, hinter die\n"
	.string "Kisten, in die Nacht.$"

Salzhoeft_Text_Aufheben:
	.string "Du hebst das Funkgerät auf.$"

Salzhoeft_Text_Bertold1:
	.string "BERTOLD: Weg sind sie. Feiges\n"
	.string "Pack.\p"
	.string "Sole in den Korb gekippt. Als\n"
	.string "ob mich Salzwasser aufhält.\p"
	.string "Ich bin Siedemeister, Kind.\n"
	.string "Salzwasser ist mein Leben.$"

Salzhoeft_Text_Bertold2:
	.string "BERTOLD klettert das Gerüst\n"
	.string "hinauf. Glut im Eimer, Fackel\l"
	.string "in der Faust.$"

Salzhoeft_Text_Bertold3:
	.string "BERTOLD: Die laufen nach\n"
	.string "Norden. Immer nach Norden.\p"
	.string "Was immer da oben ist, da\n"
	.string "wollen die hin. Und dein\l"
	.string "Freund mit.\p"
	.string "Geh schlafen, Kind. Diesmal\n"
	.string "halt ich Wache. Richtig.$"

Salzhoeft_Text_Ende:
	.string "- ENDE VON AKT 1 -\p"
	.string "DAS MOOR$"

Salzhoeft_Text_Morgen:
	.string "Am Morgen ist der Himmel über\n"
	.string "SALZHÖFT grau und still.\p"
	.string "Das Siedefeuer brennt.$"

Salzhoeft_Text_Kutten:
	.string "Die Kutte dreht dir den Rücken\n"
	.string "zu. Sie schüttet Sole in den\l"
	.string "Feuerkorb.$"

@ v2.2: Oben führt der Weg (x 21-22) in die Windheide; vor dem Ende von Akt 1 (Stand 33) schicken die
@ Trigger auf (21-22,1) den Spieler zurück.
Salzhoeft_EventScript_NachNorden::
	goto_if_ge VAR_UNUSED_0x404E, 33, Salzhoeft_EventScript_NachNordenFrei
	lockall
	msgbox Salzhoeft_Text_NachNorden, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkDown
	waitmovement 0
	releaseall
Salzhoeft_EventScript_NachNordenFrei:
	end

Salzhoeft_Text_NachNorden:
	.string "Der Weg führt hinauf in die\n"
	.string "Heide, nach Norden.\p"
	.string "Aber erst will ich wissen, was\n"
	.string "hier in SALZHÖFT los ist.$"
