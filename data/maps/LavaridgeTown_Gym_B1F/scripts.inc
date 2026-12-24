@ Pfannenkeller unter dem Siedehaus (v1.9), Layout B1F der Arena von Bad Lavastadt.
@ MOMME = TRAINER_JACE, TAMME = TRAINER_KEEGAN, beide im warmen Salz vergraben.

LavaridgeTown_Gym_B1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Pfannenkeller_OnTransition
	.byte 0

Pfannenkeller_OnTransition:
	goto_if_defeated TRAINER_JACE, Pfannenkeller_OnTransition_Tamme
	setobjectmovementtype LOCALID_JACE, MOVEMENT_TYPE_BURIED
Pfannenkeller_OnTransition_Tamme:
	goto_if_defeated TRAINER_KEEGAN, Pfannenkeller_OnTransition_Ende
	setobjectmovementtype LOCALID_KEEGAN, MOVEMENT_TYPE_BURIED
Pfannenkeller_OnTransition_Ende:
	end

Pfannenkeller_EventScript_Momme::
	trainerbattle_single TRAINER_JACE, Pfannenkeller_Text_Momme, Pfannenkeller_Text_MommeSieg
	goto Zufall_EventScript_SiedeMomme
	end

Pfannenkeller_EventScript_Tamme::
	trainerbattle_single TRAINER_KEEGAN, Pfannenkeller_Text_Tamme, Pfannenkeller_Text_TammeSieg
	goto Zufall_EventScript_SiedeTamme
	end

Pfannenkeller_Text_Momme:
	.string "Hier unten ist es heiß wie in\n"
	.string "der Hölle. Und still. Bis einer\l"
	.string "wie du runterplumpst!$"

Pfannenkeller_Text_MommeSieg:
	.string "Puh. Ich brauch Wasser.$"

Pfannenkeller_Text_MommeDanach:
	.string "Stell dich aufs Ventil. Der\n"
	.string "Dampf schießt dich hoch, ganz\l"
	.string "genau an dieselbe Stelle oben.$"

Pfannenkeller_Text_Tamme:
	.string "Du bist weit gekommen. Aber an\n"
	.string "mir kommst du nicht vorbei!$"

Pfannenkeller_Text_TammeSieg:
	.string "Na gut. Du kommst vorbei.$"

Pfannenkeller_Text_TammeDanach:
	.string "Das letzte Ventil da hinten\n"
	.string "bläst direkt in die Kammer vom\l"
	.string "Meister.\p"
	.string "Er wartet schon. Glaub ich.$"
