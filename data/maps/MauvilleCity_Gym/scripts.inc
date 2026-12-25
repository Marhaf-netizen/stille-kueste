@ Funkstation in der Funkhöhe (v2.3): Arena 4, ILKA, ELEKTRO. Layout und Schalter-Rätsel der Arena
@ von Malvenfroh (unerreichbar): Bodenschalter legen die Strombarrieren zwischen den Masten um.
@ Trainer: JONTE = TRAINER_SHAWN, MAREIKE = TRAINER_VIVIAN, FINN = TRAINER_BEN, KALLE = TRAINER_KIRK,
@ ARNE = TRAINER_ANGELO, ILKA = TRAINER_WATTSON_1 (Sprite und Bild von Roxanne).
@ Story: 36 Station offen, 37 Aufnahmen vom singenden Wasser gehört (ON_FRAME beim ersten Betreten),
@ 38 ILKA besiegt (Orden 4, FLAG_BADGE04_GET), danach draußen „Funkfeuer brennt“ (39).
@ ILKA ist hier ab FLAG_DEFEATED_MAUVILLE_GYM versteckt (sie steht dann draußen).

MauvilleCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, MauvilleCity_Gym_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Funkstation_OnFrame
	.byte 0

Funkstation_OnFrame:
	map_script_2 VAR_UNUSED_0x404E, 36, Funkstation_EventScript_Aufnahmen
	.2byte 0

MauvilleCity_Gym_OnLoad:
	goto_if_set FLAG_DEFEATED_MAUVILLE_GYM, MauvilleCity_Gym_EventScript_DeactivatePuzzle
	switch VAR_MAUVILLE_GYM_STATE
	case 0, MauvilleCity_Gym_EventScript_UpdateBarriers
	case 1, MauvilleCity_Gym_EventScript_Switch1Pressed
	case 2, MauvilleCity_Gym_EventScript_Switch2Pressed
	case 3, MauvilleCity_Gym_EventScript_Switch3Pressed
	case 4, MauvilleCity_Gym_EventScript_Switch4Pressed
	end

MauvilleCity_Gym_EventScript_UpdateBarriers::
	goto_if_set FLAG_MAUVILLE_GYM_BARRIERS_STATE, MauvilleCity_Gym_EventScript_SetAltBarriers
	end

MauvilleCity_Gym_EventScript_SetAltBarriers::
	setmetatile 3, 11, METATILE_MauvilleGym_RedBeamV1_On, TRUE
	setmetatile 3, 12, METATILE_MauvilleGym_RedBeamV2_On, TRUE
	setmetatile 3, 13, METATILE_MauvilleGym_PoleTop_On, TRUE
	setmetatile 4, 10, METATILE_MauvilleGym_RedBeamH1_On, FALSE
	setmetatile 5, 10, METATILE_MauvilleGym_RedBeamH2_On, FALSE
	setmetatile 4, 11, METATILE_MauvilleGym_RedBeamH3_On, TRUE
	setmetatile 5, 11, METATILE_MauvilleGym_RedBeamH4_On, TRUE
	setmetatile 7, 10, METATILE_MauvilleGym_RedBeamH1_On, FALSE
	setmetatile 8, 10, METATILE_MauvilleGym_RedBeamH2_On, FALSE
	setmetatile 7, 11, METATILE_MauvilleGym_RedBeamH3_On, TRUE
	setmetatile 8, 11, METATILE_MauvilleGym_RedBeamH4_On, TRUE
	setmetatile 4, 13, METATILE_MauvilleGym_GreenBeamH1_Off, FALSE
	setmetatile 5, 13, METATILE_MauvilleGym_GreenBeamH2_Off, FALSE
	setmetatile 4, 14, METATILE_MauvilleGym_GreenBeamH3_Off, FALSE
	setmetatile 5, 14, METATILE_MauvilleGym_GreenBeamH4_Off, FALSE
	setmetatile 1, 10, METATILE_MauvilleGym_GreenBeamH1_Off, FALSE
	setmetatile 2, 10, METATILE_MauvilleGym_GreenBeamH2_Off, FALSE
	setmetatile 1, 11, METATILE_MauvilleGym_GreenBeamH3_Off, FALSE
	setmetatile 2, 11, METATILE_MauvilleGym_GreenBeamH4_Off, FALSE
	setmetatile 6, 8, METATILE_MauvilleGym_PoleBottom_On, TRUE
	setmetatile 6, 9, METATILE_MauvilleGym_FloorTile, FALSE
	setmetatile 6, 10, METATILE_MauvilleGym_PoleTop_Off, FALSE
	setmetatile 4, 6, METATILE_MauvilleGym_GreenBeamH1_Off, FALSE
	setmetatile 5, 6, METATILE_MauvilleGym_GreenBeamH2_Off, FALSE
	setmetatile 4, 7, METATILE_MauvilleGym_GreenBeamH3_Off, FALSE
	setmetatile 5, 7, METATILE_MauvilleGym_GreenBeamH4_Off, FALSE
	end

MauvilleCity_Gym_EventScript_Switch1Pressed::
	setvar VAR_0x8004, 0
	special MauvilleGymPressSwitch
	goto MauvilleCity_Gym_EventScript_UpdateBarriers
	end

MauvilleCity_Gym_EventScript_Switch2Pressed::
	setvar VAR_0x8004, 1
	special MauvilleGymPressSwitch
	goto MauvilleCity_Gym_EventScript_UpdateBarriers
	end

MauvilleCity_Gym_EventScript_Switch3Pressed::
	setvar VAR_0x8004, 2
	special MauvilleGymPressSwitch
	goto MauvilleCity_Gym_EventScript_UpdateBarriers
	end

MauvilleCity_Gym_EventScript_Switch4Pressed::
	setvar VAR_0x8004, 3
	special MauvilleGymPressSwitch
	goto MauvilleCity_Gym_EventScript_UpdateBarriers
	end

MauvilleCity_Gym_EventScript_DeactivatePuzzle::
	special MauvilleGymDeactivatePuzzle
	end


MauvilleCity_Gym_EventScript_Switch1::
	lockall
	goto_if_set FLAG_DEFEATED_MAUVILLE_GYM, MauvilleCity_Gym_EventScript_SwitchDoNothing
	goto_if_eq VAR_MAUVILLE_GYM_STATE, 1, MauvilleCity_Gym_EventScript_SwitchDoNothing
	setvar VAR_MAUVILLE_GYM_STATE, 1
	setvar VAR_0x8004, 0
	goto MauvilleCity_Gym_EventScript_PressFloorSwitch
	end

MauvilleCity_Gym_EventScript_Switch2::
	lockall
	goto_if_set FLAG_DEFEATED_MAUVILLE_GYM, MauvilleCity_Gym_EventScript_SwitchDoNothing
	goto_if_eq VAR_MAUVILLE_GYM_STATE, 2, MauvilleCity_Gym_EventScript_SwitchDoNothing
	setvar VAR_MAUVILLE_GYM_STATE, 2
	setvar VAR_0x8004, 1
	goto MauvilleCity_Gym_EventScript_PressFloorSwitch
	end

MauvilleCity_Gym_EventScript_Switch3::
	lockall
	goto_if_set FLAG_DEFEATED_MAUVILLE_GYM, MauvilleCity_Gym_EventScript_SwitchDoNothing
	goto_if_eq VAR_MAUVILLE_GYM_STATE, 3, MauvilleCity_Gym_EventScript_SwitchDoNothing
	setvar VAR_MAUVILLE_GYM_STATE, 3
	setvar VAR_0x8004, 2
	goto MauvilleCity_Gym_EventScript_PressFloorSwitch
	end

MauvilleCity_Gym_EventScript_Switch4::
	lockall
	goto_if_set FLAG_DEFEATED_MAUVILLE_GYM, MauvilleCity_Gym_EventScript_SwitchDoNothing
	goto_if_eq VAR_MAUVILLE_GYM_STATE, 4, MauvilleCity_Gym_EventScript_SwitchDoNothing
	setvar VAR_MAUVILLE_GYM_STATE, 4
	setvar VAR_0x8004, 3
	goto MauvilleCity_Gym_EventScript_PressFloorSwitch
	end

MauvilleCity_Gym_EventScript_PressFloorSwitch::
	special MauvilleGymSetDefaultBarriers
	special MauvilleGymPressSwitch
	special DrawWholeMapView
	playse SE_UNLOCK
	goto_if_set FLAG_MAUVILLE_GYM_BARRIERS_STATE, MauvilleCity_Gym_EventScript_ClearBarriersAltState
	goto_if_unset FLAG_MAUVILLE_GYM_BARRIERS_STATE, MauvilleCity_Gym_EventScript_SetBarriersAltState
	releaseall
	end

MauvilleCity_Gym_EventScript_SwitchDoNothing::
	releaseall
	end

MauvilleCity_Gym_EventScript_SetBarriersAltState::
	setflag FLAG_MAUVILLE_GYM_BARRIERS_STATE
	releaseall
	end

MauvilleCity_Gym_EventScript_ClearBarriersAltState::
	clearflag FLAG_MAUVILLE_GYM_BARRIERS_STATE
	releaseall
	end

@ ---------------------------------------------------------------- Aufnahmen vom singenden Wasser
Funkstation_EventScript_Aufnahmen::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	delay 20
	msgbox Funkstation_Text_Drinnen, MSGBOX_DEFAULT
	closemessage
	playse SE_PC_ON
	waitse
	msgbox Funkstation_Text_Lautsprecher1, MSGBOX_DEFAULT
	closemessage
	delay 30
	playmoncry SPECIES_WAILORD, CRY_MODE_WEAK
	waitmoncry
	delay 40
	msgbox Funkstation_Text_Singen, MSGBOX_DEFAULT
	closemessage
	delay 60
	playmoncry SPECIES_WAILORD, CRY_MODE_WEAK
	waitmoncry
	delay 30
	msgbox Funkstation_Text_Lautsprecher2, MSGBOX_DEFAULT
	closemessage
	playse SE_PC_OFF
	setvar VAR_UNUSED_0x404E, 37
	releaseall
	end

@ ---------------------------------------------------------------- ILKA
Funkstation_EventScript_Ilka::
	trainerbattle_single TRAINER_WATTSON_1, Funkstation_Text_IlkaIntro, Funkstation_Text_IlkaNiederlage, Funkstation_EventScript_IlkaBesiegt, NO_MUSIC
	release
	end

Funkstation_EventScript_IlkaBesiegt::
	message Funkstation_Text_Orden
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_BADGE04_GET
	setflag FLAG_DEFEATED_MAUVILLE_GYM
	special MauvilleGymDeactivatePuzzle
	special DrawWholeMapView
	playse SE_UNLOCK
	msgbox Funkstation_Text_OrdenInfo, MSGBOX_DEFAULT
	giveitem ITEM_TM_SHOCK_WAVE
	call_if_eq VAR_RESULT, TRUE, Funkstation_EventScript_TMErhalten
	msgbox Funkstation_Text_Mast, MSGBOX_DEFAULT
	closemessage
	setvar VAR_UNUSED_0x404E, 38
	warpsilent MAP_FUNKHOEHE, 11, 10
	waitstate
	release
	end

Funkstation_EventScript_TMErhalten::
	setflag FLAG_RECEIVED_TM_SHOCK_WAVE
	msgbox Funkstation_Text_TMInfo, MSGBOX_DEFAULT
	return

@ ---------------------------------------------------------------- Trainer
Funkstation_EventScript_Jonte::
	trainerbattle_single TRAINER_SHAWN, Funkstation_Text_Jonte, Funkstation_Text_JonteSieg
	goto Zufall_EventScript_StationJonte
	end

Funkstation_EventScript_Mareike::
	trainerbattle_single TRAINER_VIVIAN, Funkstation_Text_Mareike, Funkstation_Text_MareikeSieg
	goto Zufall_EventScript_StationMareike
	end

Funkstation_EventScript_Finn::
	trainerbattle_single TRAINER_BEN, Funkstation_Text_Finn, Funkstation_Text_FinnSieg
	goto Zufall_EventScript_StationFinn
	end

Funkstation_EventScript_Kalle::
	trainerbattle_single TRAINER_KIRK, Funkstation_Text_Kalle, Funkstation_Text_KalleSieg
	goto Zufall_EventScript_StationKalle
	end

Funkstation_EventScript_Arne::
	trainerbattle_single TRAINER_ANGELO, Funkstation_Text_Arne, Funkstation_Text_ArneSieg
	goto Zufall_EventScript_StationArne
	end

@ ---------------------------------------------------------------- Gehilfe am Eingang
Funkstation_EventScript_Helfer::
	lock
	faceplayer
	goto_if_set FLAG_BADGE04_GET, Funkstation_EventScript_HelferDanach
	msgbox Funkstation_Text_Helfer, MSGBOX_DEFAULT
	release
	end

Funkstation_EventScript_HelferDanach::
	msgbox Funkstation_Text_HelferDanach, MSGBOX_DEFAULT
	release
	end

Funkstation_EventScript_Schrank::
	msgbox Funkstation_Text_Schrank, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------- Texte
Funkstation_Text_Drinnen:
	.string "Drinnen summt und knistert es.\n"
	.string "Zwischen Masten aus Porzellan\l"
	.string "springen blaue Funken.\p"
	.string "Überall Kabel, Bandmaschinen\n"
	.string "und Lautsprecher.$"

Funkstation_Text_Lautsprecher1:
	.string "Ein Lautsprecher knackt.\p"
	.string "ILKA: Da bist du ja. Gut.\n"
	.string "Hör zu. Sag nichts. Hör nur.$"

Funkstation_Text_Singen:
	.string "Ein Ton, tief und lang, wie ein\n"
	.string "Atemzug unter Wasser.\p"
	.string "Dann Stille. Nur Rauschen.\p"
	.string "Du zählst mit, ohne es zu\n"
	.string "wollen. …Vierzig. Einundvierzig.\l"
	.string "Zweiundvierzig. Dreiundvierzig.$"

Funkstation_Text_Lautsprecher2:
	.string "ILKA: Dreiundvierzig. Jedes\n"
	.string "Mal. Seit sechs Wochen.\p"
	.string "Das ist kein Wetter. Keine\n"
	.string "Strömung. Kein Schiff.\p"
	.string "Das ist ein Lebewesen. Da unten\n"
	.string "atmet etwas. Etwas Großes.\p"
	.string "Und die Stimme auf deinem\n"
	.string "Funkgerät? Die sendet genau in\l"
	.string "den Pausen. Als würde sie mit\l"
	.string "dem Ding reden.\p"
	.string "Mehr sag ich nicht über den\n"
	.string "Lautsprecher. Komm nach hinten.\p"
	.string "Ich hab den Schaltraum unter\n"
	.string "Strom gesetzt. Seit einer an\l"
	.string "meinem Mast war, lass ich\l"
	.string "keinen mehr einfach rein.\p"
	.string "Die Schalter im Boden legen die\n"
	.string "Sperren um. Viel Spaß.$"

Funkstation_Text_IlkaIntro:
	.string "ILKA: Du hast es durch den\n"
	.string "Schaltraum geschafft. Nicht\l"
	.string "schlecht.\p"
	.string "Jemand hat mein Funkfeuer\n"
	.string "ausgeknipst. In derselben Nacht\l"
	.string "kam das grüne Licht.\p"
	.string "Am Mast hing ein Fetzen graue\n"
	.string "Wolle. Kuttenwolle.\p"
	.string "Ich hab eine Ahnung, was dieses\n"
	.string "grüne Licht ist. Aber das sag\l"
	.string "ich nur jemandem, der den\l"
	.string "Kutten auch standhält.\p"
	.string "Also: Zeig mir, ob du Strom\n"
	.string "verträgst!$"

Funkstation_Text_IlkaNiederlage:
	.string "Kurzschluss. Bei mir.\n"
	.string "…Na gut. Du verträgst Strom.$"

Funkstation_Text_Orden:
	.string "{PLAYER} erhält von ILKA\n"
	.string "den FUNKORDEN!$"

Funkstation_Text_OrdenInfo:
	.string "ILKA: Der FUNKORDEN. Ein Blitz\n"
	.string "in einem Kreis. Den hab ich aus\l"
	.string "einer alten Röhre gebaut.\p"
	.string "Und das hier gehört auch dir.$"

Funkstation_Text_TMInfo:
	.string "ILKA: SCHOCKWELLE. Die trifft\n"
	.string "immer. Auch im Nebel, auch\l"
	.string "nachts auf dem Wasser.$"

Funkstation_Text_Mast:
	.string "ILKA: Den Mast hab ich geflickt.\n"
	.string "Die Kabel waren zerschnitten.\l"
	.string "Sauber. Mit Werkzeug.\p"
	.string "Heute Nacht schalten wir das\n"
	.string "Funkfeuer wieder ein.\p"
	.string "Und dann zeig ich dir, was da\n"
	.string "draußen auf dem Meer leuchtet.\l"
	.string "Komm mit raus.$"

Funkstation_Text_Jonte:
	.string "Ich spiel hier Gitarre, damit\n"
	.string "die Bänder was Schönes hören.\p"
	.string "Und dir spiel ich eins auf!$"

Funkstation_Text_JonteSieg:
	.string "Saite gerissen.$"

Funkstation_Text_Mareike:
	.string "Ich passe auf die Kabel auf.\n"
	.string "Wer drüber stolpert, kriegt\l"
	.string "eine gewischt!$"

Funkstation_Text_MareikeSieg:
	.string "Autsch. Selber gewischt.$"

Funkstation_Text_Finn:
	.string "ILKA hat gesagt, ich darf die\n"
	.string "Schalter bewachen! Ich bin ihr\l"
	.string "Lehrling!$"

Funkstation_Text_FinnSieg:
	.string "Sag ILKA nicht, dass ich\n"
	.string "verloren hab, ja?$"

Funkstation_Text_Kalle:
	.string "Hörst du das Brummen? Das ist\n"
	.string "der Strom. Und das hier ist\l"
	.string "mein Solo!$"

Funkstation_Text_KalleSieg:
	.string "Verdammt, aus dem Takt.$"

Funkstation_Text_Arne:
	.string "Meine Käfer fressen Strom.\n"
	.string "Hier drin werden sie richtig\l"
	.string "fett. Willst du sehen?$"

Funkstation_Text_ArneSieg:
	.string "Satt sind sie jedenfalls.$"

Funkstation_Text_Helfer:
	.string "Ich bin der Gehilfe hier.\n"
	.string "Ich wickle Bänder auf.\p"
	.string "Die gelben Felder am Boden sind\n"
	.string "Schalter. Tritt drauf, und die\l"
	.string "Sperren zwischen den Masten\l"
	.string "springen um.\p"
	.string "ILKAS POKéMON sind ELEKTRO.\n"
	.string "BODEN-POKéMON lachen darüber.\p"
	.string "Aber pass auf: Manche schweben.\n"
	.string "Und ihr LANTURN ist auch noch\l"
	.string "WASSER.$"

Funkstation_Text_HelferDanach:
	.string "Seit Wochen hat ILKA nicht mehr\n"
	.string "gelacht. Eben hat sie gelacht.\p"
	.string "Ich glaub, das war wegen dir.$"

Funkstation_Text_Schrank:
	.string "Ein Schrank voller Tonbänder.\n"
	.string "Auf jedem steht ein Datum und\l"
	.string "“43”.$"
