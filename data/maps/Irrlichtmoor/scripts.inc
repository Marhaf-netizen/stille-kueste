@ Irrlichtmoor – Moor nördlich von Fennhusen (v1.6, seit v2.5.8 Labyrinth mit Trainern), Akt 1 Szene 4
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
	@ v2.5.13.10: besiegte Kutten HAUKE und TALEA sind weg (auch in älteren Spielständen)
	goto_if_not_defeated TRAINER_GRUNT_MT_PYRE_1, Irrlichtmoor_OnTransition_Talea
	setflag FLAG_UNUSED_0x2AF
Irrlichtmoor_OnTransition_Talea:
	goto_if_not_defeated TRAINER_GRUNT_MT_PYRE_2, Irrlichtmoor_OnTransition_Weiter
	setflag FLAG_UNUSED_0x2B0
Irrlichtmoor_OnTransition_Weiter:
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
	warpsilent MAP_IRRLICHTMOOR, 8, 64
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

@ ---------------------------------------------------------------
@ v2.5.8: Trainer im Moor (HAUKE und TALEA am Bohlenweg nach Salzhöft sind Pflicht, JELLE, ALKE, BENNE abseits)
@ v2.5.13.10 (Hinweis des Nutzers, 30.12.2026): nach dem Sieg sagen sie ihren Satz und verschwinden im Nebel
Irrlichtmoor_EventScript_Hauke::
	trainerbattle_single TRAINER_GRUNT_MT_PYRE_1, Irrlichtmoor_Text_HaukeIntro, Irrlichtmoor_Text_HaukeNiederlage, Irrlichtmoor_EventScript_HaukeWeg
	goto Irrlichtmoor_EventScript_HaukeWeg
	end

Irrlichtmoor_EventScript_HaukeWeg::
	lock
	faceplayer
	msgbox Irrlichtmoor_Text_HaukeDanach, MSGBOX_DEFAULT
	closemessage
	setvar VAR_0x8004, 0
	goto Irrlichtmoor_EventScript_KutteWeg

Irrlichtmoor_EventScript_Talea::
	trainerbattle_single TRAINER_GRUNT_MT_PYRE_2, Irrlichtmoor_Text_TaleaIntro, Irrlichtmoor_Text_TaleaNiederlage, Irrlichtmoor_EventScript_TaleaWeg
	goto Irrlichtmoor_EventScript_TaleaWeg
	end

Irrlichtmoor_EventScript_TaleaWeg::
	lock
	faceplayer
	msgbox Irrlichtmoor_Text_TaleaDanach, MSGBOX_DEFAULT
	closemessage
	setvar VAR_0x8004, 1
	goto Irrlichtmoor_EventScript_KutteWeg

Irrlichtmoor_EventScript_KutteWeg::
	fadescreen FADE_TO_BLACK
	goto_if_eq VAR_0x8004, 1, Irrlichtmoor_EventScript_KutteWegTalea
	setflag FLAG_UNUSED_0x2AF
	removeobject LOCALID_MOOR_HAUKE
	goto Irrlichtmoor_EventScript_KutteWegEnde
Irrlichtmoor_EventScript_KutteWegTalea:
	setflag FLAG_UNUSED_0x2B0
	removeobject LOCALID_MOOR_TALEA
Irrlichtmoor_EventScript_KutteWegEnde:
	fadescreen FADE_FROM_BLACK
	msgbox Irrlichtmoor_Text_KutteWeg, MSGBOX_DEFAULT
	release
	end

Irrlichtmoor_Text_KutteWeg:
	.string "Die Kutte ist im Nebel\n"
	.string "verschwunden.$"

Irrlichtmoor_EventScript_Jelle::
	trainerbattle_single TRAINER_GRUNT_MT_PYRE_3, Irrlichtmoor_Text_JelleIntro, Irrlichtmoor_Text_JelleNiederlage
	msgbox Irrlichtmoor_Text_JelleDanach, MSGBOX_AUTOCLOSE
	end

Irrlichtmoor_EventScript_Alke::
	trainerbattle_single TRAINER_GRUNT_MT_PYRE_4, Irrlichtmoor_Text_AlkeIntro, Irrlichtmoor_Text_AlkeNiederlage
	msgbox Irrlichtmoor_Text_AlkeDanach, MSGBOX_AUTOCLOSE
	end

Irrlichtmoor_EventScript_Benne::
	trainerbattle_single TRAINER_GRUNT_WEATHER_INST_5, Irrlichtmoor_Text_BenneIntro, Irrlichtmoor_Text_BenneNiederlage
	msgbox Irrlichtmoor_Text_BenneDanach, MSGBOX_AUTOCLOSE
	end

Irrlichtmoor_Text_HaukeIntro:
	.string "Halt. Der Weg nach SALZHÖFT\n"
	.string "gehört heute der TIEFE.\p"
	.string "Die Lichter haben dich\n"
	.string "durchgelassen? Ich nicht.$"

Irrlichtmoor_Text_HaukeNiederlage:
	.string "Verdammt … Dann geh halt.\n"
	.string "Das Meer merkt sich dich.$"

Irrlichtmoor_Text_HaukeDanach:
	.string "Was in SALZHÖFT in den\n"
	.string "Kisten liegt, geht dich nichts\l"
	.string "an. Hörst du?$"

Irrlichtmoor_Text_TaleaIntro:
	.string "Du hast unsere Lichter\n"
	.string "gesehen, oder?\p"
	.string "Hübsch, nicht? Sie halten so\n"
	.string "schön still an der Kette.$"

Irrlichtmoor_Text_TaleaNiederlage:
	.string "Scheiße. Der PROPHET wird\n"
	.string "nicht begeistert sein.$"

Irrlichtmoor_Text_TaleaDanach:
	.string "Lauf ruhig weiter. Oben\n"
	.string "warten Leute, die nicht so\l"
	.string "nett sind wie ich.$"

Irrlichtmoor_Text_JelleIntro:
	.string "Pst! Im Moorwasser beißt\n"
	.string "nachts was Großes an.\p"
	.string "Seit Wochen. Ich will wissen,\n"
	.string "was es ist. Aber erst du!$"

Irrlichtmoor_Text_JelleNiederlage:
	.string "Na gut. Dann sitz ich eben\n"
	.string "weiter allein hier.$"

Irrlichtmoor_Text_JelleDanach:
	.string "Manchmal zieht es an der\n"
	.string "Schnur, und es ist kein Fisch.\p"
	.string "Es ist ein Stiefel.\n"
	.string "Mit Socke drin.$"

Irrlichtmoor_Text_AlkeIntro:
	.string "Die Lichter da draußen?\n"
	.string "Die meisten sind echt.\p"
	.string "Nur die angebundenen nicht.\n"
	.string "Die armen Dinger …\p"
	.string "Willst du hören, was die\n"
	.string "Toten im Moor flüstern?$"

Irrlichtmoor_Text_AlkeNiederlage:
	.string "Sie flüstern: Lass die Hexe\n"
	.string "in Ruhe. Na schön.$"

Irrlichtmoor_Text_AlkeDanach:
	.string "UBBO hat den Lichtern\n"
	.string "geglaubt. Jetzt liegt er\l"
	.string "im Graben.\p"
	.string "Folg keinem Licht, das tanzt.$"

Irrlichtmoor_Text_BenneIntro:
	.string "Ich stech hier Torf, seit\n"
	.string "ich laufen kann.\p"
	.string "Und jetzt trau ich mich nicht\n"
	.string "mal mehr allein raus.\p"
	.string "Mal sehen, ob du dich\n"
	.string "wehren kannst!$"

Irrlichtmoor_Text_BenneNiederlage:
	.string "Du kannst es. Gut.\n"
	.string "Dann pass auf dich auf.$"

Irrlichtmoor_Text_BenneDanach:
	.string "Bleib auf den Bohlen. Neben\n"
	.string "den Brettern ist das Moor\l"
	.string "tiefer, als es aussieht.$"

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
