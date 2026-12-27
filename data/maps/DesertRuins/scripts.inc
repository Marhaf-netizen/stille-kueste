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
	call_if_unset FLAG_DEFEATED_REGIROCK, DesertRuins_EventScript_ShowRegirock
	end

DesertRuins_EventScript_ShowRegirock::
	clearflag FLAG_HIDE_REGIROCK
	return

@ DÜNENRUINE (v2.5.1): Tafeln in der SCHRIFT DER ALTEN. Ohne SCHRIFTLESER nur Punkte, mit ihm die
@ Punkte und danach die deutsche Übersetzung. Die Pforte (7-9,20) bleibt bis v2.5.2 zu
@ (ShouldDoBrailleRegirockEffect in src/braille_puzzles.c ist abgeschaltet).
DesertRuins_EventScript_CaveEntranceMiddle::
	lockall
	goto_if_set FLAG_SYS_REGIROCK_PUZZLE_COMPLETED, DesertRuins_EventScript_BigHoleInWall
	braillemsgbox DesertRuins_Braille_Pforte1
	braillemsgbox DesertRuins_Braille_Pforte2
	checkitem ITEM_SCHRIFTLESER
	goto_if_eq VAR_RESULT, FALSE, DesertRuins_EventScript_NurPunkte
	call DesertRuins_EventScript_LeserPiept
	msgbox DesertRuins_Text_Pforte, MSGBOX_DEFAULT
	releaseall
	end

DesertRuins_EventScript_BigHoleInWall::
	msgbox gText_BigHoleInTheWall, MSGBOX_DEFAULT
	releaseall
	end

DesertRuins_EventScript_CaveEntranceSide::
	lockall
	msgbox DesertRuins_Text_Wand, MSGBOX_DEFAULT
	releaseall
	end

DesertRuins_EventScript_TafelLinks::
	lockall
	braillemsgbox DesertRuins_Braille_Links1
	braillemsgbox DesertRuins_Braille_Links2
	checkitem ITEM_SCHRIFTLESER
	goto_if_eq VAR_RESULT, FALSE, DesertRuins_EventScript_NurPunkte
	call DesertRuins_EventScript_LeserPiept
	msgbox DesertRuins_Text_Links, MSGBOX_DEFAULT
	releaseall
	end

DesertRuins_EventScript_TafelRechts::
	lockall
	braillemsgbox DesertRuins_Braille_Rechts1
	braillemsgbox DesertRuins_Braille_Rechts2
	checkitem ITEM_SCHRIFTLESER
	goto_if_eq VAR_RESULT, FALSE, DesertRuins_EventScript_NurPunkte
	call DesertRuins_EventScript_LeserPiept
	msgbox DesertRuins_Text_Rechts, MSGBOX_DEFAULT
	releaseall
	end

DesertRuins_EventScript_NurPunkte:
	msgbox DesertRuins_Text_NurPunkte, MSGBOX_DEFAULT
	releaseall
	end

DesertRuins_EventScript_LeserPiept:
	playse SE_BALL_TRAY_ENTER
	waitse
	msgbox DesertRuins_Text_LeserPiept, MSGBOX_DEFAULT
	return

DesertRuins_Text_NurPunkte:
	.string "Reihen von Punkten, tief in\n"
	.string "den Stein geritzt.\p"
	.string "Eine Schrift? Lesen kannst\n"
	.string "du sie nicht.$"

DesertRuins_Text_LeserPiept:
	.string "Der SCHRIFTLESER am POKéDEX\n"
	.string "piept und tastet die Punkte\l"
	.string "ab. Auf dem Schirm steht:$"

DesertRuins_Text_Links:
	.string "“Vor RUNGHOLT hüteten drei\n"
	.string "Wächter die ersten Feuer der\l"
	.string "Küste.\p"
	.string "Sie wachten, damit der Herr\n"
	.string "der Tiefe schläft.”$"

DesertRuins_Text_Rechts:
	.string "“Und mit ihm der Atem unter\n"
	.string "dem Meer.\p"
	.string "Ein Riese formte die Wächter\n"
	.string "aus Fels, Eis und Eisen.”$"

DesertRuins_Text_Pforte:
	.string "“Hier schläft der erste\n"
	.string "Wächter.\p"
	.string "Die Pforte öffnet sich nur\n"
	.string "dem, der lesen kann.”\p"
	.string "Die Wand rührt sich nicht.$"

DesertRuins_Text_Wand:
	.string "Eine Wand aus großen Steinen.\n"
	.string "Die Fugen sind voller Sand.$"

DesertRuins_Braille_Links1:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "VOR RUNGHOLT\n"
	.braille "HUETETEN\n"
	.braille "DREI WAECHTER\n"
	.braille "DIE ERSTEN\n"
	.braille "FEUER.$"

DesertRuins_Braille_Links2:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "SIE WACHTEN,\n"
	.braille "DAMIT DER\n"
	.braille "HERR DER\n"
	.braille "TIEFE\n"
	.braille "SCHLAEFT.$"

DesertRuins_Braille_Rechts1:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "UND MIT IHM\n"
	.braille "DER ATEM\n"
	.braille "UNTER DEM\n"
	.braille "MEER.$"

DesertRuins_Braille_Rechts2:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "EIN RIESE\n"
	.braille "FORMTE DIE\n"
	.braille "WAECHTER\n"
	.braille "AUS FELS,\n"
	.braille "EIS, EISEN.$"

DesertRuins_Braille_Pforte1:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "HIER\n"
	.braille "SCHLAEFT\n"
	.braille "DER ERSTE\n"
	.braille "WAECHTER.$"

DesertRuins_Braille_Pforte2:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "DIE PFORTE\n"
	.braille "OEFFNET SICH\n"
	.braille "NUR DEM,\n"
	.braille "DER LESEN\n"
	.braille "KANN.$"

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

