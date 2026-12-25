@ Die Stille Küste (v2.3.5): FUNKRAUM, eine gemeinsame Karte für das Obergeschoss aller
@ Pokémon-Center. Die Treppe zurück ist ein dynamischer Warp (MAP_DYNAMIC): Die Engine
@ merkt sich beim Hinaufgehen das Center. special Funkraum_Ort gibt in VAR_RESULT den Ort
@ zurück (0 Grauwasser, 1 Ankerbrück, 2 Fennhusen, 3 Salzhöft, 4 Funkhöhe); special
@ Funkraum_Kartenname setzt den Kartennamen (Speichern, Karte) auf den des Centers, ohne
@ VAR_RESULT zu ändern (ON_RESUME läuft auch nach dem Attacken-Erinnerer).
@ Links die Funkerin am Funkgerät, Mitte der ATTACKEN-ERINNERER (5.000 P je Attacke),
@ rechts bleibt die Theke frei für die Pflegestation (v2.3.6). Davor das VERMISSTENBRETT.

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
	msgbox Funkraum_Text_BrettDrei, MSGBOX_DEFAULT
	msgbox Funkraum_Text_GrauMutter, MSGBOX_DEFAULT
	msgbox Funkraum_Text_GrauHauke, MSGBOX_DEFAULT
	call_if_ge VAR_UNUSED_0x404E, 6, Funkraum_EventScript_GrauKreide
	msgbox Funkraum_Text_GrauWingull, MSGBOX_DEFAULT
	releaseall
	end

Funkraum_EventScript_GrauKreide:
	msgbox Funkraum_Text_GrauKreide, MSGBOX_DEFAULT
	return

Funkraum_EventScript_BrettAnker:
	msgbox Funkraum_Text_BrettDrei, MSGBOX_DEFAULT
	msgbox Funkraum_Text_AnkerKai, MSGBOX_DEFAULT
	msgbox Funkraum_Text_AnkerZobiris, MSGBOX_DEFAULT
	call_if_ge VAR_UNUSED_0x404E, 9, Funkraum_EventScript_AnkerMarke
	msgbox Funkraum_Text_AnkerAbra, MSGBOX_DEFAULT
	releaseall
	end

Funkraum_EventScript_AnkerMarke:
	msgbox Funkraum_Text_AnkerMarke, MSGBOX_DEFAULT
	return

Funkraum_EventScript_BrettFenn:
	goto_if_ge VAR_UNUSED_0x404E, 23, Funkraum_EventScript_BrettFennSpaet
	msgbox Funkraum_Text_BrettZwei, MSGBOX_DEFAULT
	msgbox Funkraum_Text_FennFiete, MSGBOX_DEFAULT
	msgbox Funkraum_Text_FennUbbo, MSGBOX_DEFAULT
	releaseall
	end

Funkraum_EventScript_BrettFennSpaet:
	msgbox Funkraum_Text_BrettEiner, MSGBOX_DEFAULT
	msgbox Funkraum_Text_FennUbbo, MSGBOX_DEFAULT
	msgbox Funkraum_Text_FennFieteWeg, MSGBOX_DEFAULT
	releaseall
	end

Funkraum_EventScript_BrettSalz:
	msgbox Funkraum_Text_BrettZwei, MSGBOX_DEFAULT
	msgbox Funkraum_Text_SalzJork, MSGBOX_DEFAULT
	msgbox Funkraum_Text_SalzBarne, MSGBOX_DEFAULT
	call_if_ge VAR_UNUSED_0x404E, 27, Funkraum_EventScript_SalzHelme
	releaseall
	end

Funkraum_EventScript_SalzHelme:
	msgbox Funkraum_Text_SalzHelme, MSGBOX_DEFAULT
	return

Funkraum_EventScript_BrettFunk:
	msgbox Funkraum_Text_BrettZwei, MSGBOX_DEFAULT
	msgbox Funkraum_Text_FunkWiebke, MSGBOX_DEFAULT
	msgbox Funkraum_Text_FunkBenno, MSGBOX_DEFAULT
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

Funkraum_Text_BrettDrei:
	.string "Das VERMISSTENBRETT.\n"
	.string "Drei Zettel hängen daran.$"

Funkraum_Text_BrettZwei:
	.string "Das VERMISSTENBRETT.\n"
	.string "Zwei Zettel hängen daran.$"

Funkraum_Text_BrettEiner:
	.string "Das VERMISSTENBRETT.\n"
	.string "Ein Zettel hängt daran.$"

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

Funkraum_Text_GrauWingull:
	.string "VERMISST: WINGULL\n"
	.string "Hört auf den Namen PIEPS.\p"
	.string "Ist am KLIPPENPFAD weggeflogen\n"
	.string "und nicht wiedergekommen.\l"
	.string "Ein Flügel ist verletzt.\p"
	.string "Es sucht: TJADE, 8 Jahre.\p"
	.string "“Bitte. Es kann doch nicht\n"
	.string "richtig fliegen.”$"

Funkraum_Text_AnkerKai:
	.string "VERMISST: KAI LÜDERS\n"
	.string "Hafenarbeiter, ANKERBRÜCK.\p"
	.string "Seit der Versammlung an den\n"
	.string "Klippen nicht mehr zur Schicht\l"
	.string "gekommen.\p"
	.string "Es sucht: ANKE LÜDERS, seine\n"
	.string "Frau.\p"
	.string "“Wenn du bei denen bist, komm\n"
	.string "heim. Die Kinder fragen.”$"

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

Funkraum_Text_AnkerAbra:
	.string "VERMISST: ABRA\n"
	.string "Schläft fast immer.\p"
	.string "Wenn es Angst hat, teleportiert\n"
	.string "es sich weg. Seit dem Nebel ist\l"
	.string "es nicht zurückgekommen.\p"
	.string "Es sucht: LENE, Hafengasse 4.\p"
	.string "“Es findet sonst immer heim.\n"
	.string "Immer.”$"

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

Funkraum_Text_FennUbbo:
	.string "VERMISST: UBBO\n"
	.string "Torfstecher, FENNHUSEN.\p"
	.string "Ging nachts ins Moor. Er wollte\n"
	.string "den Lichtern nach. Er sagte,\l"
	.string "sie rufen ihn.\p"
	.string "Es sucht: GESINE, seine Frau.\p"
	.string "“Du Sturkopf. Ich stell dir\n"
	.string "jeden Abend einen Teller hin.”$"

Funkraum_Text_SalzJork:
	.string "VERMISST: JORK\n"
	.string "Salzsieder, SALZHÖFT.\p"
	.string "Zuletzt nachts am alten\n"
	.string "Lagerhaus gesehen. Er hat\l"
	.string "die Kisten gezählt.\p"
	.string "Es sucht: TELSE, Vorarbeiterin.\p"
	.string "“Er hat zu viele Fragen\n"
	.string "gestellt. Ich hab's ihm gesagt.”$"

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

Funkraum_Text_FunkWiebke:
	.string "VERMISST: WIEBKE\n"
	.string "Funkerin, FUNKHÖHE.\p"
	.string "Hat bei ILKA die Nachtschicht\n"
	.string "gemacht. Seit sechs Wochen\l"
	.string "nicht mehr gekommen.\p"
	.string "Es sucht: ihr Vater.\p"
	.string "“Sie hat nachts so lange\n"
	.string "zugehört. Viel zu lange.”$"

Funkraum_Text_FunkBenno:
	.string "VERMISST: BENNO\n"
	.string "Elektriker, FUNKHÖHE.\p"
	.string "Wollte die Leitung über die\n"
	.string "WINDHEIDE flicken. Kam nicht\l"
	.string "zurück.\p"
	.string "Es sucht: die Funkstation.\p"
	.string "“Wer ihn findet: Ohne BENNO\n"
	.string "fällt uns bald der Strom aus.”$"
