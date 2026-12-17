DewfordTown_House1_MapScripts::
	.byte 0

@ Marins Haus (v0.5)
DewfordTown_House1_EventScript_Man::
	goto_if_ge VAR_UNUSED_0x404E, 1, DewfordTown_House1_EventScript_ManEvening
	msgbox DewfordTown_House1_Text_LotToBeSaidForLivingOnIsland, MSGBOX_NPC
	end

DewfordTown_House1_EventScript_ManEvening::
	msgbox DewfordTown_House1_Text_ManEvening, MSGBOX_NPC
	end

DewfordTown_House1_EventScript_Woman::
	goto_if_ge VAR_UNUSED_0x404E, 1, DewfordTown_House1_EventScript_WomanEvening
	msgbox DewfordTown_House1_Text_LifeGoesSlowlyOnIsland, MSGBOX_NPC
	end

DewfordTown_House1_EventScript_WomanEvening::
	msgbox DewfordTown_House1_Text_WomanEvening, MSGBOX_NPC
	end

DewfordTown_House1_EventScript_Zigzagoon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_ZIGZAGOON, CRY_MODE_NORMAL
	msgbox DewfordTown_House1_Text_Zigzagoon, MSGBOX_DEFAULT
	waitmoncry
	release
	end

DewfordTown_House1_Text_LotToBeSaidForLivingOnIsland:
	.string "Mein Bruder ist mit deinem\n"
	.string "Vater rausgefahren.\p"
	.string "Marins Onkel. Ich hätte\n"
	.string "mitfahren sollen.$"

DewfordTown_House1_Text_ManEvening:
	.string "Diese Kutten versprechen den\n"
	.string "Leuten, was sie hören wollen.\p"
	.string "Und Marin hört ihnen zu.$"

DewfordTown_House1_Text_LifeGoesSlowlyOnIsland:
	.string "MARINS MUTTER: Marin ist wieder\n"
	.string "unten am Strand.\p"
	.string "Jeden Tag steht er dort, wo sie\n"
	.string "das KRABBY gefunden haben.$"

DewfordTown_House1_Text_WomanEvening:
	.string "MARINS MUTTER: Marin ist nicht\n"
	.string "nach Hause gekommen.\p"
	.string "Bitte bring ihn zurück, bevor\n"
	.string "er etwas Dummes tut.$"

DewfordTown_House1_Text_Zigzagoon:
	.string "ZIGZACHS: Guguuh!$"
