@ Windheide – Route von Salzhöft nach Norden zur Funkhöhe (v2.2), Akt 2 Szene 1
@ VAR_UNUSED_0x404E: 34 = Windheide betreten, Akt 2 beginnt (Titel „AKT 2 – DAS WATT“).
@ FLAG_UNUSED_0x044: Hypertrank in der Heide eingesammelt.
@ Trainer: PIET = TRAINER_BRENT, MALTE = TRAINER_DONALD, SVEN = TRAINER_TAYLOR,
@ v2.3.16: DUELLANT TORBEN = TRAINER_HIDEO (8,3, Nische oben links, Easter Egg).

Windheide_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Windheide_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Windheide_OnTransition
	.byte 0

Windheide_OnTransition:
	call Grauwasser_EventScript_SetTime
	special Vermisst_Figuren   @ v2.3.9: BENNO am Kliff
	end

@ ---------------------------------------------------------------
@ Beginn von Akt 2 am Waldrand über Salzhöft
Windheide_EventScript_Akt2::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	delay 30
	msgbox Windheide_Text_Akt2, MSGBOX_DEFAULT
	closemessage
	delay 20
	msgbox Windheide_Text_Akt2Weg, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 34
	releaseall
	end

@ ---------------------------------------------------------------
@ Trainer
Windheide_EventScript_Piet::
	trainerbattle_single TRAINER_BRENT, Windheide_Text_PietIntro, Windheide_Text_PietDefeat
	goto Zufall_EventScript_Piet
	end

Windheide_EventScript_Malte::
	trainerbattle_single TRAINER_DONALD, Windheide_Text_MalteIntro, Windheide_Text_MalteDefeat
	goto Zufall_EventScript_Malte
	end

Windheide_EventScript_Sven::
	trainerbattle_single TRAINER_TAYLOR, Windheide_Text_SvenIntro, Windheide_Text_SvenDefeat
	goto Zufall_EventScript_Sven
	end

@ v2.3.16 Easter Egg: der DUELLANT hält den Kampf für ein Kartenspiel
Windheide_EventScript_Duellant::
	trainerbattle_single TRAINER_HIDEO, Windheide_Text_DuellantIntro, Windheide_Text_DuellantDefeat, Windheide_EventScript_DuellantDrache
	goto_if_unset FLAG_DUELLANT_DRACHE, Windheide_EventScript_DuellantDrache
	goto Zufall_EventScript_Duellant
	end

@ Direkt nach dem Sieg (einmal): der weisse Drache, Teaser fuer das Nachspiel (KYUREM)
Windheide_EventScript_DuellantDrache::
	lock
	faceplayer
	msgbox Windheide_Text_DuellantDrache, MSGBOX_DEFAULT
	setflag FLAG_DUELLANT_DRACHE
	release
	end

@ ---------------------------------------------------------------
@ Schild, Gegenstand
Windheide_EventScript_Schild::
	msgbox Windheide_Text_Schild, MSGBOX_SIGN
	end

Windheide_EventScript_Item::
	finditem ITEM_HYPER_POTION
	end

@ ---------------------------------------------------------------
Windheide_Text_Akt2:
	.string "- AKT 2 -\p"
	.string "DAS WATT$"

Windheide_Text_Akt2Weg:
	.string "Hinter SALZHÖFT steigt der Weg\n"
	.string "in die Heide. Der Wind riecht\l"
	.string "nach Salz und nach Regen.\p"
	.string "Das Funkgerät in deiner Tasche\n"
	.string "knackt leise. Irgendwer da\l"
	.string "draußen sendet noch.\p"
	.string "Oben auf der Klippe steht die\n"
	.string "Funkstation. Wenn einer weiß,\l"
	.string "wer da spricht, dann die.$"

Windheide_Text_PietIntro:
	.string "Halt! Wer hier hoch will,\n"
	.string "muss erst an mir vorbei.\p"
	.string "Nichts Persönliches. Ich bin\n"
	.string "nur gern im Weg.$"

Windheide_Text_PietDefeat:
	.string "Na gut. Dann bin ich eben\n"
	.string "nicht mehr im Weg.$"

Windheide_Text_MalteIntro:
	.string "Siehst du die Möwen? Nein?\n"
	.string "Eben. Keine einzige.\p"
	.string "Die liegen unten im Watt.\n"
	.string "Dutzende. Keiner weiß, warum.\p"
	.string "Meine Vögel fliegen trotzdem.\n"
	.string "Pass auf!$"

Windheide_Text_MalteDefeat:
	.string "Gegen den Wind verloren.\n"
	.string "Wie immer.$"

Windheide_Text_SvenIntro:
	.string "Ich spiel hier oben Gitarre,\n"
	.string "weil mich keiner hört.\p"
	.string "Außer dir jetzt. Pech gehabt!$"

Windheide_Text_SvenDefeat:
	.string "Autsch. Falscher Akkord.$"

Windheide_Text_DuellantIntro:
	.string "Halt! Es ist Zeit für\n"
	.string "ein Duell!\p"
	.string "Wir beginnen beide mit 4000\n"
	.string "Lebenspunkten. Ich bin am Zug!\p"
	.string "Ich ziehe eine Karte …\n"
	.string "und lege eine Falle verdeckt.\p"
	.string "Und jetzt: Ich beschwöre\n"
	.string "den DUNKLEN MAGIER!$"

Windheide_Text_DuellantDefeat:
	.string "Unmöglich! Ich hatte doch\n"
	.string "noch eine Falle!$"

Windheide_Text_DuellantDrache:
	.string "TORBEN: Weißt du, warum ich\n"
	.string "eigentlich hier oben bin?\p"
	.string "Nicht wegen der Duelle.\n"
	.string "Wegen eines Drachen.\p"
	.string "Ein weißer Drache mit\n"
	.string "eiskaltem Blick.\p"
	.string "Die alten Fischer erzählen\n"
	.string "von ihm. In klaren\l"
	.string "Winternächten zog er übers\l"
	.string "Meer.\p"
	.string "Wo er atmete, gefror das\n"
	.string "Wasser zu Schollen. Morgens\l"
	.string "lag Reif auf den Netzen.\p"
	.string "Ich bin seiner Spur bis an\n"
	.string "diese Küste gefolgt.\l"
	.string "Und dann … nichts mehr.\p"
	.string "Seit mit dem Meer etwas nicht\n"
	.string "stimmt, hat ihn keiner mehr\l"
	.string "gesehen.\p"
	.string "Ich glaube, das hat ihn\n"
	.string "verscheucht.\p"
	.string "Wenn das Meer wieder ist wie\n"
	.string "früher, kommt er vielleicht\l"
	.string "zurück.\p"
	.string "Dann komm wieder zu mir.\n"
	.string "Diese Karte spielen wir\l"
	.string "zusammen aus.$"

Windheide_Text_Schild:
	.string "WINDHEIDE\n"
	.string "Norden: FUNKHÖHE\l"
	.string "Süden: SALZHÖFT$"
