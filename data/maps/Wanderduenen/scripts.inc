@ Wanderdünen – Route östlich von WATTENHAVEN (v2.5.1), Dünen wie auf Sylt, Sandsturm.
@ Karte aus tools/claude/gen_wanderduenen.py (General + Mauville, Sand aus Route 111). Links (Versatz 0) WATTENHAVEN.
@ Wild Lv 26-30 (seit v2.5.13.1): Sandan, Knacklion, Hippopotas, Sankabuh, selten Kabuto, Schilterus, Aerodactyl, seit v2.5.18 Kaumalat Lv 19-22 (1 %),
@ seit v2.5.13.3 nur im welligen Sand der Duenenfelder.
@ Trainer (v2.5.13.3): ARCHAEOLOGE GERRIT = TRAINER_CHIP, ARCHAEOLOGE TAMMO = TRAINER_GARRISON,
@ PICKNICKERIN ELSKE = TRAINER_CELIA, CAMPER BENNO = TRAINER_DUDLEY (v2.5.18, zeigt KAUMALAT). Items: Pudersand, Hypertrank, TM Sandsturm (FLAG_UNUSED_0x2AC-0x2AE).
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

@ ---------------------------------------------------------------
@ Trainer (v2.5.13.3)
Wanderduenen_EventScript_Gerrit::
	trainerbattle_single TRAINER_CHIP, Wanderduenen_Text_GerritIntro, Wanderduenen_Text_GerritDefeat
	msgbox Wanderduenen_Text_GerritPost, MSGBOX_AUTOCLOSE
	end

Wanderduenen_EventScript_Tammo::
	trainerbattle_single TRAINER_GARRISON, Wanderduenen_Text_TammoIntro, Wanderduenen_Text_TammoDefeat
	msgbox Wanderduenen_Text_TammoPost, MSGBOX_AUTOCLOSE
	end

Wanderduenen_EventScript_Elske::
	trainerbattle_single TRAINER_CELIA, Wanderduenen_Text_ElskeIntro, Wanderduenen_Text_ElskeDefeat
	msgbox Wanderduenen_Text_ElskePost, MSGBOX_AUTOCLOSE
	end

Wanderduenen_EventScript_Benno::
	trainerbattle_single TRAINER_DUDLEY, Wanderduenen_Text_BennoIntro, Wanderduenen_Text_BennoDefeat
	msgbox Wanderduenen_Text_BennoPost, MSGBOX_AUTOCLOSE
	end

Wanderduenen_Text_BennoIntro:
	.string "Pssst! Nicht so laut!\p"
	.string "Hier im Sand schlafen kleine\n"
	.string "Landhaie. Mein KAUMALAT hab\l"
	.string "ich hier gefunden!$"

Wanderduenen_Text_BennoDefeat:
	.string "Autsch! Die Zähne hat es\n"
	.string "wohl nur für mich.$"

Wanderduenen_Text_BennoPost:
	.string "Wilde KAUMALAT sind ganz\n"
	.string "selten und noch klein.\p"
	.string "Sie graben sich im welligen\n"
	.string "Sand ein. Man muss Glück haben\l"
	.string "und lange suchen.\p"
	.string "Aber wer eins großzieht,\n"
	.string "hat später einen Drachen!$"

Wanderduenen_Text_GerritIntro:
	.string "Die Punkte am Hügel sind älter\n"
	.string "als jede Karte der Küste.\p"
	.string "Und du trampelst hier rum!$"

Wanderduenen_Text_GerritDefeat:
	.string "Gut. Dann trampel weiter.$"

Wanderduenen_Text_GerritPost:
	.string "Die Alten haben da drin etwas\n"
	.string "eingeschlossen. Mit Absicht.\p"
	.string "Manche Türen macht man besser\n"
	.string "nicht auf.$"

Wanderduenen_Text_TammoIntro:
	.string "Der Sand wandert und legt\n"
	.string "jeden Winter was frei.\p"
	.string "Scherben, Knochen …\n"
	.string "Und manchmal POKéMON!$"

Wanderduenen_Text_TammoDefeat:
	.string "Verschüttet.\n"
	.string "Wie meine Grabung.$"

Wanderduenen_Text_TammoPost:
	.string "Letzten Winter lag hier ein\n"
	.string "Fischerboot im Sand. Mitten in\l"
	.string "den Dünen.\p"
	.string "Kein Mensch weiß, wie es\n"
	.string "hergekommen ist.$"

Wanderduenen_Text_ElskeIntro:
	.string "Picknick am Strand, hab ich\n"
	.string "gesagt. Bei dem Sturm!\p"
	.string "Dann wenigstens ein Kampf!$"

Wanderduenen_Text_ElskeDefeat:
	.string "Jetzt ist auch noch Sand\n"
	.string "im Brot.$"

Wanderduenen_Text_ElskePost:
	.string "Meine Mutter sagt, früher war\n"
	.string "hier alles Wiese.\p"
	.string "Dann kam das Meer näher.\n"
	.string "Jedes Jahr ein Stück.$"
