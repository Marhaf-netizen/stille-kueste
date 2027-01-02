@ Labor von Prof. Klipp in Ankerbrück (v0.8), Szene 7
@ VAR_UNUSED_0x404E: 10 = Szene beim Betreten, 11 = Pokédex und Laufschuhe erhalten

Ankerbrueck_Labor_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Ankerbrueck_Labor_OnFrame
	map_script MAP_SCRIPT_ON_TRANSITION, Ankerbrueck_Labor_OnTransition
	.byte 0

@ v2.4: Ab Stand 40 ist KLIPP mit seinem LAPRAS auf der Funkhöhe
Ankerbrueck_Labor_OnTransition:
	clearflag FLAG_KLIPP_LABOR_WEG
	call_if_ge VAR_UNUSED_0x404E, 40, Ankerbrueck_Labor_EventScript_KlippWeg
	setflag FLAG_SEEKARTE_WEG
	call_if_ge VAR_UNUSED_0x404E, 15, Ankerbrueck_Labor_EventScript_KarteDa   @ v2.4: Seekarte liegt auf dem Tisch
	end

Ankerbrueck_Labor_EventScript_KarteDa:
	clearflag FLAG_SEEKARTE_WEG
	return

@ v2.4: Der Spieler kommt durch die linke (6,12) oder rechte (7,12) Tür und steht danach immer
@ auf (6,5), direkt vor KLIPP (6,4).
Ankerbrueck_Labor_EventScript_Reinlaufen:
	getplayerxy VAR_0x8004, VAR_0x8005
	goto_if_eq VAR_0x8004, 7, Ankerbrueck_Labor_EventScript_ReinlaufenRechts
	applymovement LOCALID_PLAYER, Ankerbrueck_Labor_Movement_WalkIn
	waitmovement 0
	return

Ankerbrueck_Labor_EventScript_ReinlaufenRechts:
	applymovement LOCALID_PLAYER, Ankerbrueck_Labor_Movement_WalkInRechts
	waitmovement 0
	return

Ankerbrueck_Labor_EventScript_KlippWeg:
	setflag FLAG_KLIPP_LABOR_WEG
	return

Ankerbrueck_Labor_OnFrame:
	map_script_2 VAR_UNUSED_0x404E, 10, Ankerbrueck_Labor_EventScript_Scene
	map_script_2 VAR_UNUSED_0x404E, 14, Ankerbrueck_Labor_EventScript_Morgen
	.2byte 0

Ankerbrueck_Labor_EventScript_Scene::
	lockall
	call Ankerbrueck_Labor_EventScript_Reinlaufen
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

Ankerbrueck_Labor_Movement_WalkInRechts:
	walk_up
	walk_left
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	face_up
	step_end

@ v2.4: KLIPP und der Spieler gehen zum oberen Tisch, KLIPP (7,2), Spieler (8,2)
Ankerbrueck_Labor_Movement_KlippZumTisch:
	walk_up
	walk_up
	walk_right
	face_up
	step_end

Ankerbrueck_Labor_Movement_SpielerZumTisch:
	walk_up
	walk_up
	walk_right
	walk_right
	walk_up
	face_up
	step_end

Ankerbrueck_Labor_EventScript_Klipp::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 15, Ankerbrueck_Labor_EventScript_KlippNorden
	msgbox Ankerbrueck_Labor_Text_KlippRepeat, MSGBOX_DEFAULT
	release
	end

Ankerbrueck_Labor_EventScript_KlippNorden::
	call Medaillon_EventScript_Nachreichen   @ v2.5.12: aeltere Spielstaende
	msgbox Ankerbrueck_Labor_Text_KlippNorden, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------
@ v1.4, Akt 1 Szene 1: Morgen danach. Klipp zeigt die Leuchtfeuer-Karte, Edda funkt.
@ VAR_UNUSED_0x404E: 14 = Demo-Ende (Szene beim Betreten), 15 = Karte und Funkspruch
Ankerbrueck_Labor_EventScript_Morgen::
	lockall
	call Ankerbrueck_Labor_EventScript_Reinlaufen
	msgbox Ankerbrueck_Labor_Text_Nacht, MSGBOX_DEFAULT
	closemessage
	fadeoutbgm 1
	fadescreen FADE_TO_BLACK
	setvar VAR_UNUSED_0x404E, 15
	special HealPlayerParty
	msgbox Ankerbrueck_Labor_Text_Schlaf, MSGBOX_DEFAULT
	closemessage
	delay 30
	fadedefaultbgm
	fadescreen FADE_FROM_BLACK
	msgbox Ankerbrueck_Labor_Text_KarteKomm, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_LABOR_KLIPP, Ankerbrueck_Labor_Movement_KlippZumTisch
	waitmovement 0
	applymovement LOCALID_PLAYER, Ankerbrueck_Labor_Movement_SpielerZumTisch
	waitmovement 0
	delay 10
	playse SE_RG_BAG_POCKET
	clearflag FLAG_SEEKARTE_WEG
	addobject LOCALID_LABOR_SEEKARTE
	waitse
	msgbox Ankerbrueck_Labor_Text_Karte, MSGBOX_DEFAULT
	closemessage
	delay 20
	playse SE_POKENAV_CALL
	waitse
	msgbox Ankerbrueck_Labor_Text_FunkAn, MSGBOX_DEFAULT
	applymovement LOCALID_LABOR_KLIPP, Common_Movement_FaceRight
	waitmovement 0
	msgbox Ankerbrueck_Labor_Text_EddaFunk, MSGBOX_DEFAULT
	playse SE_POKENAV_HANG_UP
	waitse
	applymovement LOCALID_LABOR_KLIPP, Common_Movement_FaceRight
	waitmovement 0
	msgbox Ankerbrueck_Labor_Text_Auftrag, MSGBOX_DEFAULT
	giveitem ITEM_SUPER_POTION, 3
	call Medaillon_EventScript_Geben   @ v2.5.12
	msgbox Ankerbrueck_Labor_Text_KlippNorden, MSGBOX_DEFAULT
	releaseall
	end

Ankerbrueck_Labor_EventScript_Nils::
	msgbox Ankerbrueck_Labor_Text_Nils, MSGBOX_NPC
	end

Ankerbrueck_Labor_EventScript_Machine::
	special VaterMon_Puffern
	msgbox Ankerbrueck_Labor_Text_Machine, MSGBOX_SIGN
	end

Ankerbrueck_Labor_EventScript_Map::
	goto_if_ge VAR_UNUSED_0x404E, 15, Ankerbrueck_Labor_EventScript_MapFeuer
	msgbox Ankerbrueck_Labor_Text_Map, MSGBOX_SIGN
	end

Ankerbrueck_Labor_EventScript_MapFeuer::
	goto_if_ge VAR_UNUSED_0x404E, 24, Ankerbrueck_Labor_EventScript_MapFeuer2
	msgbox Ankerbrueck_Labor_Text_MapFeuer, MSGBOX_SIGN
	end

@ v1.7: Klipp hat die Moorlaterne nachgetragen; VAR_UNUSED_0x408B zählt die brennenden Feuer
Ankerbrueck_Labor_EventScript_MapFeuer2::
	goto_if_ge VAR_UNUSED_0x404E, 30, Ankerbrueck_Labor_EventScript_MapFeuer3
	buffernumberstring STR_VAR_1, VAR_UNUSED_0x408B
	msgbox Ankerbrueck_Labor_Text_MapFeuer2, MSGBOX_SIGN
	end

@ v1.9: auch das Siedefeuer in Salzhöft ist eingetragen
Ankerbrueck_Labor_EventScript_MapFeuer3::
	goto_if_ge VAR_UNUSED_0x404E, 39, Ankerbrueck_Labor_EventScript_MapFeuer4
	buffernumberstring STR_VAR_1, VAR_UNUSED_0x408B
	msgbox Ankerbrueck_Labor_Text_MapFeuer3, MSGBOX_SIGN
	end

@ v2.3: das Funkfeuer in der Funkhöhe brennt wieder
Ankerbrueck_Labor_EventScript_MapFeuer4::
	goto_if_ge VAR_UNUSED_0x404E, 47, Ankerbrueck_Labor_EventScript_MapFeuer5
	buffernumberstring STR_VAR_1, VAR_UNUSED_0x408B
	msgbox Ankerbrueck_Labor_Text_MapFeuer4, MSGBOX_SIGN
	end

@ v2.7: das Glockenlicht in RUNGHOLT brennt wieder
Ankerbrueck_Labor_EventScript_MapFeuer5::
	goto_if_ge VAR_UNUSED_0x404E, 50, Ankerbrueck_Labor_EventScript_MapFeuer6
	buffernumberstring STR_VAR_1, VAR_UNUSED_0x408B
	msgbox Ankerbrueck_Labor_Text_MapFeuer5, MSGBOX_SIGN
	end

@ v2.9: das Klosterlicht in STILLWASSER brennt wieder
Ankerbrueck_Labor_EventScript_MapFeuer6::
	buffernumberstring STR_VAR_1, VAR_UNUSED_0x408B
	msgbox Ankerbrueck_Labor_Text_MapFeuer6, MSGBOX_SIGN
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
	.string "Und eine FEUERWÄRTERIN.\p"
	.string "An der Küste stehen acht\n"
	.string "Leuchtfeuer. Jedes hat seinen\l"
	.string "Wärter, seit alter Zeit.\p"
	.string "Die Wärter sind zugleich die\n"
	.string "ARENALEITER. Sie vergeben die\l"
	.string "ORDEN der Stillen Küste.\p"
	.string "Wer einen Wärter besiegt,\n"
	.string "bekommt seinen ORDEN. Und er\l"
	.string "hilft ihm, sein Feuer wieder\l"
	.string "anzuzünden, wenn es aus ist.\p"
	.string "EDDA redet nur mit denen, die\n"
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
	.string "{STR_VAR_1} atmet im selben Takt.$"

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

Ankerbrueck_Labor_Text_Nacht:
	.string "KLIPP: {PLAYER}! EDDA hat mich\n"
	.string "angefunkt. Ich weiß Bescheid.\p"
	.string "Das Boot ohne Licht. Marin an\n"
	.string "Deck. Verdammt noch mal.\p"
	.string "Heute Nacht tun wir nichts\n"
	.string "mehr. Da hinten steht ein\l"
	.string "Feldbett. Schlaf.$"

Ankerbrueck_Labor_Text_Schlaf:
	.string "Du schläfst unruhig.\p"
	.string "Im Traum zählst du bis\n"
	.string "dreiundvierzig. Immer wieder.$"

Ankerbrueck_Labor_Text_KarteKomm:
	.string "KLIPP: Morgen. Kaffee gibt es\n"
	.string "keinen, aber das hier.\p"
	.string "Komm mit, rüber zum Tisch.$"

Ankerbrueck_Labor_Text_Karte:
	.string "KLIPP breitet eine alte Seekarte\n"
	.string "auf dem Tisch aus.\p"
	.string "Acht kleine Türme sind darauf\n"
	.string "gezeichnet. Von Ankerbrück bis\l"
	.string "hinauf zum Kap.\p"
	.string "KLIPP: Die acht Leuchtfeuer der\n"
	.string "Stillen Küste.\p"
	.string "Früher haben sie die ganze\n"
	.string "Küste bewacht. Heute brennen\l"
	.string "nur noch zwei.\p"
	.string "EDDAs Turm hier. Und ganz im\n"
	.string "Norden das Nordfeuer am Kap.\p"
	.string "Die anderen sechs sind aus.\n"
	.string "Eins nach dem anderen.\p"
	.string "Seit die Fischer verschwinden.\n"
	.string "Das ist kein Zufall.\p"
	.string "Jedes Feuer hat seinen\n"
	.string "Wärter. Und jeder Wärter\l"
	.string "leitet eine ARENA.\p"
	.string "Deinen ersten ORDEN hast du\n"
	.string "von EDDA. Ihr Feuer brennt.\p"
	.string "Hol dir die anderen sieben.\n"
	.string "Mit jedem ORDEN hilfst du\l"
	.string "einem Wärter, sein Feuer\l"
	.string "wieder anzuzünden.$"

Ankerbrueck_Labor_Text_FunkAn:
	.string "Das Funkgerät auf dem Regal\n"
	.string "knackt und rauscht.$"

Ankerbrueck_Labor_Text_EddaFunk:
	.string "EDDA: KLIPP? Hier Leuchtturm.\n"
	.string "Hörst du mich?\p"
	.string "Ich habe die ganze Nacht die\n"
	.string "Küste abgefunkt.\p"
	.string "FENNHUSEN hat geantwortet.\n"
	.string "Ihr Moorlicht ist aus.\p"
	.string "Ausgegangen in der Nacht, als\n"
	.string "zum ersten Mal das grüne Licht\l"
	.string "auf dem Meer war.\p"
	.string "Sag dem Kind, es soll die\n"
	.string "Augen offen halten. Ende.$"

Ankerbrueck_Labor_Text_Auftrag:
	.string "KLIPP: Wer die Feuer löscht,\n"
	.string "will, dass nachts nur noch ein\l"
	.string "Licht auf dem Meer brennt.\p"
	.string "Das grüne.\p"
	.string "Wenn wir die Feuer wieder\n"
	.string "anzünden, sehen wir, wer da\l"
	.string "draußen fährt. Und wohin.\p"
	.string "Nimm die hier mit. Du wirst\n"
	.string "sie brauchen.$"

Ankerbrueck_Labor_Text_KlippNorden:
	.string "KLIPP: Das Wasser ist über\n"
	.string "Nacht zurückgegangen.\p"
	.string "Am Nordende der Stadt ist der\n"
	.string "alte Steg wieder aufgetaucht.\p"
	.string "Sie führt über den DEICHWEG\n"
	.string "nach FENNHUSEN ins Moor.\p"
	.string "Frag dort nach HANNE. Sie\n"
	.string "hütet das Licht der Kapelle.$"

Ankerbrueck_Labor_Text_MapFeuer2:
	.string "Die Karte der acht Leuchtfeuer.\p"
	.string "Neben dem Moor hat KLIPP das\n"
	.string "schwarze Kreuz wegradiert und\l"
	.string "eine Flamme gemalt.\p"
	.string "Darunter: “FENNHUSEN brennt\n"
	.string "wieder! {STR_VAR_1} von 8.”$"

Ankerbrueck_Labor_Text_MapFeuer3:
	.string "Die Karte der acht Leuchtfeuer.\p"
	.string "Neben FENNHUSEN und SALZHÖFT\n"
	.string "hat KLIPP Flammen gemalt.\p"
	.string "Darunter: “Das Siedefeuer\n"
	.string "brennt! {STR_VAR_1} von 8.”$"

Ankerbrueck_Labor_Text_MapFeuer4:
	.string "Die Karte der acht Leuchtfeuer.\p"
	.string "Neben FENNHUSEN, SALZHÖFT und\n"
	.string "der FUNKHÖHE hat KLIPP Flammen\l"
	.string "gemalt.\p"
	.string "Darunter: “Das Funkfeuer\n"
	.string "blinkt! {STR_VAR_1} von 8.”\p"
	.string "Daneben, dick unterstrichen:\n"
	.string "“Grünes Licht = LANTURN?”$"

Ankerbrueck_Labor_Text_MapFeuer6:
	.string "Die Karte der acht Leuchtfeuer.\p"
	.string "Jetzt hat auch das KLOSTER\n"
	.string "STILLWASSER eine Flamme.\p"
	.string "Darunter: “Das Klosterlicht!\n"
	.string "{STR_VAR_1} von 8. Nur noch eins.”$"

Ankerbrueck_Labor_Text_MapFeuer5:
	.string "Die Karte der acht Leuchtfeuer.\p"
	.string "Neben FENNHUSEN, SALZHÖFT,\n"
	.string "der FUNKHÖHE und RUNGHOLT hat\l"
	.string "KLIPP Flammen gemalt.\p"
	.string "Darunter: “Das Glockenlicht\n"
	.string "leuchtet! {STR_VAR_1} von 8.”\p"
	.string "Daneben ein kleines LAPRAS\n"
	.string "mit einem Fragezeichen.$"

Ankerbrueck_Labor_Text_MapFeuer:
	.string "Die Karte der acht Leuchtfeuer.\n"
	.string "Sechs Türme sind schwarz\l"
	.string "durchgestrichen.\p"
	.string "Neben dem Moor hat KLIPP mit\n"
	.string "Bleistift geschrieben:\l"
	.string "“FENNHUSEN: aus seit dem\l"
	.string "grünen Licht”.$"
