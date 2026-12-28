@ Laden von WATTENHAVEN (v2.5): verkauft auch die VERBINDUNGSSCHNUR (Entwicklung ohne Tausch, v2.3.4).
MossdeepCity_Mart_MapScripts::
	.byte 0

MossdeepCity_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart MossdeepCity_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
MossdeepCity_Mart_Pokemart:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_LINKING_CORD
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_DUSK_STONE
	pokemartlistend

MossdeepCity_Mart_EventScript_Alter::
	msgbox MossdeepCity_Mart_Text_Alter, MSGBOX_NPC
	end

MossdeepCity_Mart_Text_Alter:
	.string "Die VERBINDUNGSSCHNUR kommt\n"
	.string "mit dem Schiff von weit her.\p"
	.string "Manche POKéMON entwickeln\n"
	.string "sich damit. Teuer, aber gut.$"
