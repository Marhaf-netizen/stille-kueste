@ v2.5.13.2: SALZGROTTE 1F (Wunsch des Nutzers, 30.12.2026), Kopie des Mondbergs aus Feuerrot (LAYOUT_SALZGROTTE_1F).
@ Eingang unten (18,37) aus der WINDHEIDE (Felshügel oben, Tür 11,3). Leiterlöcher nach B1F wie im Mondberg.
@ Trainer: WANDERER JOOST (TRAINER_ALBERT), PICKNICKER FENJA (TRAINER_HOPE, seit v2.5.13.9 auf 45,12); alter SALZHAUER (42,7).
@ v2.5.13.9: Fels-Objekt (4,24) vor TM SCHAUFLER, Findling (43,25) vor AP-PLUS, Leiter (9,34) in den Nebenraum auf B1F.

Salzgrotte_1F_MapScripts::
	.byte 0

Salzgrotte_1F_EventScript_Joost::
	trainerbattle_single TRAINER_ALBERT, Salzgrotte_1F_Text_JoostIntro, Salzgrotte_1F_Text_JoostDefeat
	msgbox Salzgrotte_1F_Text_JoostDanach, MSGBOX_AUTOCLOSE
	end

Salzgrotte_1F_EventScript_Fenja::
	trainerbattle_single TRAINER_HOPE, Salzgrotte_1F_Text_FenjaIntro, Salzgrotte_1F_Text_FenjaDefeat
	msgbox Salzgrotte_1F_Text_FenjaDanach, MSGBOX_AUTOCLOSE
	end

Salzgrotte_1F_EventScript_Hauer::
	msgbox Salzgrotte_1F_Text_Hauer, MSGBOX_NPC
	end

Salzgrotte_1F_EventScript_Schild::
	msgbox Salzgrotte_1F_Text_Schild, MSGBOX_SIGN
	end

Salzgrotte_1F_Text_JoostIntro:
	.string "Hier unten schmeckt sogar die\n"
	.string "Luft nach Salz. Herrlich!$"

Salzgrotte_1F_Text_JoostDefeat:
	.string "Puh. Da bröckelt mein Fels.$"

Salzgrotte_1F_Text_JoostDanach:
	.string "Die Grotte hat vier Ebenen.\n"
	.string "Ganz unten war ich noch nie.\p"
	.string "Da soll es noch alte Stollen\n"
	.string "geben. Mir ist das zu dunkel.$"

Salzgrotte_1F_Text_FenjaIntro:
	.string "Ich suche PIEPI! Die tanzen\n"
	.string "hier, sagt man. Hast du eins?$"

Salzgrotte_1F_Text_FenjaDefeat:
	.string "Gar nicht getanzt. Schade.$"

Salzgrotte_1F_Text_FenjaDanach:
	.string "LUNASTEIN und SONNFEL gibt es\n"
	.string "hier auch. Weiter unten öfter.\p"
	.string "Die beiden sehen aus, als\n"
	.string "wären sie vom Himmel gefallen.$"

Salzgrotte_1F_Text_Hauer:
	.string "Früher haben wir hier Salz\n"
	.string "gebrochen. Ich war Hauer.\p"
	.string "Heute läuft nur noch ILKAs\n"
	.string "Kabel durch die Grotte.\p"
	.string "Von der Station oben bis\n"
	.string "runter in den Kohlenstollen.\p"
	.string "Wer zur FUNKHÖHE will, muss\n"
	.string "durch. Nimm die Leiter dort\l"
	.string "links oben.\p"
	.string "Seit dem letzten Beben liegt\n"
	.string "überall Geröll im Weg.\p"
	.string "Manchen Brocken kriegst du nur\n"
	.string "mit Kraft oder Schlägen weg.$"

Salzgrotte_1F_Text_Schild:
	.string "SALZGROTTE\p"
	.string "Durchgang zur FUNKHÖHE.\n"
	.string "Vorsicht, Steinschlag!$"
