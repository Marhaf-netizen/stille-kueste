@ KLOSTERKIRCHE (v2.8), Layout des Pyrobergs 1F (Gedenksteine der Ertrunkenen). MUTTER AGNES erzählt, wie
@ DIE TIEFE begann, und nennt den Propheten nicht beim Namen (Stand 47 -> 48). Die Tür links (3-4,6) führt in
@ den KREUZGANG (Arena 6, v2.9) und ist bis dahin verriegelt (ON_LOAD macht die Matte unbegehbar); die Treppe oben (11,1) zum TURM mit dem
@ KLOSTERLICHT bewacht eine Schwester. Die Heilerin (20,8) heilt das Team. Ball LEUCHTSTEIN im linken Flügel.

Kloster_Kirche_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Kloster_Kirche_OnLoad
	.byte 0

@ Kreuzgangtür zu: die Matte (3-4,6) ist bis v2.9 nicht begehbar, Ansehen zeigt den Text
Kloster_Kirche_OnLoad:
	setmetatile 3, 6, 0x206, TRUE
	setmetatile 4, 6, 0x207, TRUE
	end

Kloster_EventScript_Agnes::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 48, Kloster_EventScript_AgnesDanach
	msgbox Kloster_Text_Agnes1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KL_AGNES, Common_Movement_FaceUp
	waitmovement 0
	delay 30
	msgbox Kloster_Text_Agnes2, MSGBOX_DEFAULT
	closemessage
	faceplayer
	msgbox Kloster_Text_Agnes3, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 48
	release
	end

Kloster_EventScript_AgnesDanach:
	msgbox Kloster_Text_AgnesDanach, MSGBOX_DEFAULT
	release
	end

Kloster_EventScript_Turmschwester::
	msgbox Kloster_Text_Turmschwester, MSGBOX_NPC
	end

Kloster_EventScript_Heilerin::
	lock
	faceplayer
	msgbox Kloster_Text_Heilerin, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special HealPlayerParty
	playfanfare MUS_HEAL
	waitfanfare
	fadescreen FADE_FROM_BLACK
	msgbox Kloster_Text_Geheilt, MSGBOX_DEFAULT
	release
	end

Kloster_EventScript_Trauernd::
	msgbox Kloster_Text_Trauernd, MSGBOX_NPC
	end

Kloster_EventScript_Kreuzgang::
	msgbox Kloster_Text_Kreuzgang, MSGBOX_SIGN
	end

Kloster_Text_Agnes1:
	.string "MUTTER AGNES: Da bist du ja.\n"
	.string "SMILLA hat mir von dir\l"
	.string "erzählt. Bleib stehen. Was\l"
	.string "ich erzähle, hört man besser\l"
	.string "im Stehen.\p"
	.string "Vor vielen Jahren kam ein\n"
	.string "Fischer zu uns herauf. Jede\l"
	.string "Nacht. Er kniete da vorn und\l"
	.string "sprach mit dem Wasser.\p"
	.string "Ich war jung. Ich saß bei ihm\n"
	.string "und hörte zu. Er erzählte von\l"
	.string "RUNGHOLT.\p"
	.string "Von etwas, das unter dem Watt\n"
	.string "schläft. Das atmet. Das alles\l"
	.string "zurückgibt, was das Meer\l"
	.string "nimmt, wenn man es weckt.$"

Kloster_Text_Agnes2:
	.string "Ich habe ihm geglaubt. Ich war\n"
	.string "die Erste, die ihm gefolgt\l"
	.string "ist. Vor allen anderen.\p"
	.string "Wir waren zu fünft. Wir sangen\n"
	.string "am Strand. Wir ließen Lichter\l"
	.string "aufs Wasser. Wir nannten uns\l"
	.string "DIE TIEFE. Das war mein Wort.\p"
	.string "Dann wollte er mehr. Er sagte,\n"
	.string "das Meer will erst etwas\l"
	.string "haben, bevor es etwas gibt.\p"
	.string "Das erste Boot, das nicht\n"
	.string "wiederkam, war kein Unglück.\p"
	.string "Ich habe es in seinen Augen\n"
	.string "gesehen. In der Nacht bin\l"
	.string "ich gegangen.$"

Kloster_Text_Agnes3:
	.string "Seinen Namen sage ich nicht.\n"
	.string "Nicht hier, nicht vor den\l"
	.string "Steinen der Ertrunkenen.\p"
	.string "Er hat seine Frau ans Meer\n"
	.string "verloren.\p"
	.string "Mehr musst du nicht wissen.\n"
	.string "Noch nicht.\p"
	.string "Im GÄSTEHAUS wohnen Leute wie\n"
	.string "ich. Sie haben die Kutte\l"
	.string "getragen und sind gegangen.\l"
	.string "Sprich mit ihnen.\p"
	.string "Den KREUZGANG öffne ich dir\n"
	.string "noch nicht. Erst muss ich\l"
	.string "wissen, ob du kämpfst, um zu\l"
	.string "retten, oder um zu strafen.$"

Kloster_Text_AgnesDanach:
	.string "MUTTER AGNES: Sprich mit denen\n"
	.string "im GÄSTEHAUS. Der KREUZGANG\l"
	.string "bleibt noch zu.\p"
	.string "Ich bete für dich. Und für\n"
	.string "ihn. Das ist das Schwerste.$"

Kloster_Text_Turmschwester:
	.string "Die Treppe führt in den TURM.\n"
	.string "Dort oben steht das\l"
	.string "KLOSTERLICHT.\p"
	.string "Es ist aus, seit die Kutten\n"
	.string "kamen. Nur MUTTER AGNES darf\l"
	.string "es wieder anzünden.$"

Kloster_Text_Heilerin:
	.string "Du siehst müde aus. Lass\n"
	.string "deine POKéMON ausruhen.$"

Kloster_Text_Geheilt:
	.string "Das Wasser aus unserem\n"
	.string "Brunnen heilt. Das Meer nicht.$"

Kloster_Text_Trauernd:
	.string "Jeder Stein hier steht für\n"
	.string "einen, den das Meer behalten\l"
	.string "hat. Ohne Grab, ohne Leiche.\p"
	.string "Dieser ist für meinen Sohn.\n"
	.string "Seit dem Herbst fehlt er.$"

Kloster_Text_Kreuzgang:
	.string "Eine schwere Tür aus Eichenholz.\n"
	.string "Dahinter liegt der KREUZGANG.\p"
	.string "Sie ist von innen verriegelt.$"
