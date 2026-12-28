@ Klippenpfad (v0.6) – Szene 5: Versammlung der TIEFE
@ VAR_UNUSED_0x404E: 4 = Logbuch gelesen, 5 = Versammlung gesehen und entdeckt,
@                    6 = beide Rüpel besiegt, Marin ist mit der TIEFE gegangen,
@                    7 bis 9: siehe Nebelgrotte
@ FLAG_UNUSED_0x023: gesetzt = Figuren der Versammlung versteckt
@ FLAG_UNUSED_0x024, 0x025: Tränke am Wegrand eingesammelt

Klippenpfad_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Klippenpfad_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Klippenpfad_OnResume
	map_script MAP_SCRIPT_ON_LOAD, Klippenpfad_OnResume
	.byte 0

Klippenpfad_OnTransition:
	setflag FLAG_GLUMANDA_SZENE   @ v2.4.1: Szenenfiguren (POKéMON des Vaters, ULF am Boden) versteckt
	special Vermisst_Figuren   @ v2.3.7: Figuren der Vermisstenaufträge
	call Grauwasser_EventScript_SetTime
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call_if_lt VAR_TEMP_1, 35, Klippenpfad_EventScript_SetFog
	clearflag FLAG_NOVIZE_WEG
	call_if_ge VAR_UNUSED_0x404E, 9, Klippenpfad_EventScript_NovizeWeg   @ 28.12.2026: nach der Nebelgrotte ist der NOVIZE fort
	clearflag FLAG_UNUSED_0x023
	goto_if_lt VAR_UNUSED_0x404E, 6, Klippenpfad_EventScript_End
	setflag FLAG_UNUSED_0x023
Klippenpfad_EventScript_End:
	end

Klippenpfad_EventScript_NovizeWeg:
	setflag FLAG_NOVIZE_WEG
	return

Klippenpfad_EventScript_SetFog:
	setweather WEATHER_FOG_HORIZONTAL
	return

Klippenpfad_OnResume:
	call Grauwasser_EventScript_SetTime
	end

@ ---------------------------------------------------------------
@ Trainer am Weg
Klippenpfad_EventScript_Hinnerk::
	trainerbattle_single TRAINER_ANDREW, Klippenpfad_Text_HinnerkIntro, Klippenpfad_Text_HinnerkDefeat
	goto Zufall_EventScript_Hinnerk
	end

Klippenpfad_EventScript_Ole::
	trainerbattle_single TRAINER_DEVAN, Klippenpfad_Text_OleIntro, Klippenpfad_Text_OleDefeat
	goto Zufall_EventScript_Ole
	end

Klippenpfad_EventScript_Novize::
	trainerbattle_single TRAINER_GRUNT_PETALBURG_WOODS, Klippenpfad_Text_NovizeIntro, Klippenpfad_Text_NovizeDefeat
	goto Zufall_EventScript_Novize
	end

Klippenpfad_EventScript_Sign::
	msgbox Klippenpfad_Text_Sign, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------
@ Versammlung: erster Besuch
Klippenpfad_EventScript_AssemblyLeft::
	lockall
	applymovement LOCALID_PLAYER, Klippenpfad_Movement_StepRight
	waitmovement 0
Klippenpfad_EventScript_AssemblyRight::
	lockall
	fadeoutbgm 1
	applymovement LOCALID_PLAYER, Klippenpfad_Movement_SneakUp
	waitmovement 0
	msgbox Klippenpfad_Text_Arrive, MSGBOX_DEFAULT
	closemessage
	playbgm MUS_SEALED_CHAMBER, FALSE
	delay 40
	msgbox Klippenpfad_Text_Prophet1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KLIPPEN_RUENE, Klippenpfad_Movement_Bow
	applymovement LOCALID_KLIPPEN_IMKE, Klippenpfad_Movement_Bow
	applymovement LOCALID_KLIPPEN_JUENGER1, Klippenpfad_Movement_Bow
	applymovement LOCALID_KLIPPEN_JUENGER2, Klippenpfad_Movement_Bow
	waitmovement 0
	msgbox Klippenpfad_Text_Disciples, MSGBOX_DEFAULT
	msgbox Klippenpfad_Text_Prophet2, MSGBOX_DEFAULT
	closemessage
	delay 20
	applymovement LOCALID_KLIPPEN_MARIN, Klippenpfad_Movement_MarinStep
	waitmovement 0
	msgbox Klippenpfad_Text_MarinOffer, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KLIPPEN_MARIN, Klippenpfad_Movement_Offer
	waitmovement 0
	playse SE_PUDDLE
	waitse
	delay 40
	msgbox Klippenpfad_Text_BoatSinks, MSGBOX_DEFAULT
	msgbox Klippenpfad_Text_Prophet3, MSGBOX_DEFAULT
	closemessage
	delay 30
	playmoncry SPECIES_KRABBY, CRY_MODE_NORMAL
	msgbox Klippenpfad_Text_KrabbyNoise, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setvar VAR_UNUSED_0x404E, 5
	goto Klippenpfad_EventScript_Discovered

@ Nach einer Niederlage: ohne die lange Szene
Klippenpfad_EventScript_AgainLeft::
	lockall
	applymovement LOCALID_PLAYER, Klippenpfad_Movement_StepRight
	waitmovement 0
Klippenpfad_EventScript_AgainRight::
	lockall
	applymovement LOCALID_KLIPPEN_MARIN, Klippenpfad_Movement_MarinStep
	applymovement LOCALID_PLAYER, Klippenpfad_Movement_SneakUp
	waitmovement 0
Klippenpfad_EventScript_Discovered:
	playse SE_PIN
	applymovement LOCALID_KLIPPEN_RUENE, Common_Movement_ExclamationMark
	applymovement LOCALID_KLIPPEN_IMKE, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_KLIPPEN_MARIN, Klippenpfad_Movement_FaceLeft
	applymovement LOCALID_KLIPPEN_IMKE, Klippenpfad_Movement_FaceLeft
	applymovement LOCALID_KLIPPEN_JUENGER1, Klippenpfad_Movement_FaceLeft
	applymovement LOCALID_KLIPPEN_JUENGER2, Klippenpfad_Movement_FaceLeft
	applymovement LOCALID_KLIPPEN_WOMAN, Klippenpfad_Movement_FaceLeft
	applymovement LOCALID_KLIPPEN_FISHER, Klippenpfad_Movement_FaceLeft
	applymovement LOCALID_KLIPPEN_RUENE, Klippenpfad_Movement_RueneApproach
	waitmovement 0
	applymovement LOCALID_PLAYER, Klippenpfad_Movement_FaceRight
	waitmovement 0
	goto_if_defeated TRAINER_GRUNT_AQUA_HIDEOUT_1, Klippenpfad_EventScript_SecondGrunt
	playbgm MUS_ENCOUNTER_AQUA, FALSE
	msgbox Klippenpfad_Text_RueneIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_GRUNT_AQUA_HIDEOUT_1, Klippenpfad_Text_RueneDefeat
	settrainerflag TRAINER_GRUNT_AQUA_HIDEOUT_1
Klippenpfad_EventScript_SecondGrunt:
	applymovement LOCALID_KLIPPEN_RUENE, Klippenpfad_Movement_RueneBack
	waitmovement 0
	applymovement LOCALID_KLIPPEN_IMKE, Klippenpfad_Movement_ImkeApproach
	waitmovement 0
	msgbox Klippenpfad_Text_ImkeIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_GRUNT_AQUA_HIDEOUT_2, Klippenpfad_Text_ImkeDefeat
	setvar VAR_UNUSED_0x404E, 6
	playbgm MUS_SEALED_CHAMBER, FALSE
	delay 30
	msgbox Klippenpfad_Text_Prophet4, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KLIPPEN_IMKE, Klippenpfad_Movement_ImkeBack
	waitmovement 0
	applymovement LOCALID_KLIPPEN_MARIN, Klippenpfad_Movement_MarinApproach
	waitmovement 0
	msgbox Klippenpfad_Text_Marin1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KLIPPEN_MARIN, Klippenpfad_Movement_MarinTurn
	waitmovement 0
	msgbox Klippenpfad_Text_Marin2, MSGBOX_DEFAULT
	closemessage
	fadescreenswapbuffers FADE_TO_BLACK
	setflag FLAG_UNUSED_0x023
	removeobject LOCALID_KLIPPEN_MARIN
	removeobject LOCALID_KLIPPEN_RUENE
	removeobject LOCALID_KLIPPEN_IMKE
	removeobject LOCALID_KLIPPEN_JUENGER1
	removeobject LOCALID_KLIPPEN_JUENGER2
	removeobject LOCALID_KLIPPEN_WOMAN
	removeobject LOCALID_KLIPPEN_FISHER
	delay 40
	fadescreenswapbuffers FADE_FROM_BLACK
	msgbox Klippenpfad_Text_Gone, MSGBOX_DEFAULT
	closemessage
	savebgm MUS_DUMMY
	fadedefaultbgm
	releaseall
	end

Klippenpfad_Movement_StepRight:
	walk_slow_right
	step_end

Klippenpfad_Movement_SneakUp:
	walk_slow_up
	walk_slow_up
	step_end

Klippenpfad_Movement_Bow:
	delay_8
	walk_in_place_down
	delay_16
	step_end

Klippenpfad_Movement_MarinStep:
	walk_slow_up
	step_end

Klippenpfad_Movement_Offer:
	delay_16
	walk_in_place_slow_up
	delay_16
	step_end

Klippenpfad_Movement_FaceLeft:
	face_left
	step_end

Klippenpfad_Movement_FaceRight:
	face_right
	step_end

@ von (8,13) nach (8,16)
Klippenpfad_Movement_RueneApproach:
	walk_down
	walk_down
	walk_down
	face_left
	step_end

@ macht Platz, bleibt bei (8,15)
Klippenpfad_Movement_RueneBack:
	walk_up
	face_down
	step_end

@ von (12,16) nach (8,16)
Klippenpfad_Movement_ImkeApproach:
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

Klippenpfad_Movement_ImkeBack:
	walk_right
	walk_right
	walk_right
	face_left
	step_end

@ von (10,14) nach (8,16)
Klippenpfad_Movement_MarinApproach:
	walk_slow_down
	walk_slow_down
	walk_slow_left
	walk_slow_left
	step_end

Klippenpfad_Movement_MarinTurn:
	face_up
	delay_16
	delay_16
	step_end

@ ---------------------------------------------------------------
@ Flucht: nach der Versammlung bis zum Bosskampf kein Weg zurück ins Dorf.
@ Wer nach einer Niederlage von unten kommt, darf hinauf.
Klippenpfad_EventScript_NoWayBack::
	lockall
	specialvar VAR_RESULT, GetPlayerFacingDirection
	goto_if_ne VAR_RESULT, DIR_SOUTH, Klippenpfad_EventScript_NoWayBackEnd
	msgbox Klippenpfad_Text_NoWayBack, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Klippenpfad_Movement_WalkUp
	waitmovement 0
Klippenpfad_EventScript_NoWayBackEnd:
	releaseall
	end

Klippenpfad_Movement_WalkUp:
	walk_up
	step_end

Klippenpfad_EventScript_Basin::
	lockall
	msgbox Klippenpfad_Text_Basin, MSGBOX_DEFAULT
	goto_if_lt VAR_UNUSED_0x404E, 6, Klippenpfad_EventScript_BasinEnd
	msgbox Klippenpfad_Text_BasinAfter, MSGBOX_DEFAULT
Klippenpfad_EventScript_BasinEnd:
	releaseall
	end

@ Jünger und Dorfbewohner sind nur in der Szene zu sehen
Klippenpfad_EventScript_Silent::
	msgbox Klippenpfad_Text_Silent, MSGBOX_NPC
	end

@ ---------------------------------------------------------------
Klippenpfad_Text_Sign:
	.string "KLIPPENPFAD\n"
	.string "Norden: ANKERBRÜCK\p"
	.string "Vorsicht, Absturzgefahr!\n"
	.string "Bei Nebel nicht betreten.$"

Klippenpfad_Text_HinnerkIntro:
	.string "Kehr um, Kind! Meine Frau ist\n"
	.string "da oben, und sie hört nicht.\p"
	.string "Ich lass niemanden mehr zu\n"
	.string "diesen Kutten!$"

Klippenpfad_Text_HinnerkDefeat:
	.string "Stur wie dein Vater.$"

Klippenpfad_Text_HinnerkPost:
	.string "BROER: Dein Vater und ich\n"
	.string "haben zwanzig Jahre gefischt.\p"
	.string "Nie war das Meer so still.$"

Klippenpfad_Text_OleIntro:
	.string "Halt! Bei dem Nebel läuft man\n"
	.string "hier schnell ins Leere.\p"
	.string "Zeig mir erst, dass du auf dich\n"
	.string "aufpassen kannst!$"

Klippenpfad_Text_OleDefeat:
	.string "Gut. Du fällst nicht so leicht.$"

Klippenpfad_Text_OlePost:
	.string "OLE: Mein WUFFELS hat keine\n"
	.string "Angst vor Vögeln. Gestein ist\l"
	.string "gut gegen alles, was fliegt.\p"
	.string "Im Gras hier oben leben wilde.\n"
	.string "Fang dir eins, es hilft dir.$"

Klippenpfad_Text_NovizeIntro:
	.string "Du trägst keine Kutte.\p"
	.string "Die Versammlung hat begonnen.\n"
	.string "Niemand stört den PROPHETEN!$"

Klippenpfad_Text_NovizeDefeat:
	.string "Ich bin doch erst seit einer\n"
	.string "Woche dabei…$"

Klippenpfad_Text_NovizePost:
	.string "Sie haben gesagt, ich sehe\n"
	.string "meinen Bruder wieder.\p"
	.string "Ich muss nur genug geben.$"

Klippenpfad_Text_Arrive:
	.string "Auf den Felsen glimmen Lichter.\n"
	.string "Dazwischen graue Kutten.\p"
	.string "Und Leute aus dem Dorf.\p"
	.string "Niemand spricht. Alle starren\n"
	.string "in ein Becken voll Meerwasser.$"

Klippenpfad_Text_Prophet1:
	.string "STIMME: Hört ihr es?\p"
	.string "Kein Wind. Keine Welle.\n"
	.string "Das Meer hält den Atem an.\p"
	.string "Es wartet auf euch.$"

Klippenpfad_Text_Disciples:
	.string "DIE TIEFE: Das Meer nimmt.\n"
	.string "Das Meer gibt zurück.$"

Klippenpfad_Text_Prophet2:
	.string "Die Stimme kommt aus dem Nebel.\n"
	.string "Zu sehen ist niemand.\p"
	.string "STIMME: Einer von euch ist zum\n"
	.string "ersten Mal hier.\p"
	.string "Tritt vor, MARIN.\n"
	.string "Was ist dir das Liebste?$"

Klippenpfad_Text_MarinOffer:
	.string "MARIN: Das… das hier.\p"
	.string "MARIN hält ein kleines Boot aus\n"
	.string "Holz in den Händen.\p"
	.string "Sein Onkel hat es ihm\n"
	.string "geschnitzt. Er trägt es immer\l"
	.string "bei sich.\p"
	.string "MARIN: Wenn ich es hergebe…\n"
	.string "kommt er dann zurück?\p"
	.string "STIMME: Gib. Und frag nicht.$"

Klippenpfad_Text_BoatSinks:
	.string "Das kleine Boot schwimmt nicht.\p"
	.string "Es sinkt wie ein Stein, ohne\n"
	.string "einen einzigen Ring im Wasser.$"

Klippenpfad_Text_Prophet3:
	.string "STIMME: Das Meer hat dich\n"
	.string "gehört.\p"
	.string "Und es hört noch jemanden.$"

Klippenpfad_Text_KrabbyNoise:
	.string "KRABBY klappert laut mit den\n"
	.string "Scheren!$"

Klippenpfad_Text_RueneIntro:
	.string "Scheiße, da ist jemand!\n"
	.string "Ohne Kutte!\p"
	.string "Das KRABBY… Das Meer hat es\n"
	.string "ausgespuckt. Gib's zurück, du\l"
	.string "kleiner Dieb!$"

Klippenpfad_Text_RueneDefeat:
	.string "Verdammt… es wehrt sich?$"

Klippenpfad_Text_ImkeIntro:
	.string "Geh beiseite, RUNE, du\n"
	.string "Jammerlappen.\p"
	.string "Wer das Meer bestiehlt, den\n"
	.string "zieht es runter. Ich hab\l"
	.string "gesehen, wie das aussieht.\p"
	.string "Die Augen bleiben offen.$"

Klippenpfad_Text_ImkeDefeat:
	.string "Du kleines Arschloch.\n"
	.string "Das wirst du bereuen.$"

Klippenpfad_Text_Prophet4:
	.string "STIMME: Genug.\p"
	.string "Lasst das Kind gehen.\n"
	.string "Das Meer kennt seinen Namen.\p"
	.string "Es kannte auch den des Vaters.$"

Klippenpfad_Text_Marin1:
	.string "MARIN: {PLAYER}…\n"
	.string "Warum bist du hergekommen?\p"
	.string "Du hast alles kaputt gemacht,\n"
	.string "verdammt!\p"
	.string "Er hat mich gehört! Zum ersten\n"
	.string "Mal hat mir jemand zugehört!$"

Klippenpfad_Text_Marin2:
	.string "MARIN: Sag meiner Mutter, ich\n"
	.string "komme, wenn mein Onkel kommt.\p"
	.string "Geh nach Hause, {PLAYER}.$"

Klippenpfad_Text_Gone:
	.string "Der Nebel schließt sich um die\n"
	.string "Kutten. Dann ist es still.\p"
	.string "MARIN ist mit ihnen gegangen.\p"
	.string "Unten am Pfad rufen Stimmen.\n"
	.string "Sie suchen noch jemanden.\p"
	.string "Links oben in der Felswand ist\n"
	.string "ein dunkler Spalt. Eine Grotte.$"

Klippenpfad_Text_NoWayBack:
	.string "Unten am Pfad schwanken\n"
	.string "Laternen. Die TIEFE sucht dich.\p"
	.string "Dort hinunter geht es nicht.\n"
	.string "Bleibt nur die Grotte.$"

Klippenpfad_Text_Basin:
	.string "Ein Becken voll Meerwasser.\n"
	.string "Es ist eiskalt und ganz glatt.$"

Klippenpfad_Text_BasinAfter:
	.string "Auf dem Grund liegt nichts.\p"
	.string "Auch MARINS Boot ist nicht\n"
	.string "mehr da.$"

Klippenpfad_Text_Silent:
	.string "…$"
