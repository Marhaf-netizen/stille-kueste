@ WANDERDÜNEN (v2.5.1): Dünen östlich von WATTENHAVEN, Ausschnitt der Wüste von Route 111
@ (tools/claude/gen_wanderduenen.py), Sandsturm, Kartenname über MAPSEC_ROUTE_111.
@ Links (y 8-9) mit WATTENHAVEN verbunden (dort der Weg y 16-17). Ruine (DÜNENRUINE = MAP_DESERT_RUINS)
@ mit Eingang (12,23). CHEMIKER MAIK (TRAINER_MAIK = TRAINER_BRYAN, sechs HIGHES ENTON) sperrt den Weg in
@ WATTENHAVEN (37,16), sein ENTON (37,17); nach dem Sieg gehen beide in die Dünen (2-3,11).
@ FLAG_MAIK_WATT_WEG / FLAG_MAIK_DUENE_WEG setzt Duenen_EventScript_MaikFlags (ON_TRANSITION beider Karten).
@ Nebenquest: DÜNENKRAUT (verstecktes Item (21,52)) zu MAIK bringen -> TM29 PSYCHOKINESE (FLAG_MAIK_KRAUT).

Wanderduenen_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Wanderduenen_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Wanderduenen_OnResume
	.byte 0

Wanderduenen_OnTransition:
	call Grauwasser_EventScript_SetTime
	call Duenen_EventScript_MaikFlags
	end

Wanderduenen_OnResume:
	call Grauwasser_EventScript_SetTime
	end

Duenen_EventScript_MaikFlags::
	clearflag FLAG_MAIK_WATT_WEG
	setflag FLAG_MAIK_DUENE_WEG
	goto_if_not_defeated TRAINER_MAIK, Duenen_EventScript_MaikFlagsEnde
	setflag FLAG_MAIK_WATT_WEG
	clearflag FLAG_MAIK_DUENE_WEG
Duenen_EventScript_MaikFlagsEnde:
	return

@ ---------------------------------------------------------------
@ Sperre am Weg in WATTENHAVEN: Szene und Kampf
Duenen_EventScript_MaikSperre::
	goto_if_defeated TRAINER_MAIK, Duenen_EventScript_Ende
	lockall
	@ Spielstand aus WATTENHAVEN von vor v2.5.1: MAIK ist noch nicht geladen -> Karte neu laden
	setvar VAR_0x8004, LOCALID_WATT_MAIK
	special Duenen_FigurDa
	goto_if_eq VAR_RESULT, FALSE, Duenen_EventScript_NeuLaden
	playse SE_PIN
	applymovement LOCALID_WATT_MAIK, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	msgbox Duenen_Text_MaikHalt, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_PSYDUCK, CRY_MODE_NORMAL
	applymovement LOCALID_WATT_ENTON, Duenen_Movement_EntonSchwankt
	waitmovement 0
	waitmoncry
	msgbox Duenen_Text_MaikEnton, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_MAIK, Duenen_Text_MaikNiederlage
	msgbox Duenen_Text_MaikNachKampf, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_WATT_MAIK, Duenen_Movement_MaikGeht
	applymovement LOCALID_WATT_ENTON, Duenen_Movement_MaikGeht
	waitmovement 0
	removeobject LOCALID_WATT_MAIK
	removeobject LOCALID_WATT_ENTON
	setflag FLAG_MAIK_WATT_WEG
	clearflag FLAG_MAIK_DUENE_WEG
	releaseall
	end

Duenen_EventScript_Ende:
	end

Duenen_EventScript_NeuLaden:
	warpsilent MAP_WATTENHAVEN, 34, 16
	waitstate
	releaseall
	end

@ MAIK am Weg angesprochen (vor dem Sieg): gleiche Szene
Duenen_EventScript_MaikWatt::
	goto Duenen_EventScript_MaikSperre

@ ---------------------------------------------------------------
@ MAIK in den Dünen: Nebenquest DÜNENKRAUT
Duenen_EventScript_Maik::
	lock
	faceplayer
	goto_if_set FLAG_MAIK_KRAUT, Duenen_EventScript_MaikDanach
	goto_if_unset FLAG_HIDDEN_ITEM_ROUTE_111_PROTEIN, Duenen_EventScript_MaikSuche
	checkitem ITEM_DUENENKRAUT
	goto_if_eq VAR_RESULT, FALSE, Duenen_EventScript_MaikSuche
	msgbox Duenen_Text_MaikKraut1, MSGBOX_DEFAULT
	removeitem ITEM_DUENENKRAUT
	closemessage
	playmoncry SPECIES_PSYDUCK, CRY_MODE_NORMAL
	applymovement LOCALID_DUENEN_ENTON, Duenen_Movement_EntonDreht
	waitmovement 0
	waitmoncry
	msgbox Duenen_Text_MaikKraut2, MSGBOX_DEFAULT
	giveitem ITEM_TM_PSYCHIC
	goto_if_eq VAR_RESULT, FALSE, Duenen_EventScript_MaikVoll
	setflag FLAG_MAIK_KRAUT
	msgbox Duenen_Text_MaikKraut3, MSGBOX_DEFAULT
	release
	end

Duenen_EventScript_MaikVoll:
	@ Beutel voll (TM-Tasche): Kraut zurück, später noch einmal
	additem ITEM_DUENENKRAUT
	msgbox Duenen_Text_MaikVoll, MSGBOX_DEFAULT
	release
	end

Duenen_EventScript_MaikSuche:
	msgbox Duenen_Text_MaikSuche, MSGBOX_DEFAULT
	release
	end

Duenen_EventScript_MaikDanach:
	msgbox Duenen_Text_MaikDanach, MSGBOX_DEFAULT
	release
	end

@ ENTON neben MAIK (am Weg und in den Dünen)
Duenen_EventScript_Enton::
	lock
	playmoncry SPECIES_PSYDUCK, CRY_MODE_NORMAL
	applymovement VAR_LAST_TALKED, Duenen_Movement_EntonSchwankt
	waitmovement 0
	waitmoncry
	msgbox Duenen_Text_Enton, MSGBOX_DEFAULT
	release
	end

Duenen_EventScript_RuineAussen::
	msgbox Duenen_Text_RuineAussen, MSGBOX_SIGN
	end

Duenen_Movement_EntonSchwankt:
	face_left
	delay_8
	face_right
	delay_8
	face_left
	delay_8
	face_down
	emote_question_mark
	step_end

Duenen_Movement_EntonDreht:
	face_up
	delay_4
	face_left
	delay_4
	face_down
	delay_4
	face_right
	delay_4
	face_up
	delay_4
	face_left
	emote_exclamation_mark
	step_end

Duenen_Movement_MaikGeht:
	walk_right
	walk_right
	walk_right
	step_end

@ ---------------------------------------------------------------
Duenen_Text_MaikHalt:
	.string "Ey! Stopp, du Pfeife!\p"
	.string "Da hinten sind die WANDERDÜNEN.\n"
	.string "Meine Dünen.\p"
	.string "Da kommt keiner rein, der\n"
	.string "nicht an mir vorbei ist.\p"
	.string "Ich bin MAIK. CHEMIKER.\n"
	.string "Hab sogar mal studiert.\l"
	.string "Fast.$"

Duenen_Text_MaikEnton:
	.string "MAIK: Siehst du den da?\n"
	.string "Ich hab sechs davon.\l"
	.string "Alles HIGHES ENTON.\p"
	.string "ENTON haben immer\n"
	.string "Kopfschmerzen, weißt du?\l"
	.string "So wie ich.\p"
	.string "Ich hab sie mir geholt, um\n"
	.string "meine Kopfschmerzen besser\l"
	.string "zu verstehen.\p"
	.string "Hat nix gebracht. Die Viecher\n"
	.string "wissen auch nicht, was hilft.\p"
	.string "Aber dann hab ich Cannabis\n"
	.string "entdeckt. Und saure Skittles.\p"
	.string "Seitdem geht's uns allen\n"
	.string "prächtig. Mir und den Jungs.\p"
	.string "Und jetzt verpiss dich, oder\n"
	.string "die Jungs machen dich fertig!$"

Duenen_Text_MaikNiederlage:
	.string "Scheiße, Alter.\n"
	.string "Mein Kopf …$"

Duenen_Text_MaikNachKampf:
	.string "MAIK: Na gut. Geh halt durch,\n"
	.string "du Arsch.\p"
	.string "Hey, warte. Wenn du schon in\n"
	.string "die Dünen gehst …\p"
	.string "Ganz hinten im Süden wächst\n"
	.string "DÜNENKRAUT. Zäh, grau,\l"
	.string "riecht nach nassem Hund.\p"
	.string "Bring's mir. Dann kriegst du\n"
	.string "was Feines. Ehrenwort.\p"
	.string "Komm, Jungs. Wir gehen\n"
	.string "Sand gucken.$"

Duenen_Text_MaikSuche:
	.string "MAIK: Das DÜNENKRAUT wächst\n"
	.string "ganz hinten im Süden, in der\l"
	.string "Ecke am Fels.\p"
	.string "Musst schon genau gucken.\n"
	.string "Der Sand frisst alles.$"

Duenen_Text_MaikKraut1:
	.string "MAIK: Ist das … DÜNENKRAUT?\n"
	.string "Alter! Gib her!\p"
	.string "{PLAYER} gibt MAIK\n"
	.string "das DÜNENKRAUT.\p"
	.string "MAIK reibt das Kraut zwischen\n"
	.string "den Fingern und riecht daran.$"

Duenen_Text_MaikKraut2:
	.string "MAIK: Siehst du? Die Jungs\n"
	.string "riechen das schon.\p"
	.string "Hier, nimm das. Ich brauch\n"
	.string "das nicht mehr.$"

Duenen_Text_MaikKraut3:
	.string "MAIK: Das ist PSYCHOKINESE.\p"
	.string "Damit kann ein ENTON angeblich\n"
	.string "Dinge mit dem Kopf bewegen.\p"
	.string "Meine bewegen mit dem Kopf\n"
	.string "nur sich selbst. Im Kreis.$"

Duenen_Text_MaikVoll:
	.string "MAIK: Du hast ja gar keinen\n"
	.string "Platz mehr, du Messie.\p"
	.string "Behalt das Kraut erst mal.\n"
	.string "Komm wieder, wenn du Platz\l"
	.string "hast.$"

Duenen_Text_MaikDanach:
	.string "MAIK: Mein Kopf ist leer.\n"
	.string "Endlich mal.\p"
	.string "Die alte Ruine da? Da geh\n"
	.string "ich nicht rein. Da summt was.$"

Duenen_Text_Enton:
	.string "ENTON schwankt hin und her und\n"
	.string "hält sich mit beiden Flossen\l"
	.string "den Kopf.\p"
	.string "Es schaut durch dich hindurch.$"

Duenen_Text_RuineAussen:
	.string "Ein Hügel aus alten Steinen,\n"
	.string "halb vom Sand verschluckt.\p"
	.string "In die Steine sind Reihen\n"
	.string "von Punkten geritzt.$"
