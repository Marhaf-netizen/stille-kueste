@ Pokémon-Center der Funkhöhe (v2.2). Figuren sprechen über data/scripts/zufallstexte.inc.
FortreeCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FortreeCity_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, FortreeCity_PokemonCenter_1F_OnFrame
	.byte 0

FortreeCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_FORTREE_CITY
	setvar VAR_0x800A, LOCALID_FUNK_CENTER_TREPPE
	call Funkraum_EventScript_TreppeLaden
	end

@ v2.3.5: Einführung in den Funkraum beim ersten Besuch nach EDDAs Orden
FortreeCity_PokemonCenter_1F_OnFrame:
	map_script_2 VAR_TEMP_5, 1, FortreeCity_PokemonCenter_1F_EventScript_Funkraum
	.2byte 0

FortreeCity_PokemonCenter_1F_EventScript_Funkraum:
	setvar VAR_0x800A, LOCALID_FUNK_CENTER_TREPPE
	goto Funkraum_EventScript_Einfuehrung
	end

FortreeCity_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_FORTREE_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end
