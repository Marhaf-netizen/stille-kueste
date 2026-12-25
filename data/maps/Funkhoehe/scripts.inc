@ Funkhöhe – Station auf der Klippe (v2.2), Akt 2 Szene 1
@ VAR_UNUSED_0x404E: 35 = in der Funkhöhe angekommen, 36 = ILKA hat das Funkgerät gehört und die
@                    Stimme kopiert, sie ist in der Station verschwunden (Tür bis v2.3 zu).
@ FLAG_UNUSED_0x043 = ILKA vor der Station versteckt (ab Stand 36; ON_TRANSITION).
@ Die Stationstür (11,7) ist die Tür des Wetterinstituts (Metatile 0x2CA, aus gen_funkhoehe.py); bis v2.3
@ legt ON_LOAD Kollision darauf, das bg-Event dort sagt, dass ILKA drinnen ihre Bänder hört.
@ Für v2.3: Warp auf (11,7) eintragen und die Kollision in ON_LOAD erst ab dem neuen Stand weglassen.

Funkhoehe_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Funkhoehe_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Funkhoehe_OnResume
	map_script MAP_SCRIPT_ON_LOAD, Funkhoehe_OnLoad
	.byte 0

Funkhoehe_OnTransition:
	call Grauwasser_EventScript_SetTime
	setflag FLAG_VISITED_FORTREE_CITY
	clearflag FLAG_UNUSED_0x043
	call_if_ge VAR_UNUSED_0x404E, 36, Funkhoehe_EventScript_IlkaDrinnen
	end

Funkhoehe_OnResume:
	call Grauwasser_EventScript_SetTime
	end

Funkhoehe_OnLoad:
	setmetatile 11, 7, 0x2CA, TRUE
	end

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

@ ---------------------------------------------------------------
@ Schilder und Tür
Funkhoehe_EventScript_StationSchild::
	msgbox Funkhoehe_Text_StationSchild, MSGBOX_SIGN
	end

Funkhoehe_EventScript_Ortsschild::
	msgbox Funkhoehe_Text_Ortsschild, MSGBOX_SIGN
	end

Funkhoehe_EventScript_Tuer::
	goto_if_ge VAR_UNUSED_0x404E, 36, Funkhoehe_EventScript_TuerIlka
	msgbox Funkhoehe_Text_TuerZu, MSGBOX_SIGN
	end
Funkhoehe_EventScript_TuerIlka:
	msgbox Funkhoehe_Text_TuerIlka, MSGBOX_SIGN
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
	.string "Tonbänder. Dann ILKAS Stimme:\p"
	.string "“Noch nicht! Ich bin am Hören!”$"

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

Funkhoehe_Text_TuerIlka:
	.string "Die Tür ist verriegelt.\p"
	.string "Hinter der Tür rattern\n"
	.string "Tonbänder. Dann ILKAS Stimme:\p"
	.string "“Noch nicht! Ich bin am Hören!”$"
