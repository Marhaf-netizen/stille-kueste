@ Seeweg – Wasserroute von der Funkhöhe nach Norden Richtung WATTENHAVEN (v2.4), Akt 2 Szene 2
@ Nur mit KLIPPs Leih-LAPRAS befahrbar (SURFER vor dem fünften Orden, src/leih_lapras.c).
@ Karte aus tools/claude/gen_seeweg.py (Grundlage Route 105). Rechts unten (y 58-79) die Funkhöhe.
@ Oben (y 3) bremsen Trigger den Spieler vor der Hafeneinfahrt von WATTENHAVEN, wenn dort Ebbe ist (v2.5).
@ Oben (Versatz 0) ist seit v2.5 WATTENHAVEN angeschlossen.
@ Trainer: ONNO = TRAINER_LUIS, TEDJE = TRAINER_DOMINIK, INKEN = TRAINER_BEVERLY, MAREN = TRAINER_IMANI.
@ Items aus Route 105: Netzball (FLAG_ITEM_ROUTE_105_IRON), versteckt Herzschuppe und Riesenperle.

Seeweg_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Seeweg_OnTransition
	.byte 0

Seeweg_OnTransition:
	call Grauwasser_EventScript_SetTime
	end

@ ---------------------------------------------------------------
@ Vor der Hafeneinfahrt: Sandbank bei Ebbe (seit v2.5 nur, wenn in WATTENHAVEN Ebbe ist, FLAG_EBBE,
@ und nur auf dem Weg nach Norden; bei Flut geht es durch)
Seeweg_EventScript_Einfahrt::
	goto_if_unset FLAG_EBBE, Seeweg_EventScript_EinfahrtFrei
	specialvar VAR_RESULT, GetPlayerFacingDirection
	goto_if_ne VAR_RESULT, DIR_NORTH, Seeweg_EventScript_EinfahrtFrei
	lockall
	msgbox Seeweg_Text_Einfahrt, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Seeweg_Movement_Zurueck
	waitmovement 0
	releaseall
	end

Seeweg_EventScript_EinfahrtFrei:
	end

Seeweg_Movement_Zurueck:
	walk_down
	step_end

@ ---------------------------------------------------------------
@ Schwimmer
Seeweg_EventScript_Onno::
	trainerbattle_single TRAINER_LUIS, Seeweg_Text_OnnoIntro, Seeweg_Text_OnnoDefeat
	msgbox Seeweg_Text_OnnoPost, MSGBOX_AUTOCLOSE
	end

Seeweg_EventScript_Tedje::
	trainerbattle_single TRAINER_DOMINIK, Seeweg_Text_TedjeIntro, Seeweg_Text_TedjeDefeat
	msgbox Seeweg_Text_TedjePost, MSGBOX_AUTOCLOSE
	end

Seeweg_EventScript_Inken::
	trainerbattle_single TRAINER_BEVERLY, Seeweg_Text_InkenIntro, Seeweg_Text_InkenDefeat
	msgbox Seeweg_Text_InkenPost, MSGBOX_AUTOCLOSE
	end

Seeweg_EventScript_Maren::
	trainerbattle_single TRAINER_IMANI, Seeweg_Text_MarenIntro, Seeweg_Text_MarenDefeat
	msgbox Seeweg_Text_MarenPost, MSGBOX_AUTOCLOSE
	end

@ ---------------------------------------------------------------
Seeweg_Text_Einfahrt:
	.string "Vor dir liegt die Einfahrt\n"
	.string "nach WATTENHAVEN.\p"
	.string "Aber das Wasser ist zu flach.\n"
	.string "Eine Sandbank, bei Ebbe.\p"
	.string "LAPRAS schüttelt den Kopf und\n"
	.string "dreht um. Erst bei Flut kommt\l"
	.string "es hier durch.$"

Seeweg_Text_OnnoIntro:
	.string "Ein LAPRAS! Hier draußen!\n"
	.string "Das hab ich seit Jahren\l"
	.string "nicht mehr gesehen!$"

Seeweg_Text_OnnoDefeat:
	.string "Gluck… Salzwasser.\n"
	.string "Überall Salzwasser.$"

Seeweg_Text_OnnoPost:
	.string "ONNO: Ich schwimm jeden Tag\n"
	.string "von der Funkhöhe bis zu den\l"
	.string "Felsnadeln und zurück.\p"
	.string "Seit das Meer so still ist,\n"
	.string "ist es auch so kalt.$"

Seeweg_Text_TedjeIntro:
	.string "He! Das ist meine Bahn!\n"
	.string "Wer hier durch will, zahlt!$"

Seeweg_Text_TedjeDefeat:
	.string "Na gut. Freie Bahn.$"

Seeweg_Text_TedjePost:
	.string "TEDJE: Nachts sieht man von\n"
	.string "hier ein grünes Licht auf dem\l"
	.string "Wasser.\p"
	.string "Da schwimm ich nicht hin.\n"
	.string "Nicht für Geld.$"

Seeweg_Text_InkenIntro:
	.string "Pst! Hörst du das? Unter\n"
	.string "Wasser. Wie ein Atmen.\p"
	.string "Ach, egal. Kämpfen!$"

Seeweg_Text_InkenDefeat:
	.string "Du bist schneller als die\n"
	.string "Strömung.$"

Seeweg_Text_InkenPost:
	.string "INKEN: Wenn ich tauche, höre\n"
	.string "ich es. Ganz tief unten.\p"
	.string "Ein, aus. Ein, aus.\n"
	.string "Ich tauche nicht mehr tief.$"

Seeweg_Text_MarenIntro:
	.string "Du willst nach WATTENHAVEN?\n"
	.string "Erst an mir vorbei!$"

Seeweg_Text_MarenDefeat:
	.string "Puh. Du darfst durch.\n"
	.string "Wenn das Wasser dich lässt.$"

Seeweg_Text_MarenPost:
	.string "MAREN: Die Einfahrt ist bei\n"
	.string "Ebbe zu flach. Da kommt nicht\l"
	.string "mal ein LAPRAS durch.\p"
	.string "In WATTENHAVEN richtet sich\n"
	.string "alles nach der Gezeitenuhr.$"
