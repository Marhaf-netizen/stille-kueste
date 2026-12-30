@ Die Glutstube (v2.5.13): HARDERs Huette am Rand der WINDHEIDE (Tuer 17,14), Layout LAYOUT_HOUSE1.
@ Freiwillige Nebenquest. HARDER, ein alter Feuerwaerter, huetet die letzten drei jungen Feuer-POKeMON
@ FEURIGEL, PANFLAM und FLEMMLI. Erst ab Orden 3 (FLAG_BADGE03_GET, SIEDEFEUER brennt) vertraut er dem
@ Spieler: Sturmnacht, die Kutten HAUKE (TRAINER_GRUNT_SPACE_CENTER_1) und TALKE (TRAINER_GRUNT_SPACE_CENTER_2)
@ kommen, zwei Kaempfe (FLAG_GLUT_STURMNACHT). Danach waehlt der Spieler eines der drei (Lv 20, givemon,
@ FLAG_GLUT_STARTER), Nein und "Spaeter" moeglich wie in LINDENHAG; die anderen zwei bleiben bei HARDER.

Windheide_Huette_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Windheide_Huette_OnTransition
	.byte 0

Windheide_Huette_OnTransition:
	setflag FLAG_GLUT_KUTTEN_WEG
	end

@ ---------------------------------------------------------------- HARDER
Windheide_Huette_EventScript_Harder::
	lock
	faceplayer
	goto_if_set FLAG_GLUT_STARTER, Windheide_Huette_EventScript_HarderDanach
	goto_if_set FLAG_GLUT_STURMNACHT, Windheide_Huette_EventScript_HarderNochmal
	goto_if_set FLAG_BADGE03_GET, Windheide_Huette_EventScript_Vertrauen
	msgbox Windheide_Huette_Text_HarderZuFrueh, MSGBOX_DEFAULT
	release
	end

Windheide_Huette_EventScript_Vertrauen:
	msgbox Windheide_Huette_Text_HarderOrden, MSGBOX_DEFAULT
	closemessage
	hidefollower
	fadescreen FADE_TO_BLACK
	@ Spieler steht neben HARDER (5,3): unten (5,4), links (4,3) oder rechts (6,3); im Dunkeln nach (4,5)
	getplayerxy VAR_0x8005, VAR_0x8006
	call_if_eq VAR_0x8005, 5, Windheide_Huette_EventScript_PlatzUnten
	call_if_eq VAR_0x8005, 4, Windheide_Huette_EventScript_PlatzLinks
	call_if_eq VAR_0x8005, 6, Windheide_Huette_EventScript_PlatzRechts
	turnobject LOCALID_PLAYER, DIR_SOUTH
	setobjectxy LOCALID_HUETTE_HARDER, 5, 5
	turnobject LOCALID_HUETTE_HARDER, DIR_WEST
	delay 30
	msgbox Windheide_Huette_Text_Nacht, MSGBOX_DEFAULT
	closemessage
	playse SE_THUNDER
	fadescreen FADE_FROM_BLACK
	waitse
	delay 20
	playse SE_THUNDER
	delay 40
	msgbox Windheide_Huette_Text_Klopfen, MSGBOX_DEFAULT
	closemessage
	playse SE_DOOR
	clearflag FLAG_GLUT_KUTTEN_WEG
	addobject LOCALID_HUETTE_HAUKE
	addobject LOCALID_HUETTE_TALKE
	playbgm MUS_ENCOUNTER_AQUA, FALSE
	applymovement LOCALID_HUETTE_HAUKE, Windheide_Huette_Movement_Rein
	applymovement LOCALID_HUETTE_TALKE, Windheide_Huette_Movement_Rein
	waitmovement 0
	msgbox Windheide_Huette_Text_KuttenDa, MSGBOX_DEFAULT
	closemessage
	goto_if_defeated TRAINER_GRUNT_SPACE_CENTER_1, Windheide_Huette_EventScript_Kampf2
	msgbox Windheide_Huette_Text_HaukeIntro, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_GRUNT_SPACE_CENTER_1, Windheide_Huette_Text_HaukeDefeat
	hidefollower
Windheide_Huette_EventScript_Kampf2:
	msgbox Windheide_Huette_Text_TalkeIntro, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_HUETTE_TALKE, Windheide_Huette_Movement_Vor
	waitmovement 0
	trainerbattle_no_intro TRAINER_GRUNT_SPACE_CENTER_2, Windheide_Huette_Text_TalkeDefeat
	hidefollower
	msgbox Windheide_Huette_Text_KuttenWeg, MSGBOX_DEFAULT
	closemessage
	playse SE_THUNDER
	applymovement LOCALID_HUETTE_HAUKE, Windheide_Huette_Movement_Raus
	applymovement LOCALID_HUETTE_TALKE, Windheide_Huette_Movement_Raus2
	waitmovement 0
	playse SE_DOOR
	removeobject LOCALID_HUETTE_HAUKE
	removeobject LOCALID_HUETTE_TALKE
	setflag FLAG_GLUT_KUTTEN_WEG
	setflag FLAG_GLUT_STURMNACHT
	fadedefaultbgm
	delay 30
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	msgbox Windheide_Huette_Text_HarderNachher, MSGBOX_DEFAULT
	goto Windheide_Huette_EventScript_Wahl

Windheide_Huette_EventScript_HarderNochmal:
	msgbox Windheide_Huette_Text_HarderNochmal, MSGBOX_DEFAULT
Windheide_Huette_EventScript_Wahl:
	message Windheide_Huette_Text_Welches
	waitmessage
	dynmultichoice 18, 1, FALSE, 4, 0, DYN_MULTICHOICE_CB_NONE, Windheide_Huette_Text_Feurigel, Windheide_Huette_Text_Panflam, Windheide_Huette_Text_Flemmli, Windheide_Huette_Text_Spaeter
	switch VAR_RESULT
	case 0, Windheide_Huette_EventScript_WahlFeurigel
	case 1, Windheide_Huette_EventScript_WahlPanflam
	case 2, Windheide_Huette_EventScript_WahlFlemmli
	msgbox Windheide_Huette_Text_Spaeter2, MSGBOX_DEFAULT
	release
	end

Windheide_Huette_EventScript_WahlFeurigel:
	setvar VAR_0x8004, SPECIES_CYNDAQUIL
	goto Windheide_Huette_EventScript_WahlZeigen
Windheide_Huette_EventScript_WahlPanflam:
	setvar VAR_0x8004, SPECIES_CHIMCHAR
	goto Windheide_Huette_EventScript_WahlZeigen
Windheide_Huette_EventScript_WahlFlemmli:
	setvar VAR_0x8004, SPECIES_TORCHIC
Windheide_Huette_EventScript_WahlZeigen:
	bufferspeciesname STR_VAR_1, VAR_0x8004
	showmonpic VAR_0x8004, 10, 3
	playmoncry VAR_0x8004, CRY_MODE_NORMAL
	msgbox Windheide_Huette_Text_WahlFrage, MSGBOX_YESNO
	hidemonpic
	waitmoncry
	goto_if_eq VAR_RESULT, NO, Windheide_Huette_EventScript_Wahl
	givemon VAR_0x8004, 20
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Windheide_Huette_EventScript_KeinPlatz
	copyvar VAR_0x8007, VAR_RESULT
	copyvar VAR_TEMP_TRANSFERRED_SPECIES, VAR_0x8004
	setflag FLAG_GLUT_STARTER
	call_if_eq VAR_0x8004, SPECIES_CYNDAQUIL, Windheide_Huette_EventScript_WegFeurigel
	call_if_eq VAR_0x8004, SPECIES_CHIMCHAR, Windheide_Huette_EventScript_WegPanflam
	call_if_eq VAR_0x8004, SPECIES_TORCHIC, Windheide_Huette_EventScript_WegFlemmli
	bufferspeciesname STR_VAR_1, VAR_0x8004
	playfanfare MUS_OBTAIN_ITEM
	message Windheide_Huette_Text_Erhalten
	waitmessage
	waitfanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Windheide_Huette_EventScript_OhneName
	goto_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Windheide_Huette_EventScript_NameBox
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	goto Windheide_Huette_EventScript_OhneName
	end

Windheide_Huette_EventScript_NameBox:
	call Common_EventScript_NameReceivedBoxMon
Windheide_Huette_EventScript_OhneName:
	call_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Common_EventScript_TransferredToPC
	msgbox Windheide_Huette_Text_Abschied, MSGBOX_DEFAULT
	release
	end

Windheide_Huette_EventScript_WegFeurigel:
	setflag FLAG_GLUT_FEURIGEL_WEG
	removeobject LOCALID_HUETTE_FEURIGEL
	return
Windheide_Huette_EventScript_WegPanflam:
	setflag FLAG_GLUT_PANFLAM_WEG
	removeobject LOCALID_HUETTE_PANFLAM
	return
Windheide_Huette_EventScript_WegFlemmli:
	setflag FLAG_GLUT_FLEMMLI_WEG
	removeobject LOCALID_HUETTE_FLEMMLI
	return

Windheide_Huette_EventScript_KeinPlatz:
	msgbox Windheide_Huette_Text_KeinPlatz, MSGBOX_DEFAULT
	release
	end

Windheide_Huette_EventScript_HarderDanach:
	msgbox Windheide_Huette_Text_HarderDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Die drei Jungen
Windheide_Huette_EventScript_Feurigel::
	lock
	faceplayer
	setvar VAR_0x8004, SPECIES_CYNDAQUIL
	playmoncry VAR_0x8004, CRY_MODE_NORMAL
	msgbox Windheide_Huette_Text_Feurigel1, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Windheide_Huette_EventScript_Panflam::
	lock
	faceplayer
	setvar VAR_0x8004, SPECIES_CHIMCHAR
	playmoncry VAR_0x8004, CRY_MODE_NORMAL
	msgbox Windheide_Huette_Text_Panflam1, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Windheide_Huette_EventScript_Flemmli::
	lock
	faceplayer
	setvar VAR_0x8004, SPECIES_TORCHIC
	playmoncry VAR_0x8004, CRY_MODE_NORMAL
	msgbox Windheide_Huette_Text_Flemmli1, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Windheide_Huette_EventScript_PlatzUnten:
	applymovement LOCALID_PLAYER, Windheide_Huette_Movement_PlatzUnten
	waitmovement 0
	return
Windheide_Huette_EventScript_PlatzLinks:
	applymovement LOCALID_PLAYER, Windheide_Huette_Movement_PlatzLinks
	waitmovement 0
	return
Windheide_Huette_EventScript_PlatzRechts:
	applymovement LOCALID_PLAYER, Windheide_Huette_Movement_PlatzRechts
	waitmovement 0
	return

@ ---------------------------------------------------------------- Bewegungen
Windheide_Huette_Movement_PlatzUnten:
	walk_faster_left
	walk_faster_down
	step_end

Windheide_Huette_Movement_PlatzLinks:
	walk_faster_down
	walk_faster_down
	step_end

Windheide_Huette_Movement_PlatzRechts:
	walk_faster_down
	walk_faster_down
	walk_faster_left
	walk_faster_left
	step_end

Windheide_Huette_Movement_Rein:
	walk_up
	walk_up
	step_end

Windheide_Huette_Movement_Vor:
	walk_in_place_faster_up
	step_end

Windheide_Huette_Movement_Raus:
	walk_fast_down
	walk_fast_down
	set_invisible
	step_end

Windheide_Huette_Movement_Raus2:
	walk_fast_down
	walk_fast_down
	set_invisible
	step_end

@ ---------------------------------------------------------------- Texte
Windheide_Huette_Text_HarderZuFrueh:
	.string "HARDER: Was willst du hier?\p"
	.string "Hier gibt's nichts. Keinen\n"
	.string "Turm mehr, kein Feuer mehr.\l"
	.string "Nur einen alten Mann.\p"
	.string "Die Kleinen da? Geht dich\n"
	.string "nichts an.\p"
	.string "Ich hab genug Leute an dieser\n"
	.string "Tür gehabt, die freundlich\l"
	.string "taten. Und dann kam die Kutte.\p"
	.string "Geh. Mach die Tür zu.$"

Windheide_Huette_Text_HarderOrden:
	.string "HARDER: …Warte.\p"
	.string "Unten in SALZHÖFT brennt das\n"
	.string "SIEDEFEUER wieder. Hab den\l"
	.string "Schein von der Heide aus\l"
	.string "gesehen.\p"
	.string "Das warst du, oder?\n"
	.string "Dann bist du keiner von denen.\p"
	.string "Setz dich. Ich heiß HARDER.\n"
	.string "Ich war Feuerwärter, oben am\l"
	.string "Kliff. Der Turm ist seit\l"
	.string "vielen Jahren kalt.\p"
	.string "Früher zog jeder Wärter junge\n"
	.string "Feuer-POKéMON groß. Die haben\l"
	.string "die Leuchtfeuer angezündet,\l"
	.string "wenn Sturm war.\p"
	.string "Die drei da sind die letzten.\n"
	.string "FEURIGEL, PANFLAM, FLEMMLI.\p"
	.string "Die TIEFE weiß von ihnen.\n"
	.string "Ein POKéMON, das Feuer macht,\l"
	.string "ist für Leute, die Feuer\l"
	.string "löschen, eine Gefahr.\p"
	.string "Hör mal, wie der Wind dreht.\n"
	.string "Da kommt was. Bleib heute\l"
	.string "Nacht hier.$"

Windheide_Huette_Text_Nacht:
	.string "Nacht über der WINDHEIDE.\p"
	.string "Der Sturm reißt am Dach.\n"
	.string "Die drei Jungen drängen sich\l"
	.string "an die letzte Glut.$"

Windheide_Huette_Text_Klopfen:
	.string "Jemand hämmert an die Tür.\p"
	.string "HARDER: Da sind sie.\n"
	.string "Pünktlich wie die Flut.$"

Windheide_Huette_Text_KuttenDa:
	.string "HAUKE: Na, Alter.\n"
	.string "Du weißt, warum wir hier sind.\p"
	.string "Das Meer will die Glut.\n"
	.string "Gib uns die drei, und wir\l"
	.string "lassen dir dein Dach.\p"
	.string "HARDER: Verpisst euch.\p"
	.string "TALKE: Und wer ist der da?\n"
	.string "Der Kleine aus GRAUWASSER?\l"
	.string "Der vom SIEDEFEUER?$"

Windheide_Huette_Text_HaukeIntro:
	.string "HAUKE: Umso besser.\n"
	.string "Dann ertränken wir heute\l"
	.string "zwei Feuer auf einmal!$"

Windheide_Huette_Text_HaukeDefeat:
	.string "HAUKE: Scheiße…\n"
	.string "Das Feuer ist zäher als\l"
	.string "gedacht.$"

Windheide_Huette_Text_TalkeIntro:
	.string "TALKE: Weg da, du Versager.\p"
	.string "Ich mach das selbst. Die\n"
	.string "Glut geht heute Nacht aus.$"

Windheide_Huette_Text_TalkeDefeat:
	.string "TALKE: Das… das geht nicht.\n"
	.string "Das Meer nimmt alles.$"

Windheide_Huette_Text_KuttenWeg:
	.string "TALKE: Behalt deine Glut,\n"
	.string "Alter. Lange brennt die nicht.\p"
	.string "Der PROPHET weiß jetzt,\n"
	.string "wo sie ist. Und bei wem.\p"
	.string "HAUKE: Raus hier!$"

Windheide_Huette_Text_HarderNachher:
	.string "HARDER: …Sie kommen wieder.\n"
	.string "Nicht morgen, aber bald.\p"
	.string "Drei kann ich nicht mehr\n"
	.string "schützen. Ich bin zu alt.\l"
	.string "Eins aber kann gehen.\p"
	.string "Nimm eins mit. Du hast heute\n"
	.string "gezeigt, dass du für das\l"
	.string "Feuer kämpfst.$"

Windheide_Huette_Text_HarderNochmal:
	.string "HARDER: Du bist wieder da.\n"
	.string "Gut. Sie warten auf dich.$"

Windheide_Huette_Text_Welches:
	.string "Welches nimmst du mit?$"

Windheide_Huette_Text_Feurigel:
	.string "FEURIGEL$"

Windheide_Huette_Text_Panflam:
	.string "PANFLAM$"

Windheide_Huette_Text_Flemmli:
	.string "FLEMMLI$"

Windheide_Huette_Text_Spaeter:
	.string "Später$"

Windheide_Huette_Text_Spaeter2:
	.string "HARDER: Lass dir Zeit.\n"
	.string "Aber nicht zu viel.\l"
	.string "Die Glut wartet nicht ewig.$"

Windheide_Huette_Text_WahlFrage:
	.string "HARDER: {STR_VAR_1} also?\n"
	.string "Willst du es mitnehmen?$"

Windheide_Huette_Text_Erhalten:
	.string "{PLAYER} erhält {STR_VAR_1}!$"

Windheide_Huette_Text_Abschied:
	.string "HARDER: Bring es dahin,\n"
	.string "wo wieder Feuer brennen.\p"
	.string "Die anderen zwei bleiben bei\n"
	.string "mir. Solang ich atme, geht\l"
	.string "hier die Glut nicht aus.$"

Windheide_Huette_Text_KeinPlatz:
	.string "HARDER: Du hast keinen Platz\n"
	.string "mehr, nicht mal im PC.\p"
	.string "Mach erst Platz. Ich lauf\n"
	.string "nicht weg.$"

Windheide_Huette_Text_HarderDanach:
	.string "HARDER: Die zwei hier sind\n"
	.string "noch klein. Aber sie wärmen.\p"
	.string "Und du? Zeig deinem Feuer die\n"
	.string "Küste. Es soll wissen, wofür\l"
	.string "es brennt.$"

Windheide_Huette_Text_Feurigel1:
	.string "FEURIGEL rollt sich zusammen.\n"
	.string "Auf seinem Rücken glimmt ein\l"
	.string "schwaches Feuer.$"

Windheide_Huette_Text_Panflam1:
	.string "PANFLAM hüpft herum. Die\n"
	.string "kleine Flamme am Schwanz\l"
	.string "flackert im Luftzug.$"

Windheide_Huette_Text_Flemmli1:
	.string "FLEMMLI pickt an der Glut und\n"
	.string "piepst leise.$"
