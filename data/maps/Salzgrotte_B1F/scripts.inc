@ v2.5.13.2: SALZGROTTE B1F, Kopie des Mondbergs aus Feuerrot (LAYOUT_SALZGROTTE_B1F): vier kleine Räume mit Leitern.
@ Der Raum oben rechts erreicht man nur von B2F (5,10) aus; dort führt die Leiter (45,4) hinauf in die
@ FUNKHÖHE (Felshügel unten, Tür 11,20).
@ v2.5.13.9: Nebenraum NR1 (x 2-12, y 22-29): Leiter (3,24) zur 1F (9,34), Felsstufe nach Westen (x 7),
@ Loch (10,27) nach B2F (9,13). Unter dem Raum oben rechts ein Höhlensee (surfbar) und dahinter der
@ Wassergang mit ZAUBERWASSER und dem verschlossenen Höhleneingang (29,11), Platzhalter für v3.0.4.

Salzgrotte_B1F_MapScripts::
	.byte 0

Salzgrotte_B1F_EventScript_Spalt::
	msgbox Salzgrotte_B1F_Text_Spalt, MSGBOX_SIGN
	end

Salzgrotte_B1F_Text_Spalt:
	.string "Ein dunkler Spalt im Fels.\n"
	.string "Kalte Luft zieht heraus.\p"
	.string "Geröll versperrt den Weg.\n"
	.string "Dahinter tropft Wasser.$"
