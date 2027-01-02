@ FEENWALD (v2.5.17) – bunter Wald am Ende des BLÜTENPFADS: rosa Bäume, Blumen, oben ein Wasserfall mit
@ Teich und dem Platz davor (hier erscheint im Nachspiel MEW, N8; bis dahin nur ein Text am Ufer).
@ Karte aus tools/claude/gen_feenwald.py. Ball: FEENDAUNE (9,8) FLAG_FEEN_FEENDAUNE.
@ CHANTI (TRAINER_ANGELICA, zweiter Kampf) steht vor dem Teich (20,12), aber erst, wenn sie im UHLENWALD
@ das EVOLI verschenkt hat (FLAG_CHANTI_EVOLI); dort ist sie seitdem versteckt. FLAG_CHANTI_FEEN_WEG setzt
@ ON_TRANSITION, solange FLAG_CHANTI_EVOLI fehlt.

Feenwald_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Feenwald_OnTransition
	.byte 0

Feenwald_OnTransition:
	call Grauwasser_EventScript_SetTime
	call_if_unset FLAG_CHANTI_EVOLI, Feenwald_EventScript_ChantiVerstecken
	call_if_set FLAG_CHANTI_EVOLI, Feenwald_EventScript_ChantiZeigen
	end

Feenwald_EventScript_ChantiVerstecken::
	setflag FLAG_CHANTI_FEEN_WEG
	return

Feenwald_EventScript_ChantiZeigen::
	clearflag FLAG_CHANTI_FEEN_WEG
	return

Feenwald_EventScript_Teich::
	msgbox Feenwald_Text_Teich, MSGBOX_SIGN
	end

Feenwald_EventScript_Chanti::
	trainerbattle_single TRAINER_ANGELICA, Feenwald_Text_ChantiIntro, Feenwald_Text_ChantiDefeat, Feenwald_EventScript_ChantiBesiegt
	msgbox Feenwald_Text_ChantiDanach, MSGBOX_NPC
	end

@ 02.01.2027 (Wunsch des Nutzers): direkt nach dem Sieg erzählt CHANTI von der Melodie
Feenwald_EventScript_ChantiBesiegt::
	msgbox Feenwald_Text_ChantiDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------
Feenwald_Text_Teich:
	.string "Das Wasser fällt leise in\n"
	.string "den Teich. Mitten darin liegt\l"
	.string "ein flacher, moosiger Stein.\p"
	.string "Alles ist still. Als würde der\n"
	.string "Stein auf etwas warten.$"

Feenwald_Text_ChantiIntro:
	.string "Oh, du bist es! Der mit\n"
	.string "meinem EVOLI!\p"
	.string "Ich war in LINDENHAG. Die\n"
	.string "HAINLEUTE haben mich fast\l"
	.string "aus dem Dorf gejagt.\p"
	.string "CELEBI ist gar nicht das\n"
	.string "süßeste POKéMON. Es ist ein\l"
	.string "Gott. Das ist was anderes.\p"
	.string "Aber hier im FEENWALD gibt\n"
	.string "es Geschichten …\p"
	.string "Von einem rosa POKéMON,\n"
	.string "klein wie ein Kätzchen!\p"
	.string "Das MUSS es sein! Und das\n"
	.string "krieg ich, nicht du!$"

Feenwald_Text_ChantiDefeat:
	.string "Neiiin! Dabei hab ich jetzt\n"
	.string "sogar TOGETIC dabei!$"

Feenwald_Text_ChantiDanach:
	.string "CHANTI: Pff. Gut, du hast\n"
	.string "gewonnen. Aber hör zu!\p"
	.string "Das rosa POKéMON soll am\n"
	.string "Wasserfall erscheinen, auf dem\l"
	.string "flachen Stein im Teich.\p"
	.string "Die alten Leute sagen, es\n"
	.string "kommt nur, wenn man ihm eine\l"
	.string "ganz bestimmte Melodie\l"
	.string "vorspielt.\p"
	.string "Die suche ich jetzt. Und wenn\n"
	.string "ich sie finde, bin ich die\l"
	.string "Erste hier. Du wirst sehen!$"

Feenwald_EventScript_SchildWeg::
	msgbox Feenwald_Text_SchildWeg, MSGBOX_SIGN
	end

Feenwald_Text_SchildWeg:
	.string "Westen: NEBELGANG,\nBLÜTENPFAD$"
