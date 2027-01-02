@ KLOSTERWEG (v2.8) – Heide östlich der FUNKHÖHE, Weg zum KLOSTER STILLWASSER. Karte aus tools/claude/gen_kloster.py.
@ Vor Stand 47 (GLOCKENORDEN) schickt Schwester MARTHE den Spieler zurück (Trigger x 2, y 9-11, VAR_TEMP_1 = 0).
@ Trainer: MEDIUM GESA (TRAINER_KAYLA), WANDERER BROMME (TRAINER_MARK), HEXE WILMA (TRAINER_TASHA),
@ MEDIUM ONNO (TRAINER_WILLIAM). Bälle: OVALER STEIN, HYPERTRANK.

Klosterweg_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Klosterweg_OnTransition
	.byte 0

Klosterweg_OnTransition:
	setvar VAR_TEMP_1, 0
	clearflag FLAG_KW_SCHWESTER_WEG
	goto_if_lt VAR_UNUSED_0x404E, 47, Klosterweg_OnTransitionEnde
	setvar VAR_TEMP_1, 1
	setflag FLAG_KW_SCHWESTER_WEG
Klosterweg_OnTransitionEnde:
	end

Klosterweg_EventScript_Sperre::
	lockall
	applymovement LOCALID_KW_MARTHE, Common_Movement_FaceLeft
	waitmovement 0
	msgbox Klosterweg_Text_Marthe, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, Klosterweg_Movement_Zurueck
	waitmovement 0
	releaseall
	end

Klosterweg_Movement_Zurueck:
	walk_left
	step_end

Klosterweg_EventScript_Marthe::
	msgbox Klosterweg_Text_Marthe, MSGBOX_NPC
	end

Klosterweg_EventScript_Schild::
	msgbox Klosterweg_Text_Schild, MSGBOX_SIGN
	end

Klosterweg_EventScript_Gesa::
	trainerbattle_single TRAINER_KAYLA, Klosterweg_Text_Gesa, Klosterweg_Text_GesaSieg
	msgbox Klosterweg_Text_GesaDanach, MSGBOX_AUTOCLOSE
	end

Klosterweg_EventScript_Bromme::
	trainerbattle_single TRAINER_MARK, Klosterweg_Text_Bromme, Klosterweg_Text_BrommeSieg
	msgbox Klosterweg_Text_BrommeDanach, MSGBOX_AUTOCLOSE
	end

Klosterweg_EventScript_Wilma::
	trainerbattle_single TRAINER_TASHA, Klosterweg_Text_Wilma, Klosterweg_Text_WilmaSieg
	msgbox Klosterweg_Text_WilmaDanach, MSGBOX_AUTOCLOSE
	end

Klosterweg_EventScript_Onno::
	trainerbattle_single TRAINER_WILLIAM, Klosterweg_Text_Onno, Klosterweg_Text_OnnoSieg
	msgbox Klosterweg_Text_OnnoDanach, MSGBOX_AUTOCLOSE
	end

Klosterweg_Text_Marthe:
	.string "SCHWESTER MARTHE: Halt, Kind.\n"
	.string "Der Weg führt nur zum KLOSTER\l"
	.string "STILLWASSER.\p"
	.string "MUTTER AGNES empfängt zur Zeit\n"
	.string "niemanden. Nicht, solange die\l"
	.string "Kutten an der Küste sind.\p"
	.string "Komm wieder, wenn dich jemand\n"
	.string "schickt, dem sie vertraut.$"

Klosterweg_Text_Schild:
	.string "KLOSTERWEG\p"
	.string "Westen: FUNKHÖHE\n"
	.string "Osten: KLOSTER STILLWASSER$"

Klosterweg_Text_Gesa:
	.string "Die Schwestern sagen, das Meer\n"
	.string "hört zu, wenn man still ist.\p"
	.string "Ich bin aber nicht still!$"

Klosterweg_Text_GesaSieg:
	.string "Jetzt bin ich still.$"

Klosterweg_Text_GesaDanach:
	.string "Im KLOSTER beten sie für die,\n"
	.string "die das Meer behalten hat.\l"
	.string "Jede Woche werden es mehr.$"

Klosterweg_Text_Bromme:
	.string "Ich geh den Weg jedes Jahr.\n"
	.string "Dieses Jahr zum ersten Mal\l"
	.string "mit Angst im Nacken!$"

Klosterweg_Text_BrommeSieg:
	.string "Uff. Du hast Kraft in den\n"
	.string "Beinen, Kleiner.$"

Klosterweg_Text_BrommeDanach:
	.string "Letzte Woche kamen Kutten den\n"
	.string "Weg herauf. Nicht zum Beten.\l"
	.string "Die wollten wen holen.$"

Klosterweg_Text_Wilma:
	.string "Hihi... die Toten im KLOSTER\n"
	.string "flüstern. Willst du hören,\l"
	.string "was sie über dich sagen?$"

Klosterweg_Text_WilmaSieg:
	.string "Sie sagen: Der ist zäh.$"

Klosterweg_Text_WilmaDanach:
	.string "Im KLOSTER wohnen Leute, die\n"
	.string "mal Kutten trugen. Die Toten\l"
	.string "mögen sie nicht. Ich auch\l"
	.string "nicht.$"

Klosterweg_Text_Onno:
	.string "Ich sehe ein Licht in dir.\n"
	.string "Ein altes. Lass mich prüfen,\l"
	.string "ob es hell genug ist!$"

Klosterweg_Text_OnnoSieg:
	.string "Hell genug. Mehr als genug.$"

Klosterweg_Text_OnnoDanach:
	.string "MUTTER AGNES sieht mehr als\n"
	.string "ich. Sie sieht auch, was man\l"
	.string "verbergen will. Sei ehrlich.$"
