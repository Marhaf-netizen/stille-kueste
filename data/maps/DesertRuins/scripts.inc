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
	call_if_unset FLAG_DEFEATED_REGIROCK, DesertRuins_EventScript_ShowRegirock
	end

DesertRuins_EventScript_ShowRegirock::
	clearflag FLAG_HIDE_REGIROCK
	return

@ v2.5.1: DÜNENRUINE in den WANDERDÜNEN. Tafeln in der SCHRIFT DER ALTEN (Punktschrift): ohne den SCHRIFTLESER
@ nur die Punkte, mit ihm danach die Übersetzung. Die Pforte (7-9, 20) bleibt bis v2.5.2 zu
@ (ShouldDoBrailleRegirockEffect in src/braille_puzzles.c gibt bis dahin FALSE zurück).
DesertRuins_EventScript_Tafel1::
	lockall
	braillemsgbox DesertRuins_Braille_Tafel1
	setvar VAR_0x8004, 1
	goto DesertRuins_EventScript_Uebersetzen

DesertRuins_EventScript_Tafel2::
	lockall
	braillemsgbox DesertRuins_Braille_Tafel2
	setvar VAR_0x8004, 2
	goto DesertRuins_EventScript_Uebersetzen

DesertRuins_EventScript_Pforte::
	lockall
	braillemsgbox DesertRuins_Braille_Pforte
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
	return

DesertRuins_EventScript_Text2:
	msgbox DesertRuins_Text_Tafel2, MSGBOX_DEFAULT
	return

DesertRuins_EventScript_Text3:
	msgbox DesertRuins_Text_Pforte, MSGBOX_DEFAULT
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

