@ KREUZGANG des KLOSTERS STILLWASSER (v2.9): Arena 6, MUTTER AGNES, PSYCHO. Karte und Rätsel der Arena von
@ Moosbach (MAP_MOSSDEEP_CITY_GYM, unerreichbar in Smaragd-Teilen des Spiels): Bodenschalter drehen die
@ Heiligenfiguren (rotating tile puzzle), die Kreise im Boden sind Teleportfelder. Paletten 6 und 8 von
@ gTileset_MossdeepGym sind auf Kalkstein umgefärbt. Eingang (6-7,35) = Warp 2 der KLOSTERKIRCHE (Tür (3-4,6)).
@ Trainer: ALMUT = TRAINER_PRESTON, VEIT = TRAINER_SAMANTHA, HILDE = TRAINER_BLAKE, LAMBERT = TRAINER_VIRGIL,
@ ODA = TRAINER_SYLVIA, CLEMENS = TRAINER_CLIFFORD, IMMA = TRAINER_NICHOLAS, AGNES = TRAINER_NORMAN_1.
@ Story: 49 AGNES hat den KREUZGANG geöffnet, 50 AGNES besiegt (Orden 6, FLAG_BADGE06_GET = KASKADE),
@ KLOSTERLICHT brennt (Leuchtfeuer 5, „7 von 8“).

MossdeepCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Kreuzgang_OnTransition
	.byte 0

Kreuzgang_OnTransition:
	setflag FLAG_TEMP_HIDE_FOLLOWER @ Die Figuren drehen sich und stoßen sonst an den Begleiter
	end

Kreuzgang_EventScript_WarpToEntrance::
	lockall
	warpmossdeepgym MAP_MOSSDEEP_CITY_GYM, 7, 30
	waitstate
	releaseall
	end

@ ---------------------------------------------------------------- MUTTER AGNES
Kreuzgang_EventScript_Agnes::
	goto_if_set FLAG_BADGE06_GET, Kreuzgang_EventScript_AgnesDanach
	trainerbattle_single TRAINER_NORMAN_1, Kreuzgang_Text_AgnesIntro, Kreuzgang_Text_AgnesNiederlage, Kreuzgang_EventScript_AgnesBesiegt, NO_MUSIC
	release
	end

Kreuzgang_EventScript_AgnesDanach::
	lock
	faceplayer
	msgbox Kreuzgang_Text_AgnesDanach, MSGBOX_DEFAULT
	release
	end

Kreuzgang_EventScript_AgnesBesiegt::
	message Kreuzgang_Text_Orden
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_BADGE06_GET
	setflag FLAG_DEFEATED_MOSSDEEP_GYM
	msgbox Kreuzgang_Text_OrdenInfo, MSGBOX_DEFAULT
	giveitem ITEM_HM_WATERFALL
	msgbox Kreuzgang_Text_KaskadeInfo, MSGBOX_DEFAULT
	giveitem ITEM_TM_CALM_MIND
	setflag FLAG_RECEIVED_TM_CALM_MIND
	msgbox Kreuzgang_Text_TmInfo, MSGBOX_DEFAULT
	msgbox Kreuzgang_Text_Licht1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KG_AGNES, Common_Movement_FaceUp
	waitmovement 0
	delay 20
	playse SE_M_PSYBEAM
	waitse
	delay 10
	playse SE_M_HEAL_BELL
	waitse
	setvar VAR_0x8005, 5
	call Leuchtfeuer_EventScript_Entzuendet
	applymovement LOCALID_KG_AGNES, Common_Movement_FaceDown
	waitmovement 0
	msgbox Kreuzgang_Text_Licht2, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 50
	release
	end

@ ---------------------------------------------------------------- Trainer
Kreuzgang_EventScript_Preston::
	trainerbattle_single TRAINER_PRESTON, Kreuzgang_Text_AlmutIntro, Kreuzgang_Text_AlmutSieg
	msgbox Kreuzgang_Text_AlmutDanach, MSGBOX_AUTOCLOSE
	end

Kreuzgang_EventScript_Samantha::
	trainerbattle_single TRAINER_SAMANTHA, Kreuzgang_Text_VeitIntro, Kreuzgang_Text_VeitSieg
	msgbox Kreuzgang_Text_VeitDanach, MSGBOX_AUTOCLOSE
	end

Kreuzgang_EventScript_Blake::
	trainerbattle_single TRAINER_BLAKE, Kreuzgang_Text_HildeIntro, Kreuzgang_Text_HildeSieg
	msgbox Kreuzgang_Text_HildeDanach, MSGBOX_AUTOCLOSE
	end

Kreuzgang_EventScript_Virgil::
	trainerbattle_single TRAINER_VIRGIL, Kreuzgang_Text_LambertIntro, Kreuzgang_Text_LambertSieg
	msgbox Kreuzgang_Text_LambertDanach, MSGBOX_AUTOCLOSE
	end

Kreuzgang_EventScript_Sylvia::
	trainerbattle_single TRAINER_SYLVIA, Kreuzgang_Text_OdaIntro, Kreuzgang_Text_OdaSieg
	msgbox Kreuzgang_Text_OdaDanach, MSGBOX_AUTOCLOSE
	end

Kreuzgang_EventScript_Clifford::
	trainerbattle_single TRAINER_CLIFFORD, Kreuzgang_Text_ClemensIntro, Kreuzgang_Text_ClemensSieg
	msgbox Kreuzgang_Text_ClemensDanach, MSGBOX_AUTOCLOSE
	end

Kreuzgang_EventScript_Nicholas::
	trainerbattle_single TRAINER_NICHOLAS, Kreuzgang_Text_ImmaIntro, Kreuzgang_Text_ImmaSieg
	msgbox Kreuzgang_Text_ImmaDanach, MSGBOX_AUTOCLOSE
	end

@ ---------------------------------------------------------------- Novizin und Heiligenfiguren am Eingang
Kreuzgang_EventScript_Novizin::
	lock
	faceplayer
	goto_if_set FLAG_BADGE06_GET, Kreuzgang_EventScript_NovizinDanach
	msgbox Kreuzgang_Text_Novizin, MSGBOX_DEFAULT
	release
	end

Kreuzgang_EventScript_NovizinDanach:
	msgbox Kreuzgang_Text_NovizinDanach, MSGBOX_DEFAULT
	release
	end

Kreuzgang_EventScript_Figur::
	lockall
	goto_if_set FLAG_BADGE06_GET, Kreuzgang_EventScript_FigurKerze
	msgbox Kreuzgang_Text_Figur, MSGBOX_DEFAULT
	releaseall
	end

Kreuzgang_EventScript_FigurKerze:
	msgbox Kreuzgang_Text_FigurKerze, MSGBOX_DEFAULT
	releaseall
	end

@ ---------------------------------------------------------------- Bodenschalter (aus Smaragd)
Kreuzgang_EventScript_YellowFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 0
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

Kreuzgang_EventScript_BlueFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 1
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

Kreuzgang_EventScript_GreenFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 2
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

Kreuzgang_EventScript_PurpleFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 3
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

Kreuzgang_EventScript_RedFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 4
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

@ ---------------------------------------------------------------- Texte
Kreuzgang_Text_AgnesIntro:
	.string "MUTTER AGNES: Du bist durch.\p"
	.string "Weißt du, warum ich PSYCHO-\n"
	.string "POKéMON halte? Sie spüren,\l"
	.string "was einer denkt. Bevor er es\l"
	.string "sagt.\p"
	.string "Damals hätte ich so eines\n"
	.string "gebraucht. Dann hätte ich\l"
	.string "früher gesehen, was in ihm\l"
	.string "wächst.\p"
	.string "Jetzt zeig mir, was in dir\n"
	.string "wächst.$"

Kreuzgang_Text_AgnesNiederlage:
	.string "Genug. Ich habe gesehen, was\n"
	.string "ich sehen musste.$"

Kreuzgang_Text_Orden:
	.string "{PLAYER} erhält von MUTTER\n"
	.string "AGNES den SCHWEIGEORDEN!$"

Kreuzgang_Text_OrdenInfo:
	.string "MUTTER AGNES: Der SCHWEIGE-\n"
	.string "ORDEN. Hier spricht man wenig.\l"
	.string "Man hört zu.\p"
	.string "Mit ihm darfst du KASKADE\n"
	.string "auch außerhalb von Kämpfen\l"
	.string "einsetzen. Nimm die hier.$"

Kreuzgang_Text_KaskadeInfo:
	.string "MUTTER AGNES: Die VM KASKADE.\p"
	.string "Damit schwimmt dein POKéMON\n"
	.string "einen Wasserfall hinauf. Was\l"
	.string "herabstürzt, muss nicht unten\l"
	.string "bleiben.\p"
	.string "Und das hier noch.$"

Kreuzgang_Text_TmInfo:
	.string "MUTTER AGNES: GEDANKENGUT.\p"
	.string "Dein POKéMON sammelt sich und\n"
	.string "wird stärker im Angriff und in\l"
	.string "der Abwehr mit Spezialkräften.\p"
	.string "Ruhe im Kopf. Das fehlt den\n"
	.string "meisten, die zu mir kommen.$"

Kreuzgang_Text_Licht1:
	.string "MUTTER AGNES: Und jetzt das\n"
	.string "Licht. Die Treppe im TURM ist\l"
	.string "lang, und meine Knie sind alt.\p"
	.string "SILEMBRIM. Du weißt, was\n"
	.string "zu tun ist.$"

Kreuzgang_Text_Licht2:
	.string "Oben im TURM brennt das\n"
	.string "KLOSTERLICHT wieder. Zum\l"
	.string "ersten Mal, seit die Kutten\l"
	.string "kamen.\p"
	.string "MUTTER AGNES: Sieben von acht.\n"
	.string "Nur eins ist noch dunkel.\p"
	.string "Noch etwas. Wenn du den\n"
	.string "Kutten wieder begegnest, und\l"
	.string "das wirst du, dann hol mich.\p"
	.string "Ich habe mit ihm angefangen.\n"
	.string "Ich will dabei sein, wenn es\l"
	.string "aufhört.$"

Kreuzgang_Text_AgnesDanach:
	.string "MUTTER AGNES: Das Licht brennt.\p"
	.string "Geh mit Gott. Oder mit wem du\n"
	.string "willst. Nur geh nicht allein.$"

Kreuzgang_Text_AlmutIntro:
	.string "Still. Hörst du das Wasser?\n"
	.string "Wir hören es jede Nacht.$"

Kreuzgang_Text_AlmutSieg:
	.string "Das Schweigen ist gebrochen.$"

Kreuzgang_Text_AlmutDanach:
	.string "Seit die Kutten kamen, beten\n"
	.string "wir lauter. Es hilft nicht.$"

Kreuzgang_Text_VeitIntro:
	.string "Ich habe die Kutte getragen.\n"
	.string "Drei Winter lang.$"

Kreuzgang_Text_VeitSieg:
	.string "Du kämpfst wie einer, der\n"
	.string "etwas sucht.$"

Kreuzgang_Text_VeitDanach:
	.string "Die Kutte habe ich verbrannt.\n"
	.string "Der Geruch von Salz bleibt.$"

Kreuzgang_Text_HildeIntro:
	.string "Die Heiligen drehen sich.\n"
	.string "Aber nur, wenn du es willst.$"

Kreuzgang_Text_HildeSieg:
	.string "Mir dreht sich der Kopf.$"

Kreuzgang_Text_HildeDanach:
	.string "Verlier die Richtung nicht.\n"
	.string "Das ist das ganze Rätsel.$"

Kreuzgang_Text_LambertIntro:
	.string "Wer zu MUTTER AGNES will, muss\n"
	.string "an mir vorbei. So steht es in\l"
	.string "der Regel.$"

Kreuzgang_Text_LambertSieg:
	.string "Über Niederlagen sagt die\n"
	.string "Regel nichts.$"

Kreuzgang_Text_LambertDanach:
	.string "Geh nur. Ich bete für deine\n"
	.string "POKéMON. Für dich auch.$"

Kreuzgang_Text_OdaIntro:
	.string "Ich höre deine Gedanken. Sie\n"
	.string "sind laut.$"

Kreuzgang_Text_OdaSieg:
	.string "Laut, aber klar.$"

Kreuzgang_Text_OdaDanach:
	.string "In der KÜCHE kocht WALBURGA\n"
	.string "den besten Tee. Sag ihr, ODA\l"
	.string "schickt dich.$"

Kreuzgang_Text_ClemensIntro:
	.string "Mein Bruder ist ertrunken.\n"
	.string "Sein Stein steht in der\l"
	.string "Kirche, ganz hinten.$"

Kreuzgang_Text_ClemensSieg:
	.string "Er hätte dich gemocht.$"

Kreuzgang_Text_ClemensDanach:
	.string "Ich glaube nicht, dass das\n"
	.string "Meer etwas zurückgibt. Aber\l"
	.string "ich höre trotzdem hin.$"

Kreuzgang_Text_ImmaIntro:
	.string "Du bist fast bei MUTTER AGNES.\n"
	.string "Fast ist nicht genug.$"

Kreuzgang_Text_ImmaSieg:
	.string "Dann eben ganz.$"

Kreuzgang_Text_ImmaDanach:
	.string "MUTTER AGNES war die Erste.\n"
	.string "Das trägt sie jeden Tag.$"

Kreuzgang_Text_Novizin:
	.string "Ich bin Novizin. Kämpfen darf\n"
	.string "ich noch nicht.\p"
	.string "MUTTER AGNES kämpft mit\n"
	.string "PSYCHO-POKéMON. KÄFER, GEIST\l"
	.string "und UNLICHT tun ihnen weh.\p"
	.string "Tritt auf die Schalter im\n"
	.string "Boden, dann drehen sich die\l"
	.string "Heiligen. Die Kreise im Boden\l"
	.string "tragen dich weiter.$"

Kreuzgang_Text_NovizinDanach:
	.string "Du hast MUTTER AGNES besiegt?\n"
	.string "Dann lächelt sie heute Abend.\l"
	.string "Das ist selten.$"

Kreuzgang_Text_Figur:
	.string "Eine Heiligenfigur aus Stein.\n"
	.string "Sie blickt nach Westen, zum\l"
	.string "Meer.$"

Kreuzgang_Text_FigurKerze:
	.string "Eine Heiligenfigur aus Stein.\n"
	.string "Zu ihren Füßen brennt eine\l"
	.string "frische Kerze.$"
