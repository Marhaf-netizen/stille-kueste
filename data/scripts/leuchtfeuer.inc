@ Gemeinsames Leuchtfeuer-Skript (v1.7, Akt 1): Nach jedem Orden wird ein Feuer der Küste wieder
@ entzündet. Der Aufrufer setzt vorher die Kacheln des brennenden Feuers (setmetatile, DrawWholeMapView).
@ Das Skript tönt das Bild warm auf, spielt die Fanfare, zählt das Feuer in VAR_LEUCHTFEUER
@ (VAR_UNUSED_0x408B; brennen von Anfang an: Ankerbrück und das Nordfeuer am Kap = 2) und meldet
@ den Stand. VAR_0x8005 = Nummer des Feuers auf Klipps Karte (1 = Moorlaterne Fennhusen),
@ wird als Bit in VAR_LEUCHTFEUER_BITS (VAR_UNUSED_0x4091) gemerkt, damit kein Feuer doppelt zählt.

Leuchtfeuer_EventScript_Entzuendet::
	goto_if_ge VAR_UNUSED_0x408B, 2, Leuchtfeuer_EventScript_Gezaehlt
	setvar VAR_UNUSED_0x408B, 2
Leuchtfeuer_EventScript_Gezaehlt:
	special Leuchtfeuer_Merken
	goto_if_eq VAR_RESULT, FALSE, Leuchtfeuer_EventScript_Glimmen
	addvar VAR_UNUSED_0x408B, 1
Leuchtfeuer_EventScript_Glimmen:
	setvar VAR_0x8004, 3
	special Leuchtfeuer_Licht
	delay 6
	setvar VAR_0x8004, 6
	special Leuchtfeuer_Licht
	delay 6
	setvar VAR_0x8004, 9
	special Leuchtfeuer_Licht
	delay 6
	playfanfare MUS_OBTAIN_BADGE
	setvar VAR_0x8004, 11
	special Leuchtfeuer_Licht
	delay 30
	setvar VAR_0x8004, 7
	special Leuchtfeuer_Licht
	delay 10
	setvar VAR_0x8004, 4
	special Leuchtfeuer_Licht
	delay 10
	setvar VAR_0x8004, 2
	special Leuchtfeuer_Licht
	delay 10
	setvar VAR_0x8004, 0
	special Leuchtfeuer_Licht
	waitfanfare
	buffernumberstring STR_VAR_1, VAR_UNUSED_0x408B
	msgbox Leuchtfeuer_Text_Brennt, MSGBOX_DEFAULT
	closemessage
	return

Leuchtfeuer_Text_Brennt:
	.string "Ein Leuchtfeuer der Küste\n"
	.string "brennt wieder.\p"
	.string "Feuer, die brennen:\n"
	.string "{STR_VAR_1} von 8.$"
