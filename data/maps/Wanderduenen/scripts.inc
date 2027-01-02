@ Wanderdünen – Route östlich von WATTENHAVEN (v2.5.1), Dünen wie auf Sylt, Sandsturm.
@ Karte aus tools/claude/gen_wanderduenen.py (General + Mauville, Sand aus Route 111). Links (Versatz 0) WATTENHAVEN.
@ Wild Lv 26-30 (seit v2.5.13.1): Sandan, Knacklion, Hippopotas, Sankabuh, selten Kabuto, Schilterus, Aerodactyl, seit v2.5.18 Kaumalat Lv 19-22 (1 %),
@ seit v2.5.13.3 nur im welligen Sand der Duenenfelder.
@ Trainer (v2.5.13.3): ARCHAEOLOGE GERRIT = TRAINER_CHIP, ARCHAEOLOGE TAMMO = TRAINER_GARRISON,
@ PICKNICKERIN ELSKE = TRAINER_CELIA, CAMPER BENNO = TRAINER_DUDLEY (v2.5.18, zeigt KAUMALAT). Items: Pudersand, Hypertrank, TM Sandsturm (FLAG_UNUSED_0x2AC-0x2AE).
@ Die Ruine (Tür 26,7) führt in die DÜNENRUINE (MAP_DESERT_RUINS). Versteckt oben rechts (36,3) das DÜNENKRAUT
@ (FLAG_HIDDEN_ITEM_ROUTE_128_HEART_SCALE_2) für MAIKs Nebenquest.

Wanderduenen_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Wanderduenen_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Wanderduenen_OnFrame
	.byte 0

@ v2.6.2: ILKA führt den Spieler zur DÜNENRUINE (FLAG_ILKA_RUINE), nach dem Raub begleitet sie ihn
@ vor der Ruine noch ein Stück (FLAG_ILKA_RUINE_FERTIG). VAR_TEMP_2 = 0: Szene am Eingang (8,16-17) oder,
@ wer schon weiter ist, an der Tür (26,8) möglich. VAR_TEMP_3 = 1: ILKA wartet nach dem Raub vor der Ruine.
Wanderduenen_OnTransition:
	call Grauwasser_EventScript_SetTime
	setflag FLAG_HIDE_ILKA_RUINE
	setvar VAR_TEMP_2, 1
	setvar VAR_TEMP_3, 0
	goto_if_set FLAG_REGIROCK_GERAUBT, Wanderduenen_EventScript_NachRaub
	goto_if_set FLAG_ILKA_RUINE, Wanderduenen_EventScript_TransEnde
	setvar VAR_TEMP_2, 0
	end

Wanderduenen_EventScript_NachRaub:
	goto_if_unset FLAG_ILKA_RUINE, Wanderduenen_EventScript_TransEnde
	goto_if_set FLAG_ILKA_RUINE_FERTIG, Wanderduenen_EventScript_TransEnde
	clearflag FLAG_HIDE_ILKA_RUINE
	setobjectxyperm LOCALID_DUENEN_ILKA, 25, 8
	setobjectmovementtype LOCALID_DUENEN_ILKA, MOVEMENT_TYPE_FACE_RIGHT
	setvar VAR_TEMP_3, 1
Wanderduenen_EventScript_TransEnde:
	end

Wanderduenen_OnFrame:
	map_script_2 VAR_TEMP_3, 1, Wanderduenen_EventScript_IlkaDraussen
	.2byte 0

@ ---------------------------------------------------------------
@ v2.6.2: ILKA holt den Spieler am Eingang ein und führt ihn zur Ruine
Wanderduenen_EventScript_IlkaKommt::
	lockall
	callnative Skript_FigurenVorlagenNeu
	setvar VAR_TEMP_2, 1
	getplayerxy VAR_0x8004, VAR_0x8005
	call_if_ne VAR_0x8005, 16, Wanderduenen_EventScript_Hoch
	msgbox Wanderduenen_Text_IlkaRuf, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, Wanderduenen_Movement_Umdrehen
	waitmovement 0
	setobjectxyperm LOCALID_DUENEN_ILKA, 1, 16
	setobjectmovementtype LOCALID_DUENEN_ILKA, MOVEMENT_TYPE_FACE_RIGHT
	clearflag FLAG_HIDE_ILKA_RUINE
	addobject LOCALID_DUENEN_ILKA
	applymovement LOCALID_DUENEN_ILKA, Wanderduenen_Movement_IlkaHerbei
	waitmovement 0
	msgbox Wanderduenen_Text_IlkaEingeholt, MSGBOX_DEFAULT
	msgbox Wanderduenen_Text_IlkaFunk, MSGBOX_DEFAULT
	msgbox Wanderduenen_Text_IlkaMitkommen, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_ILKA_RUINE
	applymovement LOCALID_DUENEN_ILKA, Wanderduenen_Movement_IlkaVor
	waitmovement 0
	applymovement LOCALID_DUENEN_ILKA, Wanderduenen_Movement_IlkaWeg
	applymovement OBJ_EVENT_ID_PLAYER, Wanderduenen_Movement_SpielerWeg
	waitmovement 0
	msgbox Wanderduenen_Text_IlkaTuer, MSGBOX_DEFAULT
	closemessage
	goto Wanderduenen_EventScript_IlkaGehtRein

Wanderduenen_EventScript_Hoch:
	applymovement OBJ_EVENT_ID_PLAYER, Wanderduenen_Movement_Hoch
	waitmovement 0
	return

@ Wer schon hinter dem Eingang ist (ältere Spielstände): ILKA wartet an der Tür der Ruine
Wanderduenen_EventScript_IlkaWartet::
	lockall
	callnative Skript_FigurenVorlagenNeu
	setvar VAR_TEMP_2, 1
	setobjectxyperm LOCALID_DUENEN_ILKA, 26, 7
	setobjectmovementtype LOCALID_DUENEN_ILKA, MOVEMENT_TYPE_FACE_DOWN
	clearflag FLAG_HIDE_ILKA_RUINE
	addobject LOCALID_DUENEN_ILKA
	applymovement OBJ_EVENT_ID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	playse SE_PIN
	applymovement LOCALID_DUENEN_ILKA, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Wanderduenen_Text_IlkaEndlich, MSGBOX_DEFAULT
	msgbox Wanderduenen_Text_IlkaFunk, MSGBOX_DEFAULT
	msgbox Wanderduenen_Text_IlkaRuecken, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_ILKA_RUINE
	applymovement LOCALID_DUENEN_ILKA, Common_Movement_FaceUp
	waitmovement 0
Wanderduenen_EventScript_IlkaGehtRein:
	playse SE_EXIT
	removeobject LOCALID_DUENEN_ILKA
	setflag FLAG_HIDE_ILKA_RUINE
	waitse
	releaseall
	end

@ v2.6.2: Nach dem Raub wartet ILKA vor der Ruine, geht ein Stück mit und leitet zu SMILLA über
Wanderduenen_EventScript_IlkaDraussen::
	lockall
	callnative Skript_FigurenVorlagenNeu
	setvar VAR_TEMP_3, 0
	applymovement OBJ_EVENT_ID_PLAYER, Common_Movement_FaceLeft
	applymovement LOCALID_DUENEN_ILKA, Common_Movement_FaceRight
	waitmovement 0
	msgbox Wanderduenen_Text_IlkaLuft, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_DUENEN_ILKA, Wanderduenen_Movement_DreiRunter
	applymovement OBJ_EVENT_ID_PLAYER, Wanderduenen_Movement_DreiRunter
	waitmovement 0
	applymovement OBJ_EVENT_ID_PLAYER, Common_Movement_FaceLeft
	applymovement LOCALID_DUENEN_ILKA, Common_Movement_FaceRight
	waitmovement 0
	msgbox Wanderduenen_Text_IlkaAbschied, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_DUENEN_ILKA, Wanderduenen_Movement_IlkaNachHause
	waitmovement 0
	removeobject LOCALID_DUENEN_ILKA
	setflag FLAG_HIDE_ILKA_RUINE
	setflag FLAG_ILKA_RUINE_FERTIG
	releaseall
	end

Wanderduenen_EventScript_IlkaReden::
	msgbox Wanderduenen_Text_IlkaReden, MSGBOX_NPC
	end

Wanderduenen_Movement_Hoch:
	walk_up
	step_end

Wanderduenen_Movement_Umdrehen:
	face_left
	emote_exclamation_mark
	delay_16
	step_end

Wanderduenen_Movement_IlkaHerbei:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

@ ILKA geht vor den Spieler: von (7,16) über (7,17) nach (9,16)
Wanderduenen_Movement_IlkaVor:
	walk_down
	walk_right
	walk_right
	walk_up
	step_end

@ ILKA vorneweg, der Spieler einen Schritt dahinter: Zeile 16 nach x 22, hoch bis Zeile 8, zur Tür (26,8)
Wanderduenen_Movement_IlkaWeg:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	walk_right
	walk_right
	face_left
	step_end

Wanderduenen_Movement_SpielerWeg:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	walk_right
	face_right
	step_end

Wanderduenen_Movement_DreiRunter:
	walk_down
	walk_down
	walk_down
	step_end

Wanderduenen_Movement_IlkaNachHause:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

Wanderduenen_Text_IlkaRuf:
	.string "He! Warte mal!$"

Wanderduenen_Text_IlkaEingeholt:
	.string "ILKA: Puh. Dich holt man\n"
	.string "nicht so leicht ein.$"

Wanderduenen_Text_IlkaEndlich:
	.string "ILKA: Da bist du ja! Ich\n"
	.string "warte hier schon ewig.$"

Wanderduenen_Text_IlkaFunk:
	.string "Seit zwei Tagen funken zwei\n"
	.string "von der TIEFE auf meiner\l"
	.string "Frequenz. Und zwar über dich.\p"
	.string "“Wer mit dem LAPRAS fährt,\n"
	.string "liest uns die Tür auf.\l"
	.string "Nicht anfassen. Nur folgen.”\p"
	.string "Die wollen in die DÜNENRUINE.\n"
	.string "Und dafür brauchen sie dich.$"

Wanderduenen_Text_IlkaMitkommen:
	.string "Allein lass ich dich da nicht\n"
	.string "rein. Komm, ich kenn den Weg.$"

Wanderduenen_Text_IlkaTuer:
	.string "ILKA: Da ist sie.\p"
	.string "Lesen kannst nur du. Ich geh\n"
	.string "vor und seh nach, ob die Luft\l"
	.string "rein ist.$"

Wanderduenen_Text_IlkaRuecken:
	.string "Allein lass ich dich da nicht\n"
	.string "rein. Lesen kannst nur du,\l"
	.string "ich halt dir den Rücken frei.$"

Wanderduenen_Text_IlkaLuft:
	.string "ILKA: Frische Luft. Gut.$"

Wanderduenen_Text_IlkaAbschied:
	.string "ILKA: Ich fahr zurück zur\n"
	.string "FUNKHÖHE und hör ihre\l"
	.string "Frequenz ab. Tag und Nacht.\p"
	.string "Wohin sie REGIROCK bringen,\n"
	.string "krieg ich raus.\p"
	.string "Und du gehst zu SMILLA ins\n"
	.string "TAUCHERHAUS. Auf der Tafel\l"
	.string "stand RUNGHOLT.\p"
	.string "Wenn einer weiß, wie man da\n"
	.string "hinkommt, dann sie.\p"
	.string "Und pass auf, wem du Türen\n"
	.string "aufmachst.$"

Wanderduenen_Text_IlkaReden:
	.string "ILKA: Ich hab die Kutten im\n"
	.string "Ohr. Du hast die Schrift.$"

Wanderduenen_EventScript_Schild::
	msgbox Wanderduenen_Text_Schild, MSGBOX_SIGN
	end

Wanderduenen_Text_Schild:
	.string "WANDERDÜNEN\p"
	.string "Die Dünen wandern jedes Jahr\n"
	.string "ein Stück. Bei Sturm bleibt\l"
	.string "man lieber in der Stadt!$"

@ ---------------------------------------------------------------
@ Trainer (v2.5.13.3)
Wanderduenen_EventScript_Gerrit::
	trainerbattle_single TRAINER_CHIP, Wanderduenen_Text_GerritIntro, Wanderduenen_Text_GerritDefeat
	msgbox Wanderduenen_Text_GerritPost, MSGBOX_AUTOCLOSE
	end

Wanderduenen_EventScript_Tammo::
	trainerbattle_single TRAINER_GARRISON, Wanderduenen_Text_TammoIntro, Wanderduenen_Text_TammoDefeat
	msgbox Wanderduenen_Text_TammoPost, MSGBOX_AUTOCLOSE
	end

Wanderduenen_EventScript_Elske::
	trainerbattle_single TRAINER_CELIA, Wanderduenen_Text_ElskeIntro, Wanderduenen_Text_ElskeDefeat
	msgbox Wanderduenen_Text_ElskePost, MSGBOX_AUTOCLOSE
	end

Wanderduenen_EventScript_Benno::
	trainerbattle_single TRAINER_DUDLEY, Wanderduenen_Text_BennoIntro, Wanderduenen_Text_BennoDefeat
	msgbox Wanderduenen_Text_BennoPost, MSGBOX_AUTOCLOSE
	end

Wanderduenen_Text_BennoIntro:
	.string "Pssst! Nicht so laut!\p"
	.string "Hier im Sand schlafen kleine\n"
	.string "Landhaie. Mein KAUMALAT hab\l"
	.string "ich hier gefunden!$"

Wanderduenen_Text_BennoDefeat:
	.string "Autsch! Die Zähne hat es\n"
	.string "wohl nur für mich.$"

Wanderduenen_Text_BennoPost:
	.string "Wilde KAUMALAT sind ganz\n"
	.string "selten und noch klein.\p"
	.string "Sie graben sich im welligen\n"
	.string "Sand ein. Man muss Glück haben\l"
	.string "und lange suchen.\p"
	.string "Aber wer eins großzieht,\n"
	.string "hat später einen Drachen!$"

Wanderduenen_Text_GerritIntro:
	.string "Die Punkte am Hügel sind älter\n"
	.string "als jede Karte der Küste.\p"
	.string "Und du trampelst hier rum!$"

Wanderduenen_Text_GerritDefeat:
	.string "Gut. Dann trampel weiter.$"

Wanderduenen_Text_GerritPost:
	.string "Die Alten haben da drin etwas\n"
	.string "eingeschlossen. Mit Absicht.\p"
	.string "Manche Türen macht man besser\n"
	.string "nicht auf.$"

Wanderduenen_Text_TammoIntro:
	.string "Der Sand wandert und legt\n"
	.string "jeden Winter was frei.\p"
	.string "Scherben, Knochen …\n"
	.string "Und manchmal POKéMON!$"

Wanderduenen_Text_TammoDefeat:
	.string "Verschüttet.\n"
	.string "Wie meine Grabung.$"

Wanderduenen_Text_TammoPost:
	.string "Letzten Winter lag hier ein\n"
	.string "Fischerboot im Sand. Mitten in\l"
	.string "den Dünen.\p"
	.string "Kein Mensch weiß, wie es\n"
	.string "hergekommen ist.$"

Wanderduenen_Text_ElskeIntro:
	.string "Picknick am Strand, hab ich\n"
	.string "gesagt. Bei dem Sturm!\p"
	.string "Dann wenigstens ein Kampf!$"

Wanderduenen_Text_ElskeDefeat:
	.string "Jetzt ist auch noch Sand\n"
	.string "im Brot.$"

Wanderduenen_Text_ElskePost:
	.string "Meine Mutter sagt, früher war\n"
	.string "hier alles Wiese.\p"
	.string "Dann kam das Meer näher.\n"
	.string "Jedes Jahr ein Stück.$"
