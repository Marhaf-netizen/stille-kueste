@ TAUCHERHAUS in WATTENHAVEN (v2.5): SMILLA (ab Stand 41, FLAG_SMILLA_HAUS_WEG) und der alte Taucher OLE.
@ v2.5.1: KLIPP funkt beim ersten Gespräch, SMILLA gibt den SCHRIFTLESER (FLAG_SCHRIFTLESER).
@ v2.5.13.5: Danach gibt SMILLA ihr altes ITEMRADAR (FLAG_ITEMRADAR); ältere Spielstände mit SCHRIFTLESER
@ bekommen es beim nächsten Gespräch.
MossdeepCity_House2_MapScripts::
	.byte 0

MossdeepCity_House2_EventScript_Smilla::
	lock
	faceplayer
	goto_if_unset FLAG_SCHRIFTLESER, MossdeepCity_House2_EventScript_SmillaFunk
	goto_if_unset FLAG_ITEMRADAR, MossdeepCity_House2_EventScript_RadarSpaeter
	goto_if_eq VAR_UNUSED_0x404E, 41, MossdeepCity_House2_EventScript_SmillaFurt
	goto_if_set FLAG_EBBE, MossdeepCity_House2_EventScript_SmillaEbbe
	msgbox MossdeepCity_House2_Text_SmillaDanach, MSGBOX_DEFAULT
	release
	end

@ v2.5.1: Beim ersten Gespräch meldet sich KLIPP über SMILLAs Funkgerät; mit dem Postboot kam der SCHRIFTLESER
MossdeepCity_House2_EventScript_SmillaFunk:
	msgbox MossdeepCity_House2_Text_Smilla, MSGBOX_DEFAULT
	closemessage
	playse SE_POKENAV_CALL
	delay 30
	playse SE_POKENAV_CALL
	waitse
	msgbox MossdeepCity_House2_Text_Funk, MSGBOX_DEFAULT
	giveitem ITEM_SCHRIFTLESER
	setflag FLAG_SCHRIFTLESER
	msgbox MossdeepCity_House2_Text_NachFunk, MSGBOX_DEFAULT
	call MossdeepCity_House2_EventScript_Radar
	release
	end

@ v2.5.13.5: ITEMRADAR
MossdeepCity_House2_EventScript_RadarSpaeter:
	msgbox MossdeepCity_House2_Text_RadarSpaeter, MSGBOX_DEFAULT
	call MossdeepCity_House2_EventScript_Radar
	release
	end

MossdeepCity_House2_EventScript_Radar:
	msgbox MossdeepCity_House2_Text_Radar, MSGBOX_DEFAULT
	giveitem ITEM_DOWSING_MACHINE
	goto_if_eq VAR_RESULT, FALSE, MossdeepCity_House2_EventScript_RadarVoll
	setflag FLAG_ITEMRADAR
	msgbox MossdeepCity_House2_Text_RadarDanach, MSGBOX_DEFAULT
MossdeepCity_House2_EventScript_RadarVoll:
	return

@ v2.6: SMILLA kennt die Furt nach RUNGHOLT und geht voraus (Stand 42)
MossdeepCity_House2_EventScript_SmillaFurt:
	msgbox MossdeepCity_House2_Text_SmillaFurt, MSGBOX_DEFAULT
	closemessage
	setvar VAR_UNUSED_0x404E, 42
	setflag FLAG_SMILLA_HAUS_WEG
	fadescreen FADE_TO_BLACK
	playse SE_EXIT
	removeobject LOCALID_TAUCHER_SMILLA
	fadescreen FADE_FROM_BLACK
	release
	end

MossdeepCity_House2_EventScript_SmillaEbbe:
	msgbox MossdeepCity_House2_Text_SmillaEbbe, MSGBOX_DEFAULT
	release
	end

MossdeepCity_House2_EventScript_Ole::
	msgbox MossdeepCity_House2_Text_Ole, MSGBOX_NPC
	end

MossdeepCity_House2_Text_SmillaFurt:
	.string "SMILLA: Ich hab nachgedacht.\p"
	.string "Alle drei Taucher wollten\n"
	.string "nach RUNGHOLT. Und keiner ist\l"
	.string "zurückgekommen.\p"
	.string "Bei Ebbe gibt es im Westen\n"
	.string "eine Furt durch den tiefen\l"
	.string "Priel. Kaum jemand kennt sie.\p"
	.string "Allein geh ich da nicht hin.\n"
	.string "Aber mit dir.\p"
	.string "Stell die GEZEITENUHR auf\n"
	.string "Ebbe und lauf im Watt ganz\l"
	.string "nach Westen. Ich komm nach.$"

MossdeepCity_House2_Text_Smilla:
	.string "SMILLA: Da bist du ja.\p"
	.string "Hier hingen einmal vier\n"
	.string "Taucherhelme. Jetzt ist nur\l"
	.string "noch meiner da.\p"
	.string "Die anderen sind mit ihren\n"
	.string "Tauchern verschwunden.\p"
	.string "Wer nimmt seinen Helm mit,\n"
	.string "wenn er einfach ertrinkt?$"

MossdeepCity_House2_Text_SmillaEbbe:
	.string "SMILLA: Das Watt ist trocken.\p"
	.string "Lauf nicht zu weit raus.\n"
	.string "Die Flut kommt schneller,\l"
	.string "als man denkt.$"

MossdeepCity_House2_Text_Ole:
	.string "OLE: Ich hab vierzig Jahre\n"
	.string "im Watt getaucht.\p"
	.string "Bei ganz stiller See hörst du\n"
	.string "unten die Glocken von\l"
	.string "RUNGHOLT.\p"
	.string "Früher hab ich das für\n"
	.string "Seemannsgarn gehalten.$"

MossdeepCity_House2_Text_Funk:
	.string "Es knackt im Funkgerät auf\n"
	.string "dem Tisch.\p"
	.string "KLIPP: Hallo? SMILLA? Ist\n"
	.string "{PLAYER} schon da?\p"
	.string "{PLAYER}! Hör zu. In den\n"
	.string "WANDERDÜNEN östlich der Stadt\l"
	.string "liegt eine alte Ruine.\p"
	.string "Die Tafeln dort sind in der\n"
	.string "SCHRIFT DER ALTEN. Lauter\l"
	.string "Punkte im Stein.\p"
	.string "Ich studiere sie seit Jahren.\n"
	.string "Für deinen POKéDEX habe ich\l"
	.string "ein Zusatzgerät gebaut.\p"
	.string "Es kam heute mit dem\n"
	.string "Postboot. SMILLA hat es.\p"
	.string "SMILLA: Stimmt, das Päckchen!\n"
	.string "Hier, das ist für dich.$"

MossdeepCity_House2_Text_NachFunk:
	.string "KLIPP: Der SCHRIFTLESER\n"
	.string "übersetzt die Punkte.\p"
	.string "Erzähl mir, was da steht!\n"
	.string "KLIPP, Ende.\p"
	.string "SMILLA: Am Weg in die DÜNEN\n"
	.string "steht übrigens MAIK. Der lässt\l"
	.string "keinen durch. Viel Glück.$"

MossdeepCity_House2_Text_SmillaDanach:
	.string "SMILLA: Warst du schon in\n"
	.string "der Ruine in den DÜNEN?\p"
	.string "Ich frage mich, was die\n"
	.string "Alten über RUNGHOLT wussten.$"

MossdeepCity_House2_Text_RadarSpaeter:
	.string "SMILLA: Warte mal, eins hab\n"
	.string "ich dir noch gar nicht\l"
	.string "gegeben.$"

MossdeepCity_House2_Text_Radar:
	.string "SMILLA: Und nimm das hier.\n"
	.string "Mein altes ITEMRADAR.\p"
	.string "Damit haben wir im Watt nach\n"
	.string "verlorenem Zeug gesucht.\l"
	.string "Unter mir taucht keiner mehr.$"

MossdeepCity_House2_Text_RadarDanach:
	.string "SMILLA: Der Sand in den DÜNEN\n"
	.string "verschluckt alles. Wenn es\l"
	.string "piept, lohnt sich das Suchen.\p"
	.string "Leg es auf SELECT, dann hast\n"
	.string "du es schneller zur Hand.$"
