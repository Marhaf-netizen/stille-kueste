@ KLOSTER STILLWASSER (v2.8) – Kloster östlich der FUNKHÖHE, Karte aus tools/claude/gen_kloster.py.
@ KLOSTERKIRCHE (Tür (16,8), MAP_KLOSTER_KIRCHE) mit MUTTER AGNES, GÄSTEHAUS der Abtrünnigen (Tür (10,15)),
@ KLOSTERKÜCHE (Tür (20,15)). Ball DUFTBEUTEL, verstecktes SAHNEHÄUBCHEN im rechten Klostergarten.
@ Der KREUZGANG (Arena 6) liegt hinter der verriegelten Tür links in der KIRCHE (bis v2.9).

Kloster_MapScripts::
	.byte 0

Kloster_EventScript_Pfoertnerin::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 48, Kloster_EventScript_PfoertnerinDanach
	msgbox Kloster_Text_Pfoertnerin, MSGBOX_DEFAULT
	release
	end

Kloster_EventScript_PfoertnerinDanach:
	msgbox Kloster_Text_PfoertnerinDanach, MSGBOX_DEFAULT
	release
	end

Kloster_EventScript_Novize::
	msgbox Kloster_Text_Novize, MSGBOX_NPC
	end

Kloster_EventScript_SchildKirche::
	msgbox Kloster_Text_SchildKirche, MSGBOX_SIGN
	end

Kloster_EventScript_SchildOrt::
	msgbox Kloster_Text_SchildOrt, MSGBOX_SIGN
	end

Kloster_Text_Pfoertnerin:
	.string "Willkommen im KLOSTER\n"
	.string "STILLWASSER.\p"
	.string "SMILLA hat uns gefunkt. Du\n"
	.string "bist das Kind, dessen Vater\l"
	.string "auf dem Boot war.\p"
	.string "MUTTER AGNES erwartet dich\n"
	.string "in der KIRCHE.$"

Kloster_Text_PfoertnerinDanach:
	.string "Die Tür der KIRCHE steht\n"
	.string "immer offen.\p"
	.string "Nur die zum KREUZGANG nicht.\n"
	.string "Die öffnet MUTTER AGNES\l"
	.string "selbst, wenn es Zeit ist.$"

Kloster_Text_Novize:
	.string "Ich fege den Hof jeden Tag.\n"
	.string "MUTTER AGNES sagt, Arbeit\l"
	.string "macht den Kopf leer.\p"
	.string "Meiner wird nie leer.$"

Kloster_Text_SchildKirche:
	.string "KLOSTERKIRCHE\p"
	.string "Gebet zu jeder Stunde.\n"
	.string "Der KREUZGANG ist geschlossen.$"

Kloster_Text_SchildOrt:
	.string "KLOSTER STILLWASSER\p"
	.string "Gäste sind willkommen.\n"
	.string "Kutten bleiben draußen.$"
