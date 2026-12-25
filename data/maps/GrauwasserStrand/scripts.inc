GrauwasserStrand_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, GrauwasserStrand_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, GrauwasserStrand_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, GrauwasserStrand_OnTransition
	.byte 0

@ Tageszeit folgt der Story (siehe Grauwasser)
GrauwasserStrand_OnTransition:
	call Grauwasser_EventScript_SetTime
	end

GrauwasserStrand_EventScript_Marin::
	lockall
	playbgm MUS_ENCOUNTER_BRENDAN, FALSE
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	msgbox GrauwasserStrand_Text_Marin1, MSGBOX_DEFAULT
	applymovement LOCALID_STRAND_MARIN, Common_Movement_FaceRight
	waitmovement 0
	playse SE_PIN
	applymovement LOCALID_STRAND_MARIN, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox GrauwasserStrand_Text_Marin2, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_WALLY_MAUVILLE, GrauwasserStrand_Text_MarinDefeat
	msgbox GrauwasserStrand_Text_Marin3, MSGBOX_DEFAULT
	applymovement LOCALID_STRAND_MARIN, GrauwasserStrand_Movement_MarinLeave
	waitmovement 0
	removeobject LOCALID_STRAND_MARIN
	setflag FLAG_UNUSED_0x020
	setvar VAR_UNUSED_0x404E, 1
	savebgm MUS_DUMMY
	fadedefaultbgm
	msgbox GrauwasserStrand_Text_Sunset, MSGBOX_DEFAULT
	closemessage
	delay 30
	call Grauwasser_EventScript_SetTime
	setflag FLAG_UNUSED_0x022
	clearflag FLAG_UNUSED_0x021
	delay 60
	msgbox GrauwasserStrand_Text_Evening, MSGBOX_DEFAULT
	releaseall
	end

GrauwasserStrand_Movement_MarinLeave:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

GrauwasserStrand_Movement_Unused:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	step_end

GrauwasserStrand_EventScript_Fisher::
	msgbox GrauwasserStrand_Text_Fisher, MSGBOX_NPC
	end

GrauwasserStrand_Text_Marin1:
	.string "MARIN: …\p"
	.string "Das Wasser ist so ruhig heute.\n"
	.string "Als ob es auf etwas wartet.$"

GrauwasserStrand_Text_Marin2:
	.string "MARIN: {PLAYER}. Du bist es.\p"
	.string "Hier haben sie es gefunden.\n"
	.string "Das KRABBY. Genau hier im Sand.\p"
	.string "Mein Onkel war auch auf dem Boot.\n"
	.string "Wusstest du das?\p"
	.string "Die Leute in den grauen Kutten…\n"
	.string "Sie nennen sich DIE TIEFE.\p"
	.string "Sie sagen, das Meer gibt zurück,\n"
	.string "was man ihm opfert.\p"
	.string "Ich weiß, wie das klingt.\n"
	.string "Aber was, wenn sie recht haben?\p"
	.string "Was, wenn er noch da unten\n"
	.string "ist und auf uns wartet? Und\l"
	.string "keiner holt ihn?\p"
	.string "…Vergiss es.\n"
	.string "Zeig mir lieber, ob KRABBY schon\l"
	.string "auf dich hört!$"

GrauwasserStrand_Text_MarinDefeat:
	.string "Hm. Es hört wirklich auf dich.$"

GrauwasserStrand_Text_Marin3:
	.string "MARIN: Heute Abend ist ihre\n"
	.string "Versammlung. Oben an den Klippen.\p"
	.string "Ich geh nur hin, um zuzuhören.\n"
	.string "Mehr nicht.\p"
	.string "Sag deiner Mutter nichts, okay?$"

GrauwasserStrand_Text_Sunset:
	.string "Lange steht {PLAYER} noch am\n"
	.string "Strand und schaut aufs Meer.$"

GrauwasserStrand_Text_Evening:
	.string "Die Sonne sinkt. Es wird Abend.\n"
	.string "Zeit, nach Hause zu gehen.$"

GrauwasserStrand_Text_Fisher:
	.string "Seit drei Wochen beißt kein\n"
	.string "einziger Fisch mehr an.\p"
	.string "Und nachts… da singt das Wasser.\n"
	.string "Ich schwör's dir.$"
