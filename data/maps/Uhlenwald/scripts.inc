@ Uhlenwald – alter, nebliger Wald östlich vom Deichweg (v2.3.13), freiwillig, ohne Voraussetzung
@ Karte aus tools/claude/gen_uhlenwald.py. Links mit dem Deichweg verbunden (Versatz -1).
@ SICHTLOCH: Lichtung oben mit dem Uhlenbaum; Wetter-Trigger: (25,6-7) Sonne, (27,6-7) und (16-17,13) Nebel.
@ VAR_TEMP_3: Text am Sichtloch in diesem Besuch schon gezeigt. Seit v2.3.14 rechts offen nach LINDENHAG.
@ FLAG_UNUSED_0x1AA: Wundersamen, 0x1AB: Silberstaub.
@ Trainer: LASSE = TRAINER_RICK, JASPER = TRAINER_LYLE, MATTIS = TRAINER_DOUG (KÄFERSAMMLER).
@ v2.3.18: ASS-TRAINER JULIAN = TRAINER_YASU (6,19, Nische links), schenkt nach dem Sieg ein BAUZ
@ (FLAG_JULIAN_BAUZ); ist kein Platz (Team und PC voll), fragt er beim nächsten Ansprechen wieder.

Uhlenwald_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Uhlenwald_OnTransition
	.byte 0

Uhlenwald_OnTransition:
	call Grauwasser_EventScript_SetTime
	special Vermisst_Figuren   @ v2.5.20: SCHWALBINI von ROLF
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

@ v2.3.18: ASS-TRAINER JULIAN mit BAUZ und ARBORETOSS; danach ein BAUZ als Geschenk
Uhlenwald_EventScript_Julian::
	trainerbattle_single TRAINER_YASU, Uhlenwald_Text_JulianIntro, Uhlenwald_Text_JulianDefeat, Uhlenwald_EventScript_JulianGeschenk
	goto_if_unset FLAG_JULIAN_BAUZ, Uhlenwald_EventScript_JulianGeschenk
	goto Zufall_EventScript_Julian
	end

Uhlenwald_EventScript_JulianGeschenk::
	lock
	faceplayer
	msgbox Uhlenwald_Text_JulianGeschenk, MSGBOX_DEFAULT
	givemon SPECIES_ROWLET, 5
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Uhlenwald_EventScript_JulianKeinPlatz
	copyvar VAR_0x8007, VAR_RESULT
	setvar VAR_TEMP_TRANSFERRED_SPECIES, SPECIES_ROWLET
	setflag FLAG_JULIAN_BAUZ
	bufferspeciesname STR_VAR_1, SPECIES_ROWLET
	playfanfare MUS_OBTAIN_ITEM
	message Uhlenwald_Text_JulianErhalten
	waitmessage
	waitfanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Uhlenwald_EventScript_JulianOhneName
	goto_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Uhlenwald_EventScript_JulianNameBox
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	goto Uhlenwald_EventScript_JulianOhneName
	end

Uhlenwald_EventScript_JulianNameBox:
	call Common_EventScript_NameReceivedBoxMon
Uhlenwald_EventScript_JulianOhneName:
	call_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Common_EventScript_TransferredToPC
	msgbox Uhlenwald_Text_JulianAbschied, MSGBOX_DEFAULT
	release
	end

Uhlenwald_EventScript_JulianKeinPlatz:
	msgbox Uhlenwald_Text_JulianKeinPlatz, MSGBOX_DEFAULT
	release
	end

@ v2.5.16: NIEDLICH-TRAINERIN CHANTI (TRAINER_CLARISSA) auf der Lichtung (14,9); sucht das
@ süßeste POKéMON (glaubt: CELEBI), schenkt nach dem Sieg ein EVOLI Lv 10 (FLAG_CHANTI_EVOLI).
Uhlenwald_EventScript_Chanti::
	trainerbattle_single TRAINER_CLARISSA, Uhlenwald_Text_ChantiIntro, Uhlenwald_Text_ChantiDefeat, Uhlenwald_EventScript_ChantiGeschenk
	goto_if_unset FLAG_CHANTI_EVOLI, Uhlenwald_EventScript_ChantiGeschenk
	msgbox Uhlenwald_Text_ChantiDanach, MSGBOX_NPC
	end

Uhlenwald_EventScript_ChantiGeschenk::
	lock
	faceplayer
	msgbox Uhlenwald_Text_ChantiGeschenk, MSGBOX_DEFAULT
	givemon SPECIES_EEVEE, 10
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Uhlenwald_EventScript_ChantiKeinPlatz
	copyvar VAR_0x8007, VAR_RESULT
	setvar VAR_TEMP_TRANSFERRED_SPECIES, SPECIES_EEVEE
	setflag FLAG_CHANTI_EVOLI
	bufferspeciesname STR_VAR_1, SPECIES_EEVEE
	playfanfare MUS_OBTAIN_ITEM
	message Uhlenwald_Text_JulianErhalten
	waitmessage
	waitfanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Uhlenwald_EventScript_ChantiOhneName
	goto_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Uhlenwald_EventScript_ChantiNameBox
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	goto Uhlenwald_EventScript_ChantiOhneName
	end

Uhlenwald_EventScript_ChantiNameBox:
	call Common_EventScript_NameReceivedBoxMon
Uhlenwald_EventScript_ChantiOhneName:
	call_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Common_EventScript_TransferredToPC
	msgbox Uhlenwald_Text_ChantiAbschied, MSGBOX_DEFAULT
	release
	end

Uhlenwald_EventScript_ChantiKeinPlatz:
	msgbox Uhlenwald_Text_ChantiKeinPlatz, MSGBOX_DEFAULT
	release
	end

Uhlenwald_Text_ChantiIntro:
	.string "Oh! Hast du es auch gesehen?\n"
	.string "Das süßeste POKéMON von allen?\p"
	.string "Ich bin CHANTI! Ich sammle\n"
	.string "nur die süßesten POKéMON.\p"
	.string "Und eins fehlt mir noch: das\n"
	.string "süßeste von allen!\p"
	.string "Die HAINLEUTE in LINDENHAG\n"
	.string "haben einen Schrein.\l"
	.string "Für den Waldgott CELEBI.\p"
	.string "Klein, grün, riesige Augen …\n"
	.string "Das MUSS es sein!\p"
	.string "Aber erst zeig ich dir, wie\n"
	.string "süß meine Lieblinge sind!$"

Uhlenwald_Text_ChantiDefeat:
	.string "Neiiin! Meine Süßen!\n"
	.string "Aber sie waren so niedlich\l"
	.string "dabei, oder?$"

Uhlenwald_Text_ChantiGeschenk:
	.string "CHANTI: Du hast ja gar nichts\n"
	.string "richtig Süßes dabei!\p"
	.string "Das geht so nicht. Hier,\n"
	.string "nimm mein EVOLI mit.\p"
	.string "Damit du auch so süße\n"
	.string "POKéMON bekommen kannst.$"

Uhlenwald_Text_ChantiAbschied:
	.string "CHANTI: Gut bürsten, jeden\n"
	.string "Tag! Und immer schön loben.\p"
	.string "Ich geh jetzt CELEBI suchen.\n"
	.string "Wenn du es siehst, sag's mir!$"

Uhlenwald_Text_ChantiKeinPlatz:
	.string "CHANTI: Du hast ja gar keinen\n"
	.string "Platz mehr! Nicht mal im PC?\p"
	.string "Komm wieder, wenn Platz ist.\n"
	.string "Mein EVOLI wartet hier.$"

Uhlenwald_Text_ChantiDanach:
	.string "CHANTI: CELEBI soll sich nur\n"
	.string "ganz selten zeigen …\p"
	.string "Aber ich bin geduldig. Und\n"
	.string "ich hab Kekse dabei!$"

@ ---------------------------------------------------------------
Uhlenwald_Text_JulianIntro:
	.string "Hey! Du hast den Weg hierher\n"
	.string "gefunden? Respekt.\p"
	.string "Ich bin JULIAN, POKé-ASS.\n"
	.string "Ass-Trainer, wenn du es\l"
	.string "genau nimmst.\p"
	.string "Meine Eulen und ich zeigen\n"
	.string "dir mal, wie das geht!$"

Uhlenwald_Text_JulianDefeat:
	.string "Wow. Das nenn ich mal einen\n"
	.string "Kampf! Respekt!$"

Uhlenwald_Text_JulianGeschenk:
	.string "JULIAN: Du bist gut.\n"
	.string "Echt gut.\p"
	.string "Weißt du was? Nimm eins von\n"
	.string "meinen BAUZ mit.\p"
	.string "Ich hab viel zu viele davon.\n"
	.string "Ehrlich, die sind überall.\p"
	.string "Und die kacken mir die ganze\n"
	.string "Wohnung voll. Jeden Tag.\p"
	.string "Bei dir hat es bestimmt\n"
	.string "mehr Platz. Hier!$"

Uhlenwald_Text_JulianErhalten:
	.string "{PLAYER} erhält {STR_VAR_1}!$"

Uhlenwald_Text_JulianAbschied:
	.string "JULIAN: Pass gut auf es auf.\n"
	.string "Und leg Zeitung aus!$"

Uhlenwald_Text_JulianKeinPlatz:
	.string "JULIAN: Oh, du hast gar keinen\n"
	.string "Platz mehr? Nicht mal im PC?\p"
	.string "Komm wieder, wenn Platz ist.\n"
	.string "Die BAUZ laufen nicht weg.$"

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


@ Stille Kueste (28.12.2026, Wunsch des Nutzers): Kraeuterfrau GESA (14,22) heilt das Team, ohne Center
Uhlenwald_EventScript_Gesa::
	lock
	faceplayer
	msgbox Uhlenwald_Text_GesaFrage, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Uhlenwald_EventScript_GesaNein
	msgbox Uhlenwald_Text_GesaHeilt, MSGBOX_DEFAULT
	closemessage
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox Uhlenwald_Text_GesaFertig, MSGBOX_DEFAULT
	release
	end

Uhlenwald_EventScript_GesaNein:
	msgbox Uhlenwald_Text_GesaNein, MSGBOX_DEFAULT
	release
	end

Uhlenwald_Text_GesaFrage:
	.string "GESA: Ich sammle hier Kräuter.\n"
	.string "Bis ins nächste CENTER ist es\l"
	.string "ein weiter Weg.\p"
	.string "Soll ich mir deine POKéMON\n"
	.string "ansehen?$"

Uhlenwald_Text_GesaHeilt:
	.string "GESA reibt Moos und Kräuter\n"
	.string "zwischen den Händen und legt\l"
	.string "sie deinen POKéMON auf.$"

Uhlenwald_Text_GesaFertig:
	.string "GESA: So. Die sind wieder auf\n"
	.string "den Beinen.\p"
	.string "Komm ruhig wieder. Der Wald\n"
	.string "hat genug für alle.$"

Uhlenwald_Text_GesaNein:
	.string "GESA: Wie du willst. Ich bin\n"
	.string "noch eine Weile hier.$"
