@ Deichweg – Route von Ankerbrück nach Norden (v1.4), Akt 1 Szene 2
@ VAR_UNUSED_0x404E: 15 = Morgen in Ankerbrück (Karte und Funkspruch),
@                    16 = vom Deich das dunkle Moorlicht gesehen
@ FLAG_UNUSED_0x034: Supertrank auf der Weide eingesammelt
@ Bis v1.5 sperrt der Deichwärter den Weg nach Fennhusen (Trigger mit VAR_TEMP_1 = 0).

Deichweg_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Deichweg_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Deichweg_OnTransition
	.byte 0

Deichweg_OnTransition:
	call Grauwasser_EventScript_SetTime
	end

@ ---------------------------------------------------------------
@ Trainer
Deichweg_EventScript_Klaas::
	trainerbattle_single TRAINER_IVAN, Deichweg_Text_KlaasIntro, Deichweg_Text_KlaasDefeat
	goto Zufall_EventScript_Klaas
	end

Deichweg_EventScript_Frieda::
	trainerbattle_single TRAINER_TIANA, Deichweg_Text_FriedaIntro, Deichweg_Text_FriedaDefeat
	goto Zufall_EventScript_Frieda
	end

Deichweg_EventScript_Gerd::
	trainerbattle_single TRAINER_ALLEN, Deichweg_Text_GerdIntro, Deichweg_Text_GerdDefeat
	goto Zufall_EventScript_Gerd
	end

Deichweg_EventScript_Jan::
	trainerbattle_single TRAINER_CALVIN_1, Deichweg_Text_JanIntro, Deichweg_Text_JanDefeat
	goto Zufall_EventScript_Jan
	end

@ ---------------------------------------------------------------
@ Figuren, Schafe, Schild, Gegenstand
Deichweg_EventScript_Harm::
	msgbox Deichweg_Text_Harm, MSGBOX_NPC
	end

Deichweg_EventScript_Wooloo::
	lock
	faceplayer
	playmoncry SPECIES_WOOLOO, CRY_MODE_NORMAL
	msgbox Deichweg_Text_Wooloo, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Deichweg_EventScript_Schild::
	msgbox Deichweg_Text_Schild, MSGBOX_SIGN
	end

Deichweg_EventScript_Item::
	finditem ITEM_SUPER_POTION
	end

@ Bis v1.5: Der Deich vor Fennhusen ist gesperrt
Deichweg_EventScript_Waerter::
	msgbox Deichweg_Text_Waerter, MSGBOX_NPC
	end

Deichweg_EventScript_Gesperrt::
	lockall
	msgbox Deichweg_Text_Waerter, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkDown
	waitmovement 0
	releaseall
	end

@ Das erste gelöschte Feuer in der Ferne
Deichweg_EventScript_Fernsicht::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	delay 30
	msgbox Deichweg_Text_Fernsicht, MSGBOX_DEFAULT
	playmoncry SPECIES_KRABBY, CRY_MODE_ENCOUNTER
	msgbox Deichweg_Text_FernsichtKrabby, MSGBOX_DEFAULT
	waitmoncry
	setvar VAR_UNUSED_0x404E, 16
	releaseall
	end

@ ---------------------------------------------------------------
Deichweg_Text_KlaasIntro:
	.string "Hier draußen beißt nichts mehr.\n"
	.string "Seit Wochen nicht.\p"
	.string "Dann beißt eben mein POKéMON.\n"
	.string "In dich.$"

Deichweg_Text_KlaasDefeat:
	.string "Verdammt. Nicht mal das.$"

Deichweg_Text_KlaasPost:
	.string "KLAAS: Das Watt da draußen war\n"
	.string "voller Leben. Jetzt ist es tot.$"

Deichweg_Text_FriedaIntro:
	.string "Bleib weg von unseren Schafen!\n"
	.string "Letzte Woche fehlten zwei.$"

Deichweg_Text_FriedaDefeat:
	.string "Du bist ja gar keine Kutte…$"

Deichweg_Text_FriedaPost:
	.string "FRIEDA: Entschuldige. Ich sehe\n"
	.string "überall nur noch graue Kutten.$"

Deichweg_Text_GerdIntro:
	.string "Die Vögel fliegen nicht mehr\n"
	.string "aufs Meer. Weißt du, warum?\p"
	.string "Ich auch nicht. Kämpf mit mir,\n"
	.string "dann denke ich nicht dran.$"

Deichweg_Text_GerdDefeat:
	.string "Gut. Jetzt denke ich wieder\n"
	.string "dran.$"

Deichweg_Text_GerdPost:
	.string "GERD: Meine Vögel schauen nur\n"
	.string "noch nach Norden. Zum Moor.$"

Deichweg_Text_JanIntro:
	.string "Ich geh zur TIEFE, wenn ich\n"
	.string "groß bin! Die sind stark!$"

Deichweg_Text_JanDefeat:
	.string "Du bist stärker als die…$"

Deichweg_Text_JanPost:
	.string "JAN: Mein Vater sagt, die TIEFE\n"
	.string "sind Arschlöcher. Stimmt das?$"

Deichweg_Text_Harm:
	.string "HARM: Ich bin der Schäfer hier.\n"
	.string "Pass auf meine WOLLY auf.$"

Deichweg_Text_Wooloo:
	.string "WOLLY blökt leise und drückt\n"
	.string "sich an deine Beine.$"

Deichweg_Text_Schild:
	.string "DEICHWEG\n"
	.string "Norden: FENNHUSEN\p"
	.string "Süden: ANKERBRÜCK$"

Deichweg_Text_Waerter:
	.string "Halt! Die Flut hat den Deich\n"
	.string "vor FENNHUSEN aufgeweicht.\p"
	.string "Wir schütten ihn gerade zu.\n"
	.string "Hier kommt keiner durch.$"

Deichweg_Text_Fernsicht:
	.string "Von hier oben sieht man weit\n"
	.string "über das flache Land.\p"
	.string "Im Norden liegt das Moor. Dunst\n"
	.string "hängt über den Gräben.\p"
	.string "Mittendrin steht ein spitzer\n"
	.string "Turm. Die Kapelle von FENNHUSEN.\p"
	.string "Ganz oben müsste das Moorlicht\n"
	.string "brennen. Es ist dunkel.$"

Deichweg_Text_FernsichtKrabby:
	.string "KRABBY klappert mit den\n"
	.string "Scheren und starrt zum Turm.$"
