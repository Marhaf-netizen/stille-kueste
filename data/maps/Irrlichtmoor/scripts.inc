@ Irrlichtmoor – Moor nördlich von Fennhusen (v1.6), Akt 1 Szene 4
@ VAR_UNUSED_0x404E: 19 = Moor betreten, 20 = Marin vor der Hütte besiegt,
@                    21 = Versteck durchsucht (Funkgerät und Seekarte)
@ Rätsel: In jeder der drei Gabelungen tanzen falsche Lichter (Irrlichter); das echte Licht hält still
@ (ein angebundenes LICHTEL der TIEFE). Auf den falschen Zweigen liegt ein Trigger "Graben".
@ FLAG_UNUSED_0x035: gesetzt = Marin versteckt (er erscheint nur in der Szene vor der Hütte).

Irrlichtmoor_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Irrlichtmoor_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Irrlichtmoor_OnResume
	.byte 0

Irrlichtmoor_OnTransition:
	special Vermisst_Figuren   @ v2.3.7: Figuren der Vermisstenaufträge
	call Grauwasser_EventScript_SetTime
	setflag FLAG_UNUSED_0x035
	end

Irrlichtmoor_OnResume:
	call Grauwasser_EventScript_SetTime
	end

@ v1.8: Bohlenweg nach Salzhöft (oben rechts); vor der Moorlaterne (Stand 24) noch nicht
Irrlichtmoor_EventScript_NachNorden::
	goto_if_ge VAR_UNUSED_0x404E, 24, Irrlichtmoor_EventScript_NachNordenFrei
	lockall
	msgbox Irrlichtmoor_Text_NachNorden, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkDown
	waitmovement 0
	releaseall
Irrlichtmoor_EventScript_NachNordenFrei:
	end

Irrlichtmoor_Text_NachNorden:
	.string "Die Bohlen führen weiter nach\n"
	.string "Norden, nach SALZHÖFT.\p"
	.string "Aber erst muss ich zurück nach\n"
	.string "FENNHUSEN. Zu HANNE.$"

@ ---------------------------------------------------------------
@ Ankunft am Rand des Moors
Irrlichtmoor_EventScript_Ankunft::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	delay 20
	msgbox Irrlichtmoor_Text_Ankunft, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 19
	releaseall
	end

@ ---------------------------------------------------------------
@ Falscher Zweig: die Bohle bricht, Krabby zieht den Spieler heraus
Irrlichtmoor_EventScript_Graben::
	lockall
	playse SE_M_DIVE
	msgbox Irrlichtmoor_Text_Graben1, MSGBOX_DEFAULT
	special VaterMon_Puffern
	playmoncry VAR_0x8009, CRY_MODE_NORMAL
	msgbox Irrlichtmoor_Text_Graben2, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	fadescreen FADE_TO_BLACK
	warpsilent MAP_IRRLICHTMOOR, 11, 40
	waitstate
	releaseall
	end

@ ---------------------------------------------------------------
@ Lichter in den Gabelungen
Irrlichtmoor_EventScript_Irrlicht::
	lock
	playmoncry SPECIES_LITWICK, CRY_MODE_NORMAL
	msgbox Irrlichtmoor_Text_Irrlicht, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Irrlichtmoor_EventScript_EchtesLicht::
	lock
	msgbox Irrlichtmoor_Text_EchtesLicht, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------
@ Vor der Hütte: Marin in der grauen Kutte (Rivalenkampf 2)
Irrlichtmoor_EventScript_Marin::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	msgbox Irrlichtmoor_Text_Huette, MSGBOX_DEFAULT
	closemessage
	opendoor 11, 5
	waitdooranim
	clearflag FLAG_UNUSED_0x035
	addobject LOCALID_MOOR_MARIN
	applymovement LOCALID_MOOR_MARIN, Irrlichtmoor_Movement_MarinRaus
	waitmovement 0
	closedoor 11, 5
	waitdooranim
	playse SE_PIN
	applymovement LOCALID_MOOR_MARIN, Common_Movement_ExclamationMark
	waitmovement 0
	playbgm MUS_ENCOUNTER_BRENDAN, FALSE
	msgbox Irrlichtmoor_Text_Marin1, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_WALLY_VR_2, Irrlichtmoor_Text_MarinNiederlage
	msgbox Irrlichtmoor_Text_Marin2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MOOR_MARIN, Irrlichtmoor_Movement_MarinWeg
	waitmovement 0
	removeobject LOCALID_MOOR_MARIN
	setflag FLAG_UNUSED_0x035
	savebgm MUS_DUMMY
	fadedefaultbgm
	msgbox Irrlichtmoor_Text_MarinWeg, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 20
	releaseall
	end

Irrlichtmoor_Movement_MarinRaus:
	walk_down
	walk_down
	step_end

Irrlichtmoor_Movement_MarinWeg:
	walk_left
	walk_left
	walk_left
	walk_up
	walk_up
	walk_up
	step_end

Irrlichtmoor_EventScript_Schild::
	msgbox Irrlichtmoor_Text_Schild, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------
Irrlichtmoor_Text_Ankunft:
	.string "Nebel liegt über dem Moor.\n"
	.string "Zwischen den Gräben führt ein\l"
	.string "schmaler Bohlenweg nach Norden.\p"
	.string "Weit draußen tanzen Lichter\n"
	.string "über dem schwarzen Wasser.\p"
	.string "IRRLICHTER.$"

Irrlichtmoor_Text_Graben1:
	.string "Die Bohle gibt nach!\p"
	.string "Du stürzt in den Graben.\n"
	.string "Das Wasser ist eiskalt und\l"
	.string "schwarz wie Teer.\p"
	.string "Unten streift etwas dein Bein.\n"
	.string "Ein Ast? Ein Stiefel?\l"
	.string "Eine Hand?$"

Irrlichtmoor_Text_Graben2:
	.string "Etwas packt dich am Ärmel.\p"
	.string "{STR_VAR_1} zieht dich mit aller\n"
	.string "Kraft ans Ufer.\p"
	.string "Als du wieder Luft bekommst,\n"
	.string "ist das Licht fort. Du bist\l"
	.string "zurück am Rand des Moors.$"

Irrlichtmoor_Text_Irrlicht:
	.string "Das Licht tanzt über dem\n"
	.string "Wasser. Es lockt dich.\p"
	.string "Als du die Hand ausstreckst,\n"
	.string "weicht es zurück. Es kichert.$"

Irrlichtmoor_Text_EchtesLicht:
	.string "Dieses Licht hält still.\p"
	.string "Es ist ein LICHTEL. Um seinen\n"
	.string "Fuß liegt eine dünne Kette.\l"
	.string "Sie hängt an einem Pflock.\p"
	.string "Jemand hat es hier angebunden.\n"
	.string "Als Wegweiser.$"

Irrlichtmoor_Text_Huette:
	.string "Mitten im Moor steht eine\n"
	.string "Hütte. Hinter den Brettern vor\l"
	.string "dem Fenster brennt Licht.$"

Irrlichtmoor_Text_Marin1:
	.string "Eine Gestalt in grauer Kutte.\n"
	.string "Sie schiebt die Kapuze zurück.\p"
	.string "Es ist MARIN.\p"
	.string "MARIN: …Du.\n"
	.string "Wie bist du durchs Moor\l"
	.string "gekommen?\p"
	.string "Die Lichter führen jeden in\n"
	.string "den Graben. Jeden, der nicht\l"
	.string "zu uns gehört.\p"
	.string "Ja, guck nur. Die Kutte.\n"
	.string "Ich gehör jetzt dazu.\p"
	.string "Die haben mir zugehört.\n"
	.string "Das hat sonst keiner.\p"
	.string "Und jetzt hau ab. Das hier\n"
	.string "geht dich nichts an.\p"
	.string "…Nein?\n"
	.string "Dann eben so.$"

Irrlichtmoor_Text_MarinNiederlage:
	.string "MARIN: Scheiße …\n"
	.string "Du warst immer schon besser.$"

Irrlichtmoor_Text_Marin2:
	.string "MARIN: Hör auf, mich so\n"
	.string "anzuglotzen, verdammt!\p"
	.string "Glaubst du, ich weiß nicht,\n"
	.string "wie das aussieht?\p"
	.string "Mein Onkel ist da draußen.\n"
	.string "Dein Vater auch.\p"
	.string "Der PROPHET sagt, das Meer\n"
	.string "gibt sie zurück. Wenn wir ihm\l"
	.string "geben, was es will.\p"
	.string "Die Lichter? Das sind nur\n"
	.string "LICHTEL. Wir binden sie an,\l"
	.string "damit unsere Leute den Weg\l"
	.string "finden. Tut ihnen nicht weh.\p"
	.string "Er sieht dich nicht an.\p"
	.string "MARIN: Geh nach Hause.\n"
	.string "Geh einfach nach Hause.$"

Irrlichtmoor_Text_MarinWeg:
	.string "MARIN verschwindet im Nebel.\p"
	.string "Die Tür der Hütte ist nicht\n"
	.string "abgeschlossen.$"

Irrlichtmoor_Text_Schild:
	.string "IRRLICHTMOOR\n"
	.string "Nicht vom Bohlenweg abweichen!\p"
	.string "Darunter hat jemand mit dem\n"
	.string "Messer geritzt:\l"
	.string "“Folg keinem Licht, das tanzt.”$"
