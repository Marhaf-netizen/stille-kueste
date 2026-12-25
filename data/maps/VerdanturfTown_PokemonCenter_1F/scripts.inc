@ Pokémon-Center von Salzhöft (v1.8). Figuren sprechen über data/scripts/zufallstexte.inc.
VerdanturfTown_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, VerdanturfTown_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, VerdanturfTown_PokemonCenter_1F_OnFrame
	.byte 0

VerdanturfTown_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_VERDANTURF_TOWN
	setvar VAR_0x800A, LOCALID_SALZ_CENTER_TREPPE
	call Funkraum_EventScript_TreppeLaden
	end

@ v2.3.5: Einführung in den Funkraum beim ersten Besuch nach EDDAs Orden
VerdanturfTown_PokemonCenter_1F_OnFrame:
	map_script_2 VAR_TEMP_5, 1, VerdanturfTown_PokemonCenter_1F_EventScript_Funkraum
	.2byte 0

VerdanturfTown_PokemonCenter_1F_EventScript_Funkraum:
	setvar VAR_0x800A, LOCALID_SALZ_CENTER_TREPPE
	goto Funkraum_EventScript_Einfuehrung
	end

VerdanturfTown_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_VERDANTURF_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end
