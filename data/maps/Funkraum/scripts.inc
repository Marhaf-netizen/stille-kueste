@ Die Stille Küste (v2.3.5): FUNKRAUM, eine gemeinsame Karte für das Obergeschoss aller
@ Pokémon-Center. Die Treppe zurück ist ein dynamischer Warp (MAP_DYNAMIC): Die Engine
@ merkt sich beim Hinaufgehen das Center. special Funkraum_Ort gibt in VAR_RESULT den Ort
@ zurück (0 Grauwasser, 1 Ankerbrück, 2 Fennhusen, 3 Salzhöft, 4 Funkhöhe); special
@ Funkraum_Kartenname setzt den Kartennamen (Speichern, Karte) auf den des Centers, ohne
@ VAR_RESULT zu ändern (ON_RESUME läuft auch nach dem Attacken-Erinnerer).
@ Links die Funkerin am Funkgerät, Mitte der ATTACKEN-ERINNERER (5.000 P je Attacke),
@ rechts TOMKE mit der Pflegestation (v2.3.6, ganz unten). Davor das VERMISSTENBRETT.
@ v2.4: Das Schild ist weg; das VERMISSTENBRETT sind jetzt die zwei alten Geräte auf den Tresen
@ (8,4) und (12,4), rundherum kleben die Zettel. Auf dem Tresen neben der Funkerin liegt ein
@ Funkgerät (Figur OBJ_EVENT_GFX_FUNKGERAET bei (1,2), über den Tresen ansprechbar, gleiches Skript wie der Empfänger bei (3,3)).

Funkraum_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Funkraum_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Funkraum_OnTransition
	.byte 0

Funkraum_OnTransition:
	special Funkraum_Kartenname
	end

@ ---------------------------------------------------------------- Funkerin und Funkgerät

Funkraum_EventScript_Funkerin::
	lock
	faceplayer
	special Funkraum_Ort
	switch VAR_RESULT
	case 1, Funkraum_EventScript_FunkerinAnker
	case 2, Funkraum_EventScript_FunkerinFenn
	case 3, Funkraum_EventScript_FunkerinSalz
	case 4, Funkraum_EventScript_FunkerinFunk
	msgbox Funkraum_Text_FunkerinGrau, MSGBOX_DEFAULT
	release
	end

Funkraum_EventScript_FunkerinAnker:
	msgbox Funkraum_Text_FunkerinAnker, MSGBOX_DEFAULT
	release
	end

Funkraum_EventScript_FunkerinFenn:
	msgbox Funkraum_Text_FunkerinFenn, MSGBOX_DEFAULT
	release
	end

Funkraum_EventScript_FunkerinSalz:
	msgbox Funkraum_Text_FunkerinSalz, MSGBOX_DEFAULT
	release
	end

Funkraum_EventScript_FunkerinFunk:
	msgbox Funkraum_Text_FunkerinFunk, MSGBOX_DEFAULT
	release
	end

Funkraum_EventScript_Funkgeraet::
	lockall
	goto_if_ge VAR_UNUSED_0x404E, 33, Funkraum_EventScript_FunkgeraetSpaet
	random 3
	switch VAR_RESULT
	case 0, Funkraum_EventScript_Funk1
	case 1, Funkraum_EventScript_Funk2
	msgbox Funkraum_Text_Funk3, MSGBOX_DEFAULT
	releaseall
	end

Funkraum_EventScript_Funk1:
	msgbox Funkraum_Text_Funk1, MSGBOX_DEFAULT
	releaseall
	end

Funkraum_EventScript_Funk2:
	msgbox Funkraum_Text_Funk2, MSGBOX_DEFAULT
	releaseall
	end

Funkraum_EventScript_FunkgeraetSpaet:
	random 2
	goto_if_eq VAR_RESULT, 0, Funkraum_EventScript_Funk4
	msgbox Funkraum_Text_Funk5, MSGBOX_DEFAULT
	releaseall
	end

Funkraum_EventScript_Funk4:
	msgbox Funkraum_Text_Funk4, MSGBOX_DEFAULT
	releaseall
	end

@ ---------------------------------------------------------------- ATTACKEN-ERINNERER

Funkraum_EventScript_Erinnerer::
	lock
	faceplayer
	goto_if_set FLAG_TEMP_1, Funkraum_EventScript_ErinnererFrage
	msgbox Funkraum_Text_ErinnererIntro, MSGBOX_DEFAULT
	setflag FLAG_TEMP_1
Funkraum_EventScript_ErinnererFrage:
	checkmoney 5000
	goto_if_eq VAR_RESULT, FALSE, Funkraum_EventScript_ErinnererKeinGeld
	showmoneybox 0, 0
	msgbox Funkraum_Text_ErinnererPreis, MSGBOX_YESNO
	hidemoneybox
	goto_if_eq VAR_RESULT, NO, Funkraum_EventScript_ErinnererTschuess
Funkraum_EventScript_ErinnererWahl:
	msgbox Funkraum_Text_ErinnererWelches, MSGBOX_DEFAULT
	setmoverelearnerstate MOVE_RELEARNER_LEVEL_UP_MOVES
	chooseboxmon SELECT_PC_MON_MOVE_RELEARNER
	waitstate
	goto_if_eq VAR_0x8004, PARTY_SLOT_CANCEL, Funkraum_EventScript_ErinnererTschuess
	special IsSelectedMonEgg
	goto_if_eq VAR_RESULT, TRUE, Funkraum_EventScript_ErinnererEi
	special Special_HasMoveToRelearn
	goto_if_eq VAR_RESULT, FALSE, Funkraum_EventScript_ErinnererNichts
	msgbox Funkraum_Text_ErinnererAttacke, MSGBOX_DEFAULT
	special TeachMoveRelearnerMove
	goto_if_eq VAR_RESULT, FALSE, Funkraum_EventScript_ErinnererWahl
	removemoney 5000
	playse SE_SHOP
	msgbox Funkraum_Text_ErinnererBezahlt, MSGBOX_DEFAULT
	goto Funkraum_EventScript_ErinnererTschuess
	end

Funkraum_EventScript_ErinnererNichts:
	msgbox Funkraum_Text_ErinnererNichts, MSGBOX_DEFAULT
	goto Funkraum_EventScript_ErinnererWahl
	end

Funkraum_EventScript_ErinnererEi:
	msgbox Funkraum_Text_ErinnererEi, MSGBOX_DEFAULT
	goto Funkraum_EventScript_ErinnererWahl
	end

Funkraum_EventScript_ErinnererKeinGeld:
	msgbox Funkraum_Text_ErinnererKeinGeld, MSGBOX_DEFAULT
	release
	end

Funkraum_EventScript_ErinnererTschuess:
	msgbox Funkraum_Text_ErinnererTschuess, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- VERMISSTENBRETT

Funkraum_EventScript_Brett::
	lockall
	special Funkraum_Ort
	switch VAR_RESULT
	case 1, Funkraum_EventScript_BrettAnker
	case 2, Funkraum_EventScript_BrettFenn
	case 3, Funkraum_EventScript_BrettSalz
	case 4, Funkraum_EventScript_BrettFunk
@ Grauwasser
	msgbox Funkraum_Text_Brett, MSGBOX_DEFAULT
	msgbox Funkraum_Text_GrauMutter, MSGBOX_DEFAULT
	msgbox Funkraum_Text_GrauHauke, MSGBOX_DEFAULT
	call_if_ge VAR_UNUSED_0x404E, 6, Funkraum_EventScript_GrauKreide
	call Vermisst_EventScript_BrettPieps
	releaseall
	end

Funkraum_EventScript_GrauKreide:
	msgbox Funkraum_Text_GrauKreide, MSGBOX_DEFAULT
	return

@ v2.3.7: Zettel mit Auftrag laufen über data/scripts/vermisst.inc (abnehmen, Stempel)
Funkraum_EventScript_BrettAnker:
	msgbox Funkraum_Text_Brett, MSGBOX_DEFAULT
	call Vermisst_EventScript_BrettKai
	msgbox Funkraum_Text_AnkerZobiris, MSGBOX_DEFAULT
	call_if_ge VAR_UNUSED_0x404E, 9, Funkraum_EventScript_AnkerMarke
	call Vermisst_EventScript_BrettAbra
	call_if_set FLAG_BADGE02_GET, Vermisst_EventScript_BrettSchwalbini   @ v2.5.20
	releaseall
	end

Funkraum_EventScript_AnkerMarke:
	msgbox Funkraum_Text_AnkerMarke, MSGBOX_DEFAULT
	return

Funkraum_EventScript_BrettFenn:
	msgbox Funkraum_Text_Brett, MSGBOX_DEFAULT
	goto_if_ge VAR_UNUSED_0x404E, 23, Funkraum_EventScript_BrettFennSpaet
	msgbox Funkraum_Text_FennFiete, MSGBOX_DEFAULT
	call Vermisst_EventScript_BrettUbbo
	releaseall
	end

Funkraum_EventScript_BrettFennSpaet:
	call Vermisst_EventScript_BrettUbbo
	msgbox Funkraum_Text_FennFieteWeg, MSGBOX_DEFAULT
	call_if_ge VAR_UNUSED_0x404E, 24, Trittbrett_EventScript_Brett   @ v2.3.8: JELLE, FLOCKE, BRUNO
	releaseall
	end

Funkraum_EventScript_BrettSalz:
	msgbox Funkraum_Text_Brett, MSGBOX_DEFAULT
	call Vermisst_EventScript_BrettJork
	msgbox Funkraum_Text_SalzBarne, MSGBOX_DEFAULT
	call_if_ge VAR_UNUSED_0x404E, 27, Funkraum_EventScript_SalzHelme
	releaseall
	end

Funkraum_EventScript_SalzHelme:
	msgbox Funkraum_Text_SalzHelme, MSGBOX_DEFAULT
	return

Funkraum_EventScript_BrettFunk:
	msgbox Funkraum_Text_Brett, MSGBOX_DEFAULT
	call Vermisst_EventScript_BrettWiebke
	call Vermisst_EventScript_BrettBenno   @ v2.3.9
	releaseall
	end

@ ---------------------------------------------------------------- Texte

Funkraum_Text_FunkerinGrau:
	.string "Hier FUNKRAUM GRAUWASSER.\p"
	.string "Ich sitze jede Nacht hier und\n"
	.string "rufe die Boote.\p"
	.string "Geantwortet hat noch keins.$"

Funkraum_Text_FunkerinAnker:
	.string "FUNKRAUM ANKERBRÜCK.\p"
	.string "EDDA meldet sich jede Nacht\n"
	.string "vom Leuchtturm. Pünktlich.\p"
	.string "Solange sie funkt, brennt\n"
	.string "ihr Licht.$"

Funkraum_Text_FunkerinFenn:
	.string "FUNKRAUM FENNHUSEN.\p"
	.string "Nachts höre ich manchmal\n"
	.string "Stimmen im Rauschen.\p"
	.string "Ich schreibe nicht mehr auf,\n"
	.string "was sie sagen.$"

Funkraum_Text_FunkerinSalz:
	.string "FUNKRAUM SALZHÖFT.\p"
	.string "Die Kutten haben ein eigenes\n"
	.string "Funkgerät. Manchmal hören wir\l"
	.string "sie zählen.\p"
	.string "Immer bis dreiundvierzig.$"

Funkraum_Text_FunkerinFunk:
	.string "FUNKRAUM FUNKHÖHE.\p"
	.string "ILKA hat uns die Antenne\n"
	.string "gebaut. Von hier erreichen\l"
	.string "wir die ganze Küste.\p"
	.string "Fast die ganze. Weiter\n"
	.string "draußen ist nur Rauschen.$"

Funkraum_Text_Funk1:
	.string "Aus dem Funkgerät knackt es.\p"
	.string "“…ANKERBRÜCK an alle.\n"
	.string "Nichts Neues. Licht brennt.\l"
	.string "Ende.”$"

Funkraum_Text_Funk2:
	.string "Aus dem Funkgerät knackt es.\p"
	.string "“…hat jemand meinen Mann\n"
	.string "gesehen? Bitte, er…”\p"
	.string "Dann nur noch Rauschen.$"

Funkraum_Text_Funk3:
	.string "Nur Rauschen.\p"
	.string "Es klingt fast wie Wellen.$"

Funkraum_Text_Funk4:
	.string "Aus dem Funkgerät knackt es.\p"
	.string "“…SALZHÖFT an alle. Feuer\n"
	.string "brennt. Wir halten Wache.\l"
	.string "Ende.”$"

Funkraum_Text_Funk5:
	.string "Aus dem Funkgerät knackt es.\p"
	.string "“…wieder das grüne Licht,\n"
	.string "draußen vor dem Watt. Wer\l"
	.string "hat ein Boot? Wer traut sich?”\p"
	.string "Niemand antwortet.$"

Funkraum_Text_ErinnererIntro:
	.string "Ich bin der ATTACKEN-ERINNERER.\p"
	.string "Ein POKéMON vergisst nichts.\n"
	.string "Es braucht nur jemanden, der\l"
	.string "es daran erinnert.\p"
	.string "Alles, was es durch Training\n"
	.string "hätte lernen können, bring ich\l"
	.string "ihm wieder bei.\p"
	.string "Früher wollte ich Herzschuppen.\n"
	.string "Heute will ich Geld. Die Zeiten\l"
	.string "sind so.$"

Funkraum_Text_ErinnererPreis:
	.string "Eine Attacke kostet 5.000 P.\n"
	.string "Soll ich anfangen?$"

Funkraum_Text_ErinnererWelches:
	.string "Welches POKéMON soll sich\n"
	.string "erinnern?$"

Funkraum_Text_ErinnererAttacke:
	.string "Welche Attacke soll es sein?$"

Funkraum_Text_ErinnererBezahlt:
	.string "Du zahlst 5.000 P.\p"
	.string "Siehst du? Es war alles noch\n"
	.string "da. Ganz unten.$"

Funkraum_Text_ErinnererNichts:
	.string "Da ist nichts, woran es sich\n"
	.string "erinnern könnte.$"

Funkraum_Text_ErinnererEi:
	.string "Ein EI erinnert sich an gar\n"
	.string "nichts.$"

Funkraum_Text_ErinnererKeinGeld:
	.string "Eine Attacke kostet 5.000 P.\n"
	.string "So viel hast du nicht dabei.\p"
	.string "Komm wieder, wenn du es hast.\n"
	.string "Ich bin nicht böse. Nur arm.$"

Funkraum_Text_ErinnererTschuess:
	.string "Komm wieder, wenn eins deiner\n"
	.string "POKéMON etwas vergessen hat.$"

Funkraum_Text_Brett:
	.string "Ein altes Gerät, das keiner\n"
	.string "mehr braucht. Jetzt ist es\l"
	.string "das VERMISSTENBRETT.\p"
	.string "Rundherum kleben Zettel,\n"
	.string "Zettel neben Zettel.$"

Funkraum_Text_GrauMutter:
	.string "VERMISST\n"
	.string "Fischer aus GRAUWASSER.\p"
	.string "Kam nicht vom Fang zurück.\n"
	.string "Sein KRABBY wurde allein an\l"
	.string "den Strand gespült.\p"
	.string "Wer etwas weiß: das Haus am\n"
	.string "Steg. Jede Kleinigkeit hilft.\p"
	.string "Das ist die Schrift deiner\n"
	.string "Mutter.$"

Funkraum_Text_GrauHauke:
	.string "VERMISST: HAUKE\n"
	.string "Fischer aus GRAUWASSER.\p"
	.string "War in der Unglücksnacht mit\n"
	.string "deinem Vater auf dem Kutter.\p"
	.string "Es sucht: MARIN, sein Neffe.\p"
	.string "“Ich hol dich zurück, Onkel.\n"
	.string "Egal wie.”$"

Funkraum_Text_GrauKreide:
	.string "Quer über den Zettel hat\n"
	.string "jemand mit grauer Kreide\l"
	.string "geschrieben:\p"
	.string "“DAS MEER GIBT ZURÜCK.”$"

Funkraum_Text_GrauWingull::
	.string "VERMISST: WINGULL\n"
	.string "Hört auf den Namen PIEPS.\p"
	.string "Ist am KLIPPENPFAD weggeflogen\n"
	.string "und nicht wiedergekommen.\l"
	.string "Ein Flügel ist verletzt.\p"
	.string "Es sucht: TJADE, 8 Jahre.\p"
	.string "“Bitte. Es kann doch nicht\n"
	.string "richtig fliegen.”\p"
	.string "Finderlohn: 3 SUPERTRÄNKE.$"

Funkraum_Text_AnkerKai::
	.string "VERMISST: KAI LÜDERS\n"
	.string "Hafenarbeiter, ANKERBRÜCK.\p"
	.string "Seit der Versammlung an den\n"
	.string "Klippen nicht mehr zur Schicht\l"
	.string "gekommen.\p"
	.string "Es sucht: ANKE LÜDERS, seine\n"
	.string "Frau.\p"
	.string "“Wenn du bei denen bist, komm\n"
	.string "heim. Die Kinder fragen.”\p"
	.string "Finderlohn: 3.000 P.$"

Funkraum_Text_AnkerZobiris:
	.string "GESUCHT: ZOBIRIS\n"
	.string "Trägt eine Marke aus Blech.\p"
	.string "Gehört einem der Fischer aus\n"
	.string "der Unglücksnacht. Der Name\l"
	.string "auf dem Zettel ist verlaufen.\p"
	.string "Wer es sieht: Hafenbüro.\n"
	.string "Nicht anfassen. Es beißt.$"

Funkraum_Text_AnkerMarke:
	.string "Das ZOBIRIS aus der Grotte…\n"
	.string "Es trug genau so eine Marke.$"

Funkraum_Text_AnkerAbra::
	.string "VERMISST: ABRA\n"
	.string "Schläft fast immer.\p"
	.string "Wenn es Angst hat, teleportiert\n"
	.string "es sich weg. Seit dem Nebel ist\l"
	.string "es nicht zurückgekommen.\p"
	.string "Es sucht: LENE, Hafengasse 4.\p"
	.string "“Es findet sonst immer heim.\n"
	.string "Immer.”\p"
	.string "Finderlohn: 2.000 P.$"

Funkraum_Text_AnkerSchwalbini::
	.string "VERMISST: SCHWALBINI\n"
	.string "Kleiner Vogel, rote Kehle,\l"
	.string "hört auf den Namen FLITZ.\p"
	.string "Ist bei einer Probefahrt über\n"
	.string "den DEICHWEG davongeflogen.\l"
	.string "Richtung Osten, in den Wald.\p"
	.string "Es sucht: ROLF, FAHRRADLADEN\n"
	.string "am Kai von ANKERBRÜCK.\p"
	.string "Finderlohn: etwas mit zwei\n"
	.string "Rädern.$"

Funkraum_Text_FennFiete:
	.string "VERMISST: FIETE\n"
	.string "Fischer aus FENNHUSEN.\p"
	.string "Fuhr in der Unglücksnacht auf\n"
	.string "dem Kutter aus GRAUWASSER mit.\p"
	.string "Es sucht: HANNE, seine\n"
	.string "Schwester.\p"
	.string "“Ich hör dich jede Nacht.\n"
	.string "Warum kommst du nicht heim?”$"

Funkraum_Text_FennFieteWeg:
	.string "Daneben ist ein Platz leer.\n"
	.string "Nur eine Reißzwecke steckt\l"
	.string "noch im Holz.\p"
	.string "Hier hing FIETEs Zettel.\n"
	.string "HANNE hat ihn abgenommen.$"

Funkraum_Text_FennUbbo::
	.string "VERMISST: UBBO\n"
	.string "Torfstecher, FENNHUSEN.\p"
	.string "Ging nachts ins Moor. Er wollte\n"
	.string "den Lichtern nach. Er sagte,\l"
	.string "sie rufen ihn.\p"
	.string "Es sucht: GESINE, seine Frau.\p"
	.string "“Du Sturkopf. Ich stell dir\n"
	.string "jeden Abend einen Teller hin.”\p"
	.string "Belohnung: ein WASSERSTEIN.$"

Funkraum_Text_SalzJork::
	.string "VERMISST: JORK\n"
	.string "Salzsieder, SALZHÖFT.\p"
	.string "Zuletzt nachts am alten\n"
	.string "Lagerhaus gesehen. Er hat\l"
	.string "die Kisten gezählt.\p"
	.string "Es sucht: TELSE, Vorarbeiterin.\p"
	.string "“Er hat zu viele Fragen\n"
	.string "gestellt. Ich hab's ihm gesagt.”\p"
	.string "Finderlohn: 5.000 P.$"

Funkraum_Text_SalzBarne:
	.string "VERMISST: BARNE\n"
	.string "Taucher, SALZHÖFT.\p"
	.string "Hat im Herbst bei Leuten in\n"
	.string "grauen Kutten angeheuert.\l"
	.string "“Gut bezahlt”, hat er gesagt.\p"
	.string "Seit dem letzten Neumond fort.\n"
	.string "Seine Ausrüstung auch.\p"
	.string "Es sucht: seine Mutter.\p"
	.string "“Wofür braucht man im Winter\n"
	.string "einen Taucher?”$"

Funkraum_Text_SalzHelme:
	.string "Taucher… Die zwölf Helme im\n"
	.string "Lagerhaus fallen dir ein.$"

Funkraum_Text_FunkWiebke::
	.string "VERMISST: WIEBKE\n"
	.string "Funkerin, FUNKHÖHE.\p"
	.string "Hat bei ILKA die Nachtschicht\n"
	.string "gemacht. Seit sechs Wochen\l"
	.string "nicht mehr gekommen.\p"
	.string "Es sucht: ihr Vater.\p"
	.string "“Sie hat nachts so lange\n"
	.string "zugehört. Viel zu lange.”\p"
	.string "Finderlohn: 10.000 P.$"

Funkraum_Text_FunkBenno::
	.string "VERMISST: BENNO\n"
	.string "Elektriker, FUNKHÖHE.\p"
	.string "Wollte die Leitung über die\n"
	.string "WINDHEIDE flicken. Kam nicht\l"
	.string "zurück.\p"
	.string "Es sucht: die Funkstation.\p"
	.string "“Wer ihn findet: Ohne BENNO\n"
	.string "fällt uns bald der Strom aus.”\p"
	.string "Belohnung: ein Gefallen.\n"
	.string "Er schuldet ihn dir.$"

@ ---------------------------------------------------------------- PFLEGESTATION (v2.3.6)
@ TOMKE an der rechten Theke pflegt angespülte POKéMON. Für 10.000 P gibt sie ein zufälliges
@ (special Strandgut_Pruefen / Strandgut_Geben in src/strandgut.c, Level 5 x Orden).
@ FLAG_UNUSED_0x046: ihre Vorstellung gehört. Kein VAR_RESULT im ON_RESUME (siehe oben).

Funkraum_EventScript_Pflegerin::
	lock
	faceplayer
	goto_if_set FLAG_UNUSED_0x046, Funkraum_EventScript_PflegerinFrage
	msgbox Funkraum_Text_PflegerinIntro, MSGBOX_DEFAULT
	setflag FLAG_UNUSED_0x046
Funkraum_EventScript_PflegerinFrage:
	call_if_ge VAR_PFLEGE, 3, Funkraum_EventScript_PflegerinWattenhaven
	special Strandgut_Pruefen
	goto_if_eq VAR_RESULT, 0, Funkraum_EventScript_PflegerinKeinOrden
	goto_if_eq VAR_RESULT, 1, Funkraum_EventScript_PflegerinVoll
	checkmoney 10000
	goto_if_eq VAR_RESULT, FALSE, Funkraum_EventScript_PflegerinKeinGeld
	showmoneybox 0, 0
	buffernumberstring STR_VAR_2, VAR_0x8005
	msgbox Funkraum_Text_PflegerinPreis, MSGBOX_YESNO
	hidemoneybox
	goto_if_eq VAR_RESULT, NO, Funkraum_EventScript_PflegerinNein
	special Strandgut_Geben
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Funkraum_EventScript_PflegerinVoll
	copyvar VAR_0x8007, VAR_RESULT
	copyvar VAR_TEMP_TRANSFERRED_SPECIES, VAR_0x8006
	removemoney 10000
	playse SE_SHOP
	msgbox Funkraum_Text_PflegerinDanke, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FUNKRAUM_PFLEGERIN, Common_Movement_FaceUp
	waitmovement 0
	delay 30
	applymovement LOCALID_FUNKRAUM_PFLEGERIN, Common_Movement_FaceDown
	waitmovement 0
	bufferspeciesname STR_VAR_1, VAR_0x8006
	random 3
	switch VAR_RESULT
	case 0, Funkraum_EventScript_PflegerinFund1
	case 1, Funkraum_EventScript_PflegerinFund2
	msgbox Funkraum_Text_PflegerinFund3, MSGBOX_DEFAULT
	goto Funkraum_EventScript_PflegerinUebergabe
	end

Funkraum_EventScript_PflegerinFund1:
	msgbox Funkraum_Text_PflegerinFund1, MSGBOX_DEFAULT
	goto Funkraum_EventScript_PflegerinUebergabe
	end

Funkraum_EventScript_PflegerinFund2:
	msgbox Funkraum_Text_PflegerinFund2, MSGBOX_DEFAULT
	goto Funkraum_EventScript_PflegerinUebergabe
	end

Funkraum_EventScript_PflegerinUebergabe:
	playfanfare MUS_OBTAIN_ITEM
	message Funkraum_Text_PflegerinErhalten
	waitmessage
	waitfanfare
	bufferspeciesname STR_VAR_1, VAR_0x8006
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Funkraum_EventScript_PflegerinOhneName
	goto_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Funkraum_EventScript_PflegerinNameBox
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	goto Funkraum_EventScript_PflegerinOhneName
	end

Funkraum_EventScript_PflegerinNameBox:
	call Common_EventScript_NameReceivedBoxMon
Funkraum_EventScript_PflegerinOhneName:
	call_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Common_EventScript_TransferredToPC
	msgbox Funkraum_Text_PflegerinAbschied, MSGBOX_DEFAULT
	release
	end

Funkraum_EventScript_PflegerinKeinOrden:
	msgbox Funkraum_Text_PflegerinKeinOrden, MSGBOX_DEFAULT
	release
	end

Funkraum_EventScript_PflegerinVoll:
	msgbox Funkraum_Text_PflegerinVoll, MSGBOX_DEFAULT
	release
	end

Funkraum_EventScript_PflegerinKeinGeld:
	msgbox Funkraum_Text_PflegerinKeinGeld, MSGBOX_DEFAULT
	release
	end

Funkraum_EventScript_PflegerinNein:
	msgbox Funkraum_Text_PflegerinNein, MSGBOX_DEFAULT
	release
	end

Funkraum_Text_PflegerinIntro:
	.string "Ich bin TOMKE. Ich pflege die\n"
	.string "POKéMON, die angespült werden.\p"
	.string "Manche treiben halb tot im Tang.\n"
	.string "Manche liegen am Strand und\l"
	.string "schreien nach jemandem.\p"
	.string "Ob sie einen Trainer hatten,\n"
	.string "weiß keiner. Manche sind wild.\l"
	.string "Manche haben einfach nur Angst.\p"
	.string "Futter, Tränke, Decken.\n"
	.string "Das kostet alles.\p"
	.string "Wer 10.000 P spendet, nimmt\n"
	.string "eins mit.\p"
	.string "Welches, such ich nicht aus.\n"
	.string "Es kommt das, das wieder\l"
	.string "jemandem trauen kann.$"

Funkraum_Text_PflegerinPreis:
	.string "Eine Spende von 10.000 P.\n"
	.string "Die hier sind etwa Level {STR_VAR_2}.\p"
	.string "Willst du eins mitnehmen?$"

Funkraum_Text_PflegerinDanke:
	.string "Danke. Wirklich.\n"
	.string "Warte kurz.$"

Funkraum_Text_PflegerinFund1:
	.string "Das hier ist {STR_VAR_1}.\p"
	.string "Es lag im Spülsaum, zwischen\n"
	.string "Tang und Netzresten. Es hat\l"
	.string "tagelang nichts gefressen.$"

Funkraum_Text_PflegerinFund2:
	.string "Das hier ist {STR_VAR_1}.\p"
	.string "Ein Fischer hat es aus dem\n"
	.string "Hafenbecken gezogen. Es hat\l"
	.string "nach ihm geschnappt.\p"
	.string "Jetzt nicht mehr. Jetzt wartet\n"
	.string "es nur noch.$"

Funkraum_Text_PflegerinFund3:
	.string "Das hier ist {STR_VAR_1}.\p"
	.string "Es saß drei Nächte auf einem\n"
	.string "Stein im Watt und hat aufs Meer\l"
	.string "gestarrt. Als würde es auf\l"
	.string "jemanden warten.$"

Funkraum_Text_PflegerinErhalten:
	.string "{PLAYER} erhält {STR_VAR_1}!$"

Funkraum_Text_PflegerinAbschied:
	.string "Sei gut zu ihm.\n"
	.string "Es hat schon genug verloren.$"

Funkraum_Text_PflegerinKeinOrden:
	.string "Die hier sind noch zu verstört.\p"
	.string "Ich gebe sie nur Trainern, die\n"
	.string "schon einen Orden haben.$"

Funkraum_Text_PflegerinVoll:
	.string "Dein Team ist voll, und im PC\n"
	.string "ist auch kein Platz mehr.\p"
	.string "Mach erst Platz. Ich will nicht,\n"
	.string "dass wieder eins irgendwo\l"
	.string "liegen bleibt.$"

Funkraum_Text_PflegerinKeinGeld:
	.string "Du hast keine 10.000 P.\p"
	.string "Ist schon gut. Die laufen\n"
	.string "nicht weg. Wohin auch.$"

Funkraum_Text_PflegerinNein:
	.string "Schon gut. Ich bin hier.\n"
	.string "Jeden Tag.$"

@ v2.5.14: Nach der falschen Pflegestation erzaehlt TOMKE einmal von den zwei Jungen, die LORENZEN gebracht hat.
Funkraum_EventScript_PflegerinWattenhaven:
	goto_if_set FLAG_PFLEGE_TOMKE, Funkraum_EventScript_PflegerinWattenhavenEnde
	setflag FLAG_PFLEGE_TOMKE
	msgbox Funkraum_Text_PflegerinWattenhaven, MSGBOX_DEFAULT
Funkraum_EventScript_PflegerinWattenhavenEnde:
	return

Funkraum_Text_PflegerinWattenhaven:
	.string "TOMKE: Ein KOMMISSAR hat mir\n"
	.string "zwei Kleine aus WATTENHAVEN\l"
	.string "gebracht. Aus engen Becken.\p"
	.string "Die waren ganz verstört. Jetzt\n"
	.string "fressen sie wieder. Langsam.\p"
	.string "Gut, dass du da warst.$"
