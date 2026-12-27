@ Pokémon-Center von WATTENHAVEN (v2.5). Oben der FUNKRAUM wie in allen Centern (v2.3.5).
MossdeepCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MossdeepCity_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, MossdeepCity_PokemonCenter_1F_OnFrame
	.byte 0

MossdeepCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_MOSSDEEP_CITY
	setvar VAR_0x800A, LOCALID_WATT_CENTER_TREPPE
	call Funkraum_EventScript_TreppeLaden
	end

MossdeepCity_PokemonCenter_1F_OnFrame:
	map_script_2 VAR_TEMP_5, 1, MossdeepCity_PokemonCenter_1F_EventScript_Funkraum
	.2byte 0

MossdeepCity_PokemonCenter_1F_EventScript_Funkraum:
	setvar VAR_0x800A, LOCALID_WATT_CENTER_TREPPE
	goto Funkraum_EventScript_Einfuehrung
	end

MossdeepCity_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_MOSSDEEP_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

MossdeepCity_PokemonCenter_1F_EventScript_Seemann::
	msgbox MossdeepCity_PokemonCenter_1F_Text_Seemann, MSGBOX_NPC
	end

MossdeepCity_PokemonCenter_1F_EventScript_Frau::
	msgbox MossdeepCity_PokemonCenter_1F_Text_Frau, MSGBOX_NPC
	end

MossdeepCity_PokemonCenter_1F_Text_Seemann:
	.string "Ich warte auf die Flut.\n"
	.string "Bei Ebbe kommt hier kein\l"
	.string "Boot raus und keins rein.\p"
	.string "Gut, dass es ein CENTER gibt.\n"
	.string "Hier ist es wenigstens warm.$"

MossdeepCity_PokemonCenter_1F_Text_Frau:
	.string "Mein Bruder ist Taucher.\n"
	.string "Er sagt, im Watt liegen noch\l"
	.string "die Mauern einer alten Stadt.\p"
	.string "Bei Ebbe sieht man manchmal\n"
	.string "die Spitze vom Kirchturm.$"
