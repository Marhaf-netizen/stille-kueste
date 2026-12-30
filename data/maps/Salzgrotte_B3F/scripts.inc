@ v2.5.13.2: SALZGROTTE B3F (alter Kohlenstollen), Kopie der Siegesstraße 1F aus Feuerrot (LAYOUT_SALZGROTTE_B3F,
@ tools/claude/gen_salzgrotte.py, Ausgang unten zugemauert). Leiter (3,2) hinauf nach B2F.
@ ILKA (11,20) flickt das Kabel ihrer Station (bg-Event 11,21). Sie ist da, solange FLAG_ILKA_GROTTE nicht gesetzt
@ ist und der Story-Stand unter 36 liegt (ab 36 setzt ON_TRANSITION das Flag, ältere Spielstände). Nach dem Gespräch
@ geht sie durch den alten Schacht hinauf (FLAG_ILKA_GROTTE): Erst dann steht sie vor der Station in der FUNKHÖHE.
@ Trainer: WANDERER HARM (TRAINER_EDGAR) auf dem oberen Ring.

Salzgrotte_B3F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Salzgrotte_B3F_OnTransition
	.byte 0

Salzgrotte_B3F_OnTransition:
	call_if_ge VAR_UNUSED_0x404E, 36, Salzgrotte_B3F_EventScript_IlkaWeg
	end

Salzgrotte_B3F_EventScript_IlkaWeg::
	setflag FLAG_ILKA_GROTTE
	return

Salzgrotte_B3F_EventScript_Ilka::
	lock
	faceplayer
	msgbox Salzgrotte_B3F_Text_Ilka1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_GROTTE_ILKA, Common_Movement_FaceDown
	waitmovement 0
	delay 20
	playse SE_THUNDER2
	waitse
	delay 30
	playse SE_SWITCH
	delay 30
	applymovement LOCALID_GROTTE_ILKA, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Salzgrotte_B3F_Text_Ilka2, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_GROTTE_ILKA
	setflag FLAG_ILKA_GROTTE
	delay 30
	fadescreen FADE_FROM_BLACK
	msgbox Salzgrotte_B3F_Text_IlkaWeg, MSGBOX_DEFAULT
	release
	end

Salzgrotte_B3F_EventScript_Harm::
	trainerbattle_single TRAINER_EDGAR, Salzgrotte_B3F_Text_HarmIntro, Salzgrotte_B3F_Text_HarmDefeat
	msgbox Salzgrotte_B3F_Text_HarmDanach, MSGBOX_AUTOCLOSE
	end

Salzgrotte_B3F_EventScript_Kabel::
	msgbox Salzgrotte_B3F_Text_Kabel, MSGBOX_SIGN
	end

Salzgrotte_B3F_Text_Ilka1:
	.string "Halt! Bleib stehen! Nicht auf\n"
	.string "das Kabel treten!\p"
	.string "…Wer bist du denn? Und was\n"
	.string "willst du so tief unten?\p"
	.string "Zur FUNKHÖHE? Zur Station?\n"
	.string "Die Station ist meine.\p"
	.string "Aber da oben ist gerade kein\n"
	.string "Strom. Schon wieder nicht.\p"
	.string "Das Kabel läuft von der Station\n"
	.string "durch die ganze Grotte bis\l"
	.string "hier in den alten Stollen.\p"
	.string "Das Salz frisst die Hülle.\n"
	.string "Jede Woche flicke ich eine\l"
	.string "neue Stelle. Warte kurz.$"

Salzgrotte_B3F_Text_Ilka2:
	.string "So. Hält wieder. Für diese\n"
	.string "Woche jedenfalls.\p"
	.string "Komm hoch zur Station, wenn du\n"
	.string "durch bist. Dann reden wir.\p"
	.string "Ich nehme den alten Schacht.\n"
	.string "Der ist schneller, aber nichts\l"
	.string "für Leute ohne Seil.$"

Salzgrotte_B3F_Text_IlkaWeg:
	.string "Die Frau ist im Dunkel des\n"
	.string "Stollens verschwunden.\p"
	.string "Irgendwo über dir summt jetzt\n"
	.string "wieder Strom in der Leitung.$"

Salzgrotte_B3F_Text_Kabel:
	.string "Ein dickes Kabel kommt aus der\n"
	.string "Wand. Frisches Isolierband\l"
	.string "glänzt an einer Stelle.$"

Salzgrotte_B3F_Text_HarmIntro:
	.string "Hier unten hat früher die Kohle\n"
	.string "für die Siedepfannen gelegen.\p"
	.string "Jetzt liegt hier nur noch ein\n"
	.string "Kabel. Und ich!$"

Salzgrotte_B3F_Text_HarmDefeat:
	.string "Kohle alle. Und ich auch.$"

Salzgrotte_B3F_Text_HarmDanach:
	.string "Die Frau von der Funkstation\n"
	.string "kommt oft hier runter.\p"
	.string "Die kennt jeden Stein in der\n"
	.string "Grotte. Und jedes Kabel.$"
