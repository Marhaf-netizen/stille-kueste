@ Salzhöft – Salzwerk-Stadt nördlich des Irrlichtmoors (v1.8), Akt 1 Szene 6
@ VAR_UNUSED_0x404E: 25 = in Salzhöft angekommen, 26 = mit TELSE gesprochen (Kisten an „Abnehmer aus dem
@                    Norden“, KNUT steht am Lagerhaus), 27 = im Lagerhaus Taucherhelme und Ketten gesehen.
@ FLAG_UNUSED_0x03C = KNUT versteckt (vor Stand 26 und nach seiner Niederlage). Das Lagertor (5,13) ist ein
@ Warp; bis Stand 26 legt ON_LOAD Kollision darauf. Die Siedehaustür (17,13) bleibt bis v1.9 zu.
@ Siedefeuer brennt (für v1.9, aus gen_salzhoeft.py): setmetatile 11, 2, 0x3B5 und 12, 2, 0x3B6.

Salzhoeft_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Salzhoeft_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Salzhoeft_OnResume
	map_script MAP_SCRIPT_ON_LOAD, Salzhoeft_OnLoad
	.byte 0

Salzhoeft_OnTransition:
	call Grauwasser_EventScript_SetTime
	setflag FLAG_VISITED_VERDANTURF_TOWN
	setflag FLAG_UNUSED_0x03C
	goto_if_lt VAR_UNUSED_0x404E, 26, Salzhoeft_OnTransition_Ende
	goto_if_defeated TRAINER_GRUNT_AQUA_HIDEOUT_3, Salzhoeft_OnTransition_Ende
	clearflag FLAG_UNUSED_0x03C
Salzhoeft_OnTransition_Ende:
	end

Salzhoeft_OnResume:
	call Grauwasser_EventScript_SetTime
	end

Salzhoeft_OnLoad:
	call_if_lt VAR_UNUSED_0x404E, 26, Salzhoeft_EventScript_TorZu
	end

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
	playmoncry SPECIES_KRABBY, CRY_MODE_NORMAL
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
	goto_if_ge VAR_UNUSED_0x404E, 27, Salzhoeft_EventScript_SiedehausTuer2
	msgbox Salzhoeft_Text_SiedehausTuer, MSGBOX_SIGN
	end

Salzhoeft_EventScript_SiedehausTuer2::
	msgbox Salzhoeft_Text_SiedehausTuer2, MSGBOX_SIGN
	end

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
	.string "KRABBY schnappt nach der Luft.\n"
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
	.string "Das Lager gehört der TIEFE.$"

Salzhoeft_Text_KnutDefeat:
	.string "Scheiße…$"

Salzhoeft_Text_KnutDanach:
	.string "KNUT: Mach doch, was du willst.\n"
	.string "Drinnen ist SÜNJE.\p"
	.string "Die ist nicht so nett wie ich.$"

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

Salzhoeft_Text_SiedehausTuer2:
	.string "Die Tür ist noch verriegelt.\p"
	.string "BERTOLD sitzt da drin.\n"
	.string "Er muss wissen, wofür sein Salz\l"
	.string "gebraucht wird.$"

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
