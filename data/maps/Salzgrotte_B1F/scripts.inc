@ v2.5.13.2: SALZGROTTE B1F, Kopie des Mondbergs aus Feuerrot (LAYOUT_SALZGROTTE_B1F): vier kleine Räume mit Leitern.
@ Der Raum oben rechts erreicht man nur von B2F (5,10) aus; dort führt die Leiter (45,4) hinauf in die
@ FUNKHÖHE (Felshügel unten, Tür 11,20).
@ v2.5.13.9: Nebenraum NR1 (x 2-12, y 22-29): Leiter (3,24) zur 1F (9,34), Felsstufe nach Westen (x 7),
@ Loch (10,27) nach B2F (9,13). Unter dem Raum oben rechts ein Höhlensee (surfbar) und dahinter der
@ Wassergang mit ZAUBERWASSER und dem verschlossenen Höhleneingang (29,11), Platzhalter für v3.0.4.

Salzgrotte_B1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Salzgrotte_B1F_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Salzgrotte_B1F_OnLoad
	.byte 0

@ v2.5.13.7: Das GLÜCKS-EI in der Nische bleibt versteckt, bis sie sich öffnet
Salzgrotte_B1F_OnTransition:
	call_if_unset FLAG_SALZ_NISCHE_OFFEN, Salzgrotte_B1F_EventScript_NischeZu
	end

Salzgrotte_B1F_EventScript_NischeZu:
	setflag FLAG_SALZ_GLUECKSEI
	return

Salzgrotte_B1F_OnLoad:
	call_if_set FLAG_SALZ_NISCHE_OFFEN, Salzgrotte_B1F_EventScript_NischeKacheln
	end

Salzgrotte_B1F_EventScript_NischeKacheln:
	setmetatile 45, 14, 0x281, FALSE
	setmetatile 46, 14, 0x281, FALSE
	setmetatile 45, 15, 0x281, FALSE
	setmetatile 46, 15, 0x281, FALSE
	return

Salzgrotte_B1F_EventScript_Spalt::
	msgbox Salzgrotte_B1F_Text_Spalt, MSGBOX_SIGN
	end

Salzgrotte_B1F_Text_Spalt:
	.string "Ein dunkler Spalt im Fels.\n"
	.string "Kalte Luft zieht heraus.\p"
	.string "Geröll versperrt den Weg.\n"
	.string "Dahinter tropft Wasser.$"

@ v2.5.13.7: SCHRIFT DER ALTEN an der Wand des Wassergangs (33,11). Rätsel: ganz im Osten, am Ende
@ des Ufers (46,12 oder 46,13), gut zehn Sekunden still stehen (src/schrift_alten.c). Dann bricht unter
@ dem Spieler eine Salzkruste weg: Nische (45-46, 14-15) mit dem GLÜCKS-EI. Nur mit dem SCHRIFTLESER.
Salzgrotte_B1F_EventScript_Schrift::
	lockall
	braillemsgbox Salzgrotte_B1F_Braille_Tafel1
	braillemsgbox Salzgrotte_B1F_Braille_Tafel2
	checkitem ITEM_SCHRIFTLESER
	goto_if_eq VAR_RESULT, FALSE, Salzgrotte_B1F_EventScript_OhneLeser
	msgbox Salzgrotte_B1F_Text_Leser, MSGBOX_DEFAULT
	msgbox Salzgrotte_B1F_Text_Tafel, MSGBOX_DEFAULT
	releaseall
	end

Salzgrotte_B1F_EventScript_OhneLeser:
	msgbox Salzgrotte_B1F_Text_OhneLeser, MSGBOX_DEFAULT
	releaseall
	end

@ VAR_TEMP_4 = 1 sperrt den Trigger (sonst läuft er jedes Bild neu und der Spieler hängt fest);
@ die Aufgabe in src/schrift_alten.c setzt ihn beim Weggehen wieder auf 0.
Salzgrotte_B1F_EventScript_UferEnde::
	setvar VAR_TEMP_4, 1
	goto_if_set FLAG_SALZ_NISCHE_OFFEN, Salzgrotte_B1F_EventScript_UferEndeNichts
	checkitem ITEM_SCHRIFTLESER
	goto_if_eq VAR_RESULT, FALSE, Salzgrotte_B1F_EventScript_UferEndeNichts
	special Salzgrotte_StilleStarten
Salzgrotte_B1F_EventScript_UferEndeNichts:
	end

Salzgrotte_B1F_EventScript_StilleOffen::
	lockall
	goto_if_set FLAG_SALZ_NISCHE_OFFEN, Salzgrotte_B1F_EventScript_StilleEnde
	msgbox Salzgrotte_B1F_Text_Stille, MSGBOX_DEFAULT
	closemessage
	playse SE_M_ROCK_THROW
	setvar VAR_0x8004, 1  @ vertical pan
	setvar VAR_0x8005, 1  @ horizontal pan
	setvar VAR_0x8006, 8  @ num shakes
	setvar VAR_0x8007, 5  @ shake delay
	special ShakeCamera
	setflag FLAG_SALZ_NISCHE_OFFEN
	call Salzgrotte_B1F_EventScript_NischeKacheln
	special DrawWholeMapView
	clearflag FLAG_SALZ_GLUECKSEI
	addobject LOCALID_SALZ_GLUECKSEI
	msgbox Salzgrotte_B1F_Text_NischeOffen, MSGBOX_DEFAULT
Salzgrotte_B1F_EventScript_StilleEnde:
	releaseall
	end

Salzgrotte_B1F_Braille_Tafel1:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "GANZ IM OSTEN\n"
	.braille "AM ENDE DES\n"
	.braille "UFERS STEH\n"
	.braille "STILL.$"

Salzgrotte_B1F_Braille_Tafel2:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "WER SCHWEIGT\n"
	.braille "DEM\n"
	.braille "ANTWORTET\n"
	.braille "DAS SALZ.$"

Salzgrotte_B1F_Text_OhneLeser:
	.string "Lauter Punkte im Stein.\n"
	.string "Sie ergeben für dich keinen\l"
	.string "Sinn.$"

Salzgrotte_B1F_Text_Leser:
	.string "Der SCHRIFTLESER piept und\n"
	.string "übersetzt die Punkte:$"

Salzgrotte_B1F_Text_Tafel:
	.string "“Ganz im Osten, am Ende des\n"
	.string "Ufers, steh still.\p"
	.string "Wer schweigt, dem antwortet\n"
	.string "das Salz.”$"

Salzgrotte_B1F_Text_Stille:
	.string "…\p"
	.string "Es ist ganz still. Nur das\n"
	.string "Salz knistert im Fels.$"

Salzgrotte_B1F_Text_NischeOffen:
	.string "Neben dir bricht eine Kruste\n"
	.string "aus Salz weg!\p"
	.string "Dahinter liegt eine kleine\n"
	.string "Nische.$"

@ v2.5.13.8: Wasserfall im Stil der METEORFÄLLE (30-34, 3-6), vorerst nur Kulisse mit Kollision.
@ Was oben am Wasserfall liegt, ist noch offen (Offene Entscheidungen, später mit KASKADE).
Salzgrotte_B1F_EventScript_Wasserfall::
	msgbox Salzgrotte_B1F_Text_Wasserfall, MSGBOX_SIGN
	end

Salzgrotte_B1F_Text_Wasserfall:
	.string "Ein Wasserfall stürzt tosend\n"
	.string "aus der Höhe in den See.\p"
	.string "Salzige Gischt sprüht auf.\n"
	.string "Hinauf kommt man so nicht.$"
