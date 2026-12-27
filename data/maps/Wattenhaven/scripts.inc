@ Wattenhaven – Hafen am Watt (v2.5), Akt 2 Szene 3
@ Karte aus tools/claude/gen_wattenhaven.py: LAYOUT_WATTENHAVEN (Flut) und LAYOUT_WATTENHAVEN_EBBE (Ebbe,
@ das Watt im Westen liegt trocken). FLAG_EBBE schaltet in ON_TRANSITION zwischen beiden Karten um;
@ die GEZEITENUHR auf dem Platz (20,12) setzt oder loescht das Flag und laedt die Karte neu.
@ Unten (Versatz 0) der SEEWEG; man kommt mit KLIPPs LAPRAS ueber das Hafenbecken und legt am Anleger
@ (24-25, 25) an; der Trigger fuer SMILLA liegt eine Reihe darueber (24-25, 24), weil das Absteigen
@ vom LAPRAS keinen Schritt-Trigger ausloest. Treppe ins Watt: (18, 13-14). Am Westrand (x 1) geht es noch nicht nach RUNGHOLT (bis v2.6).
@ VAR_UNUSED_0x404E: 41 = in Wattenhaven angekommen, SMILLA am Kai getroffen.
@ FLAG_SMILLA_KAI_WEG / FLAG_SMILLA_HAUS_WEG: SMILLA am Kai (vor 41) bzw. im TAUCHERHAUS (ab 41).
@ Innenraeume aus Moosbach: Center = MossdeepCity_PokemonCenter_1F, Laden = MossdeepCity_Mart,
@ TAUCHERHAUS = MossdeepCity_House2, Fischerhaus = MossdeepCity_House1. Heilort HEAL_LOCATION_MOSSDEEP_CITY.

Wattenhaven_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Wattenhaven_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Wattenhaven_OnResume
	.byte 0

Wattenhaven_OnTransition:
	call Grauwasser_EventScript_SetTime
	setflag FLAG_VISITED_MOSSDEEP_CITY
	call_if_set FLAG_EBBE, Wattenhaven_EventScript_KarteEbbe
	clearflag FLAG_SMILLA_KAI_WEG
	call_if_ge VAR_UNUSED_0x404E, 41, Wattenhaven_EventScript_SmillaWeg
	call Duenen_EventScript_MaikFlags
	end

Wattenhaven_OnResume:
	call Grauwasser_EventScript_SetTime
	end

Wattenhaven_EventScript_KarteEbbe::
	setmaplayoutindex LAYOUT_WATTENHAVEN_EBBE
	return

Wattenhaven_EventScript_SmillaWeg::
	setflag FLAG_SMILLA_KAI_WEG
	return

@ ---------------------------------------------------------------
@ Ankunft mit LAPRAS am Anleger: SMILLA kommt dazu
Wattenhaven_EventScript_Ankunft::
	lockall
	getplayerxy VAR_0x8004, VAR_0x8005
	playse SE_PIN
	applymovement LOCALID_WATT_SMILLA, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Wattenhaven_Text_SmillaRuf, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_WATT_SMILLA, Wattenhaven_Movement_SmillaZu25
	waitmovement 0
	call_if_eq VAR_0x8004, 24, Wattenhaven_EventScript_SmillaZu24
	applymovement LOCALID_WATT_SMILLA, Common_Movement_FaceDown
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	msgbox Wattenhaven_Text_Smilla, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_WATT_SMILLA, Wattenhaven_Movement_SmillaGeht
	waitmovement 0
	removeobject LOCALID_WATT_SMILLA
	goto Wattenhaven_EventScript_SmillaFertig

Wattenhaven_EventScript_SmillaZu24:
	applymovement LOCALID_WATT_SMILLA, Common_Movement_WalkLeft
	waitmovement 0
	return

@ Wer zuerst die Treppe am Watt nimmt und SMILLA anspricht
Wattenhaven_EventScript_Smilla::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 41, Wattenhaven_EventScript_SmillaKurz
	msgbox Wattenhaven_Text_Smilla, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_WATT_SMILLA
	fadescreen FADE_FROM_BLACK
Wattenhaven_EventScript_SmillaFertig:
	setflag FLAG_SMILLA_KAI_WEG
	clearflag FLAG_SMILLA_HAUS_WEG
	setvar VAR_UNUSED_0x404E, 41
	releaseall
	end

Wattenhaven_EventScript_SmillaKurz:
	msgbox Wattenhaven_Text_SmillaKurz, MSGBOX_DEFAULT
	release
	end

Wattenhaven_Movement_SmillaZu25:
	walk_down
	walk_down
	walk_left
	step_end

Wattenhaven_Movement_SmillaGeht:
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

@ ---------------------------------------------------------------
@ Die GEZEITENUHR: auf Ebbe bzw. Flut warten (Flag umschalten, Karte neu laden)
Wattenhaven_EventScript_Uhr::
	lock
	goto_if_set FLAG_EBBE, Wattenhaven_EventScript_UhrEbbe
	msgbox Wattenhaven_Text_UhrFlut, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Wattenhaven_EventScript_UhrNein
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_EBBE
	msgbox Wattenhaven_Text_WartenEbbe, MSGBOX_DEFAULT
	goto Wattenhaven_EventScript_UhrNeuLaden

Wattenhaven_EventScript_UhrEbbe:
	msgbox Wattenhaven_Text_UhrEbbe, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Wattenhaven_EventScript_UhrNein
	closemessage
	fadescreen FADE_TO_BLACK
	clearflag FLAG_EBBE
	msgbox Wattenhaven_Text_WartenFlut, MSGBOX_DEFAULT
Wattenhaven_EventScript_UhrNeuLaden:
	closemessage
	playse SE_WARP_IN
	getplayerxy VAR_0x8004, VAR_0x8005
	warpsilent MAP_WATTENHAVEN, VAR_0x8004, VAR_0x8005
	waitstate
	release
	end

Wattenhaven_EventScript_UhrNein:
	release
	end

@ ---------------------------------------------------------------
@ Westrand des Watts: nach RUNGHOLT geht es erst ab v2.6
Wattenhaven_EventScript_Rungholt::
	lockall
	goto_if_set FLAG_EBBE, Wattenhaven_EventScript_RungholtEbbe
	msgbox Wattenhaven_Text_RungholtFlut, MSGBOX_DEFAULT
	goto Wattenhaven_EventScript_RungholtZurueck

Wattenhaven_EventScript_RungholtEbbe:
	msgbox Wattenhaven_Text_RungholtEbbe, MSGBOX_DEFAULT
Wattenhaven_EventScript_RungholtZurueck:
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkRight
	waitmovement 0
	releaseall
	end

@ ---------------------------------------------------------------
@ Figuren und Schilder
Wattenhaven_EventScript_Fischer::
	msgbox Wattenhaven_Text_Fischer, MSGBOX_NPC
	end

Wattenhaven_EventScript_Alte::
	msgbox Wattenhaven_Text_Alte, MSGBOX_NPC
	end

Wattenhaven_EventScript_Kind::
	msgbox Wattenhaven_Text_Kind, MSGBOX_NPC
	end

Wattenhaven_EventScript_Ortsschild::
	msgbox Wattenhaven_Text_Ortsschild, MSGBOX_SIGN
	end

Wattenhaven_EventScript_TaucherSchild::
	msgbox Wattenhaven_Text_TaucherSchild, MSGBOX_SIGN
	end

Wattenhaven_EventScript_Hafenschild::
	msgbox Wattenhaven_Text_Hafenschild, MSGBOX_SIGN
	end

Wattenhaven_EventScript_FischerSchild::
	msgbox Wattenhaven_Text_FischerSchild, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------
Wattenhaven_Text_SmillaRuf:
	.string "He! Du da, mit dem LAPRAS!$"

Wattenhaven_Text_Smilla:
	.string "SMILLA: Ein echtes LAPRAS.\n"
	.string "Und es trägt dich sogar.\p"
	.string "Ich bin SMILLA. Ich tauche\n"
	.string "hier draußen im Watt.\p"
	.string "Du kommst von der FUNKHÖHE?\n"
	.string "Dann hast du das grüne Licht\l"
	.string "auch gesehen.\p"
	.string "Seit es da ist, sind drei\n"
	.string "Taucher aus WATTENHAVEN nicht\l"
	.string "zurückgekommen.\p"
	.string "Alle drei wollten nach\n"
	.string "RUNGHOLT. Die alte Stadt\l"
	.string "liegt draußen im Watt.\p"
	.string "Bei Ebbe kommt man zu Fuß\n"
	.string "hin. Bei Flut ist da nur\l"
	.string "Wasser.\p"
	.string "Siehst du die GEZEITENUHR\n"
	.string "auf dem Platz am Watt?\p"
	.string "Da warten wir hier auf die\n"
	.string "Ebbe. Oder auf die Flut.\p"
	.string "Ich bin im TAUCHERHAUS,\n"
	.string "oben rechts neben dem Laden.\l"
	.string "Komm vorbei!$"

Wattenhaven_Text_SmillaKurz:
	.string "SMILLA: Ich bin gleich im\n"
	.string "TAUCHERHAUS.$"

Wattenhaven_Text_UhrFlut:
	.string "Die GEZEITENUHR. Der Zeiger\n"
	.string "steht auf FLUT.\p"
	.string "Das Watt liegt unter Wasser.\n"
	.string "Auf die Ebbe warten?$"

Wattenhaven_Text_UhrEbbe:
	.string "Die GEZEITENUHR. Der Zeiger\n"
	.string "steht auf EBBE.\p"
	.string "Das Watt liegt trocken.\n"
	.string "Auf die Flut warten?$"

Wattenhaven_Text_WartenEbbe:
	.string "Du wartest an der Uhr…\p"
	.string "Das Wasser zieht sich zurück.\n"
	.string "Das Watt fällt trocken.$"

Wattenhaven_Text_WartenFlut:
	.string "Du wartest an der Uhr…\p"
	.string "Das Wasser kommt zurück.\n"
	.string "Bald ist das Watt überspült.$"

Wattenhaven_Text_RungholtFlut:
	.string "Über dem Watt zieht die\n"
	.string "Strömung hinaus aufs Meer.\p"
	.string "LAPRAS schüttelt den Kopf.\n"
	.string "Hier geht es nicht weiter.$"

Wattenhaven_Text_RungholtEbbe:
	.string "Weit draußen ragt ein\n"
	.string "Kirchturm aus dem Schlick.\p"
	.string "Das muss RUNGHOLT sein.\p"
	.string "Aber dazwischen zieht ein\n"
	.string "tiefer Priel durchs Watt.\l"
	.string "Heute kommst du nicht weiter.$"

Wattenhaven_Text_Fischer:
	.string "Bei Ebbe läuft hier keiner\n"
	.string "gern ins Watt. Der Schlick\l"
	.string "hält dich fest.\p"
	.string "Und seit das Meer so still\n"
	.string "ist, hört man da draußen\l"
	.string "manchmal Glocken.$"

Wattenhaven_Text_Alte:
	.string "RUNGHOLT war einmal die\n"
	.string "reichste Stadt der Küste.\p"
	.string "Dann kam die Nacht, in der\n"
	.string "das Meer ganz still war.\p"
	.string "Am Morgen war die Stadt fort.\n"
	.string "So hat es meine Oma erzählt.$"

Wattenhaven_Text_Kind:
	.string "Die GEZEITENUHR geht immer\n"
	.string "richtig! Mama sagt, sie ist\l"
	.string "älter als der Deich.$"

Wattenhaven_Text_Ortsschild:
	.string "WATTENHAVEN\n"
	.string "Hafen am Watt$"

Wattenhaven_Text_TaucherSchild:
	.string "TAUCHERHAUS WATTENHAVEN\n"
	.string "Bergung und Tauchschule$"

Wattenhaven_Text_Hafenschild:
	.string "HAFEN WATTENHAVEN\p"
	.string "Die Einfahrt ist bei Ebbe zu\n"
	.string "flach. Achtet auf die\l"
	.string "GEZEITENUHR!$"

Wattenhaven_Text_FischerSchild:
	.string "Haus der Fischerfamilie\n"
	.string "BROERSEN$"

@ v2.5.1: Schild am Weg nach Osten in die WANDERDÜNEN
Wattenhaven_EventScript_DuenenSchild::
	msgbox Wattenhaven_Text_DuenenSchild, MSGBOX_SIGN
	end

Wattenhaven_Text_DuenenSchild:
	.string "OSTEN: WANDERDÜNEN\n"
	.string "Bei Sturm nicht betreten!$"
