@ Wattenhaven – Hafen am Watt (v2.5), Akt 2 Szene 3
@ Karte aus tools/claude/gen_wattenhaven.py: LAYOUT_WATTENHAVEN (Flut) und LAYOUT_WATTENHAVEN_EBBE (Ebbe,
@ das Watt im Westen liegt trocken). FLAG_EBBE schaltet in ON_TRANSITION zwischen beiden Karten um;
@ die GEZEITENUHR auf dem Platz (20,12) setzt oder loescht das Flag und laedt die Karte neu.
@ Unten (Versatz 0) der SEEWEG; man kommt mit KLIPPs LAPRAS ueber das Hafenbecken und legt am Anleger
@ (24-25, 25) an; der Trigger fuer SMILLA liegt eine Reihe darueber (24-25, 24), weil das Absteigen
@ vom LAPRAS keinen Schritt-Trigger ausloest. Treppe ins Watt: (18, 13-14). Am Westrand (x 1) geht es noch nicht nach RUNGHOLT (bis v2.6).
@ VAR_UNUSED_0x404E: 41 = in Wattenhaven angekommen, SMILLA am Kai getroffen.
@ FLAG_SMILLA_KAI_WEG / FLAG_SMILLA_HAUS_WEG: SMILLA am Kai (vor 41) bzw. im TAUCHERHAUS (ab 41).
@ v2.5.1: Rechts (Versatz 0) die WANDERDUENEN; auf dem Weg (38, 16-17) sperren CHEMIKER MAIK (TRAINER_TYRON)
@ und sein ENTON, bis MAIK besiegt ist (Trigger x 36). Nebenquest DUENENKRAUT (FLAG_MAIK_KRAUT, Lohn TM PSYCHOKINESE).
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
	call Wattenhaven_EventScript_MaikPlatz
	end

@ v2.5.1: nach dem Kampf stehen MAIK und sein ENTON auf der Lichtung neben dem Weg
Wattenhaven_EventScript_MaikPlatz::
	goto_if_not_defeated TRAINER_TYRON, Common_EventScript_NopReturn
	setobjectxyperm LOCALID_WATT_MAIK, 38, 15
	setobjectmovementtype LOCALID_WATT_MAIK, MOVEMENT_TYPE_FACE_DOWN
	setobjectxyperm LOCALID_WATT_ENTON, 39, 15
	return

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
	goto_if_unset FLAG_EBBE, Wattenhaven_EventScript_RungholtFlut
	goto_if_eq VAR_UNUSED_0x404E, 42, Wattenhaven_EventScript_FurtSmilla
	goto_if_ge VAR_UNUSED_0x404E, 43, Wattenhaven_EventScript_Furt
	goto Wattenhaven_EventScript_RungholtEbbe

@ v2.6: Bei Ebbe führt die Furt durch den Priel nach RUNGHOLT (ab Stand 42, SMILLA kennt den Weg)
Wattenhaven_EventScript_FurtSmilla:
	msgbox Wattenhaven_Text_FurtSmilla, MSGBOX_DEFAULT
	closemessage
	playse SE_EXIT
	warp MAP_RUNGHOLT, 34, 13
	waitstate
	releaseall
	end

Wattenhaven_EventScript_Furt:
	msgbox Wattenhaven_Text_Furt, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Wattenhaven_EventScript_RungholtZurueck
	closemessage
	playse SE_EXIT
	warp MAP_RUNGHOLT, 34, 13
	waitstate
	releaseall
	end

Wattenhaven_EventScript_RungholtFlut:
	msgbox Wattenhaven_Text_RungholtFlut, MSGBOX_DEFAULT
	goto Wattenhaven_EventScript_RungholtZurueck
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
@ v2.5.15: Der Angler am Kai (31,21) gibt die PROFIANGEL (FLAG_RECEIVED_GOOD_ROD), wenn man ihm mit der ANGEL
@ ein geangeltes POKeMON zeigt: KARPADOR oder SCHMERBE im Team (beide gibt es nur an der Angel).
Wattenhaven_EventScript_Fischer::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_GOOD_ROD, Wattenhaven_EventScript_FischerDanach
	goto_if_unset FLAG_RECEIVED_OLD_ROD, Wattenhaven_EventScript_FischerOhneAngel
	checkspecies SPECIES_MAGIKARP
	goto_if_eq VAR_RESULT, TRUE, Wattenhaven_EventScript_FischerGezeigt
	checkspecies SPECIES_BARBOACH
	goto_if_eq VAR_RESULT, TRUE, Wattenhaven_EventScript_FischerGezeigt
	msgbox Wattenhaven_Text_FischerAufgabe, MSGBOX_DEFAULT
	release
	end

Wattenhaven_EventScript_FischerOhneAngel:
	msgbox Wattenhaven_Text_Fischer, MSGBOX_DEFAULT
	release
	end

Wattenhaven_EventScript_FischerGezeigt:
	msgbox Wattenhaven_Text_FischerGezeigt, MSGBOX_DEFAULT
	giveitem ITEM_GOOD_ROD
	goto_if_eq VAR_RESULT, FALSE, Wattenhaven_EventScript_FischerEnde
	setflag FLAG_RECEIVED_GOOD_ROD
	msgbox Wattenhaven_Text_FischerProfi, MSGBOX_DEFAULT
Wattenhaven_EventScript_FischerEnde:
	release
	end

Wattenhaven_EventScript_FischerDanach:
	msgbox Wattenhaven_Text_FischerDanach, MSGBOX_DEFAULT
	release
	end

Wattenhaven_Text_FischerAufgabe:
	.string "Du hast ja HINRICHs alte ANGEL!\n"
	.string "Der alte Knurrhahn lebt noch?\p"
	.string "Dann zeig mal, was du kannst.\n"
	.string "Bring mir ein KARPADOR oder ein\l"
	.string "SCHMERBE, selbst geangelt.\p"
	.string "Im Team, damit ich's sehe.$"

Wattenhaven_Text_FischerGezeigt:
	.string "Sieh an, ein selbst geangeltes\n"
	.string "POKéMON! Nicht schlecht.\p"
	.string "Damit bist du zu gut für die\n"
	.string "alte ANGEL. Nimm die hier.$"

Wattenhaven_Text_FischerProfi:
	.string "Mit der PROFIANGEL beißen auch\n"
	.string "SEEPER, MUSCHAS und andere.\p"
	.string "Und wer weiß, was da draußen\n"
	.string "noch schwimmt, seit das Meer\l"
	.string "so still ist.$"

Wattenhaven_Text_FischerDanach:
	.string "Die richtig großen Fische gibt\n"
	.string "es nur mit der SUPERANGEL.\p"
	.string "Die kriegt man nicht geschenkt.\n"
	.string "Die muss man sich erangeln.$"

@ v2.5.14: Matrose TJARK am Kai (22,21), Hinweis fuer die falsche Pflegestation (FLAG_PFLEGE_HINWEIS_TJARK).
Wattenhaven_EventScript_Tjark::
	lock
	faceplayer
	goto_if_ge VAR_PFLEGE, 2, Wattenhaven_EventScript_TjarkDanach
	goto_if_set FLAG_PFLEGE_HINWEIS_TJARK, Wattenhaven_EventScript_TjarkNochmal
	msgbox Wattenhaven_Text_Tjark, MSGBOX_DEFAULT
	setflag FLAG_PFLEGE_HINWEIS_TJARK
	goto_if_unset FLAG_PFLEGE_HINWEIS_LISTE, Wattenhaven_EventScript_TjarkEnde
	msgbox Wattenhaven_Text_TjarkListe, MSGBOX_DEFAULT
Wattenhaven_EventScript_TjarkEnde:
	release
	end

Wattenhaven_EventScript_TjarkNochmal:
	msgbox Wattenhaven_Text_TjarkNochmal, MSGBOX_DEFAULT
	release
	end

Wattenhaven_EventScript_TjarkDanach:
	msgbox Wattenhaven_Text_TjarkDanach, MSGBOX_DEFAULT
	release
	end

Wattenhaven_Text_Tjark:
	.string "TJARK: Ich fahr zur See, Monate\n"
	.string "am Stück. Mein SEEPER hab ich\l"
	.string "solange zu KNUDSEN gegeben.\p"
	.string "In seine Pflegestation, da\n"
	.string "vorn am Hafen.\p"
	.string "Jetzt bin ich zurück, und er\n"
	.string "sagt, es ist im Meer. Einfach\l"
	.string "weggeschwommen.\p"
	.string "Aber ein Kumpel hat ein SEEPER\n"
	.string "bei einem Sammler gesehen. Mit\l"
	.string "meinem roten Band an der Flosse!\p"
	.string "Verkauft hat er es. Ich hab's\n"
	.string "der Polizei gemeldet …$"

Wattenhaven_Text_TjarkListe:
	.string "Eine Spendenliste mit “Herr\n"
	.string "SEEPER, 12.000 P”? Das war\l"
	.string "mein SEEPER! Das war der Preis!$"

Wattenhaven_Text_TjarkNochmal:
	.string "TJARK: Die Polizei wollte\n"
	.string "jemanden schicken. Hoffentlich\l"
	.string "bald.$"

Wattenhaven_Text_TjarkDanach:
	.string "TJARK: Der KOMMISSAR weiß\n"
	.string "jetzt, wer mein SEEPER hat.\p"
	.string "Er holt es zurück, sagt er.\n"
	.string "Danke dir!$"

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

Wattenhaven_Text_FurtSmilla:
	.string "Hinter dir platscht es.\n"
	.string "SMILLA kommt durchs Watt.\p"
	.string "SMILLA: Da bist du ja. Siehst\n"
	.string "du die hellen Steine im Priel?\p"
	.string "Das ist die Furt. Tritt nur\n"
	.string "auf die Steine. Und bleib\l"
	.string "dicht hinter mir.$"

Wattenhaven_Text_Furt:
	.string "Bei Ebbe liegt die Furt durch\n"
	.string "den Priel frei.\p"
	.string "Nach RUNGHOLT gehen?$"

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

@ ---------------------------------------------------------------
@ v2.5.1: CHEMIKER MAIK sperrt den Weg in die WANDERDUENEN
Wattenhaven_EventScript_MaikSperre::
	goto_if_defeated TRAINER_TYRON, Wattenhaven_EventScript_MaikNichts
	lockall
	playse SE_PIN
	applymovement LOCALID_WATT_MAIK, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	goto Wattenhaven_EventScript_MaikKampf

Wattenhaven_EventScript_MaikNichts:
	end

Wattenhaven_EventScript_Maik::
	lock
	faceplayer
	goto_if_not_defeated TRAINER_TYRON, Wattenhaven_EventScript_MaikKampf
	goto_if_set FLAG_MAIK_KRAUT, Wattenhaven_EventScript_MaikFertig
	checkitem ITEM_DUENENKRAUT
	goto_if_eq VAR_RESULT, TRUE, Wattenhaven_EventScript_MaikKraut
	msgbox Wattenhaven_Text_MaikAuftrag, MSGBOX_DEFAULT
	release
	end

Wattenhaven_EventScript_MaikKampf:
	msgbox Wattenhaven_Text_MaikIntro, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_TYRON, Wattenhaven_Text_MaikNiederlage
	msgbox Wattenhaven_Text_MaikDanach, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_WATT_MAIK, Common_Movement_WalkUp
	applymovement LOCALID_WATT_ENTON, Wattenhaven_Movement_EntonWeg
	waitmovement 0
	call Wattenhaven_EventScript_MaikPlatz
	releaseall
	end

Wattenhaven_Movement_EntonWeg:
	walk_right
	walk_up
	walk_up
	step_end

Wattenhaven_EventScript_MaikKraut:
	msgbox Wattenhaven_Text_MaikKraut1, MSGBOX_DEFAULT
	removeitem ITEM_DUENENKRAUT
	playmoncry SPECIES_PSYDUCK, CRY_MODE_NORMAL
	applymovement LOCALID_WATT_ENTON, Common_Movement_ExclamationMark
	waitmovement 0
	waitmoncry
	msgbox Wattenhaven_Text_MaikKraut2, MSGBOX_DEFAULT
	giveitem ITEM_TM_PSYCHIC
	setflag FLAG_MAIK_KRAUT
	msgbox Wattenhaven_Text_MaikKraut3, MSGBOX_DEFAULT
	release
	end

Wattenhaven_EventScript_MaikFertig:
	msgbox Wattenhaven_Text_MaikFertig, MSGBOX_DEFAULT
	release
	end

Wattenhaven_EventScript_Enton::
	lock
	playmoncry SPECIES_PSYDUCK, CRY_MODE_NORMAL
	msgbox Wattenhaven_Text_Enton, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Wattenhaven_Text_MaikIntro:
	.string "MAIK: Ey! Wo willst du hin?\p"
	.string "In die DÜNEN? Vergiss es,\n"
	.string "Alter. Hier kommt keiner\l"
	.string "durch, der nicht an mir\l"
	.string "vorbei ist.\p"
	.string "Was glotzt du so? Noch nie\n"
	.string "sechs ENTON gesehen?\p"
	.string "Ich bin CHEMIKER. Ich hab\n"
	.string "mir die ENTON geholt, um\l"
	.string "meine Kopfschmerzen besser\l"
	.string "zu verstehen.\p"
	.string "Die haben ja auch immer\n"
	.string "Kopfweh. Genau wie ich.\p"
	.string "Inzwischen weiß ich, was\n"
	.string "hilft: CANNABIS und saure\l"
	.string "SKITTLES. Mir und den ENTON.\l"
	.string "Wissenschaft, Mann!\p"
	.string "Und jetzt verpiss dich…\p"
	.string "Nee, warte. Erst kriegst du\n"
	.string "eins auf die Fresse.\l"
	.string "HIGHES ENTON, los!$"

Wattenhaven_Text_MaikNiederlage:
	.string "Scheiße… mein Kopf…\n"
	.string "Das ging zu schnell, Mann.$"

Wattenhaven_Text_MaikDanach:
	.string "MAIK: Okay, okay. Geh halt\n"
	.string "durch, du Streber.\p"
	.string "Aber wenn du eh in den\n"
	.string "DÜNEN rumläufst…\p"
	.string "Ganz hinten oben in den\n"
	.string "DÜNEN wächst DÜNENKRAUT.\l"
	.string "Riecht süß. Echt guter Stoff.\p"
	.string "Bring's mir, dann kriegst du\n"
	.string "was Schönes. Ehrenwort.$"

Wattenhaven_Text_MaikAuftrag:
	.string "MAIK: Und? Hast du mein\n"
	.string "DÜNENKRAUT? Nein?\p"
	.string "Ganz hinten oben in den\n"
	.string "DÜNEN, Mann. Wo der Wald\l"
	.string "eine Ecke macht.$"

Wattenhaven_Text_MaikKraut1:
	.string "MAIK: Riechst du das?\n"
	.string "Ist das… DÜNENKRAUT?\p"
	.string "Du gibst MAIK das\n"
	.string "DÜNENKRAUT.$"

Wattenhaven_Text_MaikKraut2:
	.string "MAIK: Alter. ALTER!\n"
	.string "Du bist ja doch kein Spießer.\p"
	.string "Hier, nimm. Ehrlich verdient.$"

Wattenhaven_Text_MaikKraut3:
	.string "MAIK: Das ist PSYCHOKINESE.\n"
	.string "Meine ENTON kriegen das eh\l"
	.string "nie hin. Viel zu verpeilt.$"

Wattenhaven_Text_MaikFertig:
	.string "MAIK: Die ENTON und ich\n"
	.string "machen jetzt Pause.\l"
	.string "Eine lange Pause.$"

Wattenhaven_Text_Enton:
	.string "ENTON schwankt und hält sich\n"
	.string "mit beiden Flossen den Kopf.\p"
	.string "Psy… aaay…$"
