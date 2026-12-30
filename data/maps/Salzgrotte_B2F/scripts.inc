@ v2.5.13.2: SALZGROTTE B2F, Kopie des Mondbergs B2F (LAYOUT_SALZGROTTE_B2F, tools/claude/gen_salzgrotte.py) mit einem
@ Leiterloch (8,38) unten links in der Ecke des äußeren Gangs: hinunter nach B3F zu ILKA.
@ Trainer: SALZSIEDER HAYO (TRAINER_SHANNON), POKéMANIAC MATTIS (TRAINER_SAMUEL).

Salzgrotte_B2F_MapScripts::
	.byte 0

Salzgrotte_B2F_EventScript_Hayo::
	trainerbattle_single TRAINER_SHANNON, Salzgrotte_B2F_Text_HayoIntro, Salzgrotte_B2F_Text_HayoDefeat
	msgbox Salzgrotte_B2F_Text_HayoDanach, MSGBOX_AUTOCLOSE
	end

Salzgrotte_B2F_EventScript_Mattis::
	trainerbattle_single TRAINER_SAMUEL, Salzgrotte_B2F_Text_MattisIntro, Salzgrotte_B2F_Text_MattisDefeat
	msgbox Salzgrotte_B2F_Text_MattisDanach, MSGBOX_AUTOCLOSE
	end

Salzgrotte_B2F_Text_HayoIntro:
	.string "Ich hol mir hier das reinste\n"
	.string "Salz für die Pfannen in\l"
	.string "SALZHÖFT. Störst du etwa?$"

Salzgrotte_B2F_Text_HayoDefeat:
	.string "Versalzen. Ganz und gar.$"

Salzgrotte_B2F_Text_HayoDanach:
	.string "BERTOLD sagt immer: Das beste\n"
	.string "Salz liegt am tiefsten.\p"
	.string "Unten links im Gang ist ein\n"
	.string "Loch. Da ist vorhin jemand\l"
	.string "mit Werkzeug runtergestiegen.$"

Salzgrotte_B2F_Text_MattisIntro:
	.string "LUNASTEIN, SONNFEL! Mond und\n"
	.string "Sonne in einer Höhle! Sieh!$"

Salzgrotte_B2F_Text_MattisDefeat:
	.string "Eine Finsternis! Total!$"

Salzgrotte_B2F_Text_MattisDanach:
	.string "Man sagt, die zwei kamen mit\n"
	.string "einem Stern ins Meer.\p"
	.string "Das Salz hat sie dann hier\n"
	.string "in der Grotte festgehalten.$"
