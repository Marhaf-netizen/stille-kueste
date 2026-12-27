@ Wanderdünen – Route östlich von WATTENHAVEN (v2.5.1), Dünen wie auf Sylt, Sandsturm.
@ Karte aus tools/claude/gen_wanderduenen.py (General + Mauville, Sand aus Route 111). Links (Versatz 0) WATTENHAVEN.
@ Wild Lv 32-36: Sandan, Knacklion, Hippopotas, Sankabuh, selten Kabuto, Schilterus, Aerodactyl.
@ Die Ruine (Tür 26,7) führt in die DÜNENRUINE (MAP_DESERT_RUINS). Versteckt oben rechts (36,3) das DÜNENKRAUT
@ (FLAG_HIDDEN_ITEM_ROUTE_128_HEART_SCALE_2) für MAIKs Nebenquest.

Wanderduenen_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Wanderduenen_OnTransition
	.byte 0

Wanderduenen_OnTransition:
	call Grauwasser_EventScript_SetTime
	end

Wanderduenen_EventScript_Schild::
	msgbox Wanderduenen_Text_Schild, MSGBOX_SIGN
	end

Wanderduenen_Text_Schild:
	.string "WANDERDÜNEN\p"
	.string "Die Dünen wandern jedes Jahr\n"
	.string "ein Stück. Bei Sturm bleibt\l"
	.string "man lieber in der Stadt!$"
