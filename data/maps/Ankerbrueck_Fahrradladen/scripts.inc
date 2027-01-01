@ v2.5.20: FAHRRADLADEN von ROLF in ANKERBRÜCK (Tür (5,22) am Kai), Layout des Radladens aus Malvenfroh.
@ Vermisstenauftrag SCHWALBINI (VAR_AUFTRAG_SCHWALBINI, siehe data/scripts/vermisst.inc): Ab Orden 2
@ erzählt ROLF von FLITZ; ist FLITZ heim (Stand 2), schenkt er das FAHRRAD (ITEM_BICYCLE) und es gilt Stand 3.
@ FLITZ sitzt ab Stand 2 im Laden (FLAG_VERMISST_SCHWALBINI_HEIM, über Vermisst_Figuren).

Ankerbrueck_Fahrradladen_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Fahrradladen_OnTransition
	.byte 0

Fahrradladen_OnTransition:
	special Vermisst_Figuren
	end

Fahrradladen_EventScript_Rolf::
	lock
	faceplayer
	goto_if_ge VAR_AUFTRAG_SCHWALBINI, 3, Fahrradladen_EventScript_RolfDanach
	goto_if_eq VAR_AUFTRAG_SCHWALBINI, 2, Fahrradladen_EventScript_RolfLohn
	goto_if_eq VAR_AUFTRAG_SCHWALBINI, 1, Fahrradladen_EventScript_RolfZettel
	goto_if_unset FLAG_BADGE02_GET, Fahrradladen_EventScript_RolfFrueh
	msgbox Fahrradladen_Text_RolfBitte, MSGBOX_DEFAULT
	release
	end

Fahrradladen_EventScript_RolfFrueh:
	msgbox Fahrradladen_Text_RolfFrueh, MSGBOX_DEFAULT
	release
	end

Fahrradladen_EventScript_RolfZettel:
	msgbox Fahrradladen_Text_RolfZettel, MSGBOX_DEFAULT
	release
	end

Fahrradladen_EventScript_RolfLohn:
	msgbox Fahrradladen_Text_RolfDanke, MSGBOX_DEFAULT
	giveitem ITEM_BICYCLE
	goto_if_eq VAR_RESULT, FALSE, Fahrradladen_EventScript_RolfVoll
	removeitem ITEM_ZETTEL_SCHWALBINI
	setvar VAR_AUFTRAG_SCHWALBINI, 3
	msgbox Fahrradladen_Text_RolfErklaert, MSGBOX_DEFAULT
	release
	end

Fahrradladen_EventScript_RolfVoll:
	msgbox Fahrradladen_Text_RolfVoll, MSGBOX_DEFAULT
	release
	end

Fahrradladen_EventScript_RolfDanach:
	msgbox Fahrradladen_Text_RolfDanach, MSGBOX_DEFAULT
	release
	end

Fahrradladen_EventScript_Flitz::
	lock
	playmoncry SPECIES_TAILLOW, CRY_MODE_NORMAL
	msgbox Fahrradladen_Text_Flitz, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Fahrradladen_EventScript_Regal::
	msgbox Fahrradladen_Text_Regal, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------
Fahrradladen_Text_RolfFrueh:
	.string "ROLF: Moin! Fahrräder gibt es\n"
	.string "im Moment nur auf Bestellung.\p"
	.string "Seit die Fähren nicht mehr\n"
	.string "fahren, kommt keine Lieferung.\l"
	.string "Tut mir leid.$"

Fahrradladen_Text_RolfBitte:
	.string "ROLF: Moin … Entschuldige, ich\n"
	.string "bin gerade nicht bei der Sache.\p"
	.string "Mein SCHWALBINI FLITZ ist mir\n"
	.string "weggeflogen. Bei einer\l"
	.string "Probefahrt über den DEICHWEG.\p"
	.string "Er fliegt sonst immer neben\n"
	.string "dem Rad her. Diesmal nicht.\p"
	.string "Ich hab einen Zettel ans\n"
	.string "VERMISSTENBRETT im FUNKRAUM\l"
	.string "gehängt. Vielleicht siehst du\l"
	.string "ihn ja irgendwo.$"

Fahrradladen_Text_RolfZettel:
	.string "ROLF: Du hast meinen Zettel?\n"
	.string "Danke.\p"
	.string "FLITZ hat eine rote Kehle und\n"
	.string "einen Ring am Bein.\p"
	.string "Er ist Richtung Osten, in den\n"
	.string "Wald. Ruf ihn beim Namen, dann\l"
	.string "kommt er schon.$"

Fahrradladen_Text_RolfDanke:
	.string "ROLF: FLITZ ist wieder da!\n"
	.string "Er saß heute früh auf dem\l"
	.string "Fenstersims, als wäre nichts.\p"
	.string "Das warst du, oder? Danke!\p"
	.string "Hier, das ist das letzte Rad,\n"
	.string "das ich noch habe. Nimm es.$"

Fahrradladen_Text_RolfErklaert:
	.string "ROLF: Das FAHRRAD findest du\n"
	.string "bei den wichtigen Items.\p"
	.string "Draußen aufsteigen, drinnen\n"
	.string "bitte schieben. Gute Fahrt!$"

Fahrradladen_Text_RolfVoll:
	.string "ROLF: Dein Beutel ist voll?\n"
	.string "Dann komm später wieder.$"

Fahrradladen_Text_RolfDanach:
	.string "ROLF: Wie fährt es sich?\n"
	.string "Auf dem Deich hat man immer\l"
	.string "Gegenwind. Immer.\p"
	.string "FLITZ fliegt jetzt wieder\n"
	.string "neben mir her.$"

Fahrradladen_Text_Flitz:
	.string "FLITZ: Tschilp!$"

Fahrradladen_Text_Regal:
	.string "Werkzeug, Schläuche und\n"
	.string "Flickzeug. Aber keine Räder.$"
