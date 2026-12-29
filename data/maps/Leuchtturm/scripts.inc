@ Leuchtturm-Arena (v0.9): Lichtstrahl-Raetsel und Kampf gegen EDDA.
@ Strahl und Spiegel zeichnet src/leuchtturm.c (Spiegelzustand in VAR_UNUSED_0x4083,
@ FLAG_UNUSED_0x030 = Gitter offen). Story: 12 Leuchtturm betreten, 13 Edda besiegt.
@ Seit v1.0 fuehrt die Treppe (6,1) auf die Turmspitze (MAP_LEUCHTTURMSPITZE).
Leuchtturm_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Leuchtturm_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Leuchtturm_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Leuchtturm_OnFrame
	.byte 0

@ Nach dem Sieg steht Edda neben der Treppe zur Laterne (v1.0)
Leuchtturm_OnTransition:
	goto_if_unset FLAG_BADGE01_GET, Leuchtturm_EventScript_TransEnde
	setobjectxyperm LOCALID_LEUCHTTURM_EDDA, 5, 2
	setobjectmovementtype LOCALID_LEUCHTTURM_EDDA, MOVEMENT_TYPE_FACE_RIGHT
Leuchtturm_EventScript_TransEnde:
	end

Leuchtturm_OnLoad:
	special Leuchtturm_ZeichneStrahl
	end

Leuchtturm_OnFrame:
	map_script_2 VAR_UNUSED_0x404E, 11, Leuchtturm_EventScript_Ankunft
	.2byte 0

Leuchtturm_EventScript_Ankunft::
	lockall
	msgbox Leuchtturm_Text_Ankunft, MSGBOX_DEFAULT
	playse SE_PIN
	msgbox Leuchtturm_Text_StimmeVonOben, MSGBOX_DEFAULT
	closemessage
	setvar VAR_UNUSED_0x404E, 12
	releaseall
	end

@ ---------------------------------------------------------------- Spiegel
Leuchtturm_EventScript_Spiegel0::
	setvar VAR_0x8004, 0
	goto Leuchtturm_EventScript_Spiegel
	end

Leuchtturm_EventScript_Spiegel1::
	setvar VAR_0x8004, 1
	goto Leuchtturm_EventScript_Spiegel
	end

Leuchtturm_EventScript_Spiegel2::
	setvar VAR_0x8004, 2
	goto Leuchtturm_EventScript_Spiegel
	end

Leuchtturm_EventScript_Spiegel3::
	setvar VAR_0x8004, 3
	goto Leuchtturm_EventScript_Spiegel
	end

Leuchtturm_EventScript_Spiegel4::
	setvar VAR_0x8004, 4
	goto Leuchtturm_EventScript_Spiegel
	end

Leuchtturm_EventScript_Spiegel5::
	setvar VAR_0x8004, 5
	goto Leuchtturm_EventScript_Spiegel
	end

Leuchtturm_EventScript_Spiegel6::
	setvar VAR_0x8004, 6
	goto Leuchtturm_EventScript_Spiegel
	end

Leuchtturm_EventScript_Spiegel7::
	setvar VAR_0x8004, 7
	goto Leuchtturm_EventScript_Spiegel
	end

Leuchtturm_EventScript_Spiegel8::
	setvar VAR_0x8004, 8
	goto Leuchtturm_EventScript_Spiegel
	end

Leuchtturm_EventScript_Spiegel9::
	setvar VAR_0x8004, 9
	goto Leuchtturm_EventScript_Spiegel
	end

Leuchtturm_EventScript_Spiegel10::
	setvar VAR_0x8004, 10
	goto Leuchtturm_EventScript_Spiegel
	end

Leuchtturm_EventScript_Spiegel::
	lockall
	goto_if_set FLAG_UNUSED_0x030, Leuchtturm_EventScript_SpiegelFest
	special Leuchtturm_DreheSpiegel
	playse SE_CLICK
	special Leuchtturm_ZeichneStrahl
	special DrawWholeMapView
	waitse
	goto_if_eq VAR_RESULT, TRUE, Leuchtturm_EventScript_Geloest
	releaseall
	end

Leuchtturm_EventScript_Geloest::
	delay 20
	playse SE_UNLOCK
	setflag FLAG_UNUSED_0x030
	special Leuchtturm_ZeichneStrahl
	special DrawWholeMapView
	waitse
	msgbox Leuchtturm_Text_Geloest, MSGBOX_DEFAULT
	releaseall
	end

Leuchtturm_EventScript_SpiegelFest::
	msgbox Leuchtturm_Text_SpiegelFest, MSGBOX_DEFAULT
	releaseall
	end

@ ---------------------------------------------------------------- Figuren
Leuchtturm_EventScript_Jost::
	lock
	faceplayer
	goto_if_set FLAG_BADGE01_GET, Leuchtturm_EventScript_JostDanach
	goto_if_set FLAG_UNUSED_0x030, Leuchtturm_EventScript_JostOffen
	msgbox Leuchtturm_Text_JostTipp, MSGBOX_DEFAULT
	goto_if_set FLAG_RECEIVED_TM_ROCK_TOMB, Leuchtturm_EventScript_JostEnde
	msgbox Leuchtturm_Text_JostTM, MSGBOX_DEFAULT
	giveitem ITEM_TM_ROCK_TOMB
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_ROCK_TOMB
	msgbox Leuchtturm_Text_JostTMInfo, MSGBOX_DEFAULT
Leuchtturm_EventScript_JostEnde:
	release
	end

Leuchtturm_EventScript_JostOffen::
	msgbox Leuchtturm_Text_JostOffen, MSGBOX_DEFAULT
	release
	end

Leuchtturm_EventScript_JostDanach::
	msgbox Leuchtturm_Text_JostDanach, MSGBOX_DEFAULT
	release
	end

Leuchtturm_EventScript_Edda::
	goto_if_set FLAG_BADGE01_GET, Leuchtturm_EventScript_EddaDanach
	trainerbattle_single TRAINER_ROXANNE_1, Leuchtturm_Text_EddaIntro, Leuchtturm_Text_EddaNiederlage, Leuchtturm_EventScript_EddaBesiegt, NO_MUSIC
	goto Leuchtturm_EventScript_EddaDanach
	end

Leuchtturm_EventScript_EddaBesiegt::
	message Leuchtturm_Text_Orden
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_BADGE01_GET
	setflag FLAG_DEFEATED_RUSTBORO_GYM
	msgbox Leuchtturm_Text_OrdenInfo, MSGBOX_DEFAULT
	giveitem ITEM_TM_AERIAL_ACE
	call_if_eq VAR_RESULT, TRUE, Leuchtturm_EventScript_TMErhalten
	msgbox Leuchtturm_Text_Gestaendnis, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 13
	msgbox Leuchtturm_Text_Hinauf, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_LEUCHTTURM_EDDA, Leuchtturm_Movement_ZurSeite
	waitmovement 0
	setobjectxyperm LOCALID_LEUCHTTURM_EDDA, 5, 2
	setobjectmovementtype LOCALID_LEUCHTTURM_EDDA, MOVEMENT_TYPE_FACE_RIGHT
	release
	end

Leuchtturm_Movement_ZurSeite:
	walk_left
	face_right
	step_end

Leuchtturm_EventScript_TMErhalten::
	setflag FLAG_RECEIVED_TM_AERIAL_ACE
	msgbox Leuchtturm_Text_TMInfo, MSGBOX_DEFAULT
	return

Leuchtturm_EventScript_EddaDanach::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 14, Leuchtturm_EventScript_EddaNachSpitze
	msgbox Leuchtturm_Text_EddaDanach, MSGBOX_DEFAULT
	msgbox Leuchtturm_Text_Hinauf, MSGBOX_DEFAULT
	release
	end

Leuchtturm_EventScript_EddaNachSpitze::
	msgbox Leuchtturm_Text_EddaNachSpitze, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Schilder
Leuchtturm_EventScript_Statue::
	lockall
	msgbox Leuchtturm_Text_Statue, MSGBOX_DEFAULT
	goto_if_unset FLAG_BADGE01_GET, Leuchtturm_EventScript_StatueEnde
	msgbox Leuchtturm_Text_StatueSieger, MSGBOX_DEFAULT
Leuchtturm_EventScript_StatueEnde:
	releaseall
	end

Leuchtturm_EventScript_Lampe::
	msgbox Leuchtturm_Text_Lampe, MSGBOX_SIGN
	end

Leuchtturm_EventScript_Gitter::
	goto_if_set FLAG_UNUSED_0x030, Leuchtturm_EventScript_GitterOffen
	msgbox Leuchtturm_Text_Gitter, MSGBOX_SIGN
	end

Leuchtturm_EventScript_GitterOffen::
	end

Leuchtturm_EventScript_Fass::
	msgbox Leuchtturm_Text_Fass, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------- Texte
Leuchtturm_Text_Ankunft:
	.string "Drinnen riecht es nach\n"
	.string "Lampenöl. Irgendwo oben dreht\l"
	.string "sich etwas, langsam und schwer.$"

Leuchtturm_Text_StimmeVonOben:
	.string "???: Wer ist da unten?\p"
	.string "Geh wieder. Hier gibt es\n"
	.string "nichts mehr zu sehen.\p"
	.string "…\p"
	.string "Ein KRABBY. Mit einer Kerbe\n"
	.string "in der linken Schere.\p"
	.string "Na gut. Wer zu mir will, muss\n"
	.string "mir das Licht bringen.\p"
	.string "Dreh die Spiegel, bis der\n"
	.string "Strahl die Linse im Gitter\l"
	.string "trifft. Dann reden wir.$"

Leuchtturm_Text_Geloest:
	.string "Die Linse fängt das Licht.\n"
	.string "Das Gitter hebt sich!$"

Leuchtturm_Text_SpiegelFest:
	.string "Der Spiegel ist eingerastet.\n"
	.string "Er lässt sich nicht mehr drehen.$"

Leuchtturm_Text_JostTipp:
	.string "JOST: Ich putze hier seit\n"
	.string "vierzig Jahren die Linsen.\p"
	.string "Stoß einen Spiegel an, dann\n"
	.string "dreht er sich um.\p"
	.string "Das Licht knickt an jedem\n"
	.string "Spiegel ab. In den Fässern\l"
	.string "bleibt es stecken.\p"
	.string "Manchen Spiegel trifft das\n"
	.string "Licht sogar zweimal.\p"
	.string "Und zuletzt muss es von unten\n"
	.string "in die Linse fallen.$"

Leuchtturm_Text_JostTM:
	.string "Gegen EDDAS Vögel kommt dein\n"
	.string "KRABBY mit Wasser nicht weit.\p"
	.string "Nimm die hier. Die lag schon\n"
	.string "ewig in der Werkzeugkiste.$"

Leuchtturm_Text_JostTMInfo:
	.string "JOST: FELSGRAB. Steine holen\n"
	.string "jeden Vogel vom Himmel.\p"
	.string "Und dein KRABBY kann sie\n"
	.string "werfen, glaub mir.$"

Leuchtturm_Text_JostOffen:
	.string "JOST: Das Gitter ist offen.\p"
	.string "EDDA wartet oben am Podest.\n"
	.string "Sei nicht zu streng mit ihr.\p"
	.string "Sie hat seit drei Wochen kaum\n"
	.string "ein Wort gesagt.$"

Leuchtturm_Text_JostDanach:
	.string "JOST: Sie hat mit dir geredet?\p"
	.string "Dann hat sich das Licht heute\n"
	.string "doch gelohnt.$"

Leuchtturm_Text_EddaIntro:
	.string "EDDA: Du hast mir das Licht\n"
	.string "tatsächlich gebracht.\p"
	.string "Ich bin EDDA. Ich halte das\n"
	.string "Feuer in diesem Turm.\p"
	.string "KLIPP hat dir von den Wärtern\n"
	.string "und ihren ORDEN erzählt?\p"
	.string "Mein Feuer brennt noch. Die\n"
	.string "anderen Wärter brauchen\l"
	.string "jemanden, der ihnen hilft.\p"
	.string "Erst sehe ich, ob du das\n"
	.string "kannst.\p"
	.string "Meine Vögel fliegen nicht mehr\n"
	.string "aufs Meer. Aber kämpfen können\l"
	.string "sie noch.\p"
	.string "Zeig mir, ob dein KRABBY so zäh\n"
	.string "ist wie das deines Vaters!$"

Leuchtturm_Text_EddaNiederlage:
	.string "Gut. Das Licht ist bei dir\n"
	.string "in guten Händen.$"

Leuchtturm_Text_Orden:
	.string "{PLAYER} erhält von EDDA den\n"
	.string "LEUCHTORDEN.$"

Leuchtturm_Text_OrdenInfo:
	.string "EDDA: Er zeigt, dass du dich im\n"
	.string "Dunkeln zurechtfindest.\p"
	.string "Der erste von acht. Bring den\n"
	.string "anderen Wärtern ihr Licht\l"
	.string "zurück.\p"
	.string "Nimm das auch noch mit.$"

Leuchtturm_Text_TMInfo:
	.string "EDDA: Darin steckt AERO-ASS.\p"
	.string "Die Attacke trifft immer.\n"
	.string "Auch im Nebel.$"

Leuchtturm_Text_Gestaendnis:
	.string "EDDA: …In der Nacht, als das\n"
	.string "Boot deines Vaters verschwand,\l"
	.string "habe ich das Licht brennen\l"
	.string "lassen. Wie jede Nacht.\p"
	.string "Und ich habe ein zweites Licht\n"
	.string "gesehen. Draußen auf dem Meer.\p"
	.string "Kein Schiff. Es war grün und\n"
	.string "ganz ruhig.\p"
	.string "Es ging an und wieder aus.\n"
	.string "Dreiundvierzig Sekunden an,\l"
	.string "dreiundvierzig aus.\p"
	.string "Ich hab gesehen, wie die\n"
	.string "Laterne am Boot darauf\l"
	.string "zufuhr. Dann ging sie aus.\p"
	.string "Am Morgen lag das KRABBY\n"
	.string "allein am Strand.\p"
	.string "Vielleicht sind sie dem\n"
	.string "falschen Licht gefolgt.\p"
	.string "Und meins hat sie nicht\n"
	.string "zurückgeholt.\p"
	.string "Ich habe es keinem erzählt.\n"
	.string "Feige war das. Verdammt feige.\p"
	.string "Wer glaubt schon einer Frau,\n"
	.string "die nachts aufs Wasser starrt?$"

Leuchtturm_Text_EddaDanach:
	.string "EDDA: Ich schaue jede Nacht\n"
	.string "hinaus. Das grüne Licht ist\l"
	.string "nicht wiedergekommen.\p"
	.string "Noch nicht.$"

Leuchtturm_Text_Hinauf:
	.string "EDDA: Geh hinauf zur Laterne.\n"
	.string "Von dort sieht man den ganzen\l"
	.string "Hafen. Ich komme gleich nach.$"

Leuchtturm_Text_EddaNachSpitze:
	.string "EDDA: Ich halte das Licht an.\n"
	.string "Jede Nacht, bis sie zurück\l"
	.string "sind. Alle.$"

Leuchtturm_Text_Statue:
	.string "LEUCHTTURM VON ANKERBRÜCK\n"
	.string "ARENALEITERIN: EDDA$"

Leuchtturm_Text_StatueSieger:
	.string "Siegreiche Trainer:\n"
	.string "{PLAYER}$"

Leuchtturm_Text_Lampe:
	.string "Eine schwere Hilfslampe. Sie\n"
	.string "ist warm wie ein Ofen.$"

Leuchtturm_Text_Gitter:
	.string "Ein Eisengitter. In der Mitte\n"
	.string "sitzt eine runde Linse.$"

Leuchtturm_Text_Fass:
	.string "Ein Fass voller Lampenöl.\n"
	.string "Kein Licht kommt hindurch.$"
