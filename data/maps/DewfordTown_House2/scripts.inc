DewfordTown_House2_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, DewfordTown_House2_OnFrame
	.byte 0

DewfordTown_House2_OnFrame:
	map_script_2 VAR_DEWFORD_TOWN_STATE, 2, DewfordTown_House2_EventScript_Runter
	map_script_2 VAR_DEWFORD_TOWN_STATE, 0, DewfordTown_House2_EventScript_Opening
	.2byte 0

@ v2.5.10: Der Spieler kommt nach der Radio-Weckszene die Treppe herunter (7,2)
@ und geht zur Mutter (6,5), die am Tisch sitzt.
DewfordTown_House2_EventScript_Runter::
	lockall
	delay 20
	applymovement LOCALID_PLAYER, DewfordTown_House2_Movement_ZurMutter
	waitmovement 0
	applymovement 1, Common_Movement_FaceUp
	waitmovement 0
	goto DewfordTown_House2_EventScript_Gespraech

DewfordTown_House2_Movement_ZurMutter:
	walk_down
	walk_left
	walk_down
	face_down
	step_end

DewfordTown_House2_EventScript_Opening::
	lockall
	delay 20
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
DewfordTown_House2_EventScript_Gespraech::
	msgbox DewfordTown_House2_Text_Opening1, MSGBOX_DEFAULT
	playse SE_PIN
	msgbox DewfordTown_House2_Text_Opening2, MSGBOX_DEFAULT
	givemon SPECIES_KRABBY_KERBE, 5   @ v2.3.17: Form mit Kerbe
	special VaterMon_Markiere   @ v2.3.15: Merkmal für das POKéMON des Vaters
	setflag FLAG_SYS_POKEMON_GET
	playfanfare MUS_OBTAIN_ITEM
	message DewfordTown_House2_Text_ReceivedMon
	waitmessage
	waitfanfare
	msgbox DewfordTown_House2_Text_Opening3, MSGBOX_DEFAULT
	giveitem ITEM_POKE_BALL, 5
	giveitem ITEM_POTION, 3
	setrespawn HEAL_LOCATION_DEWFORD_TOWN
	setvar VAR_DEWFORD_TOWN_STATE, 1
	applymovement 1, Common_Movement_FaceLeft
	waitmovement 0
	releaseall
	end

DewfordTown_House2_EventScript_Mom::
	msgbox DewfordTown_House2_Text_Mom, MSGBOX_NPC
	end

DewfordTown_House2_Text_Opening1:
	.string "MUTTER: {PLAYER}…\n"
	.string "Du hast wieder kaum geschlafen.\p"
	.string "Es ist jetzt drei Wochen her.\n"
	.string "Sein Boot ist nie zurückgekommen.\p"
	.string "Heute früh haben die anderen\n"
	.string "Fischer etwas am Strand gefunden.$"

DewfordTown_House2_Text_Opening2:
	.string "Es ist sein POKéMON.\n"
	.string "Allein. Ohne ihn.\p"
	.string "Es will nicht von mir fressen.\n"
	.string "Es wartet immer nur an der Tür.\p"
	.string "Ich glaube, es sucht dich.$"

DewfordTown_House2_Text_ReceivedMon:
	.string "Das KRABBY deines Vaters\n"
	.string "schließt sich {PLAYER} an!$"

DewfordTown_House2_Text_Opening3:
	.string "Nimm das hier auch mit.\n"
	.string "Dein Vater hätte es so gewollt.$"

DewfordTown_House2_Text_Mom:
	.string "MUTTER: Geh nicht zu nah ans\n"
	.string "Wasser, {PLAYER}.\p"
	.string "Und halt dich fern von den Leuten\n"
	.string "in den grauen Kutten.$"
