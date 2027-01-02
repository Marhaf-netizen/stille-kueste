@ Funkhöhe – Station auf der Klippe (v2.2), Akt 2 Szene 1
@ VAR_UNUSED_0x404E: 35 = in der Funkhöhe angekommen, 36 = ILKA hat das Funkgerät gehört und die
@                    Stimme kopiert, sie ist in der Station verschwunden (Tür bis v2.3 zu).
@ FLAG_UNUSED_0x043 = ILKA vor der Station versteckt (ab Stand 36; ON_TRANSITION).
@ Die Stationstür (11,7) ist die Tür des Wetterinstituts (Metatile 0x2CA, aus gen_funkhoehe.py); bis v2.3
@ legt ON_LOAD Kollision darauf, das bg-Event dort sagt, dass ILKA drinnen ihre Bänder hört.
@ v2.3: Die Tür (11,7) ist Warp 2 in die Funkstation (MAP_MAUVILLE_CITY_GYM); Kollision nur vor Stand 36.
@ 38 = ILKA in der Station besiegt (Orden 4); dann 20 Uhr und ON_FRAME: Szene „Funkfeuer brennt“ mit
@ dem grünen Licht und dem LANTURN-Hinweis (39). ILKA steht ab 39 draußen auf (13,9).
@ v2.4: Nach EDDAs Funkspruch (FLIEGEN) meldet sich KLIPP über ILKAs Empfänger und kommt mit seinem
@ LAPRAS (Stand 40). Er leiht es dem Spieler (FLAG_LAPRAS_GELIEHEN, special LeihLapras_Geben) und gibt
@ eine VERBINDUNGSSCHNUR; danach steht er an der LANDESTELLE (5,15). Links (x 3, y 14-15) geht es mit
@ LAPRAS aufs Meer: Karte SEEWEG (Verbindung links, Versatz -58). FLAG_KLIPP_FUNKHOEHE_WEG und
@ FLAG_LAPRAS_FIGUR_WEG verstecken KLIPP (vor 40) und die LAPRAS-Figur (außer in der Szene).
@ v2.3.18: TISCHTENNISSPIELER CHRISTIAN = TRAINER_TAKASHI (19,2, Wiese rechts neben der Station,
@ abseits des Wegs), RELAXO Lv 29.
@ v2.5.13.2: Unten kein Kartenübergang mehr zur Windheide, sondern der Ausgang der SALZGROTTE (11,20, Warp 3).
@ Die Ankunft (Stand 34) liegt jetzt auf (10,21) und (12,21) vor dem Höhlenausgang. ILKA steht erst vor der
@ Station, wenn man sie unten in der SALZGROTTE (B3F) gefunden hat (FLAG_ILKA_GROTTE); vorher hängt an der
@ Tür ein Zettel.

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
	call_if_unset FLAG_ILKA_GROTTE, Funkhoehe_EventScript_IlkaDrinnen   @ v2.5.13.2: noch in der SALZGROTTE
	call_if_eq VAR_UNUSED_0x404E, 38, Funkhoehe_EventScript_Abend
	setflag FLAG_LAPRAS_FIGUR_WEG
	setflag FLAG_KLIPP_FUNKHOEHE_WEG
	call_if_ge VAR_UNUSED_0x404E, 40, Funkhoehe_EventScript_KlippDa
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
	call_if_unset FLAG_ILKA_GROTTE, Funkhoehe_EventScript_AnkunftZettel
	setvar VAR_UNUSED_0x404E, 35
	releaseall
	end

Funkhoehe_EventScript_AnkunftZettel::
	msgbox Funkhoehe_Text_AnkunftZettel, MSGBOX_DEFAULT
	return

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
	setmetatile 11, 7, 0x2CA, FALSE          @ v2.5.13.2: Tür gleich offen (vorher erst nach Verlassen der Karte)
	special DrawWholeMapView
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
	goto_if_eq VAR_UNUSED_0x404E, 39, Funkhoehe_EventScript_KlippFunk   @ v2.4: KLIPP meldet sich
	goto_if_ge VAR_UNUSED_0x404E, 40, Funkhoehe_EventScript_IlkaSeeweg
	msgbox Funkhoehe_Text_IlkaZuletzt, MSGBOX_DEFAULT
	release
	end

Funkhoehe_EventScript_IlkaSeeweg::
	msgbox Funkhoehe_Text_IlkaSeeweg, MSGBOX_DEFAULT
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
	goto_if_unset FLAG_ILKA_GROTTE, Funkhoehe_EventScript_TuerZettel
	msgbox Funkhoehe_Text_TuerZu, MSGBOX_SIGN
	end
Funkhoehe_EventScript_TuerZettel:
	msgbox Funkhoehe_Text_TuerZettel, MSGBOX_SIGN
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
	.string "Da bist du ja. Bleib da stehen!\n"
	.string "Hier oben liegen auch Kabel!\p"
	.string "…Also. Du bist nicht von hier.\n"
	.string "Was willst du auf meiner Klippe?\p"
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

Funkhoehe_Text_TuerZettel:
	.string "Die Tür ist verriegelt. Ein\n"
	.string "Zettel klemmt im Rahmen:\p"
	.string "“STROM WEG. BIN UNTEN IN DER\n"
	.string "SALZGROTTE, KABEL FLICKEN.\l"
	.string "NICHTS ANFASSEN! ILKA”$"

Funkhoehe_Text_AnkunftZettel:
	.string "An der Tür der Station flattert\n"
	.string "ein Zettel im Wind.$"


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

@ ---------------------------------------------------------------
@ v2.4: KLIPP und das Leih-LAPRAS
Funkhoehe_EventScript_KlippDa::
	clearflag FLAG_KLIPP_FUNKHOEHE_WEG
	return

Funkhoehe_EventScript_KlippFunk::
	delay 20
	playse SE_POKENAV_CALL
	waitse
	msgbox Funkhoehe_Text_KlippFunk1, MSGBOX_DEFAULT
	closemessage
	playse SE_SELECT
	msgbox Funkhoehe_Text_KlippFunk2, MSGBOX_DEFAULT
	closemessage
	playse SE_SELECT
	msgbox Funkhoehe_Text_KlippFunk3, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	clearflag FLAG_LAPRAS_FIGUR_WEG
	addobject LOCALID_FUNK_LAPRAS
	clearflag FLAG_KLIPP_FUNKHOEHE_WEG
	addobject LOCALID_FUNK_KLIPP
	setobjectxy LOCALID_FUNK_KLIPP, 12, 13
	setvar VAR_UNUSED_0x404E, 40
	delay 30
	msgbox Funkhoehe_Text_KlippWenigSpaeter, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_FROM_BLACK
	playmoncry SPECIES_LAPRAS, CRY_MODE_NORMAL
	waitmoncry
	applymovement LOCALID_FUNK_KLIPP, Funkhoehe_Movement_KlippKommt
	waitmovement 0
	getdirectiontoface VAR_0x8005, OBJ_EVENT_ID_PLAYER, LOCALID_FUNK_KLIPP
	call_if_eq VAR_0x8005, DIR_SOUTH, Funkhoehe_EventScript_BlickRunter
	call_if_eq VAR_0x8005, DIR_WEST, Funkhoehe_EventScript_BlickLinks
	call_if_eq VAR_0x8005, DIR_EAST, Funkhoehe_EventScript_BlickRechts
	call_if_eq VAR_0x8005, DIR_NORTH, Funkhoehe_EventScript_BlickHoch
	msgbox Funkhoehe_Text_Klipp1, MSGBOX_DEFAULT
	call Funkhoehe_EventScript_LaprasGeben
	goto_if_unset FLAG_LAPRAS_GELIEHEN, Funkhoehe_EventScript_KlippEnde
	call Funkhoehe_EventScript_Schnur
Funkhoehe_EventScript_KlippEnde:
	setobjectxyperm LOCALID_FUNK_KLIPP, 5, 15
	setobjectmovementtype LOCALID_FUNK_KLIPP, MOVEMENT_TYPE_FACE_LEFT
	release
	end

@ LAPRAS ins Team (oder in den PC); Team und PC voll: KLIPP wartet
Funkhoehe_EventScript_LaprasGeben:
	special LeihLapras_Geben
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Funkhoehe_EventScript_KeinPlatz
	copyvar VAR_0x8007, VAR_RESULT
	setvar VAR_TEMP_TRANSFERRED_SPECIES, SPECIES_LAPRAS
	setflag FLAG_LAPRAS_GELIEHEN
	removeobject LOCALID_FUNK_LAPRAS
	setflag FLAG_LAPRAS_FIGUR_WEG
	playfanfare MUS_OBTAIN_ITEM
	message Funkhoehe_Text_LaprasErhalten
	waitmessage
	waitfanfare
	call_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Common_EventScript_TransferredToPC
	call_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Funkhoehe_EventScript_LaprasImPC
	msgbox Funkhoehe_Text_Klipp2, MSGBOX_DEFAULT
	return

Funkhoehe_EventScript_LaprasImPC:
	msgbox Funkhoehe_Text_LaprasImPC, MSGBOX_DEFAULT
	return

Funkhoehe_EventScript_KeinPlatz:
	msgbox Funkhoehe_Text_KeinPlatz, MSGBOX_DEFAULT
	return

Funkhoehe_EventScript_Schnur:
	giveitem ITEM_LINKING_CORD
	msgbox Funkhoehe_Text_Schnur, MSGBOX_DEFAULT
	return

Funkhoehe_EventScript_Klipp::
	lock
	faceplayer
	call Medaillon_EventScript_Nachreichen   @ v2.5.12: aeltere Spielstaende
	goto_if_set FLAG_LAPRAS_GELIEHEN, Funkhoehe_EventScript_KlippDanach
	msgbox Funkhoehe_Text_KlippNochmal, MSGBOX_DEFAULT
	call Funkhoehe_EventScript_LaprasGeben
	call_if_set FLAG_LAPRAS_GELIEHEN, Funkhoehe_EventScript_Schnur
	release
	end

Funkhoehe_EventScript_KlippDanach:
	goto_if_eq VAR_LAPRAS_WAHL, 1, Funkhoehe_EventScript_KlippLaprasBehalten
	goto_if_eq VAR_LAPRAS_WAHL, 2, Funkhoehe_EventScript_KlippLaprasZurueck
	special LeihLapras_PruefeTeam
	goto_if_eq VAR_RESULT, FALSE, Funkhoehe_EventScript_KlippOhneLapras
	msgbox Funkhoehe_Text_KlippDanach, MSGBOX_DEFAULT
	release
	end

@ v2.7: nach der Frage im Kirchturm von RUNGHOLT
Funkhoehe_EventScript_KlippLaprasBehalten:
	msgbox Funkhoehe_Text_KlippLaprasBehalten, MSGBOX_DEFAULT
	release
	end

Funkhoehe_EventScript_KlippLaprasZurueck:
	msgbox Funkhoehe_Text_KlippLaprasZurueck, MSGBOX_DEFAULT
	release
	end

Funkhoehe_EventScript_KlippOhneLapras:
	msgbox Funkhoehe_Text_KlippOhneLapras, MSGBOX_DEFAULT
	release
	end

Funkhoehe_EventScript_Landestelle::
	msgbox Funkhoehe_Text_Landestelle, MSGBOX_SIGN
	end

Funkhoehe_EventScript_BlickRunter:
	applymovement LOCALID_PLAYER, Common_Movement_FaceDown
	waitmovement 0
	return

Funkhoehe_EventScript_BlickHoch:
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	return

Funkhoehe_EventScript_BlickLinks:
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	return

Funkhoehe_EventScript_BlickRechts:
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	return

Funkhoehe_Movement_KlippKommt:
	walk_up
	walk_up
	step_end

Funkhoehe_Text_KlippLaprasBehalten:
	.string "KLIPP: Und? Wie geht es\n"
	.string "deinem LAPRAS?\p"
	.string "Es hat dich ausgesucht. Das\n"
	.string "passiert nicht oft.$"

Funkhoehe_Text_KlippLaprasZurueck:
	.string "KLIPP: Mein LAPRAS ist gut\n"
	.string "heimgekommen.\p"
	.string "Manchmal schaut es aufs Meer\n"
	.string "hinaus. Ich glaube, es\l"
	.string "vermisst dich.$"

Funkhoehe_Text_KlippFunk1:
	.string "Der Empfänger piept schon\n"
	.string "wieder.\p"
	.string "ILKA: Das ist KLIPP! Ich stell\n"
	.string "ihn laut.$"

Funkhoehe_Text_KlippFunk2:
	.string "KLIPP: …hört ihr mich?\n"
	.string "Hier KLIPP aus ANKERBRÜCK.\p"
	.string "ILKA hat mir alles erzählt.\n"
	.string "Das grüne Licht, das LANTURN.\p"
	.string "Ein LANTURN leuchtet nicht\n"
	.string "von allein im Takt. Jemand\l"
	.string "hält es. Auf einem Boot.$"

Funkhoehe_Text_KlippFunk3:
	.string "KLIPP: Und wer ein Boot\n"
	.string "sucht, muss aufs Wasser.\p"
	.string "Bleib, wo du bist. Ich komme\n"
	.string "rauf. Auf dem Seeweg.$"

Funkhoehe_Text_KlippWenigSpaeter:
	.string "Wenig später legt unten in\n"
	.string "der Bucht ein LAPRAS an.$"

Funkhoehe_Text_Klipp1:
	.string "KLIPP: Da bist du ja!\n"
	.string "Und schon vier ORDEN.\p"
	.string "Dein Vater wäre stolz auf\n"
	.string "dich. Ganz bestimmt.\p"
	.string "Hör zu. Unten in der Bucht\n"
	.string "wartet mein LAPRAS.\p"
	.string "Es trägt mich seit vielen\n"
	.string "Jahren übers Wasser. Es\l"
	.string "kennt jede Strömung hier.\p"
	.string "Ich leih es dir. Nur dir.$"

Funkhoehe_Text_LaprasErhalten:
	.string "{PLAYER} leiht sich KLIPPs\n"
	.string "LAPRAS!$"

Funkhoehe_Text_LaprasImPC:
	.string "KLIPP: Dein Team ist voll?\n"
	.string "Dann hol es dir im CENTER\l"
	.string "aus dem PC. Ohne LAPRAS im\l"
	.string "Team kommst du nicht weit.$"

Funkhoehe_Text_KeinPlatz:
	.string "KLIPP: Kein Platz im Team und\n"
	.string "keiner im PC? Na so was.\p"
	.string "Mach Platz und sprich mich\n"
	.string "an. Ich warte unten an der\l"
	.string "LANDESTELLE.$"

Funkhoehe_Text_Klipp2:
	.string "KLIPP: Solange es bei dir im\n"
	.string "Team ist, trägt es dich. Mit\l"
	.string "SURFER, wie früher mich.\p"
	.string "Unten links am Weg, neben dem\n"
	.string "CENTER, ist die LANDESTELLE.\p"
	.string "Von da aus nach Norden, immer\n"
	.string "an der Steilküste entlang.\l"
	.string "Dann kommt WATTENHAVEN.$"

Funkhoehe_Text_Schnur:
	.string "KLIPP: Und das hier. Lag bei\n"
	.string "mir im Labor herum.\p"
	.string "Manche POKéMON entwickeln sich\n"
	.string "nur damit. Früher hat man\l"
	.string "sie dafür getauscht.\p"
	.string "Und bring mir mein LAPRAS\n"
	.string "heil zurück, ja?$"

Funkhoehe_Text_KlippNochmal:
	.string "KLIPP: Hast du jetzt Platz?\n"
	.string "Dann nimm mein LAPRAS.$"

Funkhoehe_Text_KlippDanach:
	.string "KLIPP: Nach Norden, an der\n"
	.string "Steilküste entlang.\p"
	.string "Halt dich von den Strudeln\n"
	.string "fern. Und von Booten mit\l"
	.string "grünem Licht.$"

Funkhoehe_Text_KlippOhneLapras:
	.string "KLIPP: Wo ist mein LAPRAS?\n"
	.string "Im PC? Hol es lieber raus.\p"
	.string "Ohne LAPRAS im Team trägt\n"
	.string "dich hier keiner übers Meer.$"

Funkhoehe_Text_Landestelle:
	.string "LANDESTELLE\n"
	.string "Norden: Seeweg, WATTENHAVEN$"

Funkhoehe_Text_IlkaSeeweg:
	.string "ILKA: KLIPP und sein LAPRAS.\n"
	.string "Die zwei sind älter als mein\l"
	.string "Funkmast.\p"
	.string "Ich bleib am Empfänger. Wenn\n"
	.string "das LANTURN wieder leuchtet,\l"
	.string "funk ich dich an.$"
