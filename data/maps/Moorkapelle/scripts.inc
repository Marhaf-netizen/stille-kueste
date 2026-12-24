@ Moorkapelle in Fennhusen (v1.7): Arena 2, Hanne, GEIST. Layout der Arena von Faustauhaven
@ (unerreichbar): Die Kapelle ist dunkel, jeder besiegte Trauernde zündet seine Kerze an und das
@ Licht wird größer. Trainer: Wiebke = TRAINER_TAKAO, Gesche = TRAINER_LAURA, Harke = TRAINER_LILITH,
@ Tjark = TRAINER_JOCELYN, Hanne = TRAINER_BRAWLY_1. Story: 22 Kapelle offen, 23 Hanne besiegt.
@ FLAG_UNUSED_0x03B = Hanne in der Kapelle versteckt (ab der Laternen-Szene steht sie draußen).

Moorkapelle_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Moorkapelle_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Moorkapelle_OnFrame
	.byte 0

Moorkapelle_OnTransition:
	call Moorkapelle_EventScript_SetzeLicht
	end

Moorkapelle_OnFrame:
	map_script_2 VAR_TEMP_2, 0, Moorkapelle_EventScript_Betreten
	.2byte 0

Moorkapelle_EventScript_Betreten::
	setvar VAR_TEMP_2, 1
	goto_if_ne VAR_UNUSED_0x404E, 22, Moorkapelle_EventScript_BetretenEnde
	goto_if_defeated TRAINER_TAKAO, Moorkapelle_EventScript_BetretenEnde
	lockall
	msgbox Moorkapelle_Text_Betreten, MSGBOX_DEFAULT
	releaseall
Moorkapelle_EventScript_BetretenEnde:
	end

@ ---------------------------------------------------------------- Licht (wie in Faustauhaven)
Moorkapelle_EventScript_SetzeLicht::
	goto_if_defeated TRAINER_BRAWLY_1, Moorkapelle_EventScript_LichtAn
	call Moorkapelle_EventScript_ZaehleKerzen
	copyvar VAR_0x8001, VAR_0x8000
	goto_if_eq VAR_0x8000, 0, Moorkapelle_EventScript_Licht7
	goto_if_eq VAR_0x8000, 1, Moorkapelle_EventScript_Licht6
	goto_if_eq VAR_0x8000, 2, Moorkapelle_EventScript_Licht5
	goto_if_eq VAR_0x8000, 3, Moorkapelle_EventScript_Licht3
	goto Moorkapelle_EventScript_Licht2

Moorkapelle_EventScript_LichtAn::
	setflashlevel 0
	return
Moorkapelle_EventScript_Licht2::
	setflashlevel 2
	return
Moorkapelle_EventScript_Licht3::
	setflashlevel 3
	return
Moorkapelle_EventScript_Licht5::
	setflashlevel 5
	return
Moorkapelle_EventScript_Licht6::
	setflashlevel 6
	return
Moorkapelle_EventScript_Licht7::
	setflashlevel 7
	return

@ nach jedem Trainerkampf: die Kerze brennt, das Licht wächst
Moorkapelle_EventScript_NachKampf::
	call Moorkapelle_EventScript_Kerze
	release
	end

Moorkapelle_EventScript_Kerze::
	call Moorkapelle_EventScript_ZaehleKerzen
	goto_if_eq VAR_0x8000, VAR_0x8001, Moorkapelle_EventScript_KerzeEnde
	copyvar VAR_0x8001, VAR_0x8000
	playse SE_M_EMBER
	goto_if_eq VAR_0x8000, 1, Moorkapelle_EventScript_Kerze1
	goto_if_eq VAR_0x8000, 2, Moorkapelle_EventScript_Kerze2
	goto_if_eq VAR_0x8000, 3, Moorkapelle_EventScript_Kerze3
	animateflash 2
	call Moorkapelle_EventScript_SetzeLicht
	return
Moorkapelle_EventScript_Kerze1::
	animateflash 6
	call Moorkapelle_EventScript_SetzeLicht
	return
Moorkapelle_EventScript_Kerze2::
	animateflash 5
	call Moorkapelle_EventScript_SetzeLicht
	return
Moorkapelle_EventScript_Kerze3::
	animateflash 3
	call Moorkapelle_EventScript_SetzeLicht
Moorkapelle_EventScript_KerzeEnde::
	return

Moorkapelle_EventScript_ZaehleKerzen::
	setvar VAR_0x8000, 0
	goto_if_not_defeated TRAINER_TAKAO, Moorkapelle_EventScript_Z2
	addvar VAR_0x8000, 1
Moorkapelle_EventScript_Z2:
	goto_if_not_defeated TRAINER_LAURA, Moorkapelle_EventScript_Z3
	addvar VAR_0x8000, 1
Moorkapelle_EventScript_Z3:
	goto_if_not_defeated TRAINER_LILITH, Moorkapelle_EventScript_Z4
	addvar VAR_0x8000, 1
Moorkapelle_EventScript_Z4:
	goto_if_not_defeated TRAINER_JOCELYN, Moorkapelle_EventScript_ZEnde
	addvar VAR_0x8000, 1
Moorkapelle_EventScript_ZEnde:
	return

@ ---------------------------------------------------------------- Trauernde
Moorkapelle_EventScript_Trauernde1::
	trainerbattle_single TRAINER_TAKAO, Moorkapelle_Text_Wiebke, Moorkapelle_Text_WiebkeSieg, Moorkapelle_EventScript_NachKampf
	msgbox Moorkapelle_Text_WiebkeDanach, MSGBOX_AUTOCLOSE
	end

Moorkapelle_EventScript_Trauernde2::
	trainerbattle_single TRAINER_LAURA, Moorkapelle_Text_Gesche, Moorkapelle_Text_GescheSieg, Moorkapelle_EventScript_NachKampf
	msgbox Moorkapelle_Text_GescheDanach, MSGBOX_AUTOCLOSE
	end

Moorkapelle_EventScript_Trauernde3::
	trainerbattle_single TRAINER_LILITH, Moorkapelle_Text_Harke, Moorkapelle_Text_HarkeSieg, Moorkapelle_EventScript_NachKampf
	msgbox Moorkapelle_Text_HarkeDanach, MSGBOX_AUTOCLOSE
	end

Moorkapelle_EventScript_Trauernde4::
	trainerbattle_single TRAINER_JOCELYN, Moorkapelle_Text_Tjark, Moorkapelle_Text_TjarkSieg, Moorkapelle_EventScript_NachKampf
	msgbox Moorkapelle_Text_TjarkDanach, MSGBOX_AUTOCLOSE
	end

@ ---------------------------------------------------------------- Küster
Moorkapelle_EventScript_Kuester::
	lock
	faceplayer
	goto_if_set FLAG_BADGE02_GET, Moorkapelle_EventScript_KuesterDanach
	msgbox Moorkapelle_Text_Kuester, MSGBOX_DEFAULT
	release
	end

Moorkapelle_EventScript_KuesterDanach::
	msgbox Moorkapelle_Text_KuesterDanach, MSGBOX_DEFAULT
	release
	end

Moorkapelle_EventScript_Statue::
	lockall
	msgbox Moorkapelle_Text_Statue, MSGBOX_DEFAULT
	goto_if_unset FLAG_BADGE02_GET, Moorkapelle_EventScript_StatueEnde
	msgbox Moorkapelle_Text_StatueSieger, MSGBOX_DEFAULT
Moorkapelle_EventScript_StatueEnde:
	releaseall
	end

@ ---------------------------------------------------------------- Hanne
Moorkapelle_EventScript_Hanne::
	goto_if_set FLAG_BADGE02_GET, Moorkapelle_EventScript_HanneDanach
	trainerbattle_single TRAINER_BRAWLY_1, Moorkapelle_Text_HanneIntro, Moorkapelle_Text_HanneNiederlage, Moorkapelle_EventScript_HanneBesiegt, NO_MUSIC
	goto Moorkapelle_EventScript_HanneDanach
	end

Moorkapelle_EventScript_HanneBesiegt::
	playse SE_M_EMBER
	animateflash 0
	call Moorkapelle_EventScript_SetzeLicht
	message Moorkapelle_Text_Orden
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_BADGE02_GET
	setflag FLAG_DEFEATED_DEWFORD_GYM
	msgbox Moorkapelle_Text_OrdenInfo, MSGBOX_DEFAULT
	giveitem ITEM_TM_SHADOW_BALL
	call_if_eq VAR_RESULT, TRUE, Moorkapelle_EventScript_TMErhalten
	msgbox Moorkapelle_Text_Laterne, MSGBOX_DEFAULT
	closemessage
	setvar VAR_UNUSED_0x404E, 23
	setflag FLAG_UNUSED_0x03B
	clearflag FLAG_UNUSED_0x03A
	warpsilent MAP_FENNHUSEN, 17, 10
	waitstate
	release
	end

Moorkapelle_EventScript_TMErhalten::
	setflag FLAG_RECEIVED_TM_BULK_UP
	msgbox Moorkapelle_Text_TMInfo, MSGBOX_DEFAULT
	return

Moorkapelle_EventScript_HanneDanach::
	lock
	faceplayer
	msgbox Moorkapelle_Text_HanneDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Texte
Moorkapelle_Text_Betreten:
	.string "Drinnen ist es stockdunkel.\n"
	.string "Es riecht nach kaltem Wachs.\p"
	.string "Irgendwo vorne spricht HANNE:\p"
	.string "“Meine Leute sitzen hier im\n"
	.string "Dunkeln und trauern.\p"
	.string "Jeder, den du besiegst, zündet\n"
	.string "seine Kerze wieder an.\p"
	.string "Find mich. Wenn du kannst.”$"

Moorkapelle_Text_Wiebke:
	.string "Pst. Ich hör auf meinen Mann.\n"
	.string "Er ist da draußen. Irgendwo.\l"
	.string "Stör mich nicht!$"

Moorkapelle_Text_WiebkeSieg:
	.string "…Still. Ganz still.$"

Moorkapelle_Text_WiebkeDanach:
	.string "Meine Kerze brennt wieder.\n"
	.string "Er hat sie immer gemocht.$"

Moorkapelle_Text_Gesche:
	.string "Ich sitze hier jeden Abend\n"
	.string "seit fünfzig Jahren. Und du\l"
	.string "trampelst einfach rein?$"

Moorkapelle_Text_GescheSieg:
	.string "Na schön. Du hast Mumm.$"

Moorkapelle_Text_GescheDanach:
	.string "Im Moor ertrinkt man nicht\n"
	.string "laut. Man geht einfach weg.\p"
	.string "Meinen Bruder hat es vor\n"
	.string "fünfzig Jahren geholt. Ohne\l"
	.string "Kutten. Nur das Moor.$"

Moorkapelle_Text_Harke:
	.string "Die Kutten haben gesagt, das\n"
	.string "Meer gibt zurück, was man ihm\l"
	.string "schenkt. Ich hab ihnen alles\l"
	.string "gegeben. Alles!$"

Moorkapelle_Text_HarkeSieg:
	.string "Und zurück kam nichts.$"

Moorkapelle_Text_HarkeDanach:
	.string "Wenn du einen von denen\n"
	.string "triffst, sag ihm: Ich will\l"
	.string "mein Geld zurück, du Arsch.$"

Moorkapelle_Text_Tjark:
	.string "Ich war Torfstecher. Vierzig\n"
	.string "Jahre. Ich find im Moor jeden\l"
	.string "Weg. Hier drin nicht.$"

Moorkapelle_Text_TjarkSieg:
	.string "Hah. Du hast gute Augen.$"

Moorkapelle_Text_TjarkDanach:
	.string "HANNE ist da vorne, am Altar.\n"
	.string "Lass dich nicht von ihren\l"
	.string "Geistern einlullen.$"

Moorkapelle_Text_Kuester:
	.string "Ich bin der Küster. Ich hab\n"
	.string "die Kerzen ausgemacht, als\l"
	.string "HANNE es wollte.\p"
	.string "HANNE kämpft mit GEIST-\n"
	.string "POKéMON. NORMAL-Attacken\l"
	.string "gehen durch die einfach durch.\p"
	.string "UNLICHT und GEIST treffen\n"
	.string "hart. Gegen das LICHTEL hilft\l"
	.string "Wasser, gegen PHANTUMP nicht.\p"
	.string "Und HANNE hat einen Supertrank\n"
	.string "dabei. Nur damit du's weißt.$"

Moorkapelle_Text_KuesterDanach:
	.string "Die Kerzen brennen alle.\n"
	.string "Und oben die Laterne.\p"
	.string "Ich hab nicht gedacht, dass\n"
	.string "ich das noch mal sehe.$"

Moorkapelle_Text_Statue:
	.string "MOORKAPELLE FENNHUSEN\n"
	.string "POKéMON-ARENA$"

Moorkapelle_Text_StatueSieger:
	.string "Siegerin oder Sieger:\n"
	.string "{PLAYER}$"

Moorkapelle_Text_HanneIntro:
	.string "HANNE: Du hast mich gefunden.\n"
	.string "Im Dunkeln. Nicht schlecht.\p"
	.string "Drei Wochen hab ich hier\n"
	.string "gesessen und gelauscht. Auf\l"
	.string "ein Tonband.\p"
	.string "Meine POKéMON haben mit mir\n"
	.string "gewartet. Die sind genauso\l"
	.string "wütend wie ich.\p"
	.string "Zeig mir, dass du stark genug\n"
	.string "bist, um nach den Kutten zu\l"
	.string "suchen. Sonst gehst du heim.$"

Moorkapelle_Text_HanneNiederlage:
	.string "Gut. Du findest den Weg.\n"
	.string "Auch im Dunkeln.$"

Moorkapelle_Text_Orden:
	.string "{PLAYER} erhält von HANNE den\n"
	.string "LATERNENORDEN.$"

Moorkapelle_Text_OrdenInfo:
	.string "HANNE: Der LATERNENORDEN.\n"
	.string "FIETE hat ihn mal geputzt,\l"
	.string "bis er glänzte. Der Spinner.\p"
	.string "Nimm das auch noch.$"

Moorkapelle_Text_TMInfo:
	.string "HANNE: Darin steckt SPUKBALL.\p"
	.string "Ein Schatten, der trifft und\n"
	.string "manchmal die SPEZ.-VERT.\l"
	.string "senkt.$"

Moorkapelle_Text_Laterne:
	.string "HANNE: Und jetzt die Laterne.\n"
	.string "Geh raus und schau hoch.\p"
	.string "Es wird schon dunkel.$"

Moorkapelle_Text_HanneDanach:
	.string "HANNE: Die Laterne brennt.\n"
	.string "Und sie bleibt an.$"
