@ v2.5.12: VATERS MEDAILLON. KLIPP gibt es am Morgen nach EDDAs Orden bei der Karte im LABOR
@ (Ankerbrueck_Labor_EventScript_Morgen). Aeltere Spielstaende hinter dieser Szene (Stand >= 15,
@ FLAG_MEDAILLON nicht gesetzt) bekommen es beim naechsten Gespraech mit KLIPP (Labor oder
@ FUNKHOEHE): Medaillon_EventScript_Nachreichen per call, aendert nichts, wenn es nicht faellig ist.

Medaillon_EventScript_Geben::
	special VaterMon_Puffern
	msgbox Medaillon_Text_Erinnerung, MSGBOX_DEFAULT
	giveitem ITEM_MEDAILLON
	setflag FLAG_MEDAILLON
	msgbox Medaillon_Text_Erklaerung, MSGBOX_DEFAULT
	return

Medaillon_EventScript_Nachreichen::
	goto_if_set FLAG_MEDAILLON, Medaillon_EventScript_Nichts
	goto_if_lt VAR_UNUSED_0x404E, 15, Medaillon_EventScript_Nichts
	special VaterMon_Puffern
	msgbox Medaillon_Text_Nachreichen, MSGBOX_DEFAULT
	call Medaillon_EventScript_Geben
	closemessage
Medaillon_EventScript_Nichts:
	return

Medaillon_Text_Nachreichen:
	.string "KLIPP: {PLAYER}! Gut, dass ich\n"
	.string "dich sehe.$"

Medaillon_Text_Erinnerung:
	.string "KLIPP: Ach, warte. Fast hätte\n"
	.string "ich es vergessen.\p"
	.string "KLIPP holt ein kleines\n"
	.string "Kästchen aus der Tasche.\p"
	.string "Dein Vater hat mir das hier\n"
	.string "gebracht. Kurz vor seiner\l"
	.string "letzten Fahrt.\p"
	.string "Sein MEDAILLON. Ich sollte mir\n"
	.string "den Stein darin ansehen.\p"
	.string "Ich hab so einen Stein noch\n"
	.string "nie gesehen. Ehrlich gesagt:\l"
	.string "Ich werde nicht schlau draus.\p"
	.string "Es gehört dir. Und deinem\n"
	.string "{STR_VAR_1}.$"

Medaillon_Text_Erklaerung:
	.string "KLIPP: Gib es deinem {STR_VAR_1}\n"
	.string "zum Tragen.\p"
	.string "Dein Vater hat es ihm vor\n"
	.string "jedem Kampf umgehängt.\p"
	.string "Er schwor, dass es damit\n"
	.string "fester zupackt.\p"
	.string "Bei jedem anderen POKéMON ist\n"
	.string "es nur ein hübsches Ding.$"
