SlateportCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SlateportCity_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, SlateportCity_PokemonCenter_1F_OnFrame
	.byte 0

SlateportCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_SLATEPORT_CITY
	call Common_EventScript_UpdateBrineyLocation
	setvar VAR_0x800A, LOCALID_ANKER_CENTER_TREPPE
	call Funkraum_EventScript_TreppeLaden
	end

@ v2.3.5: Einführung in den Funkraum beim ersten Besuch nach EDDAs Orden
SlateportCity_PokemonCenter_1F_OnFrame:
	map_script_2 VAR_TEMP_5, 1, SlateportCity_PokemonCenter_1F_EventScript_Funkraum
	.2byte 0

SlateportCity_PokemonCenter_1F_EventScript_Funkraum:
	setvar VAR_0x800A, LOCALID_ANKER_CENTER_TREPPE
	goto Funkraum_EventScript_Einfuehrung
	end

SlateportCity_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_SLATEPORT_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

SlateportCity_PokemonCenter_1F_EventScript_Sailor::
	msgbox SlateportCity_PokemonCenter_1F_Text_RaiseDifferentTypesOfPokemon, MSGBOX_NPC
	end

SlateportCity_PokemonCenter_1F_EventScript_Woman::
	msgbox SlateportCity_PokemonCenter_1F_Text_TradedMonWithFriend, MSGBOX_NPC
	end

SlateportCity_PokemonCenter_1F_Text_RaiseDifferentTypesOfPokemon:
	.string "Mein Schiff liegt seit drei\n"
	.string "Wochen fest. Kein Kapitän will\l"
	.string "hinaus.\p"
	.string "Bei Windstille singt das\n"
	.string "Wasser. Ich schwöre es dir.$"

SlateportCity_PokemonCenter_1F_Text_TradedMonWithFriend:
	.string "EDDAS POKéMON kommen von oben.\n"
	.string "Mein Team hat sie kaum berührt.\p"
	.string "Gestein oder Elektro hilft\n"
	.string "gegen alles, was fliegt.$"
