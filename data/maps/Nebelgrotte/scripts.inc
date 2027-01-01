@ Nebelgrotte (v0.7) – Szene 6: Flucht, Opfergaben, Boss
@ VAR_UNUSED_0x404E: 7 = Grotte betreten, 8 = Opferkammer gesehen,
@                    9 = Zobiris besiegt, Mütze des Vaters gefunden
@ FLAG_UNUSED_0x026: gesetzt = Kampf ohne Flucht und Fang (löscht sich nach dem Kampf)
@ FLAG_UNUSED_0x027: gesetzt = Zobiris versteckt
@ FLAG_UNUSED_0x028 bis 0x02A: Items eingesammelt
@ FLAG_UNUSED_0x02B: Zobiris schon einmal begegnet (kurze Szene beim nächsten Versuch)

Nebelgrotte_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Nebelgrotte_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Nebelgrotte_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Nebelgrotte_OnFrame
	.byte 0

Nebelgrotte_OnTransition:
	special Vermisst_Figuren   @ v2.3.7: Figuren der Vermisstenaufträge
	setflag FLAG_UNUSED_0x027
	call_if_unset FLAG_NEBEL_KAMMER_OFFEN, Nebelgrotte_EventScript_KammerZu
	end

@ v2.5.13.7: Solange die Schriftwand steht, sind die Items der Kammer versteckt
@ (die Flags werden beim Öffnen gelöscht; vorher kann sie niemand aufheben).
Nebelgrotte_EventScript_KammerZu:
	setflag FLAG_NEBEL_RIESENNUGGET
	setflag FLAG_NEBEL_TM_ERDBEBEN
	return

@ Nach dem Boss liegt die Mütze nicht mehr zwischen den Kerzen
Nebelgrotte_OnLoad:
	call_if_ge VAR_UNUSED_0x404E, 9, Nebelgrotte_EventScript_RemoveCap
	call_if_set FLAG_NEBEL_KAMMER_OFFEN, Nebelgrotte_EventScript_KammerKacheln
	end

Nebelgrotte_EventScript_RemoveCap:
	setmetatile 9, 14, METATILE_Nebelgrotte_Sand, TRUE
	return

Nebelgrotte_OnFrame:
	map_script_2 VAR_UNUSED_0x404E, 6, Nebelgrotte_EventScript_Enter
	.2byte 0

Nebelgrotte_EventScript_Enter::
	lockall
	msgbox Nebelgrotte_Text_Enter, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 7
	releaseall
	end

@ ---------------------------------------------------------------
@ Opferkammer
Nebelgrotte_EventScript_Chamber::
	lockall
	fadeoutbgm 1
	applymovement LOCALID_PLAYER, Nebelgrotte_Movement_WalkIn
	waitmovement 0
	playbgm MUS_SEALED_CHAMBER, TRUE
	msgbox Nebelgrotte_Text_Chamber, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_KRABBY, CRY_MODE_NORMAL
	msgbox Nebelgrotte_Text_ChamberKrabby, MSGBOX_DEFAULT
	waitmoncry
	setvar VAR_UNUSED_0x404E, 8
	releaseall
	end

@ Nordausgang der Kammer erst nach dem Boss
Nebelgrotte_EventScript_NotYet::
	lockall
	msgbox Nebelgrotte_Text_NotYet, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Nebelgrotte_Movement_StepBack
	waitmovement 0
	releaseall
	end

Nebelgrotte_EventScript_Cap::
	lockall
	goto_if_ge VAR_UNUSED_0x404E, 9, Nebelgrotte_EventScript_CapGone
	goto_if_set FLAG_UNUSED_0x02B, Nebelgrotte_EventScript_CapAgain
	msgbox Nebelgrotte_Text_Cap1, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_KRABBY, CRY_MODE_NORMAL
	msgbox Nebelgrotte_Text_Cap2, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	fadeoutbgm 1
	delay 40
	msgbox Nebelgrotte_Text_Eyes, MSGBOX_DEFAULT
	setflag FLAG_UNUSED_0x02B
	goto Nebelgrotte_EventScript_Boss

Nebelgrotte_EventScript_CapAgain:
	msgbox Nebelgrotte_Text_CapAgain, MSGBOX_DEFAULT
Nebelgrotte_EventScript_Boss:
	closemessage
	clearflag FLAG_UNUSED_0x027
	addobject LOCALID_GROTTE_ZOBIRIS
	playse SE_PIN
	applymovement LOCALID_PLAYER, Nebelgrotte_Movement_LookRight
	waitmovement 0
	applymovement LOCALID_GROTTE_ZOBIRIS, Nebelgrotte_Movement_Attack
	waitmovement 0
	playmoncry SPECIES_SABLEYE, CRY_MODE_ENCOUNTER
	msgbox Nebelgrotte_Text_Attack, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_SABLEYE, 11
	setflag FLAG_UNUSED_0x026
	special BattleSetup_StartLegendaryBattle
	waitstate
	playbgm MUS_SEALED_CHAMBER, TRUE
	applymovement LOCALID_GROTTE_ZOBIRIS, Nebelgrotte_Movement_Retreat
	waitmovement 0
	msgbox Nebelgrotte_Text_Tag, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_GROTTE_ZOBIRIS, Nebelgrotte_Movement_Leave
	waitmovement 0
	setflag FLAG_UNUSED_0x027
	removeobject LOCALID_GROTTE_ZOBIRIS
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	msgbox Nebelgrotte_Text_TakeCap, MSGBOX_DEFAULT
	call Nebelgrotte_EventScript_RemoveCap
	special DrawWholeMapView
	playfanfare MUS_OBTAIN_ITEM
	message Nebelgrotte_Text_GotCap
	waitmessage
	waitfanfare
	msgbox Nebelgrotte_Text_Thoughts, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	applymovement LOCALID_PLAYER, Nebelgrotte_Movement_LookDown
	waitmovement 0
	msgbox Nebelgrotte_Text_Voices, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 9
	releaseall
	end

Nebelgrotte_EventScript_CapGone:
	msgbox Nebelgrotte_Text_CapGone, MSGBOX_DEFAULT
	releaseall
	end

Nebelgrotte_Movement_WalkIn:
	walk_slow_up
	walk_slow_up
	walk_slow_up
	step_end

Nebelgrotte_Movement_StepBack:
	walk_down
	step_end

Nebelgrotte_Movement_LookRight:
	face_right
	emote_exclamation_mark
	delay_16
	step_end

Nebelgrotte_Movement_LookDown:
	face_down
	emote_exclamation_mark
	delay_16
	step_end

@ von (14,15) nach (10,15)
Nebelgrotte_Movement_Attack:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	step_end

Nebelgrotte_Movement_Retreat:
	walk_slow_right
	face_left
	step_end

Nebelgrotte_Movement_Leave:
	delay_16
	walk_slow_right
	walk_right
	walk_right
	step_end

@ ---------------------------------------------------------------
@ Süßwasserquelle: heilt das Team (auf der Flucht ist das Center nicht erreichbar)
Nebelgrotte_EventScript_Spring::
	lockall
	msgbox Nebelgrotte_Text_Spring, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special HealPlayerParty
	playfanfare MUS_HEAL
	waitfanfare
	fadescreen FADE_FROM_BLACK
	msgbox Nebelgrotte_Text_SpringHealed, MSGBOX_DEFAULT
	releaseall
	end

@ ---------------------------------------------------------------
@ Opfergaben
Nebelgrotte_EventScript_Candle::
	msgbox Nebelgrotte_Text_Candle, MSGBOX_SIGN
	end

Nebelgrotte_EventScript_MarinsBoat::
	msgbox Nebelgrotte_Text_MarinsBoat, MSGBOX_SIGN
	end

Nebelgrotte_EventScript_Bottle::
	msgbox Nebelgrotte_Text_Bottle, MSGBOX_SIGN
	end

Nebelgrotte_EventScript_Shells::
	msgbox Nebelgrotte_Text_Shells, MSGBOX_SIGN
	end

Nebelgrotte_EventScript_Ball::
	msgbox Nebelgrotte_Text_Ball, MSGBOX_SIGN
	end

Nebelgrotte_EventScript_Doll::
	msgbox Nebelgrotte_Text_Doll, MSGBOX_SIGN
	end

Nebelgrotte_EventScript_Lantern::
	msgbox Nebelgrotte_Text_Lantern, MSGBOX_SIGN
	end

Nebelgrotte_EventScript_Boots::
	msgbox Nebelgrotte_Text_Boots, MSGBOX_SIGN
	end

Nebelgrotte_EventScript_Bowl::
	msgbox Nebelgrotte_Text_Bowl, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------
Nebelgrotte_Text_Enter:
	.string "Drinnen ist es eiskalt. Wasser\n"
	.string "tropft von den Wänden.\p"
	.string "Draußen rufen die Stimmen noch\n"
	.string "immer nach dir.\p"
	.string "Aber von irgendwo weht Luft\n"
	.string "herein. Es muss einen zweiten\l"
	.string "Ausgang geben.$"

Nebelgrotte_Text_Chamber:
	.string "Kerzen. Überall brennen Kerzen.\p"
	.string "Im Sand liegen Puppen, Stiefel,\n"
	.string "Flaschen, Muscheln. Hunderte\l"
	.string "Dinge, dicht an dicht.\p"
	.string "Und POKéBÄLLE. Alle offen.\n"
	.string "Alle leer.\p"
	.string "Was mit den POKéMON passiert\n"
	.string "ist, steht nirgends.\p"
	.string "Das sind die Opfer der TIEFE.\p"
	.string "Das Meer hat sie nie geholt.$"

Nebelgrotte_Text_ChamberKrabby:
	.string "KRABBY wird unruhig. Es starrt\n"
	.string "auf die Kerzen in der Mitte.$"

Nebelgrotte_Text_NotYet:
	.string "KRABBY will nicht weiter.\p"
	.string "Es starrt auf etwas Blaues\n"
	.string "zwischen den Kerzen.$"

Nebelgrotte_Text_Cap1:
	.string "Eine blaue Mütze. Der Schirm\n"
	.string "ist weiß vom Salz.\p"
	.string "Innen sind zwei Buchstaben\n"
	.string "eingenäht. Das war MUTTER.\p"
	.string "Es ist die Mütze deines Vaters.$"

Nebelgrotte_Text_Cap2:
	.string "KRABBY legt ganz vorsichtig\n"
	.string "eine Schere darauf.$"

Nebelgrotte_Text_Eyes:
	.string "Im Dunkeln gehen zwei Lichter\n"
	.string "an. Das sind keine Kerzen.\p"
	.string "Das sind Augen.$"

Nebelgrotte_Text_CapAgain:
	.string "Du greifst noch einmal nach\n"
	.string "der Mütze.\p"
	.string "Wieder leuchten die Augen auf.$"

Nebelgrotte_Text_Attack:
	.string "ZOBIRIS faucht! Es verteidigt\n"
	.string "seinen Schatz!$"

Nebelgrotte_Text_Tag:
	.string "ZOBIRIS weicht zurück.\p"
	.string "An seinem Hals hängt eine Marke\n"
	.string "aus Blech. Jemand hat einen\l"
	.string "Namen hineingeritzt.\p"
	.string "Es ist nicht wild. Es hat\n"
	.string "einmal jemandem gehört.\p"
	.string "Auch ZOBIRIS war ein Opfer.\p"
	.string "Wer es hier ausgesetzt hat,\n"
	.string "hat nicht damit gerechnet,\l"
	.string "dass es überlebt.$"

Nebelgrotte_Text_TakeCap:
	.string "Es verschwindet im Dunkeln.\p"
	.string "Du hebst die Mütze auf.$"

Nebelgrotte_Text_GotCap:
	.string "{PLAYER} steckt die MÜTZE\n"
	.string "des Vaters ein.$"

Nebelgrotte_Text_Thoughts:
	.string "Sie lag nicht am Strand wie\n"
	.string "Treibgut.\p"
	.string "Jemand hat sie hergebracht und\n"
	.string "Kerzen darum aufgestellt.$"

Nebelgrotte_Text_Voices:
	.string "STIMMEN: Da war etwas! In der\n"
	.string "Kammer! Lauft!\p"
	.string "Im Norden strömt Luft herein.\n"
	.string "Schnell weg hier!$"

Nebelgrotte_Text_CapGone:
	.string "Hier lag Vaters Mütze.\n"
	.string "Die Kerzen brennen noch.$"

Nebelgrotte_Text_Spring:
	.string "Aus dem Fels rinnt klares\n"
	.string "Wasser. Es schmeckt nicht\l"
	.string "nach Salz.\p"
	.string "Dein Team trinkt und ruht sich\n"
	.string "einen Moment aus.$"

Nebelgrotte_Text_SpringHealed:
	.string "Dein Team ist wieder fit!$"

Nebelgrotte_Text_Candle:
	.string "Eine Kerze. Das Wachs ist\n"
	.string "frisch.$"

Nebelgrotte_Text_MarinsBoat:
	.string "Ein kleines Boot aus Holz.\n"
	.string "Es ist noch nass.\p"
	.string "Das ist MARINS Boot!\p"
	.string "Es ist durch das Becken hierher\n"
	.string "gespült worden.\p"
	.string "Das Meer hat es nicht genommen.\n"
	.string "Und MARIN weiß es nicht.$"

Nebelgrotte_Text_Bottle:
	.string "In der Flasche steckt ein\n"
	.string "Zettel:\p"
	.string "“Nimm meinen Ring.\n"
	.string "Aber gib mir TJARK zurück.”$"

Nebelgrotte_Text_Shells:
	.string "Muscheln, sorgfältig zu einem\n"
	.string "Haufen gelegt.$"

Nebelgrotte_Text_Ball:
	.string "Ein POKéBALL. Offen und leer.\p"
	.string "Auf der Schale steht mit\n"
	.string "Kreide: “Verzeih mir.”$"

Nebelgrotte_Text_Doll:
	.string "Eine nasse Stoffpuppe.\p"
	.string "Ein Ohr ist ganz dünn. Jemand\n"
	.string "hat sie oft daran gehalten.\p"
	.string "Ein Kind gibt so etwas nicht\n"
	.string "her. Nicht, solange es lebt.$"

Nebelgrotte_Text_Lantern:
	.string "Eine Bootslaterne.\n"
	.string "Das Glas ist noch warm.$"

Nebelgrotte_Text_Boots:
	.string "Ein Paar Fischerstiefel.\p"
	.string "Sie sind trocken. Die waren\n"
	.string "nie auf See.$"

Nebelgrotte_Text_Bowl:
	.string "Eine Schale voller Münzen\n"
	.string "und Ringe.$"

@ ---------------------------------------------------------------
@ v2.5.13.7: SCHRIFT DER ALTEN an der Nordwand (14,5). Ohne SCHRIFTLESER nur Punkte, mit ihm die
@ Übersetzung; dann mit STÄRKE (Orden 3, ein POKéMON mit der Attacke) die Wand schieben. Dahinter die
@ Kammer (12-16, 2-4) mit RIESENNUGGET und TM ERDBEBEN. Kacheln der offenen Kammer: kammer.inc
@ (erzeugt von tools/claude/gen_nebelgrotte.py).
Nebelgrotte_EventScript_Schrift::
	lockall
	goto_if_set FLAG_NEBEL_KAMMER_OFFEN, Nebelgrotte_EventScript_SchriftEnde
	braillemsgbox Nebelgrotte_Braille_Wand1
	braillemsgbox Nebelgrotte_Braille_Wand2
	checkitem ITEM_SCHRIFTLESER
	goto_if_eq VAR_RESULT, FALSE, Nebelgrotte_EventScript_SchriftOhneLeser
	msgbox Nebelgrotte_Text_SchriftLeser, MSGBOX_DEFAULT
	msgbox Nebelgrotte_Text_SchriftWand, MSGBOX_DEFAULT
	checkfieldmove FIELD_MOVE_STRENGTH, TRUE
	goto_if_eq VAR_RESULT, PARTY_SIZE, Nebelgrotte_EventScript_SchriftOhneStaerke
	setfieldeffectargument 0, VAR_RESULT
	msgbox Nebelgrotte_Text_StaerkeFrage, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Nebelgrotte_EventScript_SchriftEnde
	closemessage
	dofieldeffect FLDEFF_USE_STRENGTH
	waitstate
	msgbox Nebelgrotte_Text_StaerkeEingesetzt, MSGBOX_DEFAULT
	closemessage
	playse SE_M_STRENGTH
	setvar VAR_0x8004, 1  @ vertical pan
	setvar VAR_0x8005, 1  @ horizontal pan
	setvar VAR_0x8006, 8  @ num shakes
	setvar VAR_0x8007, 5  @ shake delay
	special ShakeCamera
	setflag FLAG_NEBEL_KAMMER_OFFEN
	call Nebelgrotte_EventScript_KammerKacheln
	special DrawWholeMapView
	playse SE_M_ROCK_THROW
	clearflag FLAG_NEBEL_RIESENNUGGET
	clearflag FLAG_NEBEL_TM_ERDBEBEN
	addobject LOCALID_NEBEL_NUGGET
	addobject LOCALID_NEBEL_TM
	msgbox Nebelgrotte_Text_KammerOffen, MSGBOX_DEFAULT
Nebelgrotte_EventScript_SchriftEnde:
	releaseall
	end

Nebelgrotte_EventScript_SchriftOhneLeser:
	msgbox Nebelgrotte_Text_SchriftOhneLeser, MSGBOX_DEFAULT
	releaseall
	end

Nebelgrotte_EventScript_SchriftOhneStaerke:
	msgbox Nebelgrotte_Text_SchriftOhneStaerke, MSGBOX_DEFAULT
	releaseall
	end

	.include "data/maps/Nebelgrotte/kammer.inc"

Nebelgrotte_Braille_Wand1:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "WER STARK IST\n"
	.braille "SCHIEBE DIE\n"
	.braille "WAND.$"

Nebelgrotte_Braille_Wand2:
	brailleformat 1, 0, 27, 19, 4, 3
	.braille "DAHINTER\n"
	.braille "RUHT WAS DAS\n"
	.braille "MEER NICHT\n"
	.braille "BEKAM.$"

Nebelgrotte_Text_SchriftOhneLeser:
	.string "Lauter Punkte im Stein.\n"
	.string "Sie ergeben für dich keinen\l"
	.string "Sinn.$"

Nebelgrotte_Text_SchriftLeser:
	.string "Der SCHRIFTLESER piept und\n"
	.string "übersetzt die Punkte:$"

Nebelgrotte_Text_SchriftWand:
	.string "“Wer stark ist, schiebe die\n"
	.string "Wand.\p"
	.string "Dahinter ruht, was das Meer\n"
	.string "nicht bekam.”$"

Nebelgrotte_Text_SchriftOhneStaerke:
	.string "Die Wand ist schwer wie ein\n"
	.string "Fels. Nur ein sehr starkes\l"
	.string "POKéMON könnte sie schieben.$"

Nebelgrotte_Text_StaerkeFrage:
	.string "Unten an der Wand ist ein\n"
	.string "Spalt. Sie liegt nur lose auf.\p"
	.string "Möchtest du STÄRKE einsetzen?$"

Nebelgrotte_Text_StaerkeEingesetzt:
	.string "{STR_VAR_1} setzt STÄRKE ein\n"
	.string "und stemmt sich gegen die Wand!$"

Nebelgrotte_Text_KammerOffen:
	.string "Knirschend gleitet die Wand\n"
	.string "zur Seite.\p"
	.string "Dahinter liegt eine kleine\n"
	.string "Kammer, trocken und still.\l"
	.string "Seit Jahrhunderten unberührt.$"
