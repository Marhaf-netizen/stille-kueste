@ Lagerhaus der TIEFE in Salzhöft (v1.8): Layout des Unterdecks der M.S. Tidal (Kisten im Laderaum).
@ SÜNJE (TRAINER_GRUNT_AQUA_HIDEOUT_4) bewacht die offene Kiste mit Taucherhelmen und Ketten (1,6), seit v2.5.6 als
@ sichtbare Figur OFFENE_KISTE auf (1,4) im Gang. Ansehen setzt VAR_UNUSED_0x404E auf 27.

Salzhoeft_Lagerhaus_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Salzhoeft_Lagerhaus_OnTransition
	.byte 0

@ v2.3.7: JORK (Vermisstenauftrag) sitzt hinter den Kisten
Salzhoeft_Lagerhaus_OnTransition:
	special Vermisst_Figuren
	end

Salzhoeft_Lagerhaus_EventScript_Suenje::
	trainerbattle_single TRAINER_GRUNT_AQUA_HIDEOUT_4, Salzhoeft_Lagerhaus_Text_SuenjeIntro, Salzhoeft_Lagerhaus_Text_SuenjeDefeat
	msgbox Salzhoeft_Lagerhaus_Text_SuenjeDanach, MSGBOX_DEFAULT
	call_if_lt VAR_UNUSED_0x404E, 27, Salzhoeft_Lagerhaus_EventScript_SuenjeKiste   @ v2.5.6: Hinweis auf die offene Kiste
	closemessage
	release
	end

Salzhoeft_Lagerhaus_EventScript_SuenjeKiste::
	msgbox Salzhoeft_Lagerhaus_Text_SuenjeKiste, MSGBOX_DEFAULT
	return

@ Die offene Kiste: Taucherhelme, Ketten, Zettel
Salzhoeft_Lagerhaus_EventScript_Helme::
	lockall
	goto_if_defeated TRAINER_GRUNT_AQUA_HIDEOUT_4, Salzhoeft_Lagerhaus_EventScript_HelmeAnsehen
	msgbox Salzhoeft_Lagerhaus_Text_FingerWeg, MSGBOX_DEFAULT
	releaseall
	end

Salzhoeft_Lagerhaus_EventScript_HelmeAnsehen::
	goto_if_ge VAR_UNUSED_0x404E, 27, Salzhoeft_Lagerhaus_EventScript_HelmeDanach
	msgbox Salzhoeft_Lagerhaus_Text_Helme1, MSGBOX_DEFAULT
	closemessage
	playse SE_M_BIND
	delay 20
	msgbox Salzhoeft_Lagerhaus_Text_Helme2, MSGBOX_DEFAULT
	closemessage
	special VaterMon_Puffern
	playmoncry VAR_0x8009, CRY_MODE_ENCOUNTER
	msgbox Salzhoeft_Lagerhaus_Text_Helme3, MSGBOX_DEFAULT
	waitmoncry
	msgbox Salzhoeft_Lagerhaus_Text_Zettel, MSGBOX_DEFAULT
	msgbox Salzhoeft_Lagerhaus_Text_Gedanke, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 27
	releaseall
	end

Salzhoeft_Lagerhaus_EventScript_HelmeDanach::
	msgbox Salzhoeft_Lagerhaus_Text_HelmeDanach, MSGBOX_DEFAULT
	releaseall
	end

Salzhoeft_Lagerhaus_EventScript_Kisten::
	goto_if_ge VAR_UNUSED_0x404E, 27, Salzhoeft_Lagerhaus_EventScript_KistenZu
	goto_if_defeated TRAINER_GRUNT_AQUA_HIDEOUT_4, Salzhoeft_Lagerhaus_EventScript_KistenHinweis
Salzhoeft_Lagerhaus_EventScript_KistenZu:
	msgbox Salzhoeft_Lagerhaus_Text_Kisten, MSGBOX_SIGN
	end

@ v2.5.6: solange die offene Kiste nicht angesehen ist, zeigen die anderen Kisten auf sie
Salzhoeft_Lagerhaus_EventScript_KistenHinweis::
	msgbox Salzhoeft_Lagerhaus_Text_KistenHinweis, MSGBOX_SIGN
	end

Salzhoeft_Lagerhaus_EventScript_Liste::
	msgbox Salzhoeft_Lagerhaus_Text_Liste, MSGBOX_SIGN
	end

Salzhoeft_Lagerhaus_Text_SuenjeIntro:
	.string "Wer hat dich reingelassen?\n"
	.string "KNUT, dieser Wichser.$"

Salzhoeft_Lagerhaus_Text_SuenjeDefeat:
	.string "Na schön. Schau in die offene\n"
	.string "Kiste. Kapierst du eh nicht.$"

Salzhoeft_Lagerhaus_Text_SuenjeDanach:
	.string "SÜNJE: Bald sind die Glocken\n"
	.string "wach. Dann braucht keiner mehr\l"
	.string "Salz. Und keine Leuchtfeuer.\p"
	.string "Die Ketten? Keine Sorge.\n"
	.string "Die sind nicht für dich.\p"
	.string "Noch nicht.$"

Salzhoeft_Lagerhaus_Text_FingerWeg:
	.string "SÜNJE: Finger weg von der Kiste!$"

Salzhoeft_Lagerhaus_Text_Helme1:
	.string "Eine offene Kiste. Kein Salz.\p"
	.string "Taucherhelme aus Messing.\n"
	.string "Schwer, frisch gefettet.\l"
	.string "Zwölf Stück.$"

Salzhoeft_Lagerhaus_Text_Helme2:
	.string "Darunter Ketten. Lange, schwere\n"
	.string "Ketten.\p"
	.string "An den Enden Schellen. Gerade\n"
	.string "groß genug für ein Fußgelenk.\p"
	.string "An einer Schelle klebt etwas\n"
	.string "Dunkles, längst getrocknet.\l"
	.string "Kein Rost.$"

Salzhoeft_Lagerhaus_Text_Helme3:
	.string "{STR_VAR_1} springt aus dem Ball und\n"
	.string "kneift in eine der Ketten.\p"
	.string "Es lässt nicht mehr los.$"

Salzhoeft_Lagerhaus_Text_Zettel:
	.string "Am Deckel klebt ein Zettel:\p"
	.string "“12 Helme. 40 Faden Kette.\n"
	.string "30 Sack Salz. Abholung bei\l"
	.string "Neumond. - G.”$"

Salzhoeft_Lagerhaus_Text_Gedanke:
	.string "Taucher. Ketten. Salz.\p"
	.string "Wofür braucht eine Sekte, die\n"
	.string "dem Meer Opfer bringt, Taucher?\p"
	.string "BERTOLD verkauft ihnen das Salz.\n"
	.string "Er muss das erfahren.$"

Salzhoeft_Lagerhaus_Text_HelmeDanach:
	.string "Taucherhelme und Ketten mit\n"
	.string "Fußschellen. Und der Zettel:\l"
	.string "“Abholung bei Neumond. - G.”$"

Salzhoeft_Lagerhaus_Text_Kisten:
	.string "Kisten voller Salz. Aufgedruckt:\n"
	.string "“SALZHÖFT - NORDEN”.$"

Salzhoeft_Lagerhaus_Text_SuenjeKiste:
	.string "SÜNJE: Die offene Kiste\n"
	.string "da vorn? Schau ruhig rein.\p"
	.string "Ist eh zu spät.$"

Salzhoeft_Lagerhaus_Text_KistenHinweis:
	.string "Kisten voller Salz, fest\n"
	.string "vernagelt.\p"
	.string "Nur die kleine Kiste vorn\n"
	.string "bei SÜNJE steht offen.$"

Salzhoeft_Lagerhaus_Text_Liste:
	.string "Eine Liste an der Wand: Kisten,\n"
	.string "Säcke, Daten. Jede Woche eine\l"
	.string "Lieferung, seit dem Frühjahr.$"
