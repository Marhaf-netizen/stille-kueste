@ Haus von Wiebke in Ankerbrück (v0.8). Ihr Zettel liegt in der Nebelgrotte (Flasche).
@ FLAG_UNUSED_0x02F: gesetzt = Supertränke erhalten
SlateportCity_House_MapScripts::
	.byte 0

SlateportCity_House_EventScript_Wiebke::
	lock
	faceplayer
	goto_if_set FLAG_UNUSED_0x02F, SlateportCity_House_EventScript_WiebkeAfter
	msgbox SlateportCity_House_Text_Wiebke1, MSGBOX_DEFAULT
	msgbox SlateportCity_House_Text_Bottle, MSGBOX_DEFAULT
	closemessage
	delay 40
	msgbox SlateportCity_House_Text_Wiebke2, MSGBOX_DEFAULT
	giveitem ITEM_SUPER_POTION, 2
	goto_if_eq VAR_RESULT, FALSE, SlateportCity_House_EventScript_End
	setflag FLAG_UNUSED_0x02F
SlateportCity_House_EventScript_WiebkeAfter:
	msgbox SlateportCity_House_Text_Wiebke3, MSGBOX_DEFAULT
SlateportCity_House_EventScript_End:
	release
	end

SlateportCity_House_EventScript_Girl::
	msgbox SlateportCity_House_Text_Girl, MSGBOX_NPC
	end

SlateportCity_House_Text_Wiebke1:
	.string "WIEBKE: Mein Mann TJARK ist im\n"
	.string "Frühjahr hinausgefahren.\p"
	.string "Ich habe der TIEFE meinen Ring\n"
	.string "gegeben. Damit er heimkommt.\p"
	.string "Danach wollten sie mehr.\n"
	.string "Sie wollen immer mehr.$"

SlateportCity_House_Text_Bottle:
	.string "Du erzählst ihr von der Grotte.\p"
	.string "Von den Kerzen, den Schalen und\n"
	.string "der Flasche mit dem Zettel.$"

SlateportCity_House_Text_Wiebke2:
	.string "WIEBKE: Er liegt noch da?\p"
	.string "Das Meer hat ihn gar nicht\n"
	.string "genommen…\p"
	.string "Dann haben sie mich belogen.\p"
	.string "Nimm das hier. Es war für\n"
	.string "TJARK. Du brauchst es jetzt.$"

SlateportCity_House_Text_Wiebke3:
	.string "WIEBKE: Ich gehe nicht mehr zu\n"
	.string "den Klippen. Nie wieder.$"

SlateportCity_House_Text_Girl:
	.string "Papa hat gesagt, er findet\n"
	.string "immer heim, wenn der Turm\l"
	.string "leuchtet.\p"
	.string "Der Turm leuchtet doch.$"
