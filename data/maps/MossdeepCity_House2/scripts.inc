@ TAUCHERHAUS in WATTENHAVEN (v2.5): SMILLA (ab Stand 41, FLAG_SMILLA_HAUS_WEG) und der alte Taucher OLE.
MossdeepCity_House2_MapScripts::
	.byte 0

MossdeepCity_House2_EventScript_Smilla::
	lock
	faceplayer
	goto_if_set FLAG_EBBE, MossdeepCity_House2_EventScript_SmillaEbbe
	msgbox MossdeepCity_House2_Text_Smilla, MSGBOX_DEFAULT
	release
	end

MossdeepCity_House2_EventScript_SmillaEbbe:
	msgbox MossdeepCity_House2_Text_SmillaEbbe, MSGBOX_DEFAULT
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
