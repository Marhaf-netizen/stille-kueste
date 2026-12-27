@ TAUCHERHAUS in WATTENHAVEN (v2.5): SMILLA (ab Stand 41, FLAG_SMILLA_HAUS_WEG) und der alte Taucher OLE.
MossdeepCity_House2_MapScripts::
	.byte 0

MossdeepCity_House2_EventScript_Smilla::
	lock
	faceplayer
	goto_if_unset FLAG_SCHRIFTLESER, MossdeepCity_House2_EventScript_Paket
	goto_if_set FLAG_EBBE, MossdeepCity_House2_EventScript_SmillaEbbe
	msgbox MossdeepCity_House2_Text_Smilla, MSGBOX_DEFAULT
	release
	end

MossdeepCity_House2_EventScript_SmillaEbbe:
	msgbox MossdeepCity_House2_Text_SmillaEbbe, MSGBOX_DEFAULT
	release
	end

@ v2.5.1: KLIPPs Paket mit dem SCHRIFTLESER (kam mit dem Postboot)
MossdeepCity_House2_EventScript_Paket:
	msgbox MossdeepCity_House2_Text_Paket1, MSGBOX_DEFAULT
	giveitem ITEM_SCHRIFTLESER
	setflag FLAG_SCHRIFTLESER
	msgbox MossdeepCity_House2_Text_Paket2, MSGBOX_DEFAULT
	release
	end

MossdeepCity_House2_EventScript_Ole::
	msgbox MossdeepCity_House2_Text_Ole, MSGBOX_NPC
	end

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

MossdeepCity_House2_Text_Paket1:
	.string "SMILLA: Ach, warte. Das kam\n"
	.string "heute mit dem Postboot.\p"
	.string "Für dich. Von KLIPP aus\n"
	.string "ANKERBRÜCK.$"

MossdeepCity_House2_Text_Paket2:
	.string "Im Paket liegt ein Zettel:\p"
	.string "“Das ist mein SCHRIFTLESER.\n"
	.string "Er passt an den POKéDEX\l"
	.string "deines Vaters.\p"
	.string "Östlich von WATTENHAVEN, in\n"
	.string "den WANDERDÜNEN, liegt eine\l"
	.string "alte Ruine.\p"
	.string "Auf ihren Tafeln steht die\n"
	.string "SCHRIFT DER ALTEN: Punkte\l"
	.string "im Stein.\p"
	.string "Ich habe sie jahrelang\n"
	.string "studiert. Der SCHRIFTLESER\l"
	.string "übersetzt sie für dich.\p"
	.string "Schreib mir, was dort steht.\n"
	.string "KLIPP”\p"
	.string "SMILLA: Die Ruine liegt halb\n"
	.string "im Sand. Pass auf den Sturm\l"
	.string "auf, er frisst die Wege.$"
