@ DÜNENRUINE (v2.5.1), aus der Wüstenruine von Smaragd; Eingang aus den WANDERDÜNEN.
DesertRuins_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, DesertRuins_OnResume
	map_script MAP_SCRIPT_ON_LOAD, DesertRuins_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, DesertRuins_OnTransition
	.byte 0

DesertRuins_OnResume:
	call_if_set FLAG_SYS_CTRL_OBJ_DELETE, DesertRuins_EventScript_TryRemoveRegirock
	end

DesertRuins_EventScript_TryRemoveRegirock::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, Common_EventScript_NopReturn
	removeobject VAR_LAST_TALKED
	return

DesertRuins_OnLoad:
	call_if_unset FLAG_SYS_REGIROCK_PUZZLE_COMPLETED, DesertRuins_EventScript_HideRegiEntrance
	setmetatile 5, 20, METATILE_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 11, 20, METATILE_Cave_SealedChamberBraille_Mid, TRUE
	end

DesertRuins_EventScript_HideRegiEntrance::
	setmetatile 7, 19, METATILE_Cave_EntranceCover, TRUE
	setmetatile 8, 19, METATILE_Cave_EntranceCover, TRUE
	setmetatile 9, 19, METATILE_Cave_EntranceCover, TRUE
	setmetatile 7, 20, METATILE_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 8, 20, METATILE_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 9, 20, METATILE_Cave_SealedChamberBraille_Mid, TRUE
	return

DesertRuins_OnTransition:
	setflag FLAG_LANDMARK_DESERT_RUINS
	setflag FLAG_RUINE_KUTTEN_WEG   @ v2.5.2: Kutten nur in der Szene sichtbar
	setvar VAR_TEMP_1, 1
	setflag FLAG_HIDE_ILKA_RUINE   @ v2.6.2: ILKA nur, wenn sie mitgekommen ist
	call_if_set FLAG_ILKA_RUINE, DesertRuins_EventScript_IlkaDa
	goto_if_set FLAG_REGIROCK_GERAUBT, DesertRuins_EventScript_RegirockFort
	call_if_unset FLAG_DEFEATED_REGIROCK, DesertRuins_EventScript_ShowRegirock
	call_if_set FLAG_SYS_REGIROCK_PUZZLE_COMPLETED, DesertRuins_EventScript_SzeneBereit
	end

DesertRuins_EventScript_IlkaDa::
	goto_if_set FLAG_REGIROCK_GERAUBT, Common_EventScript_NopReturn
	clearflag FLAG_HIDE_ILKA_RUINE
	setobjectxyperm LOCALID_RUINE_ILKA, 12, 26
	setobjectmovementtype LOCALID_RUINE_ILKA, MOVEMENT_TYPE_FACE_LEFT
	return

@ v2.5.2: Pforte offen, REGIROCK noch da: die Szene startet am Eingang der Kammer (Zeile 10)
DesertRuins_EventScript_SzeneBereit::
	setvar VAR_TEMP_1, 0
	return

@ v2.5.2: DIE TIEFE hat REGIROCK fortgeschleppt, erst im Nachspiel kehrt es zurück
DesertRuins_EventScript_RegirockFort::
	setflag FLAG_HIDE_REGIROCK
	end

DesertRuins_EventScript_ShowRegirock::
	clearflag FLAG_HIDE_REGIROCK
	return

@ v2.5.1: DÜNENRUINE in den WANDERDÜNEN. Tafeln in der SCHRIFT DER ALTEN (Punktschrift): ohne den SCHRIFTLESER
@ nur die Punkte, mit ihm danach die Übersetzung. Die Pforte (7-9, 20) öffnet seit v2.5.2 das Rätsel (siehe unten)
@ (ShouldDoBrailleRegirockEffect in src/braille_puzzles.c).
DesertRuins_EventScript_Tafel1::
	lockall
	braillemsgbox DesertRuins_Braille_Tafel1
	braillemsgbox DesertRuins_Braille_Hinweis1
	setvar VAR_0x8004, 1
	goto DesertRuins_EventScript_Uebersetzen

DesertRuins_EventScript_Tafel2::
	lockall
	braillemsgbox DesertRuins_Braille_Tafel2
	braillemsgbox DesertRuins_Braille_Hinweis2
	setvar VAR_0x8004, 2
	goto DesertRuins_EventScript_Uebersetzen

DesertRuins_EventScript_Pforte::
	lockall
	goto_if_set FLAG_SYS_REGIROCK_PUZZLE_COMPLETED, DesertRuins_EventScript_PforteIstOffen
	braillemsgbox DesertRuins_Braille_Pforte
	braillemsgbox DesertRuins_Braille_Hinweis3
	setvar VAR_0x8004, 3
DesertRuins_EventScript_Uebersetzen:
	checkitem ITEM_SCHRIFTLESER
	goto_if_eq VAR_RESULT, FALSE, DesertRuins_EventScript_OhneLeser
	msgbox DesertRuins_Text_Leser, MSGBOX_DEFAULT
	call_if_eq VAR_0x8004, 1, DesertRuins_EventScript_Text1
	call_if_eq VAR_0x8004, 2, DesertRuins_EventScript_Text2
	call_if_eq VAR_0x8004, 3, DesertRuins_EventScript_Text3
	releaseall
	end

DesertRuins_EventScript_OhneLeser:
	msgbox DesertRuins_Text_OhneLeser, MSGBOX_DEFAULT
	call_if_eq VAR_0x8004, 3, DesertRuins_EventScript_PforteZu
	releaseall
	end

DesertRuins_EventScript_Text1:
	msgbox DesertRuins_Text_Tafel1, MSGBOX_DEFAULT
	msgbox DesertRuins_Text_Hinweis1, MSGBOX_DEFAULT
	return

DesertRuins_EventScript_Text2:
	msgbox DesertRuins_Text_Tafel2, MSGBOX_DEFAULT
	msgbox DesertRuins_Text_Hinweis2, MSGBOX_DEFAULT
	return

DesertRuins_EventScript_Text3:
	msgbox DesertRuins_Text_Pforte, MSGBOX_DEFAULT
	msgbox DesertRuins_Text_Hinweis3, MSGBOX_DEFAULT
DesertRuins_EventScript_PforteZu:
	msgbox DesertRuins_Text_PforteZu, MSGBOX_DEFAULT
	return

DesertRuins_Braille_Tafel1:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "VOR RUNGHOLT\n"
	.braille "HUETETEN DREI\n"
	.braille "WAECHTER DIE\n"
	.braille "ERSTEN FEUER.$"

DesertRuins_Braille_Tafel2:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "SO SCHLIEFEN\n"
	.braille "DER HERR DER\n"
	.braille "TIEFE UND DER\n"
	.braille "ATEM IM MEER.$"

DesertRuins_Braille_Pforte:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "EIN RIESE\n"
	.braille "SCHUF DIE\n"
	.braille "WAECHTER AUS\n"
	.braille "STEIN EIS ERZ.$"

@ v2.5.2: Hinweise zum Rätsel der Pforte (nur auf den Tafeln)
DesertRuins_Braille_Hinweis1:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "NUR STEIN\n"
	.braille "WECKT DEN\n"
	.braille "STEIN. STEIN\n"
	.braille "GEHE VORAN.$"

DesertRuins_Braille_Hinweis2:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "VOM TOR DREI\n"
	.braille "SCHRITTE ZUM\n"
	.braille "AUSGANG ZWEI\n"
	.braille "GEN MORGEN.$"

DesertRuins_Braille_Hinweis3:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "DORT\n"
	.braille "ZERBRICH\n"
	.braille "WAS KEINER\n"
	.braille "SIEHT.$"

DesertRuins_Text_Hinweis1:
	.string "Darunter steht kleiner:\p"
	.string "“Nur Stein weckt den Stein.\n"
	.string "Wer ihn ruft, lasse Stein\l"
	.string "vorangehen.”$"

DesertRuins_Text_Hinweis2:
	.string "Darunter steht kleiner:\p"
	.string "“Vom Tor drei Schritte zum\n"
	.string "Ausgang, dann zwei Schritte\l"
	.string "dem Morgen zu.”$"

DesertRuins_Text_Hinweis3:
	.string "Darunter steht kleiner:\p"
	.string "“Dort zerbrich, was keiner\n"
	.string "sieht.”$"

DesertRuins_Text_OhneLeser:
	.string "Lauter Punkte im Stein.\n"
	.string "Sie ergeben für dich keinen\l"
	.string "Sinn.$"

DesertRuins_Text_Leser:
	.string "Der SCHRIFTLESER piept und\n"
	.string "übersetzt die Punkte:$"

DesertRuins_Text_Tafel1:
	.string "“Vor RUNGHOLT hüteten drei\n"
	.string "Wächter die ersten Feuer\l"
	.string "der Küste.\p"
	.string "Solange die Feuer brannten,\n"
	.string "schlief das Meer.”$"

DesertRuins_Text_Tafel2:
	.string "“So schliefen der HERR DER\n"
	.string "TIEFE und der ATEM UNTER\l"
	.string "DEM MEER.\p"
	.string "Hütet die Feuer, damit sie\n"
	.string "nicht erwachen.”$"

DesertRuins_Text_Pforte:
	.string "“Ein RIESE schuf die Wächter\n"
	.string "aus Stein, aus Eis und aus\l"
	.string "Erz.\p"
	.string "Hier schläft der Wächter aus\n"
	.string "Stein.”$"

DesertRuins_Text_PforteZu:
	.string "Die Wand gibt nicht nach.\n"
	.string "Dahinter klingt es hohl.$"

DesertRuins_EventScript_Regirock::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_REGIROCK, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_REGIROCK, 40
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special StartRegiBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, DesertRuins_EventScript_DefeatedRegirock
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, DesertRuins_EventScript_RanFromRegirock
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, DesertRuins_EventScript_RanFromRegirock
	setflag FLAG_DEFEATED_REGIROCK
	release
	end

DesertRuins_EventScript_DefeatedRegirock::
	setflag FLAG_DEFEATED_REGIROCK
	goto Common_EventScript_RemoveStaticPokemon
	end

DesertRuins_EventScript_RanFromRegirock::
	setvar VAR_0x8004, SPECIES_REGIROCK
	goto Common_EventScript_LegendaryFlewAway
	end


@ ---------------------------------------------------------------- v2.5.2: Rätsel der Pforte
@ Gelöst wird es in C (src/braille_puzzles.c): ZERTRÜMMERER auf (10,24) mit einem GESTEIN-POKéMON
@ an erster Stelle im Team. Ohne Stein voran knirscht nur der Boden.
DesertRuins_EventScript_KeinStein::
	lockall
	special DoSealedChamberShakingEffect_Short
	msgbox DesertRuins_Text_KeinStein, MSGBOX_DEFAULT
	releaseall
	end

DesertRuins_EventScript_PforteOffen::
	lockall
	special DoSealedChamberShakingEffect_Long
	msgbox DesertRuins_Text_PforteOffen, MSGBOX_DEFAULT
	setvar VAR_TEMP_1, 0
	releaseall
	end

DesertRuins_EventScript_PforteIstOffen::
	msgbox DesertRuins_Text_PforteIstOffen, MSGBOX_DEFAULT
	releaseall
	end

@ ---------------------------------------------------------------- v2.5.2: REGIROCK erwacht, DIE TIEFE schlägt zu
@ v2.6.2: ILKA ist mitgekommen (FLAG_ILKA_RUINE). Sie tritt neben den Spieler, und statt zweier Einzelkämpfe
@ gibt es einen Doppelkampf: Spieler und ILKA (PARTNER_ILKA) gegen HARK und FENNA. REGIROCK wird trotzdem geraubt.
DesertRuins_EventScript_Erwachen::
	lockall
	callnative Skript_FigurenVorlagenNeu
	setflag FLAG_FLUGSPERRE
	hidefollower
	@ Der Spieler tritt vor: eine Reihe hoch und in die Mitte (8,9), vor REGIROCK
	applymovement OBJ_EVENT_ID_PLAYER, DesertRuins_Movement_Hoch
	waitmovement 0
	getplayerxy VAR_0x8004, VAR_0x8005
DesertRuins_EventScript_ZurMitte:
	goto_if_eq VAR_0x8004, 8, DesertRuins_EventScript_InDerMitte
	call_if_lt VAR_0x8004, 8, DesertRuins_EventScript_SchrittRechts
	call_if_gt VAR_0x8004, 8, DesertRuins_EventScript_SchrittLinks
	getplayerxy VAR_0x8004, VAR_0x8005
	goto DesertRuins_EventScript_ZurMitte
DesertRuins_EventScript_InDerMitte:
	applymovement OBJ_EVENT_ID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	call_if_set FLAG_ILKA_RUINE, DesertRuins_EventScript_IlkaKommtNach
	delay 30
	playmoncry SPECIES_REGIROCK, CRY_MODE_ENCOUNTER
	special DoSealedChamberShakingEffect_Short
	waitmoncry
	msgbox DesertRuins_Text_Erwacht, MSGBOX_DEFAULT
	closemessage
	delay 30
	playse SE_EXIT
	waitse
	setobjectxyperm LOCALID_RUINE_HARK, 7, 11
	setobjectxyperm LOCALID_RUINE_FENNA, 9, 11
	clearflag FLAG_RUINE_KUTTEN_WEG
	addobject LOCALID_RUINE_HARK
	addobject LOCALID_RUINE_FENNA
	msgbox DesertRuins_Text_Schritte, MSGBOX_DEFAULT
	closemessage
	call_if_set FLAG_ILKA_RUINE, DesertRuins_EventScript_IlkaDreht
	applymovement OBJ_EVENT_ID_PLAYER, DesertRuins_Movement_Erschrecken
	waitmovement 0
	msgbox DesertRuins_Text_HarkDanke, MSGBOX_DEFAULT
	msgbox DesertRuins_Text_FennaGefolgt, MSGBOX_DEFAULT
	closemessage
	goto_if_unset FLAG_ILKA_RUINE, DesertRuins_EventScript_Einzeln
	@ v2.6.2: Doppelkampf mit ILKA
	msgbox DesertRuins_Text_IlkaFrequenz, MSGBOX_DEFAULT
	msgbox DesertRuins_Text_HarkBeide, MSGBOX_DEFAULT
	msgbox DesertRuins_Text_IlkaDrei, MSGBOX_DEFAULT
	closemessage
	special SavePlayerParty
	setmultitrainerbattle TRAINER_HARK, DesertRuins_Text_HarkNiederlage, TRAINER_FENNA, DesertRuins_Text_FennaNiederlage, PARTNER_ILKA
	callnative Ruine_WaehleErsteDrei
	multi_do MULTI_BATTLE_2_VS_2
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, DesertRuins_EventScript_DoppelGewonnen
	fadescreen FADE_TO_BLACK
	special SetCB2WhiteOut
	end

DesertRuins_EventScript_DoppelGewonnen:
	settrainerflag TRAINER_HARK
	settrainerflag TRAINER_FENNA
	goto DesertRuins_EventScript_Geraet

@ Ohne ILKA (nur falls sie nicht mitgekommen ist): zwei Einzelkämpfe wie in v2.5.2
DesertRuins_EventScript_Einzeln:
	goto_if_defeated TRAINER_HARK, DesertRuins_EventScript_KampfFenna
	msgbox DesertRuins_Text_HarkKampf, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_HARK, DesertRuins_Text_HarkNiederlage
DesertRuins_EventScript_KampfFenna:
	msgbox DesertRuins_Text_FennaKampf, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_FENNA, DesertRuins_Text_FennaNiederlage
DesertRuins_EventScript_Geraet:
	msgbox DesertRuins_Text_HarkGeraet, MSGBOX_DEFAULT
	closemessage
	@ Die beiden stellen HINNERKs Gerät vor REGIROCK auf
	fadescreen FADE_TO_BLACK
	setobjectxy LOCALID_RUINE_HARK, 7, 8
	setobjectxy LOCALID_RUINE_FENNA, 9, 8
	turnobject LOCALID_RUINE_HARK, DIR_EAST
	turnobject LOCALID_RUINE_FENNA, DIR_WEST
	turnobject OBJ_EVENT_ID_PLAYER, DIR_NORTH
	call_if_set FLAG_ILKA_RUINE, DesertRuins_EventScript_IlkaHoch
	playse SE_PC_ON
	delay 30
	fadescreen FADE_FROM_BLACK
	waitse
	msgbox DesertRuins_Text_Geraet, MSGBOX_DEFAULT
	closemessage
	call_if_set FLAG_ILKA_RUINE, DesertRuins_EventScript_IlkaLanturn
	playse SE_M_CHARGE
	waitse
	playmoncry SPECIES_REGIROCK, CRY_MODE_ENCOUNTER
	fadescreenspeed FADE_TO_WHITE, 2
	special DoSealedChamberShakingEffect_Short
	waitmoncry
	fadescreenspeed FADE_FROM_WHITE, 2
	playse SE_M_CHARGE
	fadescreenspeed FADE_TO_WHITE, 1
	fadescreenspeed FADE_FROM_WHITE, 1
	waitse
	playmoncry SPECIES_REGIROCK, CRY_MODE_WEAK
	waitmoncry
	call_if_set FLAG_ILKA_RUINE, DesertRuins_EventScript_IlkaZittert
	msgbox DesertRuins_Text_Erlischt, MSGBOX_DEFAULT
	msgbox DesertRuins_Text_FennaSchleppen, MSGBOX_DEFAULT
	closemessage
	@ Sie schleppen REGIROCK fort
	fadescreen FADE_TO_BLACK
	playse SE_M_STRENGTH
	waitse
	delay 20
	playse SE_M_STRENGTH
	waitse
	delay 20
	playse SE_M_STRENGTH
	waitse
	removeobject LOCALID_RUINE_REGIROCK
	removeobject LOCALID_RUINE_HARK
	removeobject LOCALID_RUINE_FENNA
	setflag FLAG_HIDE_REGIROCK
	setflag FLAG_RUINE_KUTTEN_WEG
	setflag FLAG_REGIROCK_GERAUBT
	setvar VAR_TEMP_1, 1
	delay 40
	fadescreen FADE_FROM_BLACK
	msgbox DesertRuins_Text_Leer, MSGBOX_DEFAULT
	call_if_set FLAG_ILKA_RUINE, DesertRuins_EventScript_IlkaDanach
	clearflag FLAG_FLUGSPERRE
	releaseall
	end

@ v2.6.2: ILKA kommt durch die Pforte nach und stellt sich links neben den Spieler (7,9)
DesertRuins_EventScript_IlkaKommtNach::
	@ Sie stand im unteren Raum, außerhalb der Sicht; dort ist sie nicht geladen
	setobjectxyperm LOCALID_RUINE_ILKA, 8, 11
	setobjectmovementtype LOCALID_RUINE_ILKA, MOVEMENT_TYPE_FACE_UP
	clearflag FLAG_HIDE_ILKA_RUINE
	addobject LOCALID_RUINE_ILKA
	setobjectxy LOCALID_RUINE_ILKA, 8, 11
	turnobject LOCALID_RUINE_ILKA, DIR_NORTH
	applymovement LOCALID_RUINE_ILKA, DesertRuins_Movement_IlkaNeben
	waitmovement 0
	msgbox DesertRuins_Text_IlkaHier, MSGBOX_DEFAULT
	closemessage
	return

DesertRuins_EventScript_IlkaDreht::
	applymovement LOCALID_RUINE_ILKA, DesertRuins_Movement_Erschrecken
	return

DesertRuins_EventScript_IlkaHoch::
	turnobject LOCALID_RUINE_ILKA, DIR_NORTH
	return

DesertRuins_EventScript_IlkaLanturn::
	msgbox DesertRuins_Text_IlkaLanturn, MSGBOX_DEFAULT
	closemessage
	return

DesertRuins_EventScript_IlkaZittert::
	msgbox DesertRuins_Text_IlkaZittert, MSGBOX_DEFAULT
	closemessage
	return

@ v2.6.2: Nach dem Raub redet ILKA mit dem Spieler und geht voraus nach draußen (sie wartet vor der Ruine)
DesertRuins_EventScript_IlkaDanach::
	closemessage
	applymovement LOCALID_RUINE_ILKA, Common_Movement_FaceRight
	applymovement OBJ_EVENT_ID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	msgbox DesertRuins_Text_IlkaDanach, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_RUINE_ILKA
	setflag FLAG_HIDE_ILKA_RUINE
	delay 20
	fadescreen FADE_FROM_BLACK
	return

@ v2.6.2: ILKA im unteren Raum der Ruine
DesertRuins_EventScript_Ilka::
	lock
	faceplayer
	goto_if_set FLAG_SYS_REGIROCK_PUZZLE_COMPLETED, DesertRuins_EventScript_IlkaOffen
	msgbox DesertRuins_Text_IlkaPunkte, MSGBOX_DEFAULT
	release
	end

DesertRuins_EventScript_IlkaOffen:
	msgbox DesertRuins_Text_IlkaOffen, MSGBOX_DEFAULT
	release
	end

DesertRuins_Movement_Hoch:
	walk_up
	step_end

DesertRuins_Movement_Rechts:
	walk_right
	step_end

DesertRuins_Movement_Links:
	walk_left
	step_end

DesertRuins_EventScript_SchrittRechts:
	applymovement OBJ_EVENT_ID_PLAYER, DesertRuins_Movement_Rechts
	waitmovement 0
	return

DesertRuins_EventScript_SchrittLinks:
	applymovement OBJ_EVENT_ID_PLAYER, DesertRuins_Movement_Links
	waitmovement 0
	return

DesertRuins_Movement_IlkaNeben:
	walk_up
	walk_left
	walk_up
	face_right
	step_end

DesertRuins_EventScript_KutteNachher::
	end

DesertRuins_Movement_Erschrecken:
	face_down
	emote_exclamation_mark
	delay_16
	step_end

DesertRuins_Text_KeinStein:
	.string "Der Boden knirscht unter dem\n"
	.string "Schlag, aber er hält.\p"
	.string "Irgendetwas fehlt noch.$"

DesertRuins_Text_PforteOffen:
	.string "Ein Grollen geht durch die\n"
	.string "Ruine!\p"
	.string "In der Wand mit der Schrift\n"
	.string "hat sich ein Durchgang\l"
	.string "geöffnet.$"

DesertRuins_Text_PforteIstOffen:
	.string "Die Schrift an der Pforte ist\n"
	.string "zerbrochen. Dahinter liegt\l"
	.string "die Kammer des Wächters.$"

DesertRuins_Text_Erwacht:
	.string "Der Stein vor dir bewegt sich.\p"
	.string "Sieben Punkte glühen auf, wie\n"
	.string "die Schrift an den Tafeln.\p"
	.string "Der Wächter aus Stein ist\n"
	.string "erwacht. REGIROCK!$"

DesertRuins_Text_Schritte:
	.string "Hinter dir hallen Schritte.$"

DesertRuins_Text_HarkDanke:
	.string "HARK: Danke fürs Aufmachen.\p"
	.string "Wir starren seit Wochen auf\n"
	.string "diese Punkte. Keiner von uns\l"
	.string "kann sie lesen.$"

DesertRuins_Text_FennaGefolgt:
	.string "FENNA: Wir sind dir seit\n"
	.string "WATTENHAVEN gefolgt.\p"
	.string "GRETE sagt, nur du kannst\n"
	.string "die Schrift der Alten lesen.\p"
	.string "Also haben wir gewartet, bis\n"
	.string "du die Tür für uns öffnest.$"

DesertRuins_Text_HarkKampf:
	.string "HARK: Geh zur Seite.\n"
	.string "Der Wächter gehört der TIEFE.$"

DesertRuins_Text_HarkNiederlage:
	.string "Verdammt …\n"
	.string "FENNA, mach du!$"

DesertRuins_Text_FennaKampf:
	.string "FENNA: Du hast genug getan.\n"
	.string "Jetzt bleib einfach liegen.$"

DesertRuins_Text_FennaNiederlage:
	.string "Egal. Kämpfen müssen wir\n"
	.string "gar nicht.$"

DesertRuins_Text_HarkGeraet:
	.string "HARK: Wir brauchen nicht zu\n"
	.string "siegen. Wir haben das Gerät.\p"
	.string "Der Apotheker aus FENNHUSEN\n"
	.string "hat es uns gebaut, bevor er\l"
	.string "seinen … Unfall hatte.$"

DesertRuins_Text_Geraet:
	.string "Sie stellen einen Kasten mit\n"
	.string "Kabeln vor REGIROCK.\p"
	.string "Du kennst diese Bauweise.\n"
	.string "So sah HINNERKs Maschine im\l"
	.string "Keller aus.$"

DesertRuins_Text_Erlischt:
	.string "Das Gerät summt und zieht.\p"
	.string "Die Punkte auf REGIROCK\n"
	.string "flackern … und erlöschen.\p"
	.string "Der Wächter sinkt in sich\n"
	.string "zusammen.$"

DesertRuins_Text_FennaSchleppen:
	.string "FENNA: Fass mit an, HARK.\n"
	.string "GRETE will ihn heil.\p"
	.string "Und du: Lies ruhig weiter.\n"
	.string "Wir finden dich bei jeder Tür.$"

DesertRuins_Text_Leer:
	.string "Sie haben REGIROCK aus der\n"
	.string "Kammer geschleppt.\p"
	.string "Nur die Spuren im Sand und\n"
	.string "ein Geruch nach heißem Metall\l"
	.string "sind geblieben.$"

@ ---------------------------------------------------------------- v2.6.2: Texte mit ILKA
DesertRuins_Text_IlkaPunkte:
	.string "ILKA: Lauter Punkte. Für mich\n"
	.string "ist das nur Rauschen.\p"
	.string "Du liest, ich pass auf die\n"
	.string "Tür auf. Wie abgemacht.$"

DesertRuins_Text_IlkaOffen:
	.string "ILKA: Die Wand ist offen.\p"
	.string "Geh vor. Ich bin direkt\n"
	.string "hinter dir.$"

DesertRuins_Text_IlkaHier:
	.string "ILKA: Bin da. Ist das …\n"
	.string "ist das ein POKéMON?$"

DesertRuins_Text_IlkaFrequenz:
	.string "ILKA: Gefolgt, ja. Und dabei\n"
	.string "auf meiner Frequenz gequatscht.\p"
	.string "Zwei Tage lang. Ihr seid echt\n"
	.string "die miesesten Spione der Küste.$"

DesertRuins_Text_HarkBeide:
	.string "HARK: Die Funkerin aus der\n"
	.string "FUNKHÖHE. Auch gut.\p"
	.string "Dann gehen eben zwei von euch\n"
	.string "zu Boden.$"

DesertRuins_Text_IlkaDrei:
	.string "ILKA: Zwei gegen zwei.\n"
	.string "Nimm deine ersten drei, ich\l"
	.string "mach den Rest!$"

DesertRuins_Text_IlkaLanturn:
	.string "ILKA: Weg da von ihm!\n"
	.string "LANTURN, Donnerwelle!$"

DesertRuins_Text_IlkaZittert:
	.string "ILKA: LANTURN? Es zittert …\p"
	.string "Das Ding zieht an allem, was\n"
	.string "Strom hat! Ich komm nicht ran!$"

DesertRuins_Text_IlkaDanach:
	.string "ILKA: Verdammt. Ich hab sie\n"
	.string "im Funk gehört und konnte\l"
	.string "trotzdem nichts machen.\p"
	.string "Der Kasten … so hat HINNERK\n"
	.string "gebaut, oder? Der Apotheker.\p"
	.string "Drei Wächter, steht auf der\n"
	.string "Tafel. Stein, Eis und Erz.\p"
	.string "Die holen sich alle drei.\n"
	.string "Fragt sich nur: wofür?\p"
	.string "Komm, raus hier. Ich bring\n"
	.string "dich noch ein Stück.$"
