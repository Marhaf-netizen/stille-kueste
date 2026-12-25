DewfordTown_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, DewfordTown_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, DewfordTown_PokemonCenter_1F_OnFrame
	.byte 0

DewfordTown_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_DEWFORD_TOWN
	call Common_EventScript_UpdateBrineyLocation
	setvar VAR_0x800A, LOCALID_GRAU_CENTER_TREPPE
	call Funkraum_EventScript_TreppeLaden
	end

@ v2.3.5: Einführung in den Funkraum beim ersten Besuch nach EDDAs Orden
DewfordTown_PokemonCenter_1F_OnFrame:
	map_script_2 VAR_TEMP_5, 1, DewfordTown_PokemonCenter_1F_EventScript_Funkraum
	.2byte 0

DewfordTown_PokemonCenter_1F_EventScript_Funkraum:
	setvar VAR_0x800A, LOCALID_GRAU_CENTER_TREPPE
	goto Funkraum_EventScript_Einfuehrung
	end

DewfordTown_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_DEWFORD_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

DewfordTown_PokemonCenter_1F_EventScript_PokefanF::
	msgbox DewfordTown_PokemonCenter_1F_Text_StoneCavern, MSGBOX_NPC
	end

DewfordTown_PokemonCenter_1F_EventScript_Man::
	msgbox DewfordTown_PokemonCenter_1F_Text_FaintedMonCanUseHM, MSGBOX_NPC
	end

DewfordTown_PokemonCenter_1F_Text_StoneCavern:
	.string "Früher war es hier voll mit\n"
	.string "Fischern und ihren POKéMON.\p"
	.string "Jetzt kommen nur noch die, die\n"
	.string "am Strand angespült werden.$"

DewfordTown_PokemonCenter_1F_Text_FaintedMonCanUseHM:
	.string "Die Schwester sagt, die POKéMON\n"
	.string "aus dem Meer sind seltsam still.\p"
	.string "Als hätten sie vor etwas Angst.$"
