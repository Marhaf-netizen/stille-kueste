@ KIRCHTURM von RUNGHOLT (v2.7): Arena 5, SMILLA, WASSER. Karte aus tools/claude/gen_kirchturm.py.
@ Das eingestürzte Kirchenschiff läuft durch die alten Siele mit dem Meer voll oder leer. Drei SIELRÄDER
@ schalten VAR_KIRCHTURM_EBBE (0 Flut, 1 Ebbe), src/kirchturm.c (special Kirchturm_Gezeiten) tauscht die
@ Kacheln: bei Flut sind die Becken voll und die Bohlen schwimmen oben, bei Ebbe sind die Becken trocken
@ und die Bohlen liegen unten in den Gruben.
@ Trainer: JENS = TRAINER_CONNIE, FREYA = TRAINER_ANDREA, ANTJE = TRAINER_DAPHNE, SMILLA = TRAINER_JUAN_1.
@ Story: 45 SMILLA hat die Kirchentür geöffnet, 46 Kirchturm betreten (SMILLA ruft von oben),
@ 47 SMILLA besiegt (Orden 5, FLAG_BADGE05_GET), Glockenlicht brennt (Leuchtfeuer 4, „6 von 8“),
@ VM SURFER, KLIPP fragt über SMILLAs Funkgerät nach dem LAPRAS (VAR_LAPRAS_WAHL).

Rungholt_Kirchturm_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Kirchturm_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Kirchturm_OnFrame
	.byte 0

Kirchturm_OnLoad:
	special Kirchturm_Gezeiten
	end

Kirchturm_OnFrame:
	map_script_2 VAR_UNUSED_0x404E, 45, Kirchturm_EventScript_Ankunft
	.2byte 0

Kirchturm_EventScript_Ankunft::
	lockall
	delay 20
	msgbox Kirchturm_Text_Ankunft, MSGBOX_DEFAULT
	closemessage
	setvar VAR_UNUSED_0x404E, 46
	releaseall
	end

@ ---------------------------------------------------------------- Sielräder
Kirchturm_EventScript_Sielrad::
	lockall
	goto_if_eq VAR_KIRCHTURM_EBBE, 1, Kirchturm_EventScript_RadBeiEbbe
	msgbox Kirchturm_Text_RadFlut, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Kirchturm_EventScript_RadNein
	setvar VAR_KIRCHTURM_EBBE, 1
	closemessage
	call Kirchturm_EventScript_RadDrehen
	msgbox Kirchturm_Text_WirdEbbe, MSGBOX_DEFAULT
	releaseall
	end

Kirchturm_EventScript_RadBeiEbbe:
	msgbox Kirchturm_Text_RadEbbe, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Kirchturm_EventScript_RadNein
	setvar VAR_KIRCHTURM_EBBE, 0
	closemessage
	call Kirchturm_EventScript_RadDrehen
	msgbox Kirchturm_Text_WirdFlut, MSGBOX_DEFAULT
	releaseall
	end

Kirchturm_EventScript_RadDrehen:
	playse SE_M_STRENGTH
	waitse
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 8
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	playse SE_M_SURF
	delay 30
	special Kirchturm_Gezeiten
	special DrawWholeMapView
	waitse
	return

Kirchturm_EventScript_RadNein:
	closemessage
	releaseall
	end

@ ---------------------------------------------------------------- Trainer
Kirchturm_EventScript_Jens::
	trainerbattle_single TRAINER_CONNIE, Kirchturm_Text_Jens, Kirchturm_Text_JensSieg
	msgbox Kirchturm_Text_JensDanach, MSGBOX_AUTOCLOSE
	end

Kirchturm_EventScript_Freya::
	trainerbattle_single TRAINER_ANDREA, Kirchturm_Text_Freya, Kirchturm_Text_FreyaSieg
	msgbox Kirchturm_Text_FreyaDanach, MSGBOX_AUTOCLOSE
	end

Kirchturm_EventScript_Antje::
	trainerbattle_single TRAINER_DAPHNE, Kirchturm_Text_Antje, Kirchturm_Text_AntjeSieg
	msgbox Kirchturm_Text_AntjeDanach, MSGBOX_AUTOCLOSE
	end

@ ---------------------------------------------------------------- SMILLA
Kirchturm_EventScript_Smilla::
	goto_if_set FLAG_BADGE05_GET, Kirchturm_EventScript_SmillaDanach
	trainerbattle_single TRAINER_JUAN_1, Kirchturm_Text_SmillaIntro, Kirchturm_Text_SmillaNiederlage, Kirchturm_EventScript_SmillaBesiegt, NO_MUSIC
	release
	end

Kirchturm_EventScript_SmillaDanach::
	lock
	faceplayer
	msgbox Kirchturm_Text_SmillaDanach, MSGBOX_DEFAULT
	release
	end

Kirchturm_EventScript_SmillaBesiegt::
	message Kirchturm_Text_Orden
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_BADGE05_GET
	msgbox Kirchturm_Text_OrdenInfo, MSGBOX_DEFAULT
	giveitem ITEM_HM_SURF
	msgbox Kirchturm_Text_SurferInfo, MSGBOX_DEFAULT
	msgbox Kirchturm_Text_Glocke1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KT_SMILLA, Common_Movement_FaceUp
	waitmovement 0
	delay 20
	playse SE_M_HEAL_BELL
	waitse
	setvar VAR_0x8005, 4
	call Leuchtfeuer_EventScript_Entzuendet
	applymovement LOCALID_KT_SMILLA, Common_Movement_FaceDown
	waitmovement 0
	msgbox Kirchturm_Text_Glocke2, MSGBOX_DEFAULT
	closemessage
	call Kirchturm_EventScript_KlippFunk
	setvar VAR_UNUSED_0x404E, 47
	release
	end

@ KLIPP meldet sich über SMILLAs Funkgerät: Das LAPRAS möchte beim Spieler bleiben.
Kirchturm_EventScript_KlippFunk:
	special LeihLapras_Suchen
	goto_if_eq VAR_RESULT, 0, Kirchturm_EventScript_KeinLapras
	delay 20
	playse SE_POKENAV_CALL
	waitse
	msgbox Kirchturm_Text_Funk1, MSGBOX_DEFAULT
	closemessage
	playse SE_SELECT
	msgbox Kirchturm_Text_Funk2, MSGBOX_DEFAULT
	msgbox Kirchturm_Text_FunkFrage, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Kirchturm_EventScript_LaprasBehalten
	goto_if_eq VAR_0x8004, TRUE, Kirchturm_EventScript_LaprasEinziges
	special LeihLapras_Zurueckgeben
	setvar VAR_LAPRAS_WAHL, 2
	msgbox Kirchturm_Text_Zurueck, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_LAPRAS, CRY_MODE_NORMAL
	waitmoncry
	msgbox Kirchturm_Text_ZurueckWeg, MSGBOX_DEFAULT
	return

Kirchturm_EventScript_LaprasEinziges:
	msgbox Kirchturm_Text_Einziges, MSGBOX_DEFAULT
Kirchturm_EventScript_LaprasBehalten:
	special LeihLapras_Behalten
	setvar VAR_LAPRAS_WAHL, 1
	msgbox Kirchturm_Text_Behalten, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_LAPRAS, CRY_MODE_NORMAL
	waitmoncry
	msgbox Kirchturm_Text_BehaltenInfo, MSGBOX_DEFAULT
	return

Kirchturm_EventScript_KeinLapras:
	setvar VAR_LAPRAS_WAHL, 3
	return

@ ---------------------------------------------------------------- Texte
Kirchturm_Text_Ankunft:
	.string "Von oben hallt eine Stimme\n"
	.string "durch das Kirchenschiff.\p"
	.string "SMILLA: Hier rauf! Ich bin\n"
	.string "oben im Turm.\p"
	.string "Die Kirche hat alte Siele.\n"
	.string "Mit den SIELRÄDERN lässt du\l"
	.string "das Meer rein oder raus.\p"
	.string "Bei Flut schwimmen die Bohlen\n"
	.string "oben. Bei Ebbe liegen die\l"
	.string "Becken trocken.\p"
	.string "Meine Taucher warten auf dich.\n"
	.string "Und dann ich. Das ist meine\l"
	.string "ARENA!$"

Kirchturm_Text_RadFlut:
	.string "Ein altes SIELRAD. Die Kirche\n"
	.string "steht voll Wasser.\p"
	.string "Rad drehen und das Wasser\n"
	.string "ablassen?$"

Kirchturm_Text_RadEbbe:
	.string "Ein altes SIELRAD. Die Becken\n"
	.string "liegen trocken.\p"
	.string "Rad drehen und das Meer\n"
	.string "hereinlassen?$"

Kirchturm_Text_WirdEbbe:
	.string "Das Wasser gurgelt durch die\n"
	.string "Siele ab. Die Becken sind\l"
	.string "trocken, die Bohlen sinken.$"

Kirchturm_Text_WirdFlut:
	.string "Das Meer rauscht herein. Die\n"
	.string "Becken laufen voll, die\l"
	.string "Bohlen schwimmen oben.$"

Kirchturm_Text_Jens:
	.string "Seit die drei Taucher weg\n"
	.string "sind, schwimmen wir für SMILLA\l"
	.string "die Priele ab.\p"
	.string "Mal sehen, ob du so lange die\n"
	.string "Luft anhalten kannst wie ich!$"

Kirchturm_Text_JensSieg:
	.string "Puh. Mir ist die Luft\n"
	.string "ausgegangen.$"

Kirchturm_Text_JensDanach:
	.string "Bei Flut kommst du über die\n"
	.string "Bohlen. Bei Ebbe nicht. So\l"
	.string "einfach ist das. Meistens.$"

Kirchturm_Text_Freya:
	.string "SMILLA bringt uns das Tauchen\n"
	.string "bei. An ihr kommt keiner so\l"
	.string "leicht vorbei!$"

Kirchturm_Text_FreyaSieg:
	.string "Ach, Schlick!$"

Kirchturm_Text_FreyaDanach:
	.string "Drei Taucher hat SMILLA schon\n"
	.string "verloren. Seitdem lässt sie\l"
	.string "uns nur noch hier üben.\p"
	.string "In der Kirche. Wo sie uns\n"
	.string "sehen kann.$"

Kirchturm_Text_Antje:
	.string "Da oben ist das Glockenlicht.\n"
	.string "Seit dem grünen Licht ist es\l"
	.string "aus. Erst musst du an mir\l"
	.string "vorbei!$"

Kirchturm_Text_AntjeSieg:
	.string "Du schwimmst gegen jede\n"
	.string "Strömung, was?$"

Kirchturm_Text_AntjeDanach:
	.string "Geh nur. SMILLA wartet schon.$"

Kirchturm_Text_SmillaIntro:
	.string "SMILLA: Du hast den Weg durch\n"
	.string "die Siele gefunden. Gut.\p"
	.string "Ich habe in RUNGHOLT jeden\n"
	.string "Stein gesehen. Ich habe die\l"
	.string "Stiefelspuren gefunden.\p"
	.string "Und jetzt weiß ich, dass\n"
	.string "meine Taucher noch leben.\l"
	.string "Irgendwo auf TIEFHOLM.\p"
	.string "Wer mit mir dorthin will, muss\n"
	.string "stärker sein als die Flut.\p"
	.string "Zeig mir, was du kannst!$"

Kirchturm_Text_SmillaNiederlage:
	.string "Du hältst dich oben, auch\n"
	.string "wenn das Wasser steigt.$"

Kirchturm_Text_Orden:
	.string "{PLAYER} erhält von SMILLA\n"
	.string "den GLOCKENORDEN!$"

Kirchturm_Text_OrdenInfo:
	.string "SMILLA: Der GLOCKENORDEN.\n"
	.string "Die Glocke von RUNGHOLT.\p"
	.string "Mit ihm kannst du SURFER auch\n"
	.string "ohne KLIPPs LAPRAS einsetzen.\p"
	.string "Und dafür brauchst du das hier.$"

Kirchturm_Text_SurferInfo:
	.string "SMILLA: Die VM SURFER.\p"
	.string "Damit trägt dich jedes\n"
	.string "POKéMON übers Wasser, das die\l"
	.string "Attacke lernen kann.\p"
	.string "Eine VM kannst du so oft\n"
	.string "benutzen, wie du willst.$"

Kirchturm_Text_Glocke1:
	.string "SMILLA: Jetzt das Wichtigste.\p"
	.string "Über uns hängt die alte Lampe\n"
	.string "im Glockenstuhl. Das\l"
	.string "GLOCKENLICHT.\p"
	.string "Sie brannte für die Fischer,\n"
	.string "schon bevor RUNGHOLT versank.\p"
	.string "Seit dem grünen Licht ist sie\n"
	.string "aus. Zünden wir sie an!$"

Kirchturm_Text_Glocke2:
	.string "SMILLA: Sieh nur. Über dem\n"
	.string "ganzen Watt liegt jetzt Licht.\p"
	.string "Wenn meine Taucher da draußen\n"
	.string "sind, sehen sie es.$"

Kirchturm_Text_Funk1:
	.string "SMILLAs Funkgerät knackt.\p"
	.string "SMILLA: Für dich. KLIPP.$"

Kirchturm_Text_Funk2:
	.string "KLIPP: …hörst du mich? Hier\n"
	.string "KLIPP aus ANKERBRÜCK.\p"
	.string "Das Glockenlicht! Ich sehe es\n"
	.string "bis hierher. Sechs Feuer!\p"
	.string "Und SMILLA hat dir die VM\n"
	.string "SURFER gegeben, ja?\p"
	.string "Dann hör zu. Es geht um mein\n"
	.string "LAPRAS.\p"
	.string "Es ist so lange mit dir\n"
	.string "gefahren. Ich glaube, es hat\l"
	.string "sich an dich gewöhnt.\p"
	.string "Es möchte bei dir bleiben.$"

Kirchturm_Text_FunkFrage:
	.string "KLIPP: Willst du das LAPRAS\n"
	.string "behalten?$"

Kirchturm_Text_Behalten:
	.string "KLIPP: Dann ist es ab jetzt\n"
	.string "dein LAPRAS. Pass gut auf\l"
	.string "es auf. Ende.$"

Kirchturm_Text_BehaltenInfo:
	.string "{PLAYER} ist jetzt der\n"
	.string "Trainer von LAPRAS!$"

Kirchturm_Text_Einziges:
	.string "KLIPP: Moment. Du hast ja\n"
	.string "sonst kein POKéMON dabei.\p"
	.string "Dann behalt es. Ganz allein\n"
	.string "lass ich dich nicht.$"

Kirchturm_Text_Zurueck:
	.string "KLIPP: Gut. Dann ruf ich es\n"
	.string "heim. Es kennt den Weg.\p"
	.string "Danke, dass du es mir\n"
	.string "zurückgibst. Ende.$"

Kirchturm_Text_ZurueckWeg:
	.string "Das LAPRAS schwimmt zurück\n"
	.string "zu KLIPP nach ANKERBRÜCK.$"

Kirchturm_Text_SmillaDanach:
	.string "SMILLA: Das Glockenlicht\n"
	.string "brennt. Sechs von acht.\p"
	.string "Ich tauche weiter, bis ich\n"
	.string "weiß, wie man nach TIEFHOLM\l"
	.string "hineinkommt.\p"
	.string "Über die Sekte weiß MUTTER\n"
	.string "AGNES mehr als jeder andere.\p"
	.string "Sie lebt im Kloster\n"
	.string "STILLWASSER. Frag sie.$"
