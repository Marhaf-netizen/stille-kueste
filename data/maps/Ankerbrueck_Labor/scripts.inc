@ Labor von Prof. Klipp in Ankerbrück (v0.8), Szene 7
@ VAR_UNUSED_0x404E: 10 = Szene beim Betreten, 11 = Pokédex und Laufschuhe erhalten

Ankerbrueck_Labor_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Ankerbrueck_Labor_OnFrame
	.byte 0

Ankerbrueck_Labor_OnFrame:
	map_script_2 VAR_UNUSED_0x404E, 10, Ankerbrueck_Labor_EventScript_Scene
	.2byte 0

Ankerbrueck_Labor_EventScript_Scene::
	lockall
	applymovement LOCALID_PLAYER, Ankerbrueck_Labor_Movement_WalkIn
	waitmovement 0
	msgbox Ankerbrueck_Labor_Text_Welcome, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	msgbox Ankerbrueck_Labor_Text_Tell, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_FROM_BLACK
	msgbox Ankerbrueck_Labor_Text_Position, MSGBOX_DEFAULT
	closemessage
	fadeoutbgm 1
	applymovement LOCALID_LABOR_KLIPP, Common_Movement_FaceRight
	waitmovement 0
	playbgm MUS_SEALED_CHAMBER, FALSE
	msgbox Ankerbrueck_Labor_Text_Curve, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_LABOR_KLIPP, Common_Movement_FaceDown
	waitmovement 0
	msgbox Ankerbrueck_Labor_Text_Measure, MSGBOX_DEFAULT
	closemessage
	delay 30
	msgbox Ankerbrueck_Labor_Text_Breath, MSGBOX_DEFAULT
	closemessage
	savebgm MUS_DUMMY
	fadedefaultbgm
	delay 30
	msgbox Ankerbrueck_Labor_Text_TakeDex, MSGBOX_DEFAULT
	removeitem ITEM_DEVON_SCOPE
	msgbox Ankerbrueck_Labor_Text_GiveDevice, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_LABOR_KLIPP, Common_Movement_FaceRight
	waitmovement 0
	playse SE_PC_LOGIN
	waitse
	delay 30
	playse SE_PIN
	waitse
	delay 10
	playse SE_PIN
	waitse
	delay 10
	playse SE_PIN
	waitse
	delay 20
	applymovement LOCALID_LABOR_KLIPP, Common_Movement_FaceDown
	waitmovement 0
	msgbox Ankerbrueck_Labor_Text_Activated, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message Ankerbrueck_Labor_Text_GotDex
	waitmessage
	waitfanfare
	setflag FLAG_SYS_POKEDEX_GET
	special SetUnlockedPokedexFlags
	special EnableNationalPokedex
	msgbox Ankerbrueck_Labor_Text_ExplainDex, MSGBOX_DEFAULT
	giveitem ITEM_POKE_BALL, 5
	msgbox Ankerbrueck_Labor_Text_TakeShoes, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message Ankerbrueck_Labor_Text_GotShoes
	waitmessage
	waitfanfare
	setflag FLAG_SYS_B_DASH
	msgbox Ankerbrueck_Labor_Text_ExplainShoes, MSGBOX_DEFAULT
	msgbox Ankerbrueck_Labor_Text_Marin, MSGBOX_DEFAULT
	msgbox Ankerbrueck_Labor_Text_Edda, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 11
	releaseall
	end

Ankerbrueck_Labor_Movement_WalkIn:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

Ankerbrueck_Labor_EventScript_Klipp::
	lock
	faceplayer
	msgbox Ankerbrueck_Labor_Text_KlippRepeat, MSGBOX_DEFAULT
	release
	end

Ankerbrueck_Labor_EventScript_Nils::
	msgbox Ankerbrueck_Labor_Text_Nils, MSGBOX_NPC
	end

Ankerbrueck_Labor_EventScript_Machine::
	msgbox Ankerbrueck_Labor_Text_Machine, MSGBOX_SIGN
	end

Ankerbrueck_Labor_EventScript_Map::
	msgbox Ankerbrueck_Labor_Text_Map, MSGBOX_SIGN
	end

Ankerbrueck_Labor_EventScript_Bookshelf::
	msgbox Ankerbrueck_Labor_Text_Bookshelf, MSGBOX_SIGN
	end

Ankerbrueck_Labor_EventScript_PC::
	msgbox Ankerbrueck_Labor_Text_PC, MSGBOX_SIGN
	end

Ankerbrueck_Labor_EventScript_Samples::
	msgbox Ankerbrueck_Labor_Text_Samples, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------
Ankerbrueck_Labor_Text_Welcome:
	.string "KLIPP: Da bist du ja. Ich habe\n"
	.string "deine MUTTER angerufen.\p"
	.string "Sie hat geweint. Vor Erleich-\n"
	.string "terung, glaube ich.\p"
	.string "Und jetzt erzähl mir alles.\n"
	.string "Von Anfang an.$"

Ankerbrueck_Labor_Text_Tell:
	.string "Du erzählst von den Klippen,\n"
	.string "von der Stimme im Nebel und\l"
	.string "von der Grotte.\p"
	.string "Dann legst du das LOGBUCH, die\n"
	.string "MÜTZE und das fremde Gerät\l"
	.string "auf den Tisch.$"

Ankerbrueck_Labor_Text_Position:
	.string "KLIPP: “Drei Seemeilen\n"
	.string "nordwestlich vom Leuchtturm.”\p"
	.string "…Das darf nicht wahr sein.\p"
	.string "{PLAYER}, sieh dir das an.$"

Ankerbrueck_Labor_Text_Curve:
	.string "Ein langer Streifen Papier.\n"
	.string "Darauf eine einzige Linie.\p"
	.string "Sie steigt und sinkt. Langsam.\n"
	.string "Ganz gleichmäßig.$"

Ankerbrueck_Labor_Text_Measure:
	.string "KLIPP: Seit elf Jahren messe ich\n"
	.string "das Meer vor dieser Küste.\p"
	.string "Seit dem Frühjahr wird es\n"
	.string "kälter. Jeden Tag ein wenig.\p"
	.string "Und leiser. Keine Brandung,\n"
	.string "keine Schwärme, kein Echo.\p"
	.string "Nur noch das hier. Dreiundvier-\n"
	.string "zig Sekunden hinauf, dann\l"
	.string "wieder hinunter.$"

Ankerbrueck_Labor_Text_Breath:
	.string "KLIPP: Als würde da unten etwas\n"
	.string "Großes atmen.\p"
	.string "Und die Mitte davon liegt genau\n"
	.string "dort, wo dein Vater war.$"

Ankerbrueck_Labor_Text_TakeDex:
	.string "KLIPP: Die Kutten nennen es\n"
	.string "einen Gott. Ich glaube das\l"
	.string "nicht. Es gibt eine Erklärung.\p"
	.string "…Moment. Das Gerät da, das\n"
	.string "aus dem Boot. Zeig mal her.\p"
	.string "Das ist mein POKéDEX! Ich habe\n"
	.string "ihn deinem Vater geliehen.\p"
	.string "Neben den Wasserproben hat er\n"
	.string "damit für mich die POKéMON\l"
	.string "auf dem Meer registriert.\p"
	.string "Seine Daten liegen hier im\n"
	.string "Labor. Gib ihn mir kurz.$"

Ankerbrueck_Labor_Text_GiveDevice:
	.string "Du gibst KLIPP das\n"
	.string "FREMDE GERÄT.$"

Ankerbrueck_Labor_Text_Activated:
	.string "KLIPP: So. Jetzt ist er\n"
	.string "aktiviert.\p"
	.string "Er stellt sich auf seinen neuen\n"
	.string "Besitzer ein. Die Einträge\l"
	.string "deines Vaters sind darum weg.\p"
	.string "Aber alles, was du seit dem\n"
	.string "Fund gesehen hast, ist drin.\p"
	.string "Ich brauche Augen da draußen.\n"
	.string "Er gehört jetzt dir.$"

Ankerbrueck_Labor_Text_GotDex:
	.string "{PLAYER} erhält den POKéDEX!$"

Ankerbrueck_Labor_Text_ExplainDex:
	.string "KLIPP: Er merkt sich jedes\n"
	.string "POKéMON, das dir begegnet.\p"
	.string "Wenn eines auftaucht, das nicht\n"
	.string "hierher gehört, will ich es\l"
	.string "wissen.\p"
	.string "Und fang ruhig ein paar. Allein\n"
	.string "schafft dein KRABBY das nicht.$"

Ankerbrueck_Labor_Text_TakeShoes:
	.string "KLIPP: Noch etwas. Deine Schuhe\n"
	.string "sind voller Wasser.\p"
	.string "Probier die hier an.$"

Ankerbrueck_Labor_Text_GotShoes:
	.string "{PLAYER} erhält die LAUFSCHUHE!$"

Ankerbrueck_Labor_Text_ExplainShoes:
	.string "KLIPP: Halte B gedrückt, dann\n"
	.string "rennst du damit.\p"
	.string "Falls dich wieder jemand jagt.$"

Ankerbrueck_Labor_Text_Marin:
	.string "KLIPP: Und dein Freund MARIN…\p"
	.string "Vor einer Stunde kamen Kutten\n"
	.string "über die Brücke. Ein Junge war\l"
	.string "bei ihnen.\p"
	.string "Sie sind hinunter zum Hafen.\n"
	.string "Mehr weiß ich nicht.$"

Ankerbrueck_Labor_Text_Edda:
	.string "KLIPP: Aber jemand weiß mehr.\p"
	.string "Im LOGBUCH steht ein zweites\n"
	.string "Licht. In jener Nacht hatte\l"
	.string "EDDA Dienst im LEUCHTTURM.\p"
	.string "Sie muss es auch gesehen haben.\n"
	.string "Doch sie schweigt seitdem.\p"
	.string "Sie ist die ARENALEITERIN hier.\n"
	.string "Sie redet nur mit denen, die\l"
	.string "sie im Kampf besiegen.\p"
	.string "Ruh dich aus, {PLAYER}.\n"
	.string "Und dann geh zu ihr.$"

Ankerbrueck_Labor_Text_KlippRepeat:
	.string "KLIPP: 3,2 Grad. Gestern waren\n"
	.string "es noch 3,4.\p"
	.string "Geh zu EDDA in den LEUCHTTURM.\n"
	.string "Er steht ganz im Osten.\p"
	.string "Sie kämpft mit Flug-POKéMON.\n"
	.string "Bereite dich gut vor.$"

Ankerbrueck_Labor_Text_Nils:
	.string "NILS: Wir pflegen hier POKéMON,\n"
	.string "die angespült wurden.\p"
	.string "Sie schlafen viel. Aber alle\n"
	.string "dreiundvierzig Sekunden heben\l"
	.string "sie den Kopf.\p"
	.string "Alle. Zur selben Zeit.$"

Ankerbrueck_Labor_Text_Machine:
	.string "Ein Messgerät. Die Nadel steigt\n"
	.string "langsam und sinkt wieder.\p"
	.string "KRABBY atmet im selben Takt.$"

Ankerbrueck_Labor_Text_Map:
	.string "Eine Seekarte. Rote Nadeln\n"
	.string "stecken vor der Küste.\p"
	.string "Neben jeder steht der Name\n"
	.string "eines Bootes.$"

Ankerbrueck_Labor_Text_Bookshelf:
	.string "“Gezeiten der Stillen Küste”,\n"
	.string "“Stimmen der Tiefsee”,\l"
	.string "“Lapras: Letzte ihrer Art?”$"

Ankerbrueck_Labor_Text_PC:
	.string "WASSERTEMPERATUR\n"
	.string "Frühjahr: 9,1 Grad\l"
	.string "Heute: 3,2 Grad$"

Ankerbrueck_Labor_Text_Samples:
	.string "Reihen kleiner Flaschen mit\n"
	.string "Meerwasser. Auf vielen steht\l"
	.string "Vaters Handschrift.$"
