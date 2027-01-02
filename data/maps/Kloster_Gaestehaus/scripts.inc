@ GÄSTEHAUS im KLOSTER STILLWASSER (v2.8): Abtrünnige der TIEFE. RIEKE hat für die Sekte den
@ FÄHIGKEITSWANDLER gebaut und bringt ihn in die Basis des Spielers (FLAG_WANDLER_ZUGESAGT; bis zum Einbau
@ steht sie in der Basis, FLAG_KL_RIEKE_WEG / FLAG_BASIS_RIEKE_WEG). JOHANN erzählt, warum man dem Propheten folgt.

Kloster_Gaestehaus_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Kloster_Gaestehaus_OnTransition
	.byte 0

Kloster_Gaestehaus_OnTransition:
	clearflag FLAG_KL_RIEKE_WEG
	goto_if_unset FLAG_WANDLER_ZUGESAGT, Kloster_Gaestehaus_OnTransitionEnde
	goto_if_set FLAG_BASIS_WANDLER, Kloster_Gaestehaus_OnTransitionEnde
	setflag FLAG_KL_RIEKE_WEG
Kloster_Gaestehaus_OnTransitionEnde:
	end

Kloster_EventScript_Rieke::
	lock
	faceplayer
	goto_if_set FLAG_BASIS_WANDLER, Kloster_EventScript_RiekeDanach
	msgbox Kloster_Text_Rieke1, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Kloster_EventScript_RiekeNein
	msgbox Kloster_Text_RiekeJa, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_WANDLER_ZUGESAGT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_KL_RIEKE
	setflag FLAG_KL_RIEKE_WEG
	fadescreen FADE_FROM_BLACK
	msgbox Kloster_Text_RiekeWeg, MSGBOX_DEFAULT
	release
	end

Kloster_EventScript_RiekeNein:
	msgbox Kloster_Text_RiekeNein, MSGBOX_DEFAULT
	release
	end

Kloster_EventScript_RiekeDanach:
	msgbox Kloster_Text_RiekeDanach, MSGBOX_DEFAULT
	release
	end

Kloster_EventScript_Johann::
	msgbox Kloster_Text_Johann, MSGBOX_NPC
	end

Kloster_Text_Rieke1:
	.string "Guck nicht so. Ja, das ist\n"
	.string "eine Kutte. Ich hab keine\l"
	.string "andere.\p"
	.string "Ich bin RIEKE. Bei der TIEFE\n"
	.string "hab ich die Maschinen gebaut.\p"
	.string "Eine davon gibt einem POKéMON\n"
	.string "eine andere FÄHIGKEIT. Wir\l"
	.string "nannten sie den WANDLER.\p"
	.string "Für die Taucher. Ihre POKéMON\n"
	.string "sollten länger unten bleiben\l"
	.string "und die Kälte nicht spüren.\p"
	.string "Ich wollte nicht mehr. Ich bin\n"
	.string "nachts abgehauen, mit dem\l"
	.string "letzten WANDLER im Rucksack.\p"
	.string "Du kämpfst gegen sie, ja?\n"
	.string "Dann soll er dir gehören.\p"
	.string "Hast du einen sicheren Ort für\n"
	.string "so ein Ding? Einen Keller?$"

Kloster_Text_RiekeJa:
	.string "Unter der APOTHEKE in\n"
	.string "FENNHUSEN? HINNERKs Keller?\p"
	.string "Ha. Den kenn ich. Da hat die\n"
	.string "TIEFE früher Ware gelagert.\p"
	.string "Ich bring dir den WANDLER hin\n"
	.string "und bau ihn ein. Geh schon\l"
	.string "vor, ich komm nach.$"

Kloster_Text_RiekeWeg:
	.string "RIEKE hat ihren Rucksack\n"
	.string "geschnürt und ist gegangen.$"

Kloster_Text_RiekeNein:
	.string "Dann überleg es dir. Ich bin\n"
	.string "hier. Wohin soll ich auch?$"

Kloster_Text_RiekeDanach:
	.string "RIEKE: Er läuft? Gut.\p"
	.string "Nimm ihn für was Gutes. Ich\n"
	.string "hab lang genug das Falsche\l"
	.string "damit gemacht.$"

Kloster_Text_Johann:
	.string "Ich war drei Jahre bei der\n"
	.string "TIEFE. Drei Jahre Salz und\l"
	.string "Gesang und Schweigen.\p"
	.string "Weißt du, warum man ihm folgt?\n"
	.string "Weil er einem zuhört. Wie\l"
	.string "sonst keiner.\p"
	.string "Er hat mir gesagt, meine Tochter\n"
	.string "kommt zurück, wenn das Meer\l"
	.string "aufwacht.\p"
	.string "Sie kommt nicht zurück. Das\n"
	.string "weiß ich jetzt. Aber ich hab\l"
	.string "es so gern geglaubt.$"
