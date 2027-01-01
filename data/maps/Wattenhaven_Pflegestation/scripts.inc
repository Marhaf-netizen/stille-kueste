@ Die falsche Pflegestation (v2.5.14, Wunsch des Nutzers, 29.12.2026): KNUDSENs "Pflegestation fuer
@ Meeres-POKeMON" am Hafen von WATTENHAVEN (Tuer 28,23), Layout LAYOUT_PFLEGESTATION (gen_pflegestation.py).
@ Freiwillige Nebenquest vor RUNGHOLT. Zwei Hinweise in beliebiger Reihenfolge: die SPENDENLISTE auf dem Tresen
@ (FLAG_PFLEGE_HINWEIS_LISTE) und der Matrose JANNES am Kai, dessen SEEPER verkauft wurde (FLAG_PFLEGE_HINWEIS_JANNES).
@ Mit beiden kommt KOMMISSAR LORENZEN dazu, sobald der Spieler ueber (5-6,16) geht; KNUDSEN flieht in den
@ Hinterraum (VAR_PFLEGE 1, Tuer 3,9 offen). Dort: enge Becken mit SCHIGGY, HYDROPI und PLINFA, Kampf gegen
@ KNUDSEN (TRAINER_GRUNT_SPACE_CENTER_3, POKeMON-ZUECHTER), LORENZEN fuehrt ihn ab (VAR_PFLEGE 2). Der Spieler
@ waehlt eines der drei (Lv 20, wie die Glutstube), "Spaeter" und Nein moeglich; die anderen zwei bringt LORENZEN
@ zu TOMKE in den FUNKRAUM (VAR_PFLEGE 3).

Wattenhaven_Pflegestation_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Wattenhaven_Pflegestation_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Wattenhaven_Pflegestation_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Wattenhaven_Pflegestation_OnFrame
	.byte 0

Wattenhaven_Pflegestation_OnTransition:
	setvar VAR_TEMP_1, 0
	setflag FLAG_PFLEGE_LORENZEN_VORN
	setflag FLAG_PFLEGE_KNUDSEN_HINTEN
	setflag FLAG_PFLEGE_LORENZEN_HINTEN
	call_if_ge VAR_PFLEGE, 1, Wattenhaven_Pflegestation_EventScript_KnudsenVornWeg
	call_if_eq VAR_PFLEGE, 1, Wattenhaven_Pflegestation_EventScript_Stand1
	call_if_eq VAR_PFLEGE, 2, Wattenhaven_Pflegestation_EventScript_Stand2
	call_if_ge VAR_PFLEGE, 3, Wattenhaven_Pflegestation_EventScript_Stand3
	end

Wattenhaven_Pflegestation_EventScript_KnudsenVornWeg:
	setflag FLAG_PFLEGE_KNUDSEN_VORN
	return

Wattenhaven_Pflegestation_EventScript_Stand1:
	clearflag FLAG_PFLEGE_KNUDSEN_HINTEN
	clearflag FLAG_PFLEGE_LORENZEN_HINTEN
	getplayerxy VAR_0x8005, VAR_0x8006
	call_if_le VAR_0x8006, 7, Wattenhaven_Pflegestation_EventScript_SzeneMerken
	return

Wattenhaven_Pflegestation_EventScript_SzeneMerken:
	setvar VAR_TEMP_1, 1
	return

Wattenhaven_Pflegestation_EventScript_Stand2:
	clearflag FLAG_PFLEGE_LORENZEN_HINTEN
	return

Wattenhaven_Pflegestation_EventScript_Stand3:
	setflag FLAG_PFLEGE_JUNGE_WEG
	return

Wattenhaven_Pflegestation_OnLoad:
	call_if_ge VAR_PFLEGE, 1, Wattenhaven_Pflegestation_EventScript_TuerAuf
	end

Wattenhaven_Pflegestation_EventScript_TuerAuf:
	setmetatile 3, 9, 0x20E, FALSE
	return

Wattenhaven_Pflegestation_OnFrame:
	map_script_2 VAR_TEMP_1, 1, Wattenhaven_Pflegestation_EventScript_Hinterraum
	.2byte 0

@ ---------------------------------------------------------------- Vorraum
Wattenhaven_Pflegestation_EventScript_Knudsen::
	lock
	faceplayer
	goto_if_set FLAG_PFLEGE_HINWEIS_LISTE, Wattenhaven_Pflegestation_EventScript_KnudsenNervoes
	goto_if_set FLAG_PFLEGE_HINWEIS_JANNES, Wattenhaven_Pflegestation_EventScript_KnudsenNervoes
	msgbox Wattenhaven_Pflegestation_Text_Knudsen, MSGBOX_DEFAULT
	msgbox Wattenhaven_Pflegestation_Text_Spende, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Wattenhaven_Pflegestation_EventScript_KeineSpende
	checkmoney 500
	goto_if_eq VAR_RESULT, FALSE, Wattenhaven_Pflegestation_EventScript_KeinGeld
	removemoney 500
	playse SE_SHOP
	msgbox Wattenhaven_Pflegestation_Text_Danke, MSGBOX_DEFAULT
	release
	end

Wattenhaven_Pflegestation_EventScript_KeineSpende:
	msgbox Wattenhaven_Pflegestation_Text_KeineSpende, MSGBOX_DEFAULT
	release
	end

Wattenhaven_Pflegestation_EventScript_KeinGeld:
	msgbox Wattenhaven_Pflegestation_Text_KeinGeld, MSGBOX_DEFAULT
	release
	end

Wattenhaven_Pflegestation_EventScript_KnudsenNervoes:
	msgbox Wattenhaven_Pflegestation_Text_KnudsenNervoes, MSGBOX_DEFAULT
	release
	end

Wattenhaven_Pflegestation_EventScript_Oma::
	goto_if_ge VAR_PFLEGE, 1, Wattenhaven_Pflegestation_EventScript_OmaDanach
	msgbox Wattenhaven_Pflegestation_Text_Oma, MSGBOX_NPC
	end

Wattenhaven_Pflegestation_EventScript_OmaDanach:
	msgbox Wattenhaven_Pflegestation_Text_OmaDanach, MSGBOX_NPC
	end

Wattenhaven_Pflegestation_EventScript_Liste::
	lockall
	msgbox Wattenhaven_Pflegestation_Text_Liste, MSGBOX_DEFAULT
	goto_if_ge VAR_PFLEGE, 1, Wattenhaven_Pflegestation_EventScript_ListeEnde
	setflag FLAG_PFLEGE_HINWEIS_LISTE
	goto_if_unset FLAG_PFLEGE_HINWEIS_JANNES, Wattenhaven_Pflegestation_EventScript_ListeEnde
	msgbox Wattenhaven_Pflegestation_Text_ListeSeeper, MSGBOX_DEFAULT
Wattenhaven_Pflegestation_EventScript_ListeEnde:
	releaseall
	end

Wattenhaven_Pflegestation_EventScript_Dose::
	msgbox Wattenhaven_Pflegestation_Text_Dose, MSGBOX_SIGN
	end

Wattenhaven_Pflegestation_EventScript_Schaubecken::
	msgbox Wattenhaven_Pflegestation_Text_Schaubecken, MSGBOX_SIGN
	end

Wattenhaven_Pflegestation_EventScript_Tuer::
	goto_if_ge VAR_PFLEGE, 1, Wattenhaven_Pflegestation_EventScript_TuerEnde
	msgbox Wattenhaven_Pflegestation_Text_Tuer, MSGBOX_SIGN
Wattenhaven_Pflegestation_EventScript_TuerEnde:
	end

@ Mit beiden Hinweisen: LORENZEN kommt herein, KNUDSEN flieht in den Hinterraum.
Wattenhaven_Pflegestation_EventScript_Razzia::
	goto_if_unset FLAG_PFLEGE_HINWEIS_LISTE, Wattenhaven_Pflegestation_EventScript_RazziaEnde
	goto_if_unset FLAG_PFLEGE_HINWEIS_JANNES, Wattenhaven_Pflegestation_EventScript_RazziaEnde
	lockall
	getplayerxy VAR_0x8005, VAR_0x8006
	call_if_eq VAR_0x8005, 6, Wattenhaven_Pflegestation_EventScript_LorenzenLinks
	clearflag FLAG_PFLEGE_LORENZEN_VORN
	addobject LOCALID_PFLEGE_LORENZEN
	applymovement LOCALID_PFLEGE_LORENZEN, Common_Movement_WalkUp
	waitmovement 0
	call_if_eq VAR_0x8005, 6, Wattenhaven_Pflegestation_EventScript_BlickLinks
	call_if_ne VAR_0x8005, 6, Wattenhaven_Pflegestation_EventScript_BlickRechts
	msgbox Wattenhaven_Pflegestation_Text_LorenzenDa, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PFLEGE_LORENZEN, Common_Movement_FaceUp
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	msgbox Wattenhaven_Pflegestation_Text_LorenzenKnudsen, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PFLEGE_KNUDSEN, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Wattenhaven_Pflegestation_Text_KnudsenFlucht, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PFLEGE_KNUDSEN, Wattenhaven_Pflegestation_Movement_Flucht
	waitmovement 0
	playse SE_EXIT
	removeobject LOCALID_PFLEGE_KNUDSEN
	setflag FLAG_PFLEGE_KNUDSEN_VORN
	setmetatile 3, 9, 0x20E, FALSE
	special DrawWholeMapView
	setvar VAR_PFLEGE, 1
	call_if_eq VAR_0x8005, 6, Wattenhaven_Pflegestation_EventScript_BlickLinks
	call_if_ne VAR_0x8005, 6, Wattenhaven_Pflegestation_EventScript_BlickRechts
	msgbox Wattenhaven_Pflegestation_Text_Hinterher, MSGBOX_DEFAULT
	closemessage
	call_if_eq VAR_0x8005, 6, Wattenhaven_Pflegestation_EventScript_LorenzenWegL
	call_if_ne VAR_0x8005, 6, Wattenhaven_Pflegestation_EventScript_LorenzenWegR
	waitmovement 0
	playse SE_EXIT
	removeobject LOCALID_PFLEGE_LORENZEN
	setflag FLAG_PFLEGE_LORENZEN_VORN
	releaseall
Wattenhaven_Pflegestation_EventScript_RazziaEnde:
	end

Wattenhaven_Pflegestation_EventScript_LorenzenLinks:
	setobjectxyperm LOCALID_PFLEGE_LORENZEN, 5, 17
	return

Wattenhaven_Pflegestation_EventScript_BlickLinks:
	applymovement LOCALID_PFLEGE_LORENZEN, Common_Movement_FaceRight
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	return

Wattenhaven_Pflegestation_EventScript_BlickRechts:
	applymovement LOCALID_PFLEGE_LORENZEN, Common_Movement_FaceLeft
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	return

Wattenhaven_Pflegestation_EventScript_LorenzenWegL:
	applymovement LOCALID_PFLEGE_LORENZEN, Wattenhaven_Pflegestation_Movement_LorenzenVon5
	return

Wattenhaven_Pflegestation_EventScript_LorenzenWegR:
	applymovement LOCALID_PFLEGE_LORENZEN, Wattenhaven_Pflegestation_Movement_LorenzenVon6
	return

Wattenhaven_Pflegestation_Movement_Flucht:
	walk_fast_up
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	step_end

Wattenhaven_Pflegestation_Movement_LorenzenVon5:
	walk_up
	walk_left
	walk_left
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

Wattenhaven_Pflegestation_Movement_LorenzenVon6:
	walk_up
	walk_left
	walk_left
	walk_left
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

@ ---------------------------------------------------------------- Hinterraum
Wattenhaven_Pflegestation_EventScript_Hinterraum::
	lockall
	setvar VAR_TEMP_1, 0
	delay 20
	msgbox Wattenhaven_Pflegestation_Text_Becken, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PFLEGE_LORENZEN2, Common_Movement_FaceRight
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	msgbox Wattenhaven_Pflegestation_Text_LorenzenHinten, MSGBOX_DEFAULT
	closemessage
	msgbox Wattenhaven_Pflegestation_Text_KnudsenGesteht, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_GRUNT_SPACE_CENTER_3, Wattenhaven_Pflegestation_Text_KnudsenDefeat
	hidefollower
	msgbox Wattenhaven_Pflegestation_Text_KnudsenNachher, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_PFLEGE_KNUDSEN2
	setflag FLAG_PFLEGE_KNUDSEN_HINTEN
	setvar VAR_PFLEGE, 2
	delay 30
	fadescreen FADE_FROM_BLACK
	applymovement LOCALID_PFLEGE_LORENZEN2, Common_Movement_FaceLeft
	waitmovement 0
	msgbox Wattenhaven_Pflegestation_Text_Abgefuehrt, MSGBOX_DEFAULT
	goto Wattenhaven_Pflegestation_EventScript_Wahl

Wattenhaven_Pflegestation_EventScript_LorenzenHinten::
	lock
	faceplayer
	goto_if_ne VAR_PFLEGE, 2, Wattenhaven_Pflegestation_EventScript_LorenzenEnde
	msgbox Wattenhaven_Pflegestation_Text_LorenzenNochmal, MSGBOX_DEFAULT
Wattenhaven_Pflegestation_EventScript_Wahl:
	message Wattenhaven_Pflegestation_Text_Welches
	waitmessage
	dynmultichoice 18, 1, FALSE, 4, 0, DYN_MULTICHOICE_CB_NONE, Wattenhaven_Pflegestation_Text_Schiggy, Wattenhaven_Pflegestation_Text_Hydropi, Wattenhaven_Pflegestation_Text_Plinfa, Wattenhaven_Pflegestation_Text_Spaeter
	switch VAR_RESULT
	case 0, Wattenhaven_Pflegestation_EventScript_WahlSchiggy
	case 1, Wattenhaven_Pflegestation_EventScript_WahlHydropi
	case 2, Wattenhaven_Pflegestation_EventScript_WahlPlinfa
	msgbox Wattenhaven_Pflegestation_Text_Spaeter2, MSGBOX_DEFAULT
	releaseall
	end

Wattenhaven_Pflegestation_EventScript_LorenzenEnde:
	release
	end

Wattenhaven_Pflegestation_EventScript_WahlSchiggy:
	setvar VAR_0x8004, SPECIES_SQUIRTLE
	goto Wattenhaven_Pflegestation_EventScript_WahlZeigen
Wattenhaven_Pflegestation_EventScript_WahlHydropi:
	setvar VAR_0x8004, SPECIES_MUDKIP
	goto Wattenhaven_Pflegestation_EventScript_WahlZeigen
Wattenhaven_Pflegestation_EventScript_WahlPlinfa:
	setvar VAR_0x8004, SPECIES_PIPLUP
Wattenhaven_Pflegestation_EventScript_WahlZeigen:
	bufferspeciesname STR_VAR_1, VAR_0x8004
	showmonpic VAR_0x8004, 10, 3
	playmoncry VAR_0x8004, CRY_MODE_NORMAL
	msgbox Wattenhaven_Pflegestation_Text_WahlFrage, MSGBOX_YESNO
	hidemonpic
	waitmoncry
	goto_if_eq VAR_RESULT, NO, Wattenhaven_Pflegestation_EventScript_Wahl
	givemon VAR_0x8004, 20
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Wattenhaven_Pflegestation_EventScript_KeinPlatz
	copyvar VAR_0x8007, VAR_RESULT
	copyvar VAR_TEMP_TRANSFERRED_SPECIES, VAR_0x8004
	setvar VAR_PFLEGE, 3
	bufferspeciesname STR_VAR_1, VAR_0x8004
	playfanfare MUS_OBTAIN_ITEM
	message Wattenhaven_Pflegestation_Text_Erhalten
	waitmessage
	waitfanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Wattenhaven_Pflegestation_EventScript_OhneName
	goto_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Wattenhaven_Pflegestation_EventScript_NameBox
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	goto Wattenhaven_Pflegestation_EventScript_OhneName
	end

Wattenhaven_Pflegestation_EventScript_NameBox:
	call Common_EventScript_NameReceivedBoxMon
Wattenhaven_Pflegestation_EventScript_OhneName:
	call_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Common_EventScript_TransferredToPC
	msgbox Wattenhaven_Pflegestation_Text_Abschied, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_PFLEGE_JUNGE_WEG
	setflag FLAG_PFLEGE_LORENZEN_HINTEN
	removeobject LOCALID_PFLEGE_SCHIGGY
	removeobject LOCALID_PFLEGE_HYDROPI
	removeobject LOCALID_PFLEGE_PLINFA
	removeobject LOCALID_PFLEGE_LORENZEN2
	delay 30
	fadescreen FADE_FROM_BLACK
	msgbox Wattenhaven_Pflegestation_Text_Leer, MSGBOX_DEFAULT
	releaseall
	end

Wattenhaven_Pflegestation_EventScript_KeinPlatz:
	msgbox Wattenhaven_Pflegestation_Text_KeinPlatz, MSGBOX_DEFAULT
	releaseall
	end

Wattenhaven_Pflegestation_EventScript_Schiggy::
	setvar VAR_0x8004, SPECIES_SQUIRTLE
	goto Wattenhaven_Pflegestation_EventScript_Junges
Wattenhaven_Pflegestation_EventScript_Hydropi::
	setvar VAR_0x8004, SPECIES_MUDKIP
	goto Wattenhaven_Pflegestation_EventScript_Junges
Wattenhaven_Pflegestation_EventScript_Plinfa::
	setvar VAR_0x8004, SPECIES_PIPLUP
Wattenhaven_Pflegestation_EventScript_Junges:
	lock
	bufferspeciesname STR_VAR_1, VAR_0x8004
	playmoncry VAR_0x8004, CRY_MODE_WEAK
	msgbox Wattenhaven_Pflegestation_Text_Junges, MSGBOX_DEFAULT
	waitmoncry
	release
	end

@ ---------------------------------------------------------------- Texte
Wattenhaven_Pflegestation_Text_Knudsen:
	.string "KNUDSEN: Moin, moin! Willkommen\n"
	.string "in meiner Pflegestation!\p"
	.string "Hier päppeln wir kranke\n"
	.string "Meeres-POKéMON wieder auf.\p"
	.string "Netze, Öl, Schiffsschrauben …\n"
	.string "Das Meer ist grausam zu ihnen.$"

Wattenhaven_Pflegestation_Text_Spende:
	.string "Magst du 500 P spenden?\n"
	.string "Jeder Taler hilft!$"

Wattenhaven_Pflegestation_Text_Danke:
	.string "Danke dir! Du hast ein gutes\n"
	.string "Herz, das sehe ich gleich.$"

Wattenhaven_Pflegestation_Text_KeineSpende:
	.string "Schon gut, schon gut.\n"
	.string "Vielleicht beim nächsten Mal.$"

Wattenhaven_Pflegestation_Text_KeinGeld:
	.string "Oh, so knapp bei Kasse?\n"
	.string "Dann ein andermal.$"

Wattenhaven_Pflegestation_Text_KnudsenNervoes:
	.string "KNUDSEN: Ist noch was?\n"
	.string "Die Liste? Ach, die …\p"
	.string "Das sind Spender von außerhalb.\n"
	.string "Alles seine Ordnung, alles!$"

Wattenhaven_Pflegestation_Text_Oma:
	.string "So ein netter Mann, dieser\n"
	.string "KNUDSEN. Ich bring ihm jede\l"
	.string "Woche ein bisschen Geld.\p"
	.string "Gesehen hab ich die kranken\n"
	.string "POKéMON noch nie. Die brauchen\l"
	.string "Ruhe, sagt er.$"

Wattenhaven_Pflegestation_Text_OmaDanach:
	.string "Ich hab ihm vertraut …\n"
	.string "Jede Woche hab ich gespendet.$"

Wattenhaven_Pflegestation_Text_Liste:
	.string "SPENDEN FÜR DIE STATION\n"
	.string "Oma Hansen ........ 200 P\p"
	.string "Kapitän Lüders .... 500 P\n"
	.string "Herr SEEPER .... 12.000 P\p"
	.string "Frau PLINFA .... 15.000 P\n"
	.string "Sammler N. ..... 20.000 P\p"
	.string "Neben den großen Beträgen\n"
	.string "steht klein: “geliefert”.\p"
	.string "Seltsam. Wer heißt schon\n"
	.string "wie ein POKéMON?$"

Wattenhaven_Pflegestation_Text_ListeSeeper:
	.string "“Herr SEEPER” … 12.000 P.\n"
	.string "Das SEEPER von JANNES!$"

Wattenhaven_Pflegestation_Text_Dose:
	.string "Eine Spendendose aus Blech.\n"
	.string "Sie ist ziemlich schwer.$"

Wattenhaven_Pflegestation_Text_Schaubecken:
	.string "Ein großes Schaubecken mit\n"
	.string "bunten Fischen …\p"
	.string "Aus der Nähe sieht man es:\n"
	.string "Die Fische sind aus Plastik.$"

Wattenhaven_Pflegestation_Text_Tuer:
	.string "PRIVAT - KEIN ZUTRITT\n"
	.string "Hier ruhen die Kranken.$"

Wattenhaven_Pflegestation_Text_LorenzenDa:
	.string "???: Sieh an. Wir kennen uns\n"
	.string "doch. Aus dem Keller in\l"
	.string "FENNHUSEN.\p"
	.string "LORENZEN: Keine Sorge, da steht\n"
	.string "immer noch “Unfall” im Bericht.\p"
	.string "Ich bin wegen JANNES hier.\n"
	.string "Er hat sein SEEPER gemeldet.\p"
	.string "Und du hast die Liste gesehen?\n"
	.string "Gut. Dann reden wir mal.$"

Wattenhaven_Pflegestation_Text_LorenzenKnudsen:
	.string "LORENZEN: Herr KNUDSEN!\n"
	.string "Kriminalpolizei ANKERBRÜCK.\p"
	.string "Ich hätte gern Ihre Bücher\n"
	.string "gesehen. Und den Hinterraum.$"

Wattenhaven_Pflegestation_Text_KnudsenFlucht:
	.string "KNUDSEN: Den … den Hinterraum?\n"
	.string "Da ruhen nur die Kranken!\p"
	.string "Die dürfen nicht gestört\n"
	.string "werden! Niemals!$"

Wattenhaven_Pflegestation_Text_Hinterher:
	.string "LORENZEN: Der läuft uns nicht\n"
	.string "weg. Da hinten gibt es keinen\l"
	.string "zweiten Ausgang.\p"
	.string "Komm mit. Ich will sehen, was\n"
	.string "er da versteckt.$"

Wattenhaven_Pflegestation_Text_Becken:
	.string "Drei enge Becken mit trübem\n"
	.string "Wasser. Es riecht nach Moder.\p"
	.string "Darin kauern drei junge\n"
	.string "POKéMON und zittern.$"

Wattenhaven_Pflegestation_Text_LorenzenHinten:
	.string "LORENZEN: Kranke, ja? Die sind\n"
	.string "nicht krank. Die sind klein.\p"
	.string "SCHIGGY, HYDROPI und PLINFA.\n"
	.string "So was gibt es hier gar nicht.$"

Wattenhaven_Pflegestation_Text_KnudsenGesteht:
	.string "KNUDSEN: Na und? Wisst ihr, was\n"
	.string "Sammler für so eins zahlen?\p"
	.string "Mehr als für hundert kranke\n"
	.string "Fische aus dem Hafen!\p"
	.string "Und die Leute in den Kutten\n"
	.string "zahlen noch besser.\p"
	.string "Die wollen sie jung. Damit sie\n"
	.string "keinem anderen gehorchen.\p"
	.string "Die kriegt ihr nicht! Die sind\n"
	.string "mein Geschäft!$"

Wattenhaven_Pflegestation_Text_KnudsenDefeat:
	.string "Aus … aus und vorbei …$"

Wattenhaven_Pflegestation_Text_KnudsenNachher:
	.string "KNUDSEN: Ich hab sie doch\n"
	.string "gefüttert! Meistens …$"

Wattenhaven_Pflegestation_Text_Abgefuehrt:
	.string "LORENZEN: So. KNUDSEN sitzt im\n"
	.string "Wagen, meine Kollegen bringen\l"
	.string "ihn nach ANKERBRÜCK.\p"
	.string "In seinen Büchern steht, wohin\n"
	.string "das SEEPER ging. Das hole ich.\p"
	.string "Und die drei hier …\n"
	.string "Die brauchen jemanden.\p"
	.string "Eins davon nimmst du. Du hast\n"
	.string "ein Händchen für so was.\p"
	.string "Die anderen zwei bringe ich zu\n"
	.string "TOMKE in den FUNKRAUM.$"

Wattenhaven_Pflegestation_Text_LorenzenNochmal:
	.string "LORENZEN: Na? Hast du dich\n"
	.string "entschieden?$"

Wattenhaven_Pflegestation_Text_Welches:
	.string "Welches nimmst du mit?$"

Wattenhaven_Pflegestation_Text_Schiggy:
	.string "SCHIGGY$"

Wattenhaven_Pflegestation_Text_Hydropi:
	.string "HYDROPI$"

Wattenhaven_Pflegestation_Text_Plinfa:
	.string "PLINFA$"

Wattenhaven_Pflegestation_Text_Spaeter:
	.string "Später$"

Wattenhaven_Pflegestation_Text_Spaeter2:
	.string "LORENZEN: Lass dir Zeit.\n"
	.string "Ich warte hier.$"

Wattenhaven_Pflegestation_Text_WahlFrage:
	.string "Möchtest du {STR_VAR_1}\n"
	.string "mitnehmen?$"

Wattenhaven_Pflegestation_Text_Erhalten:
	.string "{PLAYER} erhält {STR_VAR_1}!$"

Wattenhaven_Pflegestation_Text_KeinPlatz:
	.string "Du hast keinen Platz mehr, auch\n"
	.string "nicht im PC.$"

Wattenhaven_Pflegestation_Text_Abschied:
	.string "LORENZEN: Gut. Bei dir hat es\n"
	.string "ein richtiges Zuhause.\p"
	.string "Die anderen zwei kommen zu\n"
	.string "TOMKE. Da sind sie sicher.\p"
	.string "Und halt die Augen offen.\n"
	.string "Die Kutten kaufen nicht nur\l"
	.string "POKéMON, fürchte ich.$"

Wattenhaven_Pflegestation_Text_Leer:
	.string "Die Becken sind leer.\n"
	.string "Nur das trübe Wasser bleibt.$"

Wattenhaven_Pflegestation_Text_Junges:
	.string "{STR_VAR_1} drückt sich an das\n"
	.string "Glas. Das Becken ist viel zu\l"
	.string "eng für ein POKéMON.$"
