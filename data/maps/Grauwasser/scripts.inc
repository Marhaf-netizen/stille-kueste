@ Grauwasser – Fischerdorf (v0.5)
@ VAR_UNUSED_0x404E: 0 = Tag, 1 = nach Marin (Abend beginnt),
@                    2 = Abend gesehen, 3 = Mutter hat gesprochen,
@                    4 = Logbuch gelesen, 5 und 6: siehe Klippenpfad,
@                    7 bis 9: siehe Nebelgrotte, 10 und 11: siehe Ankerbrück
@ FLAG_UNUSED_0x021: gesetzt = Mutter und Boot (Abend) versteckt
@ FLAG_UNUSED_0x022: gesetzt = Dorfbewohner (Tag) und Mutter im Haus versteckt

Grauwasser_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Grauwasser_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Grauwasser_OnResume
	map_script MAP_SCRIPT_ON_LOAD, Grauwasser_OnResume
	.byte 0

Grauwasser_OnTransition:
	setflag FLAG_VISITED_DEWFORD_TOWN   @ v2.3.11: Flugziel
	special Vermisst_Figuren   @ v2.3.7: Figuren der Vermisstenaufträge
	call Grauwasser_EventScript_SetTime
	setflag FLAG_UNUSED_0x033
	call Grauwasser_EventScript_AnglerSichtbar   @ v2.5.15
	goto_if_ge VAR_UNUSED_0x404E, 1, Grauwasser_EventScript_SetEvening
	setflag FLAG_UNUSED_0x021
	clearflag FLAG_UNUSED_0x022
	end

Grauwasser_EventScript_SetEvening::
	clearflag FLAG_UNUSED_0x021
	setflag FLAG_UNUSED_0x022
	end

Grauwasser_OnResume:
	call Grauwasser_EventScript_SetTime
	end

@ Tageszeit folgt der Story, nicht der Uhr: Tag 12 Uhr, Abend 20 Uhr, ab Akt 1 (15) Morgen 9 Uhr
Grauwasser_EventScript_SetTime::
	setvar VAR_0x8004, 12
	goto_if_lt VAR_UNUSED_0x404E, 1, Grauwasser_EventScript_SetTimeApply
	setvar VAR_0x8004, 20
	goto_if_lt VAR_UNUSED_0x404E, 15, Grauwasser_EventScript_SetTimeApply
	setvar VAR_0x8004, 9
	goto_if_lt VAR_UNUSED_0x404E, 31, Grauwasser_EventScript_SetTimeApply
	setvar VAR_0x8004, 23
	goto_if_lt VAR_UNUSED_0x404E, 33, Grauwasser_EventScript_SetTimeApply
	setvar VAR_0x8004, 9
Grauwasser_EventScript_SetTimeApply:
	special SetStoryHoursOverride
	return

@ ---------------------------------------------------------------
@ Szene 4: Grauwasser am Abend
Grauwasser_EventScript_Evening::
	lockall
	removeobject LOCALID_GRAUWASSER_WOMAN
	removeobject LOCALID_GRAUWASSER_FISHER
	removeobject LOCALID_GRAUWASSER_BOY
	delay 16
	msgbox Grauwasser_Text_EveningIntro, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 2
	releaseall
	end

Grauwasser_EventScript_Mom::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 11, Grauwasser_EventScript_MomCalled
	goto_if_ge VAR_UNUSED_0x404E, 9, Grauwasser_EventScript_MomCap
	goto_if_ge VAR_UNUSED_0x404E, 6, Grauwasser_EventScript_MomAfterAssembly
	goto_if_ge VAR_UNUSED_0x404E, 4, Grauwasser_EventScript_MomAfterLog
	goto_if_ge VAR_UNUSED_0x404E, 3, Grauwasser_EventScript_MomRepeat
	msgbox Grauwasser_Text_Mom1, MSGBOX_DEFAULT
	msgbox Grauwasser_Text_Mom2, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 3
	release
	end

Grauwasser_EventScript_MomRepeat::
	msgbox Grauwasser_Text_MomRepeat, MSGBOX_DEFAULT
	release
	end

Grauwasser_EventScript_MomAfterLog::
	msgbox Grauwasser_Text_MomAfterLog, MSGBOX_DEFAULT
	release
	end

Grauwasser_EventScript_MomAfterAssembly::
	msgbox Grauwasser_Text_MomAfterAssembly, MSGBOX_DEFAULT
	release
	end

Grauwasser_EventScript_MomCalled::
	msgbox Grauwasser_Text_MomCalled, MSGBOX_DEFAULT
Grauwasser_EventScript_MomCap::
	msgbox Grauwasser_Text_MomCap, MSGBOX_DEFAULT
	release
	end

@ Das leere Boot und das Logbuch
Grauwasser_EventScript_Boat::
	lockall
	goto_if_ge VAR_UNUSED_0x404E, 4, Grauwasser_EventScript_BoatAgain
	goto_if_lt VAR_UNUSED_0x404E, 3, Grauwasser_EventScript_BoatTooEarly
	msgbox Grauwasser_Text_Boat1, MSGBOX_DEFAULT
	msgbox Grauwasser_Text_Logbook, MSGBOX_DEFAULT
	playmoncry SPECIES_KRABBY, CRY_MODE_NORMAL
	msgbox Grauwasser_Text_Krabby, MSGBOX_DEFAULT
	waitmoncry
	playfanfare MUS_OBTAIN_ITEM
	message Grauwasser_Text_TookLogbook
	waitmessage
	waitfanfare
	call Grauwasser_EventScript_Geraet
	msgbox Grauwasser_Text_Boat2, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 4
	releaseall
	end

@ v1.3: Der Pokedex des Vaters liegt neben dem Logbuch. Er erfasst Krabby
@ und zeigt danach nur NICHT AKTIVIERT; bis zum Labor ist er ein Basis-Item.
@ FLAG_UNUSED_0x033: gesetzt = Krabby (Objekt am Steg) versteckt
Grauwasser_EventScript_Geraet::
	msgbox Grauwasser_Text_Geraet1, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	waitse
	delay 20
	playse SE_PIN
	waitse
	delay 20
	@ Seit v2.4: KRABBY laeuft als Begleiter mit; der Spieler dreht sich zu ihm um (kein Ball mehr).
	@ Ohne sichtbaren Begleiter kommt das KRABBY am Steg (11,9) wie bisher hinzu.
	setvar VAR_0x8007, 0
	getdirectiontoface VAR_0x8005, OBJ_EVENT_ID_PLAYER, OBJ_EVENT_ID_FOLLOWER
	call_if_eq VAR_0x8005, DIR_NONE, Grauwasser_EventScript_GeraetKrabbyObjekt
	call_if_eq VAR_0x8005, DIR_NORTH, Grauwasser_EventScript_GeraetBlickHoch
	call_if_eq VAR_0x8005, DIR_SOUTH, Grauwasser_EventScript_GeraetBlickRunter
	call_if_eq VAR_0x8005, DIR_WEST, Grauwasser_EventScript_GeraetBlickLinks
	call_if_eq VAR_0x8005, DIR_EAST, Grauwasser_EventScript_GeraetBlickRechts
	playmoncry SPECIES_KRABBY, CRY_MODE_NORMAL
	msgbox Grauwasser_Text_Geraet2, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	playse SE_M_CONFUSE_RAY
	setvar VAR_0x8004, 3
	special Geraet_Lichtstrahl
	delay 4
	setvar VAR_0x8004, 6
	special Geraet_Lichtstrahl
	delay 4
	setvar VAR_0x8004, 9
	special Geraet_Lichtstrahl
	delay 4
	setvar VAR_0x8004, 12
	special Geraet_Lichtstrahl
	delay 40
	setvar VAR_0x8004, 8
	special Geraet_Lichtstrahl
	delay 4
	setvar VAR_0x8004, 4
	special Geraet_Lichtstrahl
	delay 4
	setvar VAR_0x8004, 0
	special Geraet_Lichtstrahl
	waitse
	special Geraet_PokedexNeu
	playse SE_DEX_PAGE
	msgbox Grauwasser_Text_Geraet3, MSGBOX_DEFAULT
	playse SE_PIN
	msgbox Grauwasser_Text_Geraet4, MSGBOX_DEFAULT
	closemessage
	call_if_eq VAR_0x8007, 1, Grauwasser_EventScript_GeraetKrabbyWeg
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	giveitem ITEM_DEVON_SCOPE
	msgbox Grauwasser_Text_Geraet5, MSGBOX_DEFAULT
	return

Grauwasser_EventScript_GeraetKrabbyObjekt:
	setvar VAR_0x8007, 1
	addobject LOCALID_GRAUWASSER_KRABBY
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	return

Grauwasser_EventScript_GeraetKrabbyWeg:
	removeobject LOCALID_GRAUWASSER_KRABBY
	return

Grauwasser_EventScript_GeraetBlickHoch:
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	return

Grauwasser_EventScript_GeraetBlickRunter:
	applymovement LOCALID_PLAYER, Common_Movement_FaceDown
	waitmovement 0
	return

Grauwasser_EventScript_GeraetBlickLinks:
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	return

Grauwasser_EventScript_GeraetBlickRechts:
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	return

Grauwasser_EventScript_BoatTooEarly::
	msgbox Grauwasser_Text_BoatTooEarly, MSGBOX_DEFAULT
	releaseall
	end

Grauwasser_EventScript_BoatAgain::
	msgbox Grauwasser_Text_BoatAgain, MSGBOX_DEFAULT
	releaseall
	end

@ Nordrand: Der Klippenpfad ist erst nach dem Logbuch offen
Grauwasser_EventScript_NorthHome::
	lockall
	msgbox Grauwasser_Text_NorthHome, MSGBOX_DEFAULT
	goto Grauwasser_EventScript_StepBack

Grauwasser_EventScript_NorthNotYet::
	lockall
	msgbox Grauwasser_Text_NorthNotYet, MSGBOX_DEFAULT
	goto Grauwasser_EventScript_StepBack

Grauwasser_EventScript_NorthDay::
	lockall
	msgbox Grauwasser_Text_NorthDay, MSGBOX_DEFAULT
Grauwasser_EventScript_StepBack:
	closemessage
	applymovement LOCALID_PLAYER, Grauwasser_Movement_StepBack
	waitmovement 0
	releaseall
	end

Grauwasser_Movement_StepBack:
	walk_down
	step_end

@ Dorfbewohner (nur tagsüber)
Grauwasser_EventScript_Woman::
	msgbox Grauwasser_Text_Woman, MSGBOX_NPC
	end

Grauwasser_EventScript_Fisher::
	msgbox Grauwasser_Text_Fisher, MSGBOX_NPC
	end

Grauwasser_EventScript_Boy::
	msgbox Grauwasser_Text_Boy, MSGBOX_NPC
	end

Grauwasser_EventScript_TownSign::
	msgbox Grauwasser_Text_TownSign, MSGBOX_SIGN
	end

Grauwasser_EventScript_NeighborDoor::
	msgbox Grauwasser_Text_NeighborDoor, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------
Grauwasser_Text_EveningIntro:
	.string "Die Sonne ist untergegangen.\p"
	.string "In Grauwasser brennt kein\n"
	.string "einziges Licht.\p"
	.string "Nur vor eurem Haus steht\n"
	.string "jemand und wartet: MUTTER.$"

Grauwasser_Text_Mom1:
	.string "MUTTER: {PLAYER}!\n"
	.string "Da bist du ja endlich!$"

Grauwasser_Text_Mom2:
	.string "MUTTER: Marins Mutter war eben\n"
	.string "hier. Er ist nicht heimgekommen.\p"
	.string "Das ganze Dorf ist oben an den\n"
	.string "Klippen. Bei diesen Kutten.\p"
	.string "Ich kann da nicht hin.\n"
	.string "Nicht zu diesen Aasgeiern.\p"
	.string "Bitte, {PLAYER}.\n"
	.string "Hol Marin da raus.\p"
	.string "Auf dich hört er noch.\p"
	.string "…Und noch etwas.\p"
	.string "Das Boot deines Vaters ist\n"
	.string "zurück. Es trieb in die Bucht.\p"
	.string "Leer.\n"
	.string "Die Fischer haben es am Steg\l"
	.string "festgemacht.\p"
	.string "Drei Wochen hab ich auf das\n"
	.string "Boot gewartet. Jetzt ist es\l"
	.string "da. Und er nicht.\p"
	.string "Ich bringe es nicht über mich,\n"
	.string "es anzusehen. Vielleicht du…$"

Grauwasser_Text_MomRepeat:
	.string "MUTTER: Das Boot liegt am Steg,\n"
	.string "rechts hinter dem Schild.\p"
	.string "Der Klippenpfad beginnt oben\n"
	.string "im Norden des Dorfes.$"

Grauwasser_Text_MomAfterLog:
	.string "MUTTER: Ein zweites Licht\n"
	.string "auf dem Meer…?\p"
	.string "Was hat er da draußen gesehen?\p"
	.string "Geh, {PLAYER}. Hol Marin.\n"
	.string "Und komm mir heil zurück.$"

Grauwasser_Text_MomAfterAssembly:
	.string "MUTTER: Marin ist mit ihnen\n"
	.string "gegangen…?\p"
	.string "Dann hat ihn die TIEFE.\p"
	.string "Gib ihn nicht auf, {PLAYER}.\n"
	.string "Er würde dich auch suchen.$"

Grauwasser_Text_MomCalled:
	.string "MUTTER: PROF. KLIPP hat mich\n"
	.string "angerufen. Er hat alles erzählt.\p"
	.string "Stimmt es? Du hast sie wirklich\n"
	.string "gefunden?$"

Grauwasser_Text_MomCap:
	.string "Du zeigst MUTTER die Mütze.\p"
	.string "Sie hält sie lange fest und\n"
	.string "sagt kein Wort.\p"
	.string "MUTTER: Die hat er nie\n"
	.string "abgesetzt. Nie.\p"
	.string "Behalt du sie, {PLAYER}. Dann\n"
	.string "kannst du sie ihm geben.$"

Grauwasser_Text_Boat1:
	.string "Das Boot deines Vaters.\p"
	.string "Die Netze sind fort.\n"
	.string "Das Ruder ist gesplittert.\p"
	.string "Kein Zeichen von ihm.\n"
	.string "Nur Salz und Stille.\p"
	.string "Unter der Sitzbank klemmt ein\n"
	.string "nasses Heft. Sein LOGBUCH.$"

Grauwasser_Text_Logbook:
	.string "Der letzte Eintrag ist in\n"
	.string "zittriger Schrift geschrieben:\p"
	.string "“Kein Wind. Kein Fisch.\n"
	.string "Das Wasser ist still wie Glas.\p"
	.string "Position: drei Seemeilen\n"
	.string "nordwestlich vom Leuchtturm.\p"
	.string "KRABBY ist unruhig. Es starrt\n"
	.string "aufs Wasser, als höre es etwas.\p"
	.string "Da draußen brennt ein zweites\n"
	.string "Licht. Wir fahren näher ran.”\p"
	.string "Danach sind die Seiten leer.$"

Grauwasser_Text_Krabby:
	.string "KRABBY klappert leise mit den\n"
	.string "Scheren und starrt aufs Meer.$"

Grauwasser_Text_TookLogbook:
	.string "{PLAYER} steckt das LOGBUCH\n"
	.string "des Vaters ein.$"

Grauwasser_Text_Geraet1:
	.string "Neben dem Heft liegt ein\n"
	.string "kleines rotes Gerät.\p"
	.string "Als du es aufhebst, leuchtet\n"
	.string "es auf…$"

Grauwasser_Text_Geraet2:
	.string "KRABBY schaut neugierig auf.\n"
	.string "Das Gerät richtet sich von\l"
	.string "selbst auf KRABBY!$"

Grauwasser_Text_Geraet3:
	.string "Ein Lichtstrahl tastet KRABBY\n"
	.string "ab. Das Gerät piept zufrieden.\p"
	.string "Auf dem Schirm steht:\n"
	.string "KRABBY. Gespeichert.$"

Grauwasser_Text_Geraet4:
	.string "Dann flackert der Schirm.\n"
	.string "Nur zwei Worte bleiben:\p"
	.string "NICHT AKTIVIERT.$"

Grauwasser_Text_Geraet5:
	.string "Was ist das nur? Vater hat nie\n"
	.string "davon erzählt.$"

Grauwasser_Text_Boat2:
	.string "Die Klippen. Marin.\n"
	.string "Er ist jetzt dort oben.$"

Grauwasser_Text_BoatTooEarly:
	.string "Ein Boot am Steg…\n"
	.string "Das ist doch Vaters Boot!\p"
	.string "Erst zu MUTTER. Sie wartet\n"
	.string "vor dem Haus.$"

Grauwasser_Text_NorthHome:
	.string "MUTTER wartet vor dem Haus.\n"
	.string "Erst zu ihr.$"

Grauwasser_Text_BoatAgain:
	.string "Das leere Boot deines Vaters.\n"
	.string "Es schaukelt kaum im Wasser.$"

Grauwasser_Text_NorthNotYet:
	.string "Erst zum Steg.\n"
	.string "Das Boot deines Vaters…$"

Grauwasser_Text_NorthDay:
	.string "Der Klippenpfad. Dort oben\n"
	.string "treffen sich die Kutten.\p"
	.string "MUTTER hat verboten, allein\n"
	.string "dort hinaufzugehen.$"

Grauwasser_Text_Woman:
	.string "Seit das Boot weg ist, fährt\n"
	.string "keiner mehr raus.\p"
	.string "Die Männer sitzen nur noch am\n"
	.string "Steg und starren aufs Wasser.$"

Grauwasser_Text_Fisher:
	.string "Drei Wochen. Kein Wrack, keine\n"
	.string "Planke, gar nichts.\p"
	.string "Als hätte das Meer sie einfach\n"
	.string "verschluckt.$"

Grauwasser_Text_Boy:
	.string "Meine Schwester sagt, oben an\n"
	.string "den Klippen treffen sich die\l"
	.string "Leute in den grauen Kutten.\p"
	.string "Ich darf da nicht hin.$"

Grauwasser_Text_TownSign:
	.string "GRAUWASSER\n"
	.string "Fischerdorf an der Stillen Küste$"

Grauwasser_Text_NeighborDoor:
	.string "Die Tür ist verschlossen.\n"
	.string "Niemand macht auf.$"

@ v2.5.15: OPA HINRICH am Steg (13,9) gibt die ANGEL (FLAG_RECEIVED_OLD_ROD), ohne Bedingung.
@ Versteckt nur am Abend der Story (Stand 1-14, FLAG_GRAUWASSER_ANGLER_WEG), sonst immer da.
Grauwasser_EventScript_AnglerSichtbar:
	clearflag FLAG_GRAUWASSER_ANGLER_WEG
	goto_if_lt VAR_UNUSED_0x404E, 1, Grauwasser_EventScript_AnglerSichtbarEnde
	goto_if_ge VAR_UNUSED_0x404E, 15, Grauwasser_EventScript_AnglerSichtbarEnde
	setflag FLAG_GRAUWASSER_ANGLER_WEG
Grauwasser_EventScript_AnglerSichtbarEnde:
	return

Grauwasser_EventScript_Angler::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_OLD_ROD, Grauwasser_EventScript_AnglerDanach
	msgbox Grauwasser_Text_Angler, MSGBOX_DEFAULT
	giveitem ITEM_OLD_ROD
	goto_if_eq VAR_RESULT, FALSE, Grauwasser_EventScript_AnglerEnde
	setflag FLAG_RECEIVED_OLD_ROD
	msgbox Grauwasser_Text_AnglerErklaert, MSGBOX_DEFAULT
Grauwasser_EventScript_AnglerEnde:
	release
	end

Grauwasser_EventScript_AnglerDanach:
	msgbox Grauwasser_Text_AnglerDanach, MSGBOX_DEFAULT
	release
	end

Grauwasser_Text_Angler:
	.string "OPA HINRICH: Na, du? Setz\n"
	.string "dich ruhig ein Weilchen her.\p"
	.string "Dein Vater und ich, wir haben\n"
	.string "hier jeden Morgen geangelt.\p"
	.string "Er war immer zuerst da. Und\n"
	.string "hat nie was gefangen.\p"
	.string "Hier, nimm seine alte ANGEL.\n"
	.string "Die lag bei mir im Schuppen.$"

Grauwasser_Text_AnglerErklaert:
	.string "Stell dich ans Wasser und wirf\n"
	.string "sie aus. Wenn es zuckt, zieh!\p"
	.string "Meistens beißt nur ein KARPADOR.\n"
	.string "Aber man weiß nie.\p"
	.string "In WATTENHAVEN sitzt ein alter\n"
	.string "Kumpel von mir am Kai. Der hat\l"
	.string "bessere Angeln als ich.$"

Grauwasser_Text_AnglerDanach:
	.string "OPA HINRICH: Beißt was?\n"
	.string "Geduld. Das Meer gibt,\l"
	.string "wenn es will.$"
