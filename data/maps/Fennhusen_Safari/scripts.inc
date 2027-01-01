@ v2.5.21: Eingangshaus der MOOR-SAFARI in FENNHUSEN (Tür (17,21) am Waldrand unten rechts).
@ Vorerst wegen Umbau geschlossen: Layout des Eingangs der Safari-Zone aus Smaragd, die Tür zum Gelände
@ (2-3,5) versperren zwei Arbeiter. Gelände, Bälle und Regeln kommen in einem späteren Paket.

Fennhusen_Safari_MapScripts::
	.byte 0

Safari_EventScript_Empfang::
	msgbox Safari_Text_Empfang, MSGBOX_NPC
	end

Safari_EventScript_Arbeiter::
	msgbox Safari_Text_Arbeiter, MSGBOX_NPC
	end

Safari_EventScript_Arbeiter2::
	msgbox Safari_Text_Arbeiter2, MSGBOX_NPC
	end

Safari_Text_Empfang:
	.string "Willkommen bei der MOOR-SAFARI!\p"
	.string "… Also, fast. Leider ist\n"
	.string "gerade wegen Umbau geschlossen.\p"
	.string "Draußen im Moor werden neue\n"
	.string "Stege gebaut. Die alten waren\l"
	.string "morsch, und einer ist weg.\p"
	.string "Wenn alles fertig ist, gibt es\n"
	.string "SAFARIBÄLLE, und du kannst im\l"
	.string "Moor seltene POKéMON fangen.\p"
	.string "Schau einfach bald wieder\n"
	.string "vorbei!$"

Safari_Text_Arbeiter:
	.string "Hier kommst du nicht durch.\n"
	.string "Baustelle!\p"
	.string "Im Moor versinkt dir sonst\n"
	.string "noch der Schuh. Oder mehr.$"

Safari_Text_Arbeiter2:
	.string "Wir legen Bohlen über das\n"
	.string "Moorwasser. Ganz neue Stege.\p"
	.string "Dauert noch. Das Moor frisst\n"
	.string "alles, was man reinlegt.$"
