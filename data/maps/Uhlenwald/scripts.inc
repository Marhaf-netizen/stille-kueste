@ Uhlenwald – alter, nebliger Wald östlich vom Deichweg (v2.3.13), freiwillig, ohne Voraussetzung
@ Karte aus tools/claude/gen_uhlenwald.py. Links mit dem Deichweg verbunden (Versatz -1).
@ SICHTLOCH: Lichtung oben mit dem Uhlenbaum; Wetter-Trigger: (25,6-7) Sonne, (27,6-7) und (16-17,13) Nebel.
@ VAR_TEMP_3: Text am Sichtloch in diesem Besuch schon gezeigt. Seit v2.3.14 rechts offen nach LINDENHAG.
@ FLAG_UNUSED_0x1AA: Wundersamen, 0x1AB: Silberstaub.
@ Trainer: LASSE = TRAINER_RICK, JASPER = TRAINER_LYLE, MATTIS = TRAINER_DOUG (KÄFERSAMMLER).

Uhlenwald_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Uhlenwald_OnTransition
	.byte 0

Uhlenwald_OnTransition:
	call Grauwasser_EventScript_SetTime
	end

@ ---------------------------------------------------------------
@ Das Sichtloch: der Nebel reißt auf
Uhlenwald_EventScript_Sichtloch::
	lockall
	setvar VAR_TEMP_3, 1
	delay 16
	msgbox Uhlenwald_Text_Sichtloch, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

Uhlenwald_EventScript_Aussicht::
	msgbox Uhlenwald_Text_Aussicht, MSGBOX_SIGN
	end

Uhlenwald_EventScript_Hoothoot::
	lock
	faceplayer
	playmoncry SPECIES_HOOTHOOT, CRY_MODE_NORMAL
	msgbox Uhlenwald_Text_Hoothoot, MSGBOX_DEFAULT
	waitmoncry
	release
	end

@ ---------------------------------------------------------------
@ Der Weg in den Hain: seit v2.3.14 offen, der Hainwächter steht neben dem Pfad (38,7).
@ Rechts (x 39, y 6-7) ist der Uhlenwald mit LINDENHAG (MAP_FORTREE_CITY) verbunden, Versatz 0.
Uhlenwald_EventScript_Waechter::
	lock
	faceplayer
	msgbox Uhlenwald_Text_Waechter, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------
@ Trainer
Uhlenwald_EventScript_Lasse::
	trainerbattle_single TRAINER_RICK, Uhlenwald_Text_LasseIntro, Uhlenwald_Text_LasseDefeat
	goto Zufall_EventScript_Lasse
	end

Uhlenwald_EventScript_Jasper::
	trainerbattle_single TRAINER_LYLE, Uhlenwald_Text_JasperIntro, Uhlenwald_Text_JasperDefeat
	goto Zufall_EventScript_Jasper
	end

Uhlenwald_EventScript_Mattis::
	trainerbattle_single TRAINER_DOUG, Uhlenwald_Text_MattisIntro, Uhlenwald_Text_MattisDefeat
	goto Zufall_EventScript_Mattis
	end

@ ---------------------------------------------------------------
Uhlenwald_Text_Sichtloch:
	.string "Der Nebel reißt auf.\p"
	.string "Durch ein Loch im Blätterdach\n"
	.string "fällt Licht. Richtiges Licht.\p"
	.string "Zum ersten Mal seit Wochen\n"
	.string "ist es warm im Gesicht.$"

Uhlenwald_Text_Aussicht:
	.string "Unter der Felskante liegt der\n"
	.string "Wald. Kronen, so weit man\l"
	.string "sieht, und darüber der Nebel.\p"
	.string "Im Osten steigt Rauch aus den\n"
	.string "Bäumen. Da wohnt jemand.\p"
	.string "Das Meer hört man von hier\n"
	.string "nicht. Kein bisschen.$"

Uhlenwald_Text_Hoothoot:
	.string "Ein HOOTHOOT sitzt am alten\n"
	.string "Uhlenbaum.\p"
	.string "Es dreht den Kopf ganz herum\n"
	.string "und sieht dich lange an.$"

Uhlenwald_Text_Waechter:
	.string "Du riechst nach Salz. Nach dem\n"
	.string "Meer.\p"
	.string "Der Hain hat dich trotzdem\n"
	.string "kommen sehen. Geh nur.\p"
	.string "Hinter mir liegt LINDENHAG.\n"
	.string "Sprich leise da oben.$"

Uhlenwald_Text_LasseIntro:
	.string "Pssst! Du trampelst ja wie\n"
	.string "ein TAUROS!\p"
	.string "Die Käfer hören alles!$"

Uhlenwald_Text_LasseDefeat:
	.string "Leiser verlieren geht\n"
	.string "auch nicht.$"


Uhlenwald_Text_JasperIntro:
	.string "Hier im Nebel findet mich\n"
	.string "keiner. Das ist ja gerade\l"
	.string "der Punkt.$"

Uhlenwald_Text_JasperDefeat:
	.string "Okay. Okay.\n"
	.string "Du hast gewonnen.$"


Uhlenwald_Text_MattisIntro:
	.string "Weiter oben reißt der Nebel\n"
	.string "auf. Da will ich hin.\p"
	.string "Erst musst du an mir vorbei!$"

Uhlenwald_Text_MattisDefeat:
	.string "Na gut. Geh schon.\n"
	.string "Aber sei still da oben.$"

