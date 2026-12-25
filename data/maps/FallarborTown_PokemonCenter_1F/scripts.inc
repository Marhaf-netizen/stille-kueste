@ Pokémon-Center von Fennhusen (v1.5). Figuren sprechen über data/scripts/zufallstexte.inc.
FallarborTown_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FallarborTown_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, FallarborTown_PokemonCenter_1F_OnFrame
	.byte 0

FallarborTown_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_FALLARBOR_TOWN
	setvar VAR_0x800A, LOCALID_FENN_CENTER_TREPPE
	call Funkraum_EventScript_TreppeLaden
	end

@ v2.3.5: Einführung in den Funkraum beim ersten Besuch nach EDDAs Orden
FallarborTown_PokemonCenter_1F_OnFrame:
	map_script_2 VAR_TEMP_5, 1, FallarborTown_PokemonCenter_1F_EventScript_Funkraum
	.2byte 0

FallarborTown_PokemonCenter_1F_EventScript_Funkraum:
	setvar VAR_0x800A, LOCALID_FENN_CENTER_TREPPE
	goto Funkraum_EventScript_Einfuehrung
	end

FallarborTown_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_FALLARBOR_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end
