@ Die Stille Küste (v2.3.7): Vermisstenaufträge.
@ Zettel am VERMISSTENBRETT (data/maps/Funkraum/scripts.inc) lassen sich abnehmen und liegen dann
@ als Item in der Tasche VERMISST. Je Auftrag VAR_AUFTRAG_*: 0 unbekannt, 1 Zettel genommen,
@ 2 gefunden, 3 Lohn abgeholt (Zettel weg, am Brett mit Stempel). Ohne Zettel im Beutel erkennt
@ der Spieler die Person oder das POKéMON nicht. Figuren: special Vermisst_Figuren (src/vermisst.c)
@ in ON_TRANSITION der beteiligten Karten setzt FLAG_VERMISST_*.
@ Aufträge: PIEPS (Grauwasser, WINGULL am Klippenpfad), KAI (Ankerbrück, KUTTE am Klippenpfad),
@ ABRA (Ankerbrück, Nebelgrotte), UBBO (Fennhusen, tot im Irrlichtmoor), JORK (Salzhöft, Lagerhaus),
@ WIEBKE (Funkhöhe, nur der Zettel; Kampf in einem späteren Paket).

@ ---------------------------------------------------------------- Brett: gemeinsam

@ VAR_0x8004 = Zettel-Item. Fragt nach dem Abnehmen; VAR_RESULT = TRUE, wenn genommen.
Vermisst_EventScript_Abnehmen::
	msgbox Vermisst_Text_Abnehmen, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Vermisst_EventScript_NichtAbnehmen
	giveitem VAR_0x8004
	setvar VAR_RESULT, TRUE
	return

Vermisst_EventScript_NichtAbnehmen:
	setvar VAR_RESULT, FALSE
	return

@ Zettel ist unterwegs (Stand 1 oder 2). Sollte er fehlen, liegt er wieder am Brett und wird neu gegeben.
Vermisst_EventScript_Leer::
	checkitem VAR_0x8004
	goto_if_eq VAR_RESULT, FALSE, Vermisst_EventScript_LeerNeu
	msgbox Vermisst_Text_Leer, MSGBOX_DEFAULT
	return

Vermisst_EventScript_LeerNeu:
	giveitem VAR_0x8004
	return

@ ---------------------------------------------------------------- Brett: je Auftrag

Vermisst_EventScript_BrettPieps::
	setvar VAR_0x8004, ITEM_ZETTEL_PIEPS
	goto_if_ge VAR_AUFTRAG_PIEPS, 3, Vermisst_EventScript_BrettPiepsFertig
	goto_if_ge VAR_AUFTRAG_PIEPS, 1, Vermisst_EventScript_Leer
	msgbox Funkraum_Text_GrauWingull, MSGBOX_DEFAULT
	call Vermisst_EventScript_Abnehmen
	call_if_eq VAR_RESULT, TRUE, Vermisst_EventScript_PiepsGenommen
	return

Vermisst_EventScript_PiepsGenommen:
	setvar VAR_AUFTRAG_PIEPS, 1
	return

Vermisst_EventScript_BrettPiepsFertig:
	msgbox Vermisst_Text_StempelPieps, MSGBOX_DEFAULT
	return

Vermisst_EventScript_BrettKai::
	setvar VAR_0x8004, ITEM_ZETTEL_KAI
	goto_if_ge VAR_AUFTRAG_KAI, 3, Vermisst_EventScript_BrettKaiFertig
	goto_if_ge VAR_AUFTRAG_KAI, 1, Vermisst_EventScript_Leer
	msgbox Funkraum_Text_AnkerKai, MSGBOX_DEFAULT
	call Vermisst_EventScript_Abnehmen
	call_if_eq VAR_RESULT, TRUE, Vermisst_EventScript_KaiGenommen
	return

Vermisst_EventScript_KaiGenommen:
	setvar VAR_AUFTRAG_KAI, 1
	return

Vermisst_EventScript_BrettKaiFertig:
	msgbox Vermisst_Text_StempelKai, MSGBOX_DEFAULT
	return

Vermisst_EventScript_BrettAbra::
	setvar VAR_0x8004, ITEM_ZETTEL_ABRA
	goto_if_ge VAR_AUFTRAG_ABRA, 3, Vermisst_EventScript_BrettAbraFertig
	goto_if_ge VAR_AUFTRAG_ABRA, 1, Vermisst_EventScript_Leer
	msgbox Funkraum_Text_AnkerAbra, MSGBOX_DEFAULT
	call Vermisst_EventScript_Abnehmen
	call_if_eq VAR_RESULT, TRUE, Vermisst_EventScript_AbraGenommen
	return

Vermisst_EventScript_AbraGenommen:
	setvar VAR_AUFTRAG_ABRA, 1
	return

Vermisst_EventScript_BrettAbraFertig:
	msgbox Vermisst_Text_StempelAbra, MSGBOX_DEFAULT
	return

Vermisst_EventScript_BrettUbbo::
	setvar VAR_0x8004, ITEM_ZETTEL_UBBO
	goto_if_ge VAR_AUFTRAG_UBBO, 3, Vermisst_EventScript_BrettUbboFertig
	goto_if_ge VAR_AUFTRAG_UBBO, 1, Vermisst_EventScript_Leer
	msgbox Funkraum_Text_FennUbbo, MSGBOX_DEFAULT
	call Vermisst_EventScript_Abnehmen
	call_if_eq VAR_RESULT, TRUE, Vermisst_EventScript_UbboGenommen
	return

Vermisst_EventScript_UbboGenommen:
	setvar VAR_AUFTRAG_UBBO, 1
	return

Vermisst_EventScript_BrettUbboFertig:
	msgbox Vermisst_Text_StempelUbbo, MSGBOX_DEFAULT
	return

Vermisst_EventScript_BrettJork::
	setvar VAR_0x8004, ITEM_ZETTEL_JORK
	goto_if_ge VAR_AUFTRAG_JORK, 3, Vermisst_EventScript_BrettJorkFertig
	goto_if_ge VAR_AUFTRAG_JORK, 1, Vermisst_EventScript_Leer
	msgbox Funkraum_Text_SalzJork, MSGBOX_DEFAULT
	call Vermisst_EventScript_Abnehmen
	call_if_eq VAR_RESULT, TRUE, Vermisst_EventScript_JorkGenommen
	return

Vermisst_EventScript_JorkGenommen:
	setvar VAR_AUFTRAG_JORK, 1
	return

Vermisst_EventScript_BrettJorkFertig:
	msgbox Vermisst_Text_StempelJork, MSGBOX_DEFAULT
	return

Vermisst_EventScript_BrettWiebke::
	setvar VAR_0x8004, ITEM_ZETTEL_WIEBKE
	goto_if_ge VAR_AUFTRAG_WIEBKE, 1, Vermisst_EventScript_Leer
	msgbox Funkraum_Text_FunkWiebke, MSGBOX_DEFAULT
	call Vermisst_EventScript_Abnehmen
	call_if_eq VAR_RESULT, TRUE, Vermisst_EventScript_WiebkeGenommen
	return

Vermisst_EventScript_WiebkeGenommen:
	setvar VAR_AUFTRAG_WIEBKE, 1
	return

Vermisst_EventScript_BrettBenno::
	setvar VAR_0x8004, ITEM_ZETTEL_BENNO
	goto_if_ge VAR_AUFTRAG_BENNO, 3, Vermisst_EventScript_BrettBennoFertig
	goto_if_ge VAR_AUFTRAG_BENNO, 1, Vermisst_EventScript_Leer
	msgbox Funkraum_Text_FunkBenno, MSGBOX_DEFAULT
	call Vermisst_EventScript_Abnehmen
	call_if_eq VAR_RESULT, TRUE, Vermisst_EventScript_BennoGenommen
	return

Vermisst_EventScript_BennoGenommen:
	setvar VAR_AUFTRAG_BENNO, 1
	return

Vermisst_EventScript_BrettBennoFertig:
	msgbox Vermisst_Text_StempelBenno, MSGBOX_DEFAULT
	return

@ ---------------------------------------------------------------- POKéMON einsammeln

@ Nimmt einen leeren Ball aus dem Beutel (POKéBALL, sonst SUPERBALL, sonst HYPERBALL).
@ VAR_RESULT = TRUE und STR_VAR_2 = Name des Balls, sonst FALSE.
Vermisst_EventScript_BallNehmen::
	checkitem ITEM_POKE_BALL
	goto_if_eq VAR_RESULT, TRUE, Vermisst_EventScript_BallPoke
	checkitem ITEM_GREAT_BALL
	goto_if_eq VAR_RESULT, TRUE, Vermisst_EventScript_BallSuper
	checkitem ITEM_ULTRA_BALL
	goto_if_eq VAR_RESULT, TRUE, Vermisst_EventScript_BallHyper
	setvar VAR_RESULT, FALSE
	return

Vermisst_EventScript_BallPoke:
	removeitem ITEM_POKE_BALL
	bufferitemname STR_VAR_2, ITEM_POKE_BALL
	setvar VAR_RESULT, TRUE
	return

Vermisst_EventScript_BallSuper:
	removeitem ITEM_GREAT_BALL
	bufferitemname STR_VAR_2, ITEM_GREAT_BALL
	setvar VAR_RESULT, TRUE
	return

Vermisst_EventScript_BallHyper:
	removeitem ITEM_ULTRA_BALL
	bufferitemname STR_VAR_2, ITEM_ULTRA_BALL
	setvar VAR_RESULT, TRUE
	return

@ ---------------------------------------------------------------- PIEPS (Grauwasser)

Vermisst_EventScript_Pieps::
	lock
	faceplayer
	playmoncry SPECIES_WINGULL, CRY_MODE_NORMAL
	waitmoncry
	checkitem ITEM_ZETTEL_PIEPS
	goto_if_eq VAR_RESULT, FALSE, Vermisst_EventScript_PiepsFremd
	msgbox Vermisst_Text_PiepsErkannt, MSGBOX_DEFAULT
	call Vermisst_EventScript_BallNehmen
	goto_if_eq VAR_RESULT, FALSE, Vermisst_EventScript_PiepsKeinBall
	msgbox Vermisst_Text_PiepsBall, MSGBOX_DEFAULT
	closemessage
	playse SE_BALL_OPEN
	removeobject LOCALID_VERMISST_PIEPS
	setflag FLAG_VERMISST_PIEPS
	waitse
	setvar VAR_AUFTRAG_PIEPS, 2
	giveitem ITEM_BALL_MIT_WINGULL
	msgbox Vermisst_Text_PiepsHeim, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_PiepsFremd:
	msgbox Vermisst_Text_PiepsFremd, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_PiepsKeinBall:
	msgbox Vermisst_Text_KeinBall, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_Tjade::
	lock
	faceplayer
	goto_if_ge VAR_AUFTRAG_PIEPS, 3, Vermisst_EventScript_TjadeDanach
	goto_if_eq VAR_AUFTRAG_PIEPS, 2, Vermisst_EventScript_TjadeLohn
	goto_if_eq VAR_AUFTRAG_PIEPS, 1, Vermisst_EventScript_TjadeZettel
	msgbox Vermisst_Text_TjadeBitte, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_TjadeZettel:
	msgbox Vermisst_Text_TjadeZettel, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_TjadeLohn:
	msgbox Vermisst_Text_TjadeBall, MSGBOX_DEFAULT
	closemessage
	removeitem ITEM_BALL_MIT_WINGULL
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call_if_eq VAR_TEMP_0, 14, Vermisst_EventScript_PiepsAndersHin
	playse SE_BALL_OPEN
	clearflag FLAG_VERMISST_PIEPS_HEIM
	addobject LOCALID_VERMISST_PIEPS_HEIM
	waitse
	playmoncry SPECIES_WINGULL, CRY_MODE_NORMAL
	waitmoncry
	applymovement LOCALID_VERMISST_TJADE, Vermisst_Movement_Huepfen
	waitmovement 0
	msgbox Vermisst_Text_TjadeFreude, MSGBOX_DEFAULT
	giveitem ITEM_SUPER_POTION, 3
	removeitem ITEM_ZETTEL_PIEPS
	setvar VAR_AUFTRAG_PIEPS, 3
	msgbox Vermisst_Text_TjadeEnde, MSGBOX_DEFAULT
	release
	end

@ Steht der Spieler rechts neben TJADE (14,13), landet PIEPS über ihr (13,12)
Vermisst_EventScript_PiepsAndersHin:
	goto_if_ne VAR_TEMP_1, 13, Vermisst_EventScript_Return
	setobjectxyperm LOCALID_VERMISST_PIEPS_HEIM, 13, 12
Vermisst_EventScript_Return::
	return

Vermisst_EventScript_TjadeDanach:
	msgbox Vermisst_Text_TjadeDanach, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_PiepsHeim::
	lock
	faceplayer
	playmoncry SPECIES_WINGULL, CRY_MODE_NORMAL
	msgbox Vermisst_Text_PiepsZuhause, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Vermisst_Movement_Huepfen:
	jump_in_place_down
	jump_in_place_down
	step_end

@ ---------------------------------------------------------------- KAI LÜDERS (Ankerbrück)

Vermisst_EventScript_KaiKlippe::
	lock
	faceplayer
	checkitem ITEM_ZETTEL_KAI
	goto_if_eq VAR_RESULT, FALSE, Vermisst_EventScript_KaiFremd
	goto_if_defeated TRAINER_GRUNT_MAGMA_HIDEOUT_1, Vermisst_EventScript_KaiReden
	msgbox Vermisst_Text_KaiErkannt, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_GRUNT_MAGMA_HIDEOUT_1, Vermisst_Text_KaiNiederlage
Vermisst_EventScript_KaiReden:
	msgbox Vermisst_Text_KaiFrage, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Vermisst_EventScript_KaiNein
	msgbox Vermisst_Text_KaiJa, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_VERMISST_KAI, Common_Movement_FaceDown
	waitmovement 0
	delay 30
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_VERMISST_KAI
	setflag FLAG_VERMISST_KAI_KLIPPE
	setvar VAR_AUFTRAG_KAI, 2
	fadescreen FADE_FROM_BLACK
	msgbox Vermisst_Text_KaiWeg, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_KaiNein:
	msgbox Vermisst_Text_KaiNein, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_KaiFremd:
	msgbox Vermisst_Text_KaiFremd, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_Anke::
	lock
	faceplayer
	goto_if_ge VAR_AUFTRAG_KAI, 3, Vermisst_EventScript_AnkeDanach
	goto_if_eq VAR_AUFTRAG_KAI, 2, Vermisst_EventScript_AnkeLohn
	goto_if_eq VAR_AUFTRAG_KAI, 1, Vermisst_EventScript_AnkeZettel
	msgbox Vermisst_Text_AnkeBitte, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_AnkeZettel:
	msgbox Vermisst_Text_AnkeZettel, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_AnkeLohn:
	msgbox Vermisst_Text_AnkeLohn, MSGBOX_DEFAULT
	addmoney 3000
	playse SE_SHOP
	msgbox Vermisst_Text_AnkeGeld, MSGBOX_DEFAULT
	removeitem ITEM_ZETTEL_KAI
	setvar VAR_AUFTRAG_KAI, 3
	msgbox Vermisst_Text_AnkeEnde, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_AnkeDanach:
	msgbox Vermisst_Text_AnkeDanach, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_KaiHeim::
	lock
	faceplayer
	msgbox Vermisst_Text_KaiHeim, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- ABRA (Ankerbrück)

Vermisst_EventScript_Abra::
	lock
	playmoncry SPECIES_ABRA, CRY_MODE_NORMAL
	waitmoncry
	checkitem ITEM_ZETTEL_ABRA
	goto_if_eq VAR_RESULT, FALSE, Vermisst_EventScript_AbraFremd
	faceplayer
	msgbox Vermisst_Text_AbraErkannt, MSGBOX_DEFAULT
	call Vermisst_EventScript_BallNehmen
	goto_if_eq VAR_RESULT, FALSE, Vermisst_EventScript_AbraKeinBall
	msgbox Vermisst_Text_AbraBall, MSGBOX_DEFAULT
	closemessage
	playse SE_BALL_OPEN
	removeobject LOCALID_VERMISST_ABRA
	setflag FLAG_VERMISST_ABRA
	waitse
	setvar VAR_AUFTRAG_ABRA, 2
	giveitem ITEM_BALL_MIT_ABRA
	msgbox Vermisst_Text_AbraHeim, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_AbraFremd:
	msgbox Vermisst_Text_AbraFremd, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_AbraKeinBall:
	msgbox Vermisst_Text_KeinBall, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_Lene::
	lock
	faceplayer
	goto_if_ge VAR_AUFTRAG_ABRA, 3, Vermisst_EventScript_LeneDanach
	goto_if_eq VAR_AUFTRAG_ABRA, 2, Vermisst_EventScript_LeneLohn
	goto_if_eq VAR_AUFTRAG_ABRA, 1, Vermisst_EventScript_LeneZettel
	msgbox Vermisst_Text_LeneBitte, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_LeneZettel:
	msgbox Vermisst_Text_LeneZettel, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_LeneLohn:
	msgbox Vermisst_Text_LeneBall, MSGBOX_DEFAULT
	removeitem ITEM_BALL_MIT_ABRA
	playse SE_BALL_OPEN
	waitse
	playmoncry SPECIES_ABRA, CRY_MODE_NORMAL
	waitmoncry
	msgbox Vermisst_Text_LeneFrage, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Vermisst_EventScript_LeneGeld
	special Vermisst_HatPlatz
	goto_if_eq VAR_RESULT, FALSE, Vermisst_EventScript_LeneKeinPlatz
	special Vermisst_GibAbra
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Vermisst_EventScript_LeneKeinPlatz
	copyvar VAR_0x8007, VAR_RESULT
	copyvar VAR_TEMP_TRANSFERRED_SPECIES, VAR_0x8006
	removeitem ITEM_ZETTEL_ABRA
	setvar VAR_AUFTRAG_ABRA, 3
	bufferspeciesname STR_VAR_1, SPECIES_ABRA
	playfanfare MUS_OBTAIN_ITEM
	message Vermisst_Text_LeneErhalten
	waitmessage
	waitfanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Vermisst_EventScript_LeneOhneName
	goto_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Vermisst_EventScript_LeneNameBox
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	goto Vermisst_EventScript_LeneOhneName
	end

Vermisst_EventScript_LeneNameBox:
	call Common_EventScript_NameReceivedBoxMon
Vermisst_EventScript_LeneOhneName:
	call_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Common_EventScript_TransferredToPC
	msgbox Vermisst_Text_LeneAbschied, MSGBOX_DEFAULT
	release
	end

@ Kein Platz: Der Ball bleibt beim Spieler, LENE wartet
Vermisst_EventScript_LeneKeinPlatz:
	giveitem ITEM_BALL_MIT_ABRA
	msgbox Vermisst_Text_LeneKeinPlatz, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_LeneGeld:
	msgbox Vermisst_Text_LeneBehalten, MSGBOX_DEFAULT
	addmoney 2000
	playse SE_SHOP
	msgbox Vermisst_Text_LeneGeld, MSGBOX_DEFAULT
	removeitem ITEM_ZETTEL_ABRA
	setvar VAR_AUFTRAG_ABRA, 3
	release
	end

Vermisst_EventScript_LeneDanach:
	msgbox Vermisst_Text_LeneDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- UBBO (Fennhusen)

Vermisst_EventScript_Ubbo::
	lockall
	goto_if_ge VAR_AUFTRAG_UBBO, 2, Vermisst_EventScript_UbboUhrDabei
	checkitem ITEM_ZETTEL_UBBO
	goto_if_eq VAR_RESULT, FALSE, Vermisst_EventScript_UbboFremd
	msgbox Vermisst_Text_UbboErkannt, MSGBOX_DEFAULT
	setvar VAR_AUFTRAG_UBBO, 2
	giveitem ITEM_TASCHENUHR
	msgbox Vermisst_Text_UbboUhr, MSGBOX_DEFAULT
	releaseall
	end

Vermisst_EventScript_UbboFremd:
	msgbox Vermisst_Text_UbboFremd, MSGBOX_DEFAULT
	releaseall
	end

Vermisst_EventScript_UbboUhrDabei:
	msgbox Vermisst_Text_UbboDanach, MSGBOX_DEFAULT
	releaseall
	end

Vermisst_EventScript_Gesine::
	lock
	faceplayer
	goto_if_ge VAR_AUFTRAG_UBBO, 3, Vermisst_EventScript_GesineDanach
	goto_if_eq VAR_AUFTRAG_UBBO, 2, Vermisst_EventScript_GesineLohn
	goto_if_eq VAR_AUFTRAG_UBBO, 1, Vermisst_EventScript_GesineZettel
	msgbox Vermisst_Text_GesineWarten, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_GesineZettel:
	msgbox Vermisst_Text_GesineZettel, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_GesineLohn:
	msgbox Vermisst_Text_GesineUhr, MSGBOX_DEFAULT
	closemessage
	removeitem ITEM_TASCHENUHR
	applymovement LOCALID_VERMISST_GESINE, Common_Movement_FaceUp
	waitmovement 0
	delay 60
	applymovement LOCALID_VERMISST_GESINE, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Vermisst_Text_GesineTrauer, MSGBOX_DEFAULT
	giveitem ITEM_WATER_STONE
	removeitem ITEM_ZETTEL_UBBO
	setvar VAR_AUFTRAG_UBBO, 3
	msgbox Vermisst_Text_GesineEnde, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_GesineDanach:
	msgbox Vermisst_Text_GesineDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- JORK (Salzhöft)

Vermisst_EventScript_JorkLager::
	lock
	goto_if_not_defeated TRAINER_GRUNT_AQUA_HIDEOUT_4, Vermisst_EventScript_JorkSuenje
	checkitem ITEM_ZETTEL_JORK
	goto_if_eq VAR_RESULT, FALSE, Vermisst_EventScript_JorkFremd
	faceplayer
	msgbox Vermisst_Text_JorkErkannt, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_VERMISST_JORK
	setflag FLAG_VERMISST_JORK_LAGER
	setvar VAR_AUFTRAG_JORK, 2
	fadescreen FADE_FROM_BLACK
	msgbox Vermisst_Text_JorkWeg, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_JorkSuenje:
	msgbox Vermisst_Text_JorkSuenje, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_JorkFremd:
	msgbox Vermisst_Text_JorkFremd, MSGBOX_DEFAULT
	release
	end

@ TELSE gibt den Lohn (aus Salzhoeft_EventScript_Telse, wenn VAR_AUFTRAG_JORK = 2)
Vermisst_EventScript_TelseLohn::
	msgbox Vermisst_Text_TelseLohn, MSGBOX_DEFAULT
	addmoney 5000
	playse SE_SHOP
	msgbox Vermisst_Text_TelseGeld, MSGBOX_DEFAULT
	removeitem ITEM_ZETTEL_JORK
	setvar VAR_AUFTRAG_JORK, 3
	msgbox Vermisst_Text_TelseEnde, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_JorkHeim::
	lock
	faceplayer
	goto_if_ge VAR_AUFTRAG_JORK, 3, Vermisst_EventScript_JorkHeimDanach
	msgbox Vermisst_Text_JorkHeim, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_JorkHeimDanach:
	msgbox Vermisst_Text_JorkHeimDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Texte: Brett

Vermisst_Text_Abnehmen:
	.string "Den Zettel abnehmen?$"

Vermisst_Text_Leer:
	.string "Eine Stelle am Brett ist leer.\n"
	.string "Den Zettel hast du dabei.$"

Vermisst_Text_StempelPieps:
	.string "VERMISST: WINGULL PIEPS.\p"
	.string "Quer darüber ein Stempel in\n"
	.string "roter Farbe: GEFUNDEN.\p"
	.string "Darunter in Kinderschrift:\n"
	.string "“DANKE!!!”$"

Vermisst_Text_StempelKai:
	.string "VERMISST: KAI LÜDERS.\p"
	.string "Quer darüber ein Stempel in\n"
	.string "roter Farbe: GEFUNDEN.$"

Vermisst_Text_StempelAbra:
	.string "VERMISST: ABRA.\p"
	.string "Quer darüber ein Stempel in\n"
	.string "roter Farbe: GEFUNDEN.$"

Vermisst_Text_StempelUbbo:
	.string "VERMISST: UBBO, Torfstecher.\p"
	.string "Quer darüber ein Stempel in\n"
	.string "schwarzer Farbe: VERSTORBEN.\p"
	.string "Jemand hat eine getrocknete\n"
	.string "Moorblume an die Ecke gesteckt.$"

Vermisst_Text_StempelJork:
	.string "VERMISST: JORK, Salzsieder.\p"
	.string "Quer darüber ein Stempel in\n"
	.string "roter Farbe: GEFUNDEN.$"

Vermisst_Text_KeinBall:
	.string "Du hast keinen leeren POKéBALL\n"
	.string "dabei.\p"
	.string "Es wartet hier.\n"
	.string "Hol einen POKéBALL.$"

@ ---------------------------------------------------------------- Texte: PIEPS

Vermisst_Text_PiepsFremd:
	.string "Ein WINGULL hockt zwischen den\n"
	.string "Steinen. Sein Flügel hängt\l"
	.string "schief.\p"
	.string "Es hackt nach dir und weicht\n"
	.string "zurück.$"

Vermisst_Text_PiepsErkannt:
	.string "Ein WINGULL mit schiefem Flügel.\n"
	.string "Das muss PIEPS sein.\p"
	.string "Du hältst ihm TJADEs Zettel hin.\p"
	.string "PIEPS reckt den Hals und\n"
	.string "schnuppert lange daran.\p"
	.string "Dann hüpft es auf dich zu.$"

Vermisst_Text_PiepsBall:
	.string "Du hältst ihm einen {STR_VAR_2}\n"
	.string "hin.\p"
	.string "PIEPS lässt sich hineinholen.\n"
	.string "Ohne Gegenwehr.$"

Vermisst_Text_PiepsHeim:
	.string "PIEPS will nach Hause.\n"
	.string "Zu TJADE nach GRAUWASSER.$"

Vermisst_Text_TjadeBitte:
	.string "Hast du PIEPS gesehen?\n"
	.string "Mein WINGULL.\p"
	.string "Es ist an den Klippen weg-\n"
	.string "geflogen. Mit kaputtem Flügel.\p"
	.string "Ich hab einen Zettel gemalt.\n"
	.string "Der hängt oben im FUNKRAUM.$"

Vermisst_Text_TjadeZettel:
	.string "Du hast meinen Zettel!\p"
	.string "PIEPS ist am KLIPPENPFAD.\n"
	.string "Bestimmt. Es kann ja nicht\l"
	.string "weit fliegen.\p"
	.string "Mama sagt, das Meer holt alles.\n"
	.string "Aber PIEPS nicht. Oder?$"

Vermisst_Text_TjadeBall:
	.string "Was hast du da?\n"
	.string "Ist das…$"

Vermisst_Text_TjadeFreude:
	.string "PIEPS! Du dummes Vieh!\n"
	.string "Du dummes, dummes Vieh!\p"
	.string "Ich hab jede Nacht gedacht,\n"
	.string "du liegst unten im Wasser.\p"
	.string "Danke. Mama sagt, ich soll\n"
	.string "dir das geben.$"

Vermisst_Text_TjadeEnde:
	.string "PIEPS darf nie mehr an die\n"
	.string "Klippen. Nie mehr.$"

Vermisst_Text_TjadeDanach:
	.string "Der Flügel heilt. Sagt Mama.\p"
	.string "Fliegen lass ich PIEPS\n"
	.string "trotzdem nicht. Nicht hier.$"

Vermisst_Text_PiepsZuhause:
	.string "PIEPS plustert sich auf und\n"
	.string "bleibt dicht bei TJADE.$"

@ ---------------------------------------------------------------- Texte: KAI

Vermisst_Text_KaiFremd:
	.string "Was glotzt du?\p"
	.string "Das Becken ist nicht für dich.\n"
	.string "Verpiss dich.$"

Vermisst_Text_KaiErkannt:
	.string "Unter der Kapuze ein Gesicht\n"
	.string "wie auf dem Zettel.\l"
	.string "KAI LÜDERS.\p"
	.string "Du hältst ihm den Zettel hin.\p"
	.string "… Woher hast du das?\p"
	.string "ANKE soll mich vergessen.\n"
	.string "Das Meer hat mich gerufen.\p"
	.string "Und du nimmst mir das nicht\n"
	.string "weg, du kleiner Scheißer!$"

Vermisst_Text_KaiNiederlage:
	.string "Scheiße…\n"
	.string "Das Meer hat nicht geholfen.$"

Vermisst_Text_KaiFrage:
	.string "KAI starrt auf den Zettel.\n"
	.string "“Die Kinder fragen.”\p"
	.string "Sagst du ihm, dass er heim-\n"
	.string "gehen soll?$"

Vermisst_Text_KaiJa:
	.string "Du sagst ihm, was auf dem\n"
	.string "Zettel steht. Dass ANKE wartet.\l"
	.string "Dass die Kinder fragen.\p"
	.string "… Die haben gesagt, das Meer\n"
	.string "gibt zurück, was man ihm gibt.\p"
	.string "Ich hab ihm meine Schicht\n"
	.string "gegeben. Meinen Lohn. Meine\l"
	.string "Nächte.\p"
	.string "Zurückgekommen ist nichts.\p"
	.string "Ich geh heim.\n"
	.string "Sag den Kutten nichts.$"

Vermisst_Text_KaiWeg:
	.string "KAI ist fort. Am Becken liegt\n"
	.string "seine graue Kutte.$"

Vermisst_Text_KaiNein:
	.string "KAI dreht sich wieder zum\n"
	.string "Becken. Er sagt nichts mehr.$"

Vermisst_Text_AnkeBitte:
	.string "Mein Mann KAI ist weg.\n"
	.string "Seit der Versammlung.\p"
	.string "Er sagt, das Meer ruft ihn.\n"
	.string "Er hat nie aufs Meer gewollt.\l"
	.string "Er ist Hafenarbeiter!\p"
	.string "Ich hab einen Zettel ins\n"
	.string "Center gehängt. Oben.$"

Vermisst_Text_AnkeZettel:
	.string "Du suchst ihn? Danke.\p"
	.string "Wenn er bei den Kutten ist,\n"
	.string "dann da, wo sie sich treffen.\l"
	.string "An den Klippen.$"

Vermisst_Text_AnkeLohn:
	.string "Er stand einfach vor der Tür.\n"
	.string "In dieser Scheißkutte.\p"
	.string "Ich hab ihn angeschrien.\n"
	.string "Eine Stunde lang.\p"
	.string "Dann hab ich ihn nicht mehr\n"
	.string "losgelassen.\p"
	.string "Das ist alles, was wir haben.\n"
	.string "Nimm es. Bitte.$"

Vermisst_Text_AnkeGeld:
	.string "{PLAYER} erhält 3.000 P.$"

Vermisst_Text_AnkeEnde:
	.string "Die Kutte hab ich verbrannt.\n"
	.string "Im Hof. Er hat zugesehen.$"

Vermisst_Text_AnkeDanach:
	.string "Er schläft wieder. Meistens.\p"
	.string "Manchmal steht er nachts am\n"
	.string "Fenster und schaut aufs Meer.\l"
	.string "Dann hol ich ihn zurück.$"

Vermisst_Text_KaiHeim:
	.string "Ich weiß nicht mehr, was ich\n"
	.string "da oben wollte.\p"
	.string "Ich weiß nur noch, dass es\n"
	.string "kalt war. Und dass alle\l"
	.string "gelächelt haben.$"

@ ---------------------------------------------------------------- Texte: ABRA

Vermisst_Text_AbraFremd:
	.string "Ein ABRA schläft zusammengerollt\n"
	.string "auf einem Stein.\p"
	.string "Als du näher kommst, zuckt es.\n"
	.string "Es rückt ein Stück weg.$"

Vermisst_Text_AbraErkannt:
	.string "Ein ABRA. Es schläft halb.\n"
	.string "Das muss LENEs ABRA sein.\p"
	.string "Du hältst ihm den Zettel hin.\p"
	.string "ABRA schnuppert daran und\n"
	.string "öffnet ein Auge.\p"
	.string "Es teleportiert sich nicht weg.$"

Vermisst_Text_AbraBall:
	.string "Du hältst ihm einen {STR_VAR_2}\n"
	.string "hin.\p"
	.string "ABRA lässt sich hineinholen.\n"
	.string "Es schläft einfach weiter.$"

Vermisst_Text_AbraHeim:
	.string "ABRA will nach Hause.\n"
	.string "Zu LENE nach ANKERBRÜCK.$"

Vermisst_Text_LeneBitte:
	.string "Mein ABRA ist weg.\p"
	.string "Wenn es Angst hat, teleportiert\n"
	.string "es sich. Seit dem Nebel hat es\l"
	.string "nur noch Angst.\p"
	.string "Es findet sonst immer heim.\n"
	.string "Diesmal nicht.$"

Vermisst_Text_LeneZettel:
	.string "Du hast meinen Zettel?\p"
	.string "ABRA mag es dunkel und still.\n"
	.string "Und es riecht gern an Kerzen.\l"
	.string "Klingt blöd, ich weiß.$"

Vermisst_Text_LeneBall:
	.string "Ist das… ABRA?\n"
	.string "Lass es raus! Bitte!$"

Vermisst_Text_LeneFrage:
	.string "ABRA… Du schläfst ja immer\n"
	.string "noch. Natürlich.\p"
	.string "… Siehst du das? Es dreht\n"
	.string "sich die ganze Zeit zu dir.\p"
	.string "Bei mir hat es nur Angst.\n"
	.string "Bei dir nicht.\p"
	.string "Willst du es behalten?\n"
	.string "Ich glaub, das will es.$"

Vermisst_Text_LeneErhalten:
	.string "{PLAYER} erhält {STR_VAR_1}!$"

Vermisst_Text_LeneAbschied:
	.string "Pass auf es auf.\n"
	.string "Und lass es schlafen.$"

Vermisst_Text_LeneKeinPlatz:
	.string "Du hast keinen Platz mehr?\n"
	.string "Nicht im Team, nicht im PC?\p"
	.string "Dann behalt den Ball, bis du\n"
	.string "Platz hast. Ich warte.$"

Vermisst_Text_LeneBehalten:
	.string "Wirklich? Dann bleibt es bei\n"
	.string "mir. Danke.\p"
	.string "Hier. Das stand auf dem Zettel.\n"
	.string "Versprochen ist versprochen.$"

Vermisst_Text_LeneGeld:
	.string "{PLAYER} erhält 2.000 P.$"

Vermisst_Text_LeneDanach:
	.string "Danke noch mal.\p"
	.string "Ohne dich wäre ABRA immer\n"
	.string "noch irgendwo da draußen.$"

@ ---------------------------------------------------------------- Texte: UBBO

Vermisst_Text_UbboFremd:
	.string "Im Schilf liegt ein Mann.\n"
	.string "Halb im Wasser.\p"
	.string "Er bewegt sich nicht.\n"
	.string "Seine Augen sind offen.\p"
	.string "Wer er war, weißt du nicht.$"

Vermisst_Text_UbboErkannt:
	.string "Im Schilf liegt ein toter Mann.\n"
	.string "Die Stiefel voller Moorwasser.\p"
	.string "Du vergleichst ihn mit dem\n"
	.string "Zettel. Das ist UBBO.\l"
	.string "Der Torfstecher.\p"
	.string "Er ist den Lichtern gefolgt.\n"
	.string "Bis in den Graben.\p"
	.string "In seiner Weste steckt eine\n"
	.string "Taschenuhr.$"

Vermisst_Text_UbboUhr:
	.string "Die Uhr ist um halb drei\n"
	.string "stehen geblieben.\p"
	.string "GESINE in FENNHUSEN muss es\n"
	.string "erfahren.$"

Vermisst_Text_UbboDanach:
	.string "UBBO liegt im Schilf.\n"
	.string "Du hast seine Uhr dabei.$"

Vermisst_Text_GesineWarten:
	.string "Mein UBBO ist ins Moor\n"
	.string "gegangen. Den Lichtern nach.\p"
	.string "Er kommt wieder.\n"
	.string "Er ist ein Sturkopf, aber er\l"
	.string "kommt immer wieder.$"

Vermisst_Text_GesineZettel:
	.string "Du suchst ihn? Er trägt immer\n"
	.string "seine Taschenuhr. Die von\l"
	.string "seinem Vater.\p"
	.string "Daran erkennst du ihn.$"

Vermisst_Text_GesineUhr:
	.string "Das ist… seine Uhr.$"

Vermisst_Text_GesineTrauer:
	.string "Halb drei. Da ist sie stehen\n"
	.string "geblieben.\p"
	.string "Ich hab jeden Abend einen\n"
	.string "Teller hingestellt. Jeden.\p"
	.string "Er hat gesagt, die Lichter\n"
	.string "rufen ihn. Ich hab gelacht.\p"
	.string "Danke, dass du ihn da draußen\n"
	.string "nicht allein lässt.\p"
	.string "Nimm das. Er hat es im Torf\n"
	.string "gefunden. Er wollte es immer\l"
	.string "verkaufen und hat's nie getan.$"

Vermisst_Text_GesineEnde:
	.string "Die Männer holen ihn morgen.\n"
	.string "Mit Brettern und Seilen.$"

Vermisst_Text_GesineDanach:
	.string "Er liegt jetzt hinter der\n"
	.string "Kapelle. Trocken.\p"
	.string "Ich koch trotzdem noch für\n"
	.string "zwei. Noch.$"

@ ---------------------------------------------------------------- Texte: JORK

Vermisst_Text_JorkSuenje:
	.string "Hinter den Kisten kauert ein\n"
	.string "Mann. Er flüstert:\p"
	.string "“Nicht reden. Die da vorne\n"
	.string "hört alles.”$"

Vermisst_Text_JorkFremd:
	.string "Ein Mann kauert zwischen den\n"
	.string "Kisten. Sein Fuß steckt in\l"
	.string "einer Schelle.\p"
	.string "Verschwinde. Du gehörst doch\n"
	.string "auch zu denen.$"

Vermisst_Text_JorkErkannt:
	.string "Ein Mann, am Fuß angekettet.\n"
	.string "Das Gesicht vom Zettel.\l"
	.string "JORK, der Salzsieder.\p"
	.string "Du zeigst ihm den Zettel.\p"
	.string "TELSE… Die hat mich gesucht?\p"
	.string "Die Schelle hält nur ein Splint.\n"
	.string "Du ziehst ihn heraus.\p"
	.string "Ich hab die Kisten gezählt.\n"
	.string "Die wollten wissen, wem ich's\l"
	.string "erzählt hab. Niemandem.\p"
	.string "Drei Tage hab ich hier gesessen.\n"
	.string "Ich geh heim. Sag TELSE das.$"

Vermisst_Text_JorkWeg:
	.string "JORK ist fort. Die offene\n"
	.string "Schelle liegt noch da.$"

Vermisst_Text_TelseLohn:
	.string "JORK ist heim. Mit offenen\n"
	.string "Knöcheln und leerem Blick.\p"
	.string "Diese Wichser haben ihn\n"
	.string "angekettet wie einen Hund.\p"
	.string "Ich hab's ihm gesagt.\n"
	.string "Frag nicht so viel.\p"
	.string "Hier. Aus der Kasse vom\n"
	.string "Salzwerk. Soll BERTOLD ruhig\l"
	.string "fragen.$"

Vermisst_Text_TelseGeld:
	.string "{PLAYER} erhält 5.000 P.$"

Vermisst_Text_TelseEnde:
	.string "Danke. Ehrlich.\n"
	.string "Und jetzt geh, bevor ich\l"
	.string "heule.$"

Vermisst_Text_JorkHeim:
	.string "TELSE weiß, dass ich da bin?\n"
	.string "Gut.\p"
	.string "Zwölf Helme. Vierzig Faden\n"
	.string "Kette. Ich zähl sie nachts\l"
	.string "immer noch.$"

Vermisst_Text_JorkHeimDanach:
	.string "Ich zähl jetzt wieder Salz.\n"
	.string "Nur noch Salz.$"

@ ---------------------------------------------------------------- BENNO (Funkhöhe, v2.3.9)
@ BENNO versteckt sich in der WINDHEIDE am Kliff vor der TIEFE (lebend gefunden). Mit dem Zettel geht er
@ heim in die FUNKHÖHE. Dort ist der Lohn ein Gefallen: Er baut den WESENSUMFORMER in die Basis ein
@ (VAR_AUFTRAG_BENNO = 3, er steht dann in der Basis, bis er fertig ist, FLAG_BASIS_UMFORMER).

Vermisst_EventScript_Benno::
	lock
	checkitem ITEM_ZETTEL_BENNO
	goto_if_eq VAR_RESULT, FALSE, Vermisst_EventScript_BennoFremd
	faceplayer
	msgbox Vermisst_Text_BennoErkannt, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_VERMISST_BENNO
	setflag FLAG_VERMISST_BENNO
	setvar VAR_AUFTRAG_BENNO, 2
	fadescreen FADE_FROM_BLACK
	msgbox Vermisst_Text_BennoWeg, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_BennoFremd:
	msgbox Vermisst_Text_BennoFremd, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_BennoHeim::
	lock
	faceplayer
	goto_if_ge VAR_AUFTRAG_BENNO, 3, Vermisst_EventScript_BennoHeimDanach
	msgbox Vermisst_Text_BennoLohn, MSGBOX_DEFAULT
	removeitem ITEM_ZETTEL_BENNO
	setvar VAR_AUFTRAG_BENNO, 3
	setflag FLAG_VERMISST_BENNO_HEIM
	msgbox Vermisst_Text_BennoLos, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_VERMISST_BENNO_HEIM
	fadescreen FADE_FROM_BLACK
	release
	end

Vermisst_EventScript_BennoHeimDanach:
	msgbox Vermisst_Text_BennoDanach, MSGBOX_DEFAULT
	release
	end

Vermisst_Text_StempelBenno:
	.string "VERMISST: BENNO, Elektriker.\p"
	.string "Quer darüber ein Stempel in\n"
	.string "roter Farbe: GEFUNDEN.$"

Vermisst_Text_BennoFremd:
	.string "Ein Mann mit Helm kauert im\n"
	.string "Heidekraut am Kliff.\p"
	.string "Hau ab. Ich hab nichts\n"
	.string "gesehen. Gar nichts.$"

Vermisst_Text_BennoErkannt:
	.string "Ein Mann mit Helm, dreckig und\n"
	.string "abgemagert. Das Gesicht vom\l"
	.string "Zettel. BENNO, der Elektriker.\p"
	.string "Du zeigst ihm den Zettel.\p"
	.string "Die Station sucht mich?\n"
	.string "Nicht die… anderen?\p"
	.string "Ich hab gesehen, wie die\n"
	.string "Kutten die Leitung kappen.\l"
	.string "Nachts, mit Zangen.\p"
	.string "Die haben mich gesehen. Seitdem\n"
	.string "lieg ich hier im Kraut und\l"
	.string "fress Beeren.\p"
	.string "Wenn du hier bist, sind die\n"
	.string "weg. Gut. Ich geh heim.\p"
	.string "Komm in der FUNKHÖHE vorbei.\n"
	.string "Ich schulde dir was.$"

Vermisst_Text_BennoWeg:
	.string "BENNO ist fort. Im Heidekraut\n"
	.string "liegen nur Beerenreste.$"

Vermisst_Text_BennoLohn:
	.string "BENNO: Da ist ja mein Retter.\p"
	.string "Ich war nicht immer Elektriker\n"
	.string "für die Funkstation.\p"
	.string "Früher hab ich in einem Labor\n"
	.string "gearbeitet. Wir haben Geräte\l"
	.string "gebaut, die das Wesen von\l"
	.string "POKéMON umformen.\p"
	.string "Hast du einen Ort mit Strom?\n"
	.string "Einen, wo keiner fragt?\p"
	.string "Du erzählst ihm vom Keller\n"
	.string "unter der APOTHEKE in\l"
	.string "FENNHUSEN.\p"
	.string "BENNO: Unter HINNERKs Laden?\n"
	.string "Wo der Apotheker verunglückt\l"
	.string "ist?\p"
	.string "…Frag ich nicht. Will ich\n"
	.string "gar nicht wissen.$"

Vermisst_Text_BennoLos:
	.string "BENNO: Ich bau dir was ein.\n"
	.string "Einen WESENSUMFORMER.\p"
	.string "Ich fahr gleich los. Wenn du\n"
	.string "in deinen Keller kommst, bin\l"
	.string "ich schon dran.$"

Vermisst_Text_BennoDanach:
	.string "BENNO: Der WESENSUMFORMER\n"
	.string "läuft? Gut.\p"
	.string "Und die Leitung über die\n"
	.string "Heide flick ich nur noch\l"
	.string "bei Tag.$"

@ ---------------------------------------------------------------- SCHWALBINI FLITZ von ROLF (v2.5.20)
@ Zettel ab Orden 2 am Brett von ANKERBRÜCK; FLITZ sitzt im WÜNSCHELWALD (8,14). Mit Zettel erkennt
@ der Spieler ihn, ruft ihn beim Namen, und FLITZ fliegt allein heim (Stand 2). ROLF schenkt das FAHRRAD.

Vermisst_EventScript_BrettSchwalbini::
	setvar VAR_0x8004, ITEM_ZETTEL_SCHWALBINI
	goto_if_ge VAR_AUFTRAG_SCHWALBINI, 3, Vermisst_EventScript_BrettSchwalbiniFertig
	goto_if_ge VAR_AUFTRAG_SCHWALBINI, 1, Vermisst_EventScript_Leer
	msgbox Funkraum_Text_AnkerSchwalbini, MSGBOX_DEFAULT
	call Vermisst_EventScript_Abnehmen
	call_if_eq VAR_RESULT, TRUE, Vermisst_EventScript_SchwalbiniGenommen
	return

Vermisst_EventScript_SchwalbiniGenommen:
	setvar VAR_AUFTRAG_SCHWALBINI, 1
	return

Vermisst_EventScript_BrettSchwalbiniFertig:
	msgbox Vermisst_Text_StempelSchwalbini, MSGBOX_DEFAULT
	return

Vermisst_EventScript_Schwalbini::
	lock
	playmoncry SPECIES_TAILLOW, CRY_MODE_NORMAL
	waitmoncry
	checkitem ITEM_ZETTEL_SCHWALBINI
	goto_if_eq VAR_RESULT, FALSE, Vermisst_EventScript_SchwalbiniFremd
	faceplayer
	msgbox Vermisst_Text_SchwalbiniErkannt, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_TAILLOW, CRY_MODE_NORMAL
	applymovement LOCALID_UHLEN_FLITZ, Vermisst_Movement_FlitzFliegt
	waitmovement 0
	removeobject LOCALID_UHLEN_FLITZ
	setflag FLAG_VERMISST_SCHWALBINI
	setvar VAR_AUFTRAG_SCHWALBINI, 2
	msgbox Vermisst_Text_SchwalbiniWeg, MSGBOX_DEFAULT
	release
	end

Vermisst_EventScript_SchwalbiniFremd:
	msgbox Vermisst_Text_SchwalbiniFremd, MSGBOX_DEFAULT
	release
	end

Vermisst_Movement_FlitzFliegt:
	jump_in_place_left
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

Vermisst_Text_StempelSchwalbini:
	.string "VERMISST: SCHWALBINI.\p"
	.string "Quer darüber ein Stempel in\n"
	.string "roter Farbe: GEFUNDEN.$"

Vermisst_Text_SchwalbiniFremd:
	.string "Ein SCHWALBINI. Es sieht dich\n"
	.string "an, als würde es auf etwas\l"
	.string "warten.$"

Vermisst_Text_SchwalbiniErkannt:
	.string "Rote Kehle, ein Ring am Bein …\n"
	.string "Das ist FLITZ vom Zettel!\p"
	.string "{PLAYER} ruft: “FLITZ! ROLF\n"
	.string "wartet auf dich!”$"

Vermisst_Text_SchwalbiniWeg:
	.string "FLITZ zwitschert und fliegt\n"
	.string "über die Bäume davon.\p"
	.string "Richtung Westen. Richtung\n"
	.string "ANKERBRÜCK.$"
