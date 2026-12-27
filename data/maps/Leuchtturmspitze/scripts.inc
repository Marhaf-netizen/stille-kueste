@ Turmspitze des Leuchtturms (v1.0), Szene 9: Cliffhanger und Ende der Demo.
@ Seit v2.4.3 runde Galerie mit eigenem Tileset (tools/claude/gen_turmspitze.py), Tuer (13,9).
@ VAR_UNUSED_0x404E: 13 = Edda besiegt (Szene startet beim Betreten), 14 = Boot gesehen, Demo zu Ende
@ FLAG_UNUSED_0x031: gesetzt = Boot und MARIN versteckt
@ FLAG_UNUSED_0x032: gesetzt = EDDA oben versteckt (sie kommt nur in der Szene herauf)
Leuchtturmspitze_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Leuchtturmspitze_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Leuchtturmspitze_OnResume
	map_script MAP_SCRIPT_ON_LOAD, Leuchtturmspitze_OnResume
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Leuchtturmspitze_OnFrame
	.byte 0

Leuchtturmspitze_OnTransition:
	call Grauwasser_EventScript_SetTime
	setflag FLAG_UNUSED_0x032
	setflag FLAG_UNUSED_0x031
	goto_if_ne VAR_UNUSED_0x404E, 13, Leuchtturmspitze_EventScript_TransEnde
	clearflag FLAG_UNUSED_0x031
Leuchtturmspitze_EventScript_TransEnde:
	end

Leuchtturmspitze_OnResume:
	call Grauwasser_EventScript_SetTime
	end

Leuchtturmspitze_OnFrame:
	map_script_2 VAR_UNUSED_0x404E, 13, Leuchtturmspitze_EventScript_Szene
	.2byte 0

@ ---------------------------------------------------------------- Szene
Leuchtturmspitze_EventScript_Szene::
	lockall
	applymovement LOCALID_PLAYER, Leuchtturmspitze_Movement_Heraus
	waitmovement 0
	msgbox Leuchtturmspitze_Text_Wind, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Leuchtturmspitze_Movement_ZumRand
	waitmovement 0
	@ MARIN steht an Deck: vor dem Boot zeichnen
	setobjectsubpriority LOCALID_SPITZE_MARIN, MAP_LEUCHTTURMSPITZE, 0
	setobjectsubpriority LOCALID_SPITZE_BOOT, MAP_LEUCHTTURMSPITZE, 10
	delay 20
	msgbox Leuchtturmspitze_Text_Boot, MSGBOX_DEFAULT
	closemessage
	call Leuchtturmspitze_EventScript_BootStueck
	playse SE_PIN
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Leuchtturmspitze_Text_Marin, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SPITZE_MARIN, Leuchtturmspitze_Movement_Aufschauen
	waitmovement 0
	msgbox Leuchtturmspitze_Text_Aufschauen, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SPITZE_MARIN, Leuchtturmspitze_Movement_Wegdrehen
	waitmovement 0
	msgbox Leuchtturmspitze_Text_Wegdrehen, MSGBOX_DEFAULT
	closemessage
	fadeoutbgm 1
	playbgm MUS_SEALED_CHAMBER, FALSE
	@ Das Boot faehrt hinaus, EDDA kommt die Treppe herauf
	clearflag FLAG_UNUSED_0x032
	addobject LOCALID_SPITZE_EDDA
	applymovement LOCALID_SPITZE_BOOT, Leuchtturmspitze_Movement_Hinaus
	applymovement LOCALID_SPITZE_MARIN, Leuchtturmspitze_Movement_Hinaus
	applymovement LOCALID_SPITZE_EDDA, Leuchtturmspitze_Movement_EddaKommt
	waitmovement LOCALID_SPITZE_EDDA
	waitmovement LOCALID_SPITZE_BOOT
	removeobject LOCALID_SPITZE_BOOT
	removeobject LOCALID_SPITZE_MARIN
	msgbox Leuchtturmspitze_Text_EddaBoot, MSGBOX_DEFAULT
	closemessage
	delay 40
	playse SE_M_CONFUSE_RAY
	call Leuchtturmspitze_EventScript_LichtAn
	delay 30
	msgbox Leuchtturmspitze_Text_Licht, MSGBOX_DEFAULT
	msgbox Leuchtturmspitze_Text_EddaZaehlt, MSGBOX_DEFAULT
	closemessage
	call Leuchtturmspitze_EventScript_LichtAus
	delay 20
	msgbox Leuchtturmspitze_Text_Erlischt, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SPITZE_EDDA, Common_Movement_FaceRight
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	msgbox Leuchtturmspitze_Text_EddaVersprechen, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	applymovement LOCALID_SPITZE_EDDA, Common_Movement_FaceRight
	waitmovement 0
	delay 30
	setvar VAR_UNUSED_0x404E, 14
	setflag FLAG_UNUSED_0x031
	delay 60
	msgbox Leuchtturmspitze_Text_DemoEnde, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SPITZE_EDDA, Leuchtturmspitze_Movement_EddaGeht
	waitmovement 0
	removeobject LOCALID_SPITZE_EDDA
	fadeoutbgm 1
	playbgm MUS_LILYCOVE, FALSE
	releaseall
	end

@ Das gruene Licht: Bild langsam gruen toenen und wieder zurueck (src/leuchtturm.c)
Leuchtturmspitze_EventScript_LichtAn:
	setvar VAR_0x8004, 1
Leuchtturmspitze_EventScript_LichtAnSchleife:
	special Leuchtturm_GruenesLicht
	delay 3
	addvar VAR_0x8004, 1
	goto_if_le VAR_0x8004, 7, Leuchtturmspitze_EventScript_LichtAnSchleife
	return

Leuchtturmspitze_EventScript_LichtAus:
	setvar VAR_0x8004, 7
Leuchtturmspitze_EventScript_LichtAusSchleife:
	special Leuchtturm_GruenesLicht
	delay 4
	subvar VAR_0x8004, 1
	goto_if_ne VAR_0x8004, 0, Leuchtturmspitze_EventScript_LichtAusSchleife
	special Leuchtturm_GruenesLicht
	return

@ Boot legt ab: zwei Felder nach rechts, dann warten
Leuchtturmspitze_EventScript_BootStueck:
	applymovement LOCALID_SPITZE_BOOT, Leuchtturmspitze_Movement_Ablegen
	applymovement LOCALID_SPITZE_MARIN, Leuchtturmspitze_Movement_Ablegen
	waitmovement LOCALID_SPITZE_BOOT
	return

@ ---------------------------------------------------------------- Danach
Leuchtturmspitze_EventScript_Hinunter::
	lockall
	playse SE_EXIT
	warp MAP_LEUCHTTURM, 2
	waitstate
	releaseall
	end

Leuchtturmspitze_EventScript_Laterne::
	msgbox Leuchtturmspitze_Text_Laterne, MSGBOX_SIGN
	end

Leuchtturmspitze_EventScript_GelaenderSued::
	msgbox Leuchtturmspitze_Text_GelaenderSued, MSGBOX_SIGN
	end

Leuchtturmspitze_EventScript_GelaenderOst::
	msgbox Leuchtturmspitze_Text_GelaenderOst, MSGBOX_SIGN
	end

Leuchtturmspitze_EventScript_Edda::
	msgbox Leuchtturm_Text_EddaNachSpitze, MSGBOX_NPC
	end

@ ---------------------------------------------------------------- Bewegungen
Leuchtturmspitze_Movement_Heraus:
	walk_down
	step_end

Leuchtturmspitze_Movement_ZumRand:
	walk_right
	walk_right
	walk_right
	face_right
	step_end

Leuchtturmspitze_Movement_Ablegen:
	walk_slow_right
	walk_slow_right
	step_end

Leuchtturmspitze_Movement_Aufschauen:
	face_up
	delay_16
	delay_16
	delay_16
	step_end

Leuchtturmspitze_Movement_Wegdrehen:
	delay_16
	face_right
	step_end

Leuchtturmspitze_Movement_Hinaus:
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	step_end

Leuchtturmspitze_Movement_EddaKommt:
	walk_down
	walk_right
	walk_right
	face_right
	step_end

Leuchtturmspitze_Movement_EddaGeht:
	walk_left
	walk_left
	walk_up
	step_end

@ ---------------------------------------------------------------- Texte
Leuchtturmspitze_Text_Wind:
	.string "Oben pfeift der Wind. Tief\n"
	.string "unten liegt der Hafen von\l"
	.string "ANKERBRÜCK im Abendlicht.$"

Leuchtturmspitze_Text_Boot:
	.string "Unten legt ein Boot ab.\n"
	.string "Es fährt ohne Licht.$"

Leuchtturmspitze_Text_Marin:
	.string "An Deck steht jemand…\p"
	.string "Das ist MARIN!\p"
	.string "{PLAYER} ruft hinunter, so laut\n"
	.string "es nur geht.\p"
	.string "Der Wind reißt die Worte\n"
	.string "fort.$"

Leuchtturmspitze_Text_Aufschauen:
	.string "MARIN schaut herauf.\n"
	.string "Einen langen Moment lang.$"

Leuchtturmspitze_Text_Wegdrehen:
	.string "Dann dreht er sich weg.\n"
	.string "Zum offenen Meer.$"

Leuchtturmspitze_Text_EddaBoot:
	.string "EDDA: Das ist das Boot, das\n"
	.string "die Kutten gestern gekauft\l"
	.string "haben. Mit nassen Scheinen.\p"
	.string "Sie fahren nach Norden.\p"
	.string "Genau dorthin, wo ich das\n"
	.string "grüne Licht gesehen habe.$"

Leuchtturmspitze_Text_Licht:
	.string "Weit draußen, hinter dem\n"
	.string "Nebel, glimmt etwas auf.\p"
	.string "Grün. Ganz ruhig.$"

Leuchtturmspitze_Text_EddaZaehlt:
	.string "EDDA: …einundvierzig,\n"
	.string "zweiundvierzig…\p"
	.string "…dreiundvierzig.$"

Leuchtturmspitze_Text_Erlischt:
	.string "Das Licht erlischt.\n"
	.string "Und das Boot fährt darauf zu.$"

Leuchtturmspitze_Text_EddaVersprechen:
	.string "EDDA: Erst dein Vater. Dann\n"
	.string "Marins Onkel. Jetzt Marin.\p"
	.string "Was immer da draußen atmet,\n"
	.string "es ruft sie zu sich.\p"
	.string "Ich halte mein Licht an.\n"
	.string "Jede Nacht.\p"
	.string "Damit sie den Weg zurück\n"
	.string "finden. Und du auch.$"

Leuchtturmspitze_Text_DemoEnde:
	.string "EDDA: Geh zu KLIPP ins\n"
	.string "Institut. Er muss wissen, was\l"
	.string "wir gesehen haben.\p"
	.string "Und dann schlaf. Morgen wird\n"
	.string "ein langer Tag.$"

Leuchtturmspitze_Text_GelaenderSued:
	.string "Tief unten schlagen die\n"
	.string "Wellen gegen den Turm.\p"
	.string "Der Wind zerrt an deiner\n"
	.string "Jacke.$"

Leuchtturmspitze_Text_GelaenderOst:
	.string "Das Geländer ist kalt und\n"
	.string "nass vom Salz.\p"
	.string "Ringsum nur Meer, so weit\n"
	.string "das Licht reicht.$"

Leuchtturmspitze_Text_Laterne:
	.string "Die große Laterne. Hinter dem\n"
	.string "Glas dreht sich das Licht.$"
