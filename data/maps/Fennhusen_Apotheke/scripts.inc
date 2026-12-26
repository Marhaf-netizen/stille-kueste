@ Fennhusen: APOTHEKE von HINNERK (v2.3.8), Layout des Kräuterladens von Bad Lavastadt.
@ Die Kellertür (bg-Event 5,2-3) hat ein Zahlenschloss (Code 7309 auf dem ZETTEL MIT CODE).
@ Ohne das POKéMON des Vaters (KRABBY oder KINGLER) im Team geht der Spieler nicht hinunter. Warp 2 (6,3) ist nur Ankunft aus dem Keller.

Fennhusen_Apotheke_MapScripts::
	.byte 0

Fennhusen_Apotheke_EventScript_Kellertuer::
	lockall
	goto_if_ge VAR_TRITTBRETT, 4, Fennhusen_Apotheke_EventScript_Basis
	goto_if_eq VAR_TRITTBRETT, 3, Fennhusen_Apotheke_EventScript_Hinunter
	special Trittbrett_HatKrabby
	goto_if_eq VAR_RESULT, FALSE, Fennhusen_Apotheke_EventScript_OhneKrabby
	special VaterMon_Puffern
	playmoncry VAR_0x8009, CRY_MODE_NORMAL
	msgbox Fennhusen_Apotheke_Text_Unruhig, MSGBOX_DEFAULT
	waitmoncry
	msgbox Fennhusen_Apotheke_Text_Schloss, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Fennhusen_Apotheke_EventScript_Ende
	setvar VAR_0x8005, 0
	message Fennhusen_Apotheke_Text_Rad1
	waitmessage
	call Fennhusen_Apotheke_EventScript_Ziffer
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, Fennhusen_Apotheke_EventScript_Ende
	call_if_ne VAR_RESULT, 7, Fennhusen_Apotheke_EventScript_Falsch
	message Fennhusen_Apotheke_Text_Rad2
	waitmessage
	call Fennhusen_Apotheke_EventScript_Ziffer
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, Fennhusen_Apotheke_EventScript_Ende
	call_if_ne VAR_RESULT, 3, Fennhusen_Apotheke_EventScript_Falsch
	message Fennhusen_Apotheke_Text_Rad3
	waitmessage
	call Fennhusen_Apotheke_EventScript_Ziffer
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, Fennhusen_Apotheke_EventScript_Ende
	call_if_ne VAR_RESULT, 0, Fennhusen_Apotheke_EventScript_Falsch
	message Fennhusen_Apotheke_Text_Rad4
	waitmessage
	call Fennhusen_Apotheke_EventScript_Ziffer
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, Fennhusen_Apotheke_EventScript_Ende
	call_if_ne VAR_RESULT, 9, Fennhusen_Apotheke_EventScript_Falsch
	goto_if_ne VAR_0x8005, 0, Fennhusen_Apotheke_EventScript_Zu
	playse SE_UNLOCK
	waitse
	msgbox Fennhusen_Apotheke_Text_Offen, MSGBOX_DEFAULT
	setvar VAR_TRITTBRETT, 3
	goto Fennhusen_Apotheke_EventScript_Hinunter

Fennhusen_Apotheke_EventScript_Ziffer:
	dynmultichoice 24, 1, FALSE, 5, 0, DYN_MULTICHOICE_CB_NONE, Fennhusen_Apotheke_Text_Z0, Fennhusen_Apotheke_Text_Z1, Fennhusen_Apotheke_Text_Z2, Fennhusen_Apotheke_Text_Z3, Fennhusen_Apotheke_Text_Z4, Fennhusen_Apotheke_Text_Z5, Fennhusen_Apotheke_Text_Z6, Fennhusen_Apotheke_Text_Z7, Fennhusen_Apotheke_Text_Z8, Fennhusen_Apotheke_Text_Z9
	return

Fennhusen_Apotheke_EventScript_Falsch:
	setvar VAR_0x8005, 1
	return

Fennhusen_Apotheke_EventScript_Zu:
	playse SE_FAILURE
	msgbox Fennhusen_Apotheke_Text_Zu, MSGBOX_DEFAULT
	releaseall
	end

Fennhusen_Apotheke_EventScript_OhneKrabby:
	special VaterMon_Puffern
	msgbox Fennhusen_Apotheke_Text_OhneKrabby, MSGBOX_DEFAULT
	releaseall
	end

Fennhusen_Apotheke_EventScript_Ende:
	closemessage
	releaseall
	end

Fennhusen_Apotheke_EventScript_Basis:
	msgbox Fennhusen_Apotheke_Text_Basis, MSGBOX_DEFAULT
Fennhusen_Apotheke_EventScript_Hinunter:
	closemessage
	playse SE_EXIT
	warp MAP_FENNHUSEN_KELLER, 0
	waitstate
	releaseall
	end

Fennhusen_Apotheke_EventScript_Theke::
	goto_if_ge VAR_TRITTBRETT, 4, Fennhusen_Apotheke_EventScript_TheekeDanach
	msgbox Fennhusen_Apotheke_Text_Theke, MSGBOX_SIGN
	end

Fennhusen_Apotheke_EventScript_TheekeDanach:
	msgbox Fennhusen_Apotheke_Text_TheekeDanach, MSGBOX_SIGN
	end

Fennhusen_Apotheke_EventScript_Regal::
	msgbox Fennhusen_Apotheke_Text_Regal, MSGBOX_SIGN
	end

Fennhusen_Apotheke_Text_Unruhig:
	.string "{STR_VAR_1} wird unruhig. Es kratzt\n"
	.string "von innen an seinem Ball.\p"
	.string "Hinter der Tür brummt etwas.$"

Fennhusen_Apotheke_Text_Schloss:
	.string "Eine schwere Tür hinter der\n"
	.string "Theke. Ein Zahlenschloss mit\l"
	.string "vier Rädchen.\p"
	.string "Einen Code eingeben?$"

Fennhusen_Apotheke_Text_Rad1:
	.string "Erstes Rädchen?$"

Fennhusen_Apotheke_Text_Rad2:
	.string "Zweites Rädchen?$"

Fennhusen_Apotheke_Text_Rad3:
	.string "Drittes Rädchen?$"

Fennhusen_Apotheke_Text_Rad4:
	.string "Viertes Rädchen?$"

Fennhusen_Apotheke_Text_Zu:
	.string "Das Schloss bleibt zu.$"

Fennhusen_Apotheke_Text_Offen:
	.string "Klack. Das Schloss springt auf.\p"
	.string "Eine Treppe führt nach unten.$"

Fennhusen_Apotheke_Text_OhneKrabby:
	.string "Eine schwere Tür mit einem\n"
	.string "Zahlenschloss.\p"
	.string "Ohne {STR_VAR_1} gehst du da nicht\n"
	.string "hinunter.$"

Fennhusen_Apotheke_Text_Basis:
	.string "Die Kellertür. Nur du kennst\n"
	.string "den Code.$"

Fennhusen_Apotheke_Text_Theke:
	.string "Auf der Theke liegen Rezepte.\n"
	.string "Alle in derselben engen Schrift.$"

Fennhusen_Apotheke_Text_TheekeDanach:
	.string "Staub auf der Theke. Niemand\n"
	.string "kommt mehr her.$"

Fennhusen_Apotheke_Text_Regal:
	.string "Gläser mit Kräutern, Pulvern\n"
	.string "und Salben. Alles beschriftet.$"

Fennhusen_Apotheke_Text_Z0:
	.string "0$"
Fennhusen_Apotheke_Text_Z1:
	.string "1$"
Fennhusen_Apotheke_Text_Z2:
	.string "2$"
Fennhusen_Apotheke_Text_Z3:
	.string "3$"
Fennhusen_Apotheke_Text_Z4:
	.string "4$"
Fennhusen_Apotheke_Text_Z5:
	.string "5$"
Fennhusen_Apotheke_Text_Z6:
	.string "6$"
Fennhusen_Apotheke_Text_Z7:
	.string "7$"
Fennhusen_Apotheke_Text_Z8:
	.string "8$"
Fennhusen_Apotheke_Text_Z9:
	.string "9$"
