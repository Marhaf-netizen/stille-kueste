@ Ankerbrück – Hafenstadt (v0.8), Szene 7
@ VAR_UNUSED_0x404E: 9 = Nebelgrotte geschafft, 10 = Prof. Klipp am Kai getroffen,
@                    11 = Pokédex und Laufschuhe erhalten (Szene im Labor)
@ FLAG_UNUSED_0x02C: gesetzt = Klipp am Kai versteckt
@ FLAG_UNUSED_0x02D, 0x02E: Items eingesammelt

Ankerbrueck_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Ankerbrueck_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Ankerbrueck_OnResume
	map_script MAP_SCRIPT_ON_LOAD, Ankerbrueck_OnLoad
	.byte 0

Ankerbrueck_OnTransition:
	setflag FLAG_GLUMANDA_SZENE   @ v2.4.1: Szenenfiguren (POKéMON des Vaters, ULF am Boden) versteckt
	setflag FLAG_VISITED_SLATEPORT_CITY   @ v2.3.11: Flugziel
	special Vermisst_Figuren   @ v2.3.7: Figuren der Vermisstenaufträge
	call Grauwasser_EventScript_SetTime
	clearflag FLAG_UNUSED_0x02C
	goto_if_lt VAR_UNUSED_0x404E, 10, Ankerbrueck_EventScript_End
	setflag FLAG_UNUSED_0x02C
Ankerbrueck_EventScript_End:
	end

Ankerbrueck_OnResume:
	call Grauwasser_EventScript_SetTime
	end

@ v1.4: Die Strasse nach Norden ist in der Karte offen. Seit v2.4 (Wunsch des Nutzers) gibt es
@ keinen Zaun mehr: Am Nordende (x 8-12, y 7-8) steht Wasser, darin der alte Steg (x 9-11).
@ Bis zum Morgen danach (15) liegt der Steg unter Wasser; dann ist das Wasser zurückgegangen.
Ankerbrueck_OnLoad:
	call Grauwasser_EventScript_SetTime
	goto_if_ge VAR_UNUSED_0x404E, 15, Ankerbrueck_EventScript_End
	setmetatile 9, 7, 0x189, TRUE
	setmetatile 10, 7, 0x189, TRUE
	setmetatile 11, 7, 0x189, TRUE
	setmetatile 9, 8, 0x170, TRUE
	setmetatile 10, 8, 0x170, TRUE
	setmetatile 11, 8, 0x170, TRUE
	end

@ ---------------------------------------------------------------
@ Ankunft: Prof. Klipp misst am Ende der Brücke das Wasser
Ankerbrueck_EventScript_ArriveLeft::
	lockall
	setvar VAR_TEMP_1, 0
	goto Ankerbrueck_EventScript_Arrive

Ankerbrueck_EventScript_ArriveRight::
	lockall
	setvar VAR_TEMP_1, 1
Ankerbrueck_EventScript_Arrive:
	msgbox Ankerbrueck_Text_Arrive, MSGBOX_DEFAULT
	closemessage
	delay 20
	msgbox Ankerbrueck_Text_KlippCounts, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_KRABBY, CRY_MODE_NORMAL
	waitmoncry
	playse SE_PIN
	applymovement LOCALID_ANKER_KLIPP, Ankerbrueck_Movement_KlippNotices
	waitmovement 0
	msgbox Ankerbrueck_Text_KlippKrabby, MSGBOX_DEFAULT
	closemessage
	call_if_eq VAR_TEMP_1, 0, Ankerbrueck_EventScript_ApproachLeft
	call_if_eq VAR_TEMP_1, 1, Ankerbrueck_EventScript_ApproachRight
	msgbox Ankerbrueck_Text_KlippIntro, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_ANKER_KLIPP, Ankerbrueck_Movement_KlippLeaves
	waitmovement 0
	setflag FLAG_UNUSED_0x02C
	removeobject LOCALID_ANKER_KLIPP
	setvar VAR_UNUSED_0x404E, 10
	releaseall
	end

Ankerbrueck_EventScript_ApproachLeft:
	applymovement LOCALID_ANKER_KLIPP, Ankerbrueck_Movement_KlippToLeft
	waitmovement 0
	return

Ankerbrueck_EventScript_ApproachRight:
	applymovement LOCALID_ANKER_KLIPP, Ankerbrueck_Movement_KlippToRight
	waitmovement 0
	return

Ankerbrueck_Movement_KlippNotices:
	face_left
	emote_exclamation_mark
	delay_16
	delay_16
	step_end

@ von (13,23) nach (10,23)
Ankerbrueck_Movement_KlippToLeft:
	walk_left
Ankerbrueck_Movement_KlippToRight:
	walk_left
	walk_left
	face_down
	step_end

Ankerbrueck_Movement_KlippLeaves:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

Ankerbrueck_EventScript_Klipp::
	msgbox Ankerbrueck_Text_KlippCounts, MSGBOX_NPC
	end

@ ---------------------------------------------------------------
Ankerbrueck_EventScript_OldMan::
	msgbox Ankerbrueck_Text_OldMan, MSGBOX_NPC
	end

Ankerbrueck_EventScript_Fisher::
	msgbox Ankerbrueck_Text_Fisher, MSGBOX_NPC
	end

Ankerbrueck_EventScript_Girl::
	msgbox Ankerbrueck_Text_Girl, MSGBOX_NPC
	end

Ankerbrueck_EventScript_Woman::
	msgbox Ankerbrueck_Text_Woman, MSGBOX_NPC
	end

Ankerbrueck_EventScript_Wingull::
	lock
	faceplayer
	playmoncry SPECIES_WINGULL, CRY_MODE_NORMAL
	msgbox Ankerbrueck_Text_Wingull, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Ankerbrueck_EventScript_TownSign::
	msgbox Ankerbrueck_Text_TownSign, MSGBOX_SIGN
	end

Ankerbrueck_EventScript_LabSign::
	msgbox Ankerbrueck_Text_LabSign, MSGBOX_SIGN
	end

Ankerbrueck_EventScript_NorthSign::
	goto_if_ge VAR_UNUSED_0x404E, 15, Ankerbrueck_EventScript_NorthSignOffen
	msgbox Ankerbrueck_Text_NorthSign, MSGBOX_SIGN
	end

Ankerbrueck_EventScript_NorthSignOffen::
	msgbox Ankerbrueck_Text_NorthSignOffen, MSGBOX_SIGN
	end

@ Das Tor ist seit v0.9 ein Warp in die Arena; das Schild liest man von unten
Ankerbrueck_EventScript_Lighthouse::
	msgbox Ankerbrueck_Text_LighthouseSign, MSGBOX_SIGN
	end

@ Vor dem Besuch bei Prof. Klipp (Story 10) bleibt das Tor zu
Ankerbrueck_EventScript_LighthouseTooEarly::
	lockall
	msgbox Ankerbrueck_Text_LighthouseClosed, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, Common_Movement_WalkDown
	waitmovement 0
	releaseall
	end

@ ---------------------------------------------------------------
Ankerbrueck_Text_Arrive:
	.string "Über den Dächern kreist ein\n"
	.string "Licht. Der LEUCHTTURM von\l"
	.string "ANKERBRÜCK.\p"
	.string "Die Stimmen der TIEFE sind\n"
	.string "weit hinter dir.$"

Ankerbrueck_Text_KlippCounts:
	.string "???: …einundvierzig,\n"
	.string "zweiundvierzig, dreiundvierzig.\p"
	.string "Und wieder runter. Genau wie\n"
	.string "gestern.$"

Ankerbrueck_Text_KlippKrabby:
	.string "???: Ein KRABBY? Um diese Zeit?\p"
	.string "Moment. Die Kerbe in der linken\n"
	.string "Schere kenne ich doch…$"

Ankerbrueck_Text_KlippIntro:
	.string "KLIPP: Das ist das KRABBY aus\n"
	.string "GRAUWASSER! Dann bist du\l"
	.string "{PLAYER}.\p"
	.string "Ich bin PROF. KLIPP.\n"
	.string "Ich erforsche das Meer.\p"
	.string "Dein Vater hat mir jede Woche\n"
	.string "eine Wasserprobe gebracht.\p"
	.string "Bis vor drei Wochen.\p"
	.string "…Du bist ja ganz durchnässt.\n"
	.string "Kamst du über die Klippen?\p"
	.string "Komm mit ins INSTITUT. Das große\n"
	.string "grüne Haus, gleich da oben.\p"
	.string "Hier draußen hören zu viele zu.$"

Ankerbrueck_Text_OldMan:
	.string "Vier alte Schiffsanker halten\n"
	.string "unsere Brücke. Daher der Name.\p"
	.string "Hundert Jahre lang hat sie in\n"
	.string "jeder Nacht geknarrt.\p"
	.string "Jetzt höre ich nichts mehr.\n"
	.string "Ich kann nicht schlafen.$"

Ankerbrueck_Text_Fisher:
	.string "Die Kutten haben gestern ein\n"
	.string "Boot gekauft. Bar bezahlt.\p"
	.string "Die Scheine waren nass.\p"
	.string "Keiner hier fährt noch raus.\n"
	.string "Und die kaufen ein Boot.$"

Ankerbrueck_Text_Girl:
	.string "Bei den Kutten war ein Junge.\n"
	.string "Er hat aufs Wasser gestarrt.\p"
	.string "Er hat immer dasselbe gesagt:\n"
	.string "“Er kommt zurück.”\p"
	.string "Wen hat er denn gemeint?$"

Ankerbrueck_Text_Woman:
	.string "EDDA war seit dem Unglück nicht\n"
	.string "mehr unten.\p"
	.string "Ich stelle ihr das Essen vor\n"
	.string "die Tür. Sie sagt nie etwas.\p"
	.string "Nur das Licht brennt. Immer.\n"
	.string "Sogar am Tag.$"

Ankerbrueck_Text_Wingull:
	.string "WINGULL: Kriii…\p"
	.string "Es schaut aufs Meer hinaus,\n"
	.string "aber es fliegt nicht los.$"

Ankerbrueck_Text_TownSign:
	.string "ANKERBRÜCK\n"
	.string "Der Hafen, der immer Licht hat$"

Ankerbrueck_Text_LabSign:
	.string "INSTITUT FÜR MEERESFORSCHUNG\n"
	.string "Leitung: PROF. KLIPP$"

Ankerbrueck_Text_NorthSign:
	.string "Norden: MOORLAND\p"
	.string "GESPERRT! Der Steg steht\n"
	.string "unter Wasser.$"

Ankerbrueck_Text_NorthSignOffen:
	.string "Norden: DEICHWEG, FENNHUSEN\p"
	.string "Jemand hat “GESPERRT” mit\n"
	.string "Kreide durchgestrichen. Der\l"
	.string "Steg ist wieder trocken.$"

Ankerbrueck_Text_LighthouseSign:
	.string "LEUCHTTURM VON ANKERBRÜCK\n"
	.string "ARENALEITERIN: EDDA\p"
	.string "“Wer mit mir reden will, muss\n"
	.string "bis ganz nach oben.”$"

Ankerbrueck_Text_LighthouseClosed:
	.string "Das Tor ist verschlossen.\p"
	.string "Drinnen dreht sich etwas,\n"
	.string "langsam und gleichmäßig.\p"
	.string "PROF. KLIPP wartet im INSTITUT.\n"
	.string "Erst einmal dorthin.$"
