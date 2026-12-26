@ Funkhöhe – Station auf der Klippe (v2.2), Akt 2 Szene 1
@ VAR_UNUSED_0x404E: 35 = in der Funkhöhe angekommen, 36 = ILKA hat das Funkgerät gehört und die
@                    Stimme kopiert, sie ist in der Station verschwunden (Tür bis v2.3 zu).
@ FLAG_UNUSED_0x043 = ILKA vor der Station versteckt (ab Stand 36; ON_TRANSITION).
@ Die Stationstür (11,7) ist die Tür des Wetterinstituts (Metatile 0x2CA, aus gen_funkhoehe.py); bis v2.3
@ legt ON_LOAD Kollision darauf, das bg-Event dort sagt, dass ILKA drinnen ihre Bänder hört.
@ v2.3: Die Tür (11,7) ist Warp 2 in die Funkstation (MAP_MAUVILLE_CITY_GYM); Kollision nur vor Stand 36.
@ 38 = ILKA in der Station besiegt (Orden 4); dann 20 Uhr und ON_FRAME: Szene „Funkfeuer brennt“ mit
@ dem grünen Licht und dem LANTURN-Hinweis (39). ILKA steht ab 39 draußen auf (13,9).
@ v2.3.18: TISCHTENNISSPIELER CHRISTIAN = TRAINER_TAKASHI (19,2, Wiese rechts neben der Station,
@ abseits des Wegs), RELAXO Lv 29.

Funkhoehe_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Funkhoehe_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Funkhoehe_OnResume
	map_script MAP_SCRIPT_ON_LOAD, Funkhoehe_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Funkhoehe_OnFrame
	.byte 0

Funkhoehe_OnFrame:
	map_script_2 VAR_UNUSED_0x404E, 38, Funkhoehe_EventScript_Funkfeuer
	.2byte 0

Funkhoehe_OnTransition:
	call Grauwasser_EventScript_SetTime
	special Vermisst_Figuren   @ v2.3.9: BENNO zu Hause
	setflag FLAG_VISITED_FORTREE_CITY
	clearflag FLAG_UNUSED_0x043
	call_if_ge VAR_UNUSED_0x404E, 36, Funkhoehe_EventScript_IlkaDrinnen
	call_if_eq VAR_UNUSED_0x404E, 38, Funkhoehe_EventScript_Abend
	goto_if_lt VAR_UNUSED_0x404E, 39, Funkhoehe_OnTransition_Ende
	clearflag FLAG_UNUSED_0x043
	setobjectxyperm LOCALID_FUNK_ILKA, 13, 9
Funkhoehe_OnTransition_Ende:
	end

Funkhoehe_OnResume:
	call Grauwasser_EventScript_SetTime
	call_if_eq VAR_UNUSED_0x404E, 38, Funkhoehe_EventScript_Abend
	end

Funkhoehe_OnLoad:
	call_if_lt VAR_UNUSED_0x404E, 36, Funkhoehe_EventScript_TuerZu
	end

Funkhoehe_EventScript_TuerZu::
	setmetatile 11, 7, 0x2CA, TRUE
	return

Funkhoehe_EventScript_Abend::
	setvar VAR_0x8004, 20
	special SetStoryHoursOverride
	return

Funkhoehe_EventScript_IlkaDrinnen::
	setflag FLAG_UNUSED_0x043
	return

@ ---------------------------------------------------------------
@ Ankunft oben auf der Klippe
Funkhoehe_EventScript_Ankunft::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	delay 30
	msgbox Funkhoehe_Text_Ankunft, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 35
	releaseall
	end

@ ---------------------------------------------------------------
@ ILKA vor der Station: hört das Funkgerät, kopiert die Stimme, geht hinein
Funkhoehe_EventScript_Ilka::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 39, Funkhoehe_EventScript_IlkaZuletzt
	goto_if_ge VAR_UNUSED_0x404E, 36, Funkhoehe_EventScript_IlkaDanach
	msgbox Funkhoehe_Text_Ilka1, MSGBOX_DEFAULT
	closemessage
	delay 20
	playse SE_PIN
	msgbox Funkhoehe_Text_Ilka2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FUNK_ILKA, Common_Movement_FaceUp
	waitmovement 0
	delay 40
	applymovement LOCALID_FUNK_ILKA, Common_Movement_FaceDown
	waitmovement 0
	msgbox Funkhoehe_Text_Ilka3, MSGBOX_DEFAULT
	closemessage
	playse SE_SELECT
	delay 30
	playse SE_SELECT
	msgbox Funkhoehe_Text_Ilka4, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FUNK_ILKA, Common_Movement_WalkUp
	waitmovement 0
	playse SE_DOOR
	removeobject LOCALID_FUNK_ILKA
	setflag FLAG_UNUSED_0x043
	delay 20
	msgbox Funkhoehe_Text_IlkaWeg, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 36
	release
	end

Funkhoehe_EventScript_IlkaDanach::
	msgbox Funkhoehe_Text_IlkaWeg, MSGBOX_DEFAULT
	release
	end

Funkhoehe_EventScript_IlkaZuletzt::
	goto VM_EventScript_Ilka                                     @ v2.3.12: FLIEGEN per Funk (BLITZ seit v2.3.14 gestrichen)
Funkhoehe_EventScript_IlkaZuletztText::
	msgbox Funkhoehe_Text_IlkaZuletzt, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------
@ v2.3: Abend nach dem vierten Orden. Das Funkfeuer brennt, draußen leuchtet das grüne Licht.
Funkhoehe_EventScript_Funkfeuer::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	delay 20
	clearflag FLAG_UNUSED_0x043
	addobject LOCALID_FUNK_ILKA
	setobjectxy LOCALID_FUNK_ILKA, 11, 7
	playse SE_EXIT
	applymovement LOCALID_FUNK_ILKA, Funkhoehe_Movement_IlkaRaus
	waitmovement 0
	msgbox Funkhoehe_Text_Feuer1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FUNK_ILKA, Common_Movement_FaceUp
	waitmovement 0
	delay 20
	playse SE_PC_ON
	delay 30
	playse SE_M_THUNDERBOLT2
	waitse
	setvar VAR_0x8005, 3
	call Leuchtfeuer_EventScript_Entzuendet
	msgbox Funkhoehe_Text_Feuer2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FUNK_ILKA, Common_Movement_FaceLeft
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	msgbox Funkhoehe_Text_Feuer3, MSGBOX_DEFAULT
	closemessage
	delay 30
	call Funkhoehe_EventScript_LichtAn
	msgbox Funkhoehe_Text_Gruen, MSGBOX_DEFAULT
	closemessage
	delay 40
	call Funkhoehe_EventScript_LichtAus
	delay 30
	applymovement LOCALID_FUNK_ILKA, Common_Movement_FaceDown
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	msgbox Funkhoehe_Text_Lanturn, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FUNK_ILKA, Funkhoehe_Movement_IlkaZurSeite
	waitmovement 0
	setobjectxyperm LOCALID_FUNK_ILKA, 13, 9
	setvar VAR_UNUSED_0x404E, 39
	releaseall
	end

Funkhoehe_EventScript_LichtAn:
	setvar VAR_0x8004, 1
Funkhoehe_EventScript_LichtAnSchleife:
	special Leuchtturm_GruenesLicht
	delay 3
	addvar VAR_0x8004, 1
	goto_if_le VAR_0x8004, 7, Funkhoehe_EventScript_LichtAnSchleife
	return

Funkhoehe_EventScript_LichtAus:
	setvar VAR_0x8004, 7
Funkhoehe_EventScript_LichtAusSchleife:
	special Leuchtturm_GruenesLicht
	delay 4
	subvar VAR_0x8004, 1
	goto_if_ne VAR_0x8004, 0, Funkhoehe_EventScript_LichtAusSchleife
	special Leuchtturm_GruenesLicht
	return

Funkhoehe_Movement_IlkaRaus:
	walk_down
	face_down
	step_end

Funkhoehe_Movement_IlkaZurSeite:
	walk_down
	walk_right
	walk_right
	face_down
	step_end

@ ---------------------------------------------------------------
@ Schilder und Tür
Funkhoehe_EventScript_StationSchild::
	msgbox Funkhoehe_Text_StationSchild, MSGBOX_SIGN
	end

Funkhoehe_EventScript_Ortsschild::
	msgbox Funkhoehe_Text_Ortsschild, MSGBOX_SIGN
	end

Funkhoehe_EventScript_Tuer::
	goto_if_ge VAR_UNUSED_0x404E, 36, Funkhoehe_EventScript_TuerOffen
	msgbox Funkhoehe_Text_TuerZu, MSGBOX_SIGN
Funkhoehe_EventScript_TuerOffen:
	end

@ ---------------------------------------------------------------
Funkhoehe_Text_Ankunft:
	.string "Oben auf der Klippe pfeift der\n"
	.string "Wind durch Drähte und Masten.\p"
	.string "Das Funkfeuer auf dem großen\n"
	.string "Mast ist dunkel.\p"
	.string "Unten liegt das Meer. Grau,\n"
	.string "glatt und still.$"

Funkhoehe_Text_Ilka1:
	.string "Stopp! Bleib da stehen! Da\n"
	.string "liegen Kabel!\p"
	.string "…Du bist nicht von hier. Was\n"
	.string "willst du auf meiner Klippe?\p"
	.string "Du erzählst von SALZHÖFT, von\n"
	.string "den Kutten und von GRETE.\l"
	.string "Und vom Funkgerät.\p"
	.string "Zeig her.$"

Funkhoehe_Text_Ilka2:
	.string "Sie dreht am Funkgerät.\n"
	.string "Rauschen. Dann die Stimme.\p"
	.string "“…Das Meer zählt mit.\n"
	.string "Dreiundvierzig.\p"
	.string "Wind kommt, Wind geht. Ende.”$"

Funkhoehe_Text_Ilka3:
	.string "Das ist kein Seefunk.\n"
	.string "Das ist meine Frequenz.\p"
	.string "Seit sechs Wochen nehme ich\n"
	.string "auf, was nachts übers Wasser\l"
	.string "kommt. Das singende Wasser.\p"
	.string "Und dazwischen immer wieder\n"
	.string "diese Stimme. Ich dachte\l"
	.string "schon, ich werd verrückt.\p"
	.string "Einmal hat da draußen jemand\n"
	.string "geschrien. Dann war's still.\p"
	.string "Das Band hab ich noch. Ich\n"
	.string "kann es nur nicht noch mal\l"
	.string "anhören.\p"
	.string "ILKA: Ich bin ILKA. Die Station\n"
	.string "gehört mir. Das Funkfeuer\l"
	.string "auch.\p"
	.string "Es ist aus seit der Nacht mit\n"
	.string "dem grünen Licht. Irgendwas\l"
	.string "stört den Mast. Oder irgendwer.\p"
	.string "Ich muss die Stimme mit meinen\n"
	.string "Bändern vergleichen. Lass mich\l"
	.string "sie kopieren.$"

Funkhoehe_Text_Ilka4:
	.string "ILKA hält das Funkgerät an ein\n"
	.string "kleines Tonbandgerät.\p"
	.string "ILKA: Fertig. Behalt das Ding.\p"
	.string "Und jetzt lass mich arbeiten.\n"
	.string "Wenn ich was weiß, merkst du\l"
	.string "es. Glaub mir.$"

Funkhoehe_Text_IlkaWeg:
	.string "Hinter der Tür rattern\n"
	.string "Tonbänder. Dann klickt es.\p"
	.string "ILKA hat den Riegel offen\n"
	.string "gelassen.$"

Funkhoehe_Text_IlkaZuletzt:
	.string "ILKA: Ich hab KLIPP angefunkt.\n"
	.string "Und EDDA. Die wissen jetzt, was\l"
	.string "das grüne Licht ist.\p"
	.string "Ich bleib am Empfänger. Wenn\n"
	.string "das LANTURN wieder leuchtet,\l"
	.string "peile ich es an.\p"
	.string "Und du? Du musst aufs Wasser.\n"
	.string "Zu Fuß kommst du da nicht hin.$"

Funkhoehe_Text_Feuer1:
	.string "ILKA: Der Mast hängt wieder\n"
	.string "dran. Neue Kabel, neue Röhre.\p"
	.string "Jetzt kommt der schönste Teil.\n"
	.string "Pass auf.$"

Funkhoehe_Text_Feuer2:
	.string "Oben auf dem Mast blinkt das\n"
	.string "Funkfeuer. Rot und ruhig, wie\l"
	.string "früher.\p"
	.string "ILKA: Na also. Jeder Kutter auf\n"
	.string "See sieht das jetzt wieder.$"

Funkhoehe_Text_Feuer3:
	.string "ILKA: Und jetzt schau aufs\n"
	.string "Meer. Gleich ist es so weit.\p"
	.string "Ich hab es jede Nacht\n"
	.string "beobachtet. Immer zur selben\l"
	.string "Zeit.$"

Funkhoehe_Text_Gruen:
	.string "Weit draußen glimmt ein grünes\n"
	.string "Licht auf.\p"
	.string "ILKA zählt leise mit.\n"
	.string "…Einundvierzig. Zweiundvierzig.\l"
	.string "Dreiundvierzig.$"

Funkhoehe_Text_Lanturn:
	.string "ILKA: Das ist kein Feuer. Keine\n"
	.string "Laterne. Kein Schiffslicht.\p"
	.string "Das ist ein LANTURN.\p"
	.string "Ich hab selbst eins. Ich kenne\n"
	.string "dieses Licht. Es flackert ganz\l"
	.string "leicht, wenn es atmet.\p"
	.string "Nur: Ein LANTURN leuchtet gelb.\n"
	.string "Dieses leuchtet grün. So eins\l"
	.string "hab ich noch nie gesehen.\p"
	.string "Und es leuchtet im Takt vom\n"
	.string "Meer. Dreiundvierzig an,\l"
	.string "dreiundvierzig aus.\p"
	.string "Das macht kein LANTURN von\n"
	.string "allein. Jemand steht daneben,\l"
	.string "auf einem Boot, und lässt es\l"
	.string "leuchten.\p"
	.string "Jemand antwortet dem Meer.\n"
	.string "Und dafür mussten unsere Feuer\l"
	.string "aus sein.\p"
	.string "Ich funke KLIPP an. Und EDDA.\n"
	.string "Die müssen das wissen.$"

Funkhoehe_Text_StationSchild:
	.string "FUNKSTATION FUNKHÖHE\n"
	.string "Wetter, Seefunk, Funkfeuer\p"
	.string "Unbefugten ist der Zutritt\n"
	.string "verboten. Das heißt DICH.$"

Funkhoehe_Text_Ortsschild:
	.string "FUNKHÖHE\n"
	.string "Station auf der Klippe\p"
	.string "Süden: WINDHEIDE, SALZHÖFT$"

Funkhoehe_Text_TuerZu:
	.string "Die Tür ist verriegelt.$"


@ ---------------------------------------------------------------
@ v2.3.18: TISCHTENNISSPIELER CHRISTIAN (freiwillig, oben rechts)
Funkhoehe_EventScript_Christian::
	trainerbattle_single TRAINER_TAKASHI, Funkhoehe_Text_ChristianIntro, Funkhoehe_Text_ChristianDefeat
	goto Zufall_EventScript_Christian
	end

Funkhoehe_Text_ChristianIntro:
	.string "Aufschlag! Hey, du da!\n"
	.string "Lust auf ein Match?\p"
	.string "Ich bin CHRISTIAN. Mein\n"
	.string "Trainingspartner bringt jeden\l"
	.string "Ball zurück …\p"
	.string "… wenn er wach ist.\n"
	.string "RELAXO, aufwachen! Spiel!$"

Funkhoehe_Text_ChristianDefeat:
	.string "Netz! Das war ein Netzball!\n"
	.string "Ich will eine Wiederholung!$"
