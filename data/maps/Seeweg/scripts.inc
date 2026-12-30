@ Seeweg – Wasserroute von der Funkhöhe nach Norden Richtung WATTENHAVEN (v2.4), Akt 2 Szene 2
@ Nur mit KLIPPs Leih-LAPRAS befahrbar (SURFER vor dem fünften Orden, src/leih_lapras.c).
@ Karte aus tools/claude/gen_seeweg.py (Grundlage Route 105). Rechts unten (y 58-79) die Funkhöhe.
@ Oben (y 3) bremsen Trigger den Spieler vor der Hafeneinfahrt von WATTENHAVEN, wenn dort Ebbe ist (v2.5).
@ Oben (Versatz 0) ist seit v2.5 WATTENHAVEN angeschlossen.
@ Trainer: ONNO = TRAINER_LUIS, TEDJE = TRAINER_DOMINIK, INKEN = TRAINER_BEVERLY, MAREN = TRAINER_IMANI.
@ Seit v2.5.13.3: Riff am Westrand unten links, Durchfahrt (0-1, 65-67) nach Westen (spaeter RUNGHOLT).
@ Bis zum Raetsel in der DUENENRUINE (FLAG_SYS_REGIROCK_PUZZLE_COMPLETED) liegen dort drei WAILMER;
@ danach dreht LAPRAS am Rand vor dem Nebel um, bis RUNGHOLT gebaut ist (Trigger x 0).
@ Neue Trainer (v2.5.13.3): JASPER = TRAINER_DECLAN, TJARDA = TRAINER_GRACE, RIKLEF = TRAINER_SPENCER,
@ ANGLER BROER = TRAINER_JONAH (auf der grossen Sandinsel).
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
@ Durchfahrt nach Westen (v2.5.13.3)
Seeweg_EventScript_Wailmer::
	lock
	faceplayer
	msgbox Seeweg_Text_Wailmer, MSGBOX_DEFAULT
	release
	end

Seeweg_EventScript_Westen::
	goto_if_unset FLAG_SYS_REGIROCK_PUZZLE_COMPLETED, Seeweg_EventScript_EinfahrtFrei
	lockall
	msgbox Seeweg_Text_Westen, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Seeweg_Movement_Ost
	waitmovement 0
	releaseall
	end

Seeweg_Movement_Ost:
	walk_right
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

Seeweg_EventScript_Jasper::
	trainerbattle_single TRAINER_DECLAN, Seeweg_Text_JasperIntro, Seeweg_Text_JasperDefeat
	msgbox Seeweg_Text_JasperPost, MSGBOX_AUTOCLOSE
	end

Seeweg_EventScript_Tjarda::
	trainerbattle_single TRAINER_GRACE, Seeweg_Text_TjardaIntro, Seeweg_Text_TjardaDefeat
	msgbox Seeweg_Text_TjardaPost, MSGBOX_AUTOCLOSE
	end

Seeweg_EventScript_Riklef::
	trainerbattle_single TRAINER_SPENCER, Seeweg_Text_RiklefIntro, Seeweg_Text_RiklefDefeat
	msgbox Seeweg_Text_RiklefPost, MSGBOX_AUTOCLOSE
	end

Seeweg_EventScript_Broer::
	trainerbattle_single TRAINER_JONAH, Seeweg_Text_BroerIntro, Seeweg_Text_BroerDefeat
	msgbox Seeweg_Text_BroerPost, MSGBOX_AUTOCLOSE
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

@ ---------------------------------------------------------------
@ v2.5.13.3
Seeweg_Text_Wailmer:
	.string "Drei WAILMER liegen dicht an\n"
	.string "dicht im Wasser und dösen.\p"
	.string "Sie rühren sich nicht vom\n"
	.string "Fleck. LAPRAS kommt nicht\l"
	.string "an ihnen vorbei.\p"
	.string "Aus der Tiefe kommt ein\n"
	.string "dumpfes Brummen …\p"
	.string "Als ob sie auf etwas warten.$"

Seeweg_Text_Westen:
	.string "Im Westen liegt das Watt.\n"
	.string "Irgendwo dahinter RUNGHOLT.\p"
	.string "Der Nebel steht dort wie eine\n"
	.string "Wand. LAPRAS dreht lieber um.$"

Seeweg_Text_JasperIntro:
	.string "Hier draußen ist es still.\n"
	.string "Zu still. Kämpf mit mir, dann\l"
	.string "hör ich wenigstens was!$"

Seeweg_Text_JasperDefeat:
	.string "Jetzt hör ich nur noch\n"
	.string "mein Herz.$"

Seeweg_Text_JasperPost:
	.string "Früher waren hier überall\n"
	.string "Fischerboote. Jetzt nur noch\l"
	.string "wir Schwimmer und das Wasser.$"

Seeweg_Text_TjardaIntro:
	.string "Ich trainier für die Strecke\n"
	.string "nach WATTENHAVEN. Ohne Boot!$"

Seeweg_Text_TjardaDefeat:
	.string "Ich brauch eine Pause …\n"
	.string "Und einen Strand.$"

Seeweg_Text_TjardaPost:
	.string "Unten im Südwesten liegen\n"
	.string "WAILMER mitten im Weg.\p"
	.string "Die bewegen sich keinen\n"
	.string "Zentimeter. Unheimlich.$"

Seeweg_Text_RiklefIntro:
	.string "Siehst du die Felsen im\n"
	.string "Westen? Dahinter ist nur noch\l"
	.string "Watt und Nebel!$"

Seeweg_Text_RiklefDefeat:
	.string "Gegen dich schwimm ich\n"
	.string "nicht noch mal an.$"

Seeweg_Text_RiklefPost:
	.string "Mein Opa sagt, im Watt lag\n"
	.string "mal eine Stadt. RUNGHOLT.\p"
	.string "Bei Ebbe soll man noch die\n"
	.string "Kirchturmspitze sehen.$"

Seeweg_Text_BroerIntro:
	.string "Auf der Insel ist es ruhig.\n"
	.string "Bis du kamst!$"

Seeweg_Text_BroerDefeat:
	.string "Nicht mal ein Biss.\n"
	.string "Wie jeden Tag.$"

Seeweg_Text_BroerPost:
	.string "Seit dem Unglück fährt keiner\n"
	.string "mehr raus. Ich angle lieber\l"
	.string "von hier aus.\p"
	.string "Die Fische sind die einzigen,\n"
	.string "die nicht weg sind.$"
