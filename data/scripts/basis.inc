@ Die Stille Küste (v2.3.9): Basis ausbauen. Geräte im Laborsaal rechts im Keller unter HINNERKs
@ APOTHEKE (MAP_FENNHUSEN_KELLER, Layout aus tools/claude/gen_hinnerk_keller.py, Tileset gTileset_Basis).
@ Brutsäulen (24-26 und 30-32, Zeilen 0-4; Pokémon als Figur auf (25,3) und (31,3)) mit Konsole (28,1-2):
@ Pension aus Smaragd (Specials und Pension-Speicher im Spielstand), Kosten beim Abholen als „Strom“.
@ ERMITTLUNGSWAND (34-36,0-1), abgehörtes FUNKGERÄT (37-39,1-2), ANALYSEGERÄT (24-25,7-9 und Pult 27,8-9),
@ WESENSUMFORMER (29-30,7-9; bis BENNO ihn einbaut ein leerer Sockel), Sockel für den FÄHIGKEITSWANDLER
@ (33-34,8-9) und Kabel für den KAMPFSIMULATOR (36-37,8-9). HINNERKs Maschine (12-13,9) steht im alten Raum.
@ Story-Stand: VAR_UNUSED_0x404E. Die Basis gibt es ab VAR_TRITTBRETT = 4 (Stand 24 und später).

@ ---------------------------------------------------------------- Laden der Karte
@ aus ON_TRANSITION des Kellers: Figuren in den Säulen, Hinweise beim Betreten (VAR_TEMP_1/2)
Basis_EventScript_Laden::
	special Basis_Saeulen
	call Basis_EventScript_LadenRieke
	goto_if_lt VAR_TRITTBRETT, 4, Basis_EventScript_LadenEnde
	setvar VAR_TEMP_1, 0
	setvar VAR_TEMP_2, 0
	call_if_unset FLAG_BASIS_BENNO, Basis_EventScript_LadenBenno
	specialvar VAR_TEMP_3, GetDaycareState
	call_if_eq VAR_TEMP_3, DAYCARE_EGG_WAITING, Basis_EventScript_LadenEi
Basis_EventScript_LadenEnde:
	return

@ v2.8: RIEKE steht in der Basis nur zwischen ihrer Zusage im KLOSTER und dem Einbau
Basis_EventScript_LadenRieke:
	setflag FLAG_BASIS_RIEKE_WEG
	goto_if_unset FLAG_WANDLER_ZUGESAGT, Basis_EventScript_LadenRiekeEnde
	goto_if_set FLAG_BASIS_WANDLER, Basis_EventScript_LadenRiekeEnde
	clearflag FLAG_BASIS_RIEKE_WEG
Basis_EventScript_LadenRiekeEnde:
	return

Basis_EventScript_LadenBenno:
	setvar VAR_TEMP_1, 1
	return

Basis_EventScript_LadenEi:
	setvar VAR_TEMP_2, 1
	return

@ aus ON_LOAD des Kellers
Basis_EventScript_Kacheln::
	call_if_set FLAG_BASIS_WANDLER, Basis_EventScript_WandlerKacheln
	goto_if_unset FLAG_BASIS_UMFORMER, Basis_EventScript_KachelnEnde
	call Basis_EventScript_UmformerKacheln
Basis_EventScript_KachelnEnde:
	return

Basis_EventScript_UmformerKacheln:
	setmetatile 29, 7, 0x282, FALSE
	setmetatile 30, 7, 0x283, FALSE
	setmetatile 29, 8, 0x288, TRUE
	setmetatile 30, 8, 0x289, TRUE
	setmetatile 31, 8, 0x2A1, FALSE
	setmetatile 29, 9, 0x290, TRUE
	setmetatile 30, 9, 0x291, TRUE
	setmetatile 31, 9, 0x2A1, FALSE
	setmetatile 29, 10, 0x22A, FALSE
	setmetatile 30, 10, 0x22A, FALSE
	setmetatile 31, 10, 0x2A9, FALSE
	return

@ v2.8: FAEHIGKEITSWANDLER auf dem Sockel (33-34,8-9), dieselbe Bauart wie der WESENSUMFORMER
Basis_EventScript_WandlerKacheln:
	setmetatile 33, 7, 0x282, FALSE
	setmetatile 34, 7, 0x283, FALSE
	setmetatile 33, 8, 0x288, TRUE
	setmetatile 34, 8, 0x289, TRUE
	setmetatile 35, 8, 0x2A1, FALSE
	setmetatile 33, 9, 0x290, TRUE
	setmetatile 34, 9, 0x291, TRUE
	setmetatile 35, 9, 0x2A1, FALSE
	setmetatile 33, 10, 0x22A, FALSE
	setmetatile 34, 10, 0x22A, FALSE
	setmetatile 35, 10, 0x2A9, FALSE
	return

@ ON_FRAME: BENNO arbeitet hinten (VAR_TEMP_1 = 1) bzw. ein Ei liegt bereit (VAR_TEMP_2 = 1)
Basis_EventScript_Hammern::
	lockall
	setvar VAR_TEMP_1, 0
	playse SE_M_ROCK_THROW
	delay 20
	playse SE_M_ROCK_THROW
	msgbox Basis_Text_Hammern, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_EiMeldung::
	lockall
	setvar VAR_TEMP_2, 0
	playse SE_PIN
	msgbox Basis_Text_EiMeldung, MSGBOX_DEFAULT
	releaseall
	end

@ Figuren in den Säulen neu setzen (nach Einsetzen und Herausnehmen): VAR_0x8007 = 1 merkt sich die
@ Änderung, beim Verlassen der Konsole lädt ein stiller Warp an dieselbe Stelle die Karte neu
@ (addobject mitten im Skript zeigt die Pokémon-Figuren nicht zuverlässig).
Basis_EventScript_SaeulenNeu:
	setvar VAR_0x8007, 1
	special Basis_Saeulen
	return

@ ---------------------------------------------------------------- Brutsäulen
Basis_EventScript_Saeule1::
	lockall
	special Basis_Saeulen
	special GetDaycareMonNicknames
	goto_if_set FLAG_BASIS_SAEULE1, Basis_EventScript_SaeuleLeer
	msgbox Basis_Text_Saeule1, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_Saeule2::
	lockall
	special Basis_Saeulen
	special GetDaycareMonNicknames
	goto_if_set FLAG_BASIS_SAEULE2, Basis_EventScript_SaeuleLeer
	msgbox Basis_Text_Saeule2, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_SaeuleLeer:
	msgbox Basis_Text_SaeuleLeer, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_Konsole::
	lockall
	setvar VAR_0x8007, 0
	playse SE_PC_ON
	special GetDaycareMonNicknames
	specialvar VAR_RESULT, GetDaycareState
	call_if_eq VAR_RESULT, DAYCARE_EGG_WAITING, Basis_EventScript_Ei
Basis_EventScript_KonsoleMenue:
	message Basis_Text_KonsoleWas
	waitmessage
	dynmultichoice 18, 1, FALSE, 4, 0, DYN_MULTICHOICE_CB_NONE, Basis_Text_MenueEinsetzen, Basis_Text_MenueHolen, Basis_Text_MenueZustand, Basis_Text_MenueZurueck
	switch VAR_RESULT
	case 0, Basis_EventScript_Einsetzen
	case 1, Basis_EventScript_Holen
	case 2, Basis_EventScript_Zustand
	goto Basis_EventScript_KonsoleEnde
	end

Basis_EventScript_KonsoleEnde:
	closemessage
	goto_if_eq VAR_0x8007, 1, Basis_EventScript_NeuLaden
	releaseall
	end

Basis_EventScript_NeuLaden:
	playse SE_M_BUBBLE
	fadescreen FADE_TO_BLACK
	warpsilent MAP_FENNHUSEN_KELLER, 28, 3
	waitstate
	releaseall
	end

@ Ei in der Schale (VAR_RESULT danach unverändert egal)
Basis_EventScript_Ei:
	msgbox Basis_Text_EiDa, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Basis_EventScript_EiBleibt
	specialvar VAR_RESULT, CalculatePlayerPartyCount
	goto_if_eq VAR_RESULT, PARTY_SIZE, Basis_EventScript_EiKeinPlatz
	message Basis_Text_EiGenommen
	playfanfare MUS_LEVEL_UP
	waitfanfare
	waitbuttonpress
	special GiveEggFromDaycare
	msgbox Basis_Text_EiWarm, MSGBOX_DEFAULT
	return

Basis_EventScript_EiBleibt:
	msgbox Basis_Text_EiBleibt, MSGBOX_DEFAULT
	return

Basis_EventScript_EiKeinPlatz:
	msgbox Basis_Text_EiKeinPlatz, MSGBOX_DEFAULT
	return

@ Einsetzen (wie die Pension in Smaragd, Route117_PokemonDayCare_EventScript_GiveMonToRaise)
Basis_EventScript_Einsetzen:
	specialvar VAR_RESULT, GetDaycareState
	goto_if_eq VAR_RESULT, DAYCARE_TWO_MONS, Basis_EventScript_Voll
	goto_if_eq VAR_RESULT, DAYCARE_EGG_WAITING, Basis_EventScript_EiWartet
	specialvar VAR_RESULT, CountPartyNonEggMons
	goto_if_eq VAR_RESULT, 1, Basis_EventScript_NurEins
	specialvar VAR_RESULT, CountPartyAliveNonEggMons
	goto_if_eq VAR_RESULT, 2, Basis_EventScript_NurZweiFit
	msgbox Basis_Text_Welches, MSGBOX_DEFAULT
	chooseboxmon SELECT_PC_MON_DAYCARE
	waitstate
	goto_if_eq VAR_0x8004, PARTY_SLOT_CANCEL, Basis_EventScript_KonsoleMenue
	specialvar VAR_RESULT, CountPartyAliveNonEggMons_IgnoreVar0x8004Slot
	goto_if_eq VAR_RESULT, 0, Basis_EventScript_KeinerFit
	specialvar VAR_0x8005, GetSelectedMonNicknameAndSpecies
	waitse
	playse SE_M_BUBBLE
	special StoreSelectedPokemonInDaycare
	callnative UpdateFollowingPokemon
	incrementgamestat GAME_STAT_USED_DAYCARE
	call Basis_EventScript_SaeulenNeu
	playmoncry VAR_0x8005, CRY_MODE_WEAK
	msgbox Basis_Text_Eingesetzt, MSGBOX_DEFAULT
	waitmoncry
	specialvar VAR_RESULT, GetDaycareState
	goto_if_eq VAR_RESULT, DAYCARE_ONE_MON, Basis_EventScript_NochEins
	goto Basis_EventScript_KonsoleEnde
	end

Basis_EventScript_NochEins:
	msgbox Basis_Text_NochEins, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Basis_EventScript_Einsetzen
	goto Basis_EventScript_KonsoleEnde
	end

Basis_EventScript_Voll:
	msgbox Basis_Text_Voll, MSGBOX_DEFAULT
	goto Basis_EventScript_KonsoleMenue
	end

Basis_EventScript_EiWartet:
	msgbox Basis_Text_EiWartet, MSGBOX_DEFAULT
	goto Basis_EventScript_KonsoleMenue
	end

Basis_EventScript_NurEins:
	msgbox Basis_Text_NurEins, MSGBOX_DEFAULT
	goto Basis_EventScript_KonsoleEnde
	end

Basis_EventScript_NurZweiFit:
	msgbox Basis_Text_NurZweiFit, MSGBOX_DEFAULT
	goto Basis_EventScript_KonsoleEnde
	end

Basis_EventScript_KeinerFit:
	msgbox Basis_Text_KeinerFit, MSGBOX_DEFAULT
	goto Basis_EventScript_KonsoleEnde
	end

@ Herausnehmen gegen „Strom“ (Kosten wie in der Pension)
Basis_EventScript_Holen:
	specialvar VAR_RESULT, GetDaycareState
	goto_if_eq VAR_RESULT, DAYCARE_NO_MONS, Basis_EventScript_Leer
	specialvar VAR_RESULT, CalculatePlayerPartyCount
	goto_if_eq VAR_RESULT, PARTY_SIZE, Basis_EventScript_TeamVoll
	specialvar VAR_RESULT, GetDaycareState
	setvar VAR_0x8004, 0
	goto_if_eq VAR_RESULT, DAYCARE_ONE_MON, Basis_EventScript_Kosten
	msgbox Basis_Text_WelcheSaeule, MSGBOX_DEFAULT
	special ShowDaycareLevelMenu
	copyvar VAR_0x8004, VAR_RESULT
	goto_if_eq VAR_RESULT, DAYCARE_EXITED_LEVEL_MENU, Basis_EventScript_KonsoleMenue
Basis_EventScript_Kosten:
	showmoneybox 0, 0
	special GetDaycareCostAndPrepareString
	msgbox Basis_Text_Kosten, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Basis_EventScript_HolenNein
	specialvar VAR_RESULT, IsEnoughForCostInVar0x8005
	goto_if_eq VAR_RESULT, FALSE, Basis_EventScript_KeinGeld
	special SubtractMoneyFromVar0x8005
	updatemoneybox
	playse SE_M_BUBBLE
	specialvar VAR_RESULT, TakePokemonFromDaycare
	playse SE_SHOP
	call Basis_EventScript_SaeulenNeu
	waitse
	playmoncry VAR_RESULT, CRY_MODE_NORMAL
	msgbox Basis_Text_Geholt, MSGBOX_DEFAULT
	waitmoncry
	hidemoneybox
	specialvar VAR_RESULT, GetDaycareState
	goto_if_eq VAR_RESULT, DAYCARE_ONE_MON, Basis_EventScript_AuchDasAndere
	goto Basis_EventScript_KonsoleEnde
	end

Basis_EventScript_AuchDasAndere:
	msgbox Basis_Text_AuchDasAndere, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Basis_EventScript_Holen
	goto Basis_EventScript_KonsoleEnde
	end

Basis_EventScript_HolenNein:
	hidemoneybox
	goto Basis_EventScript_KonsoleMenue
	end

Basis_EventScript_KeinGeld:
	hidemoneybox
	msgbox Basis_Text_KeinGeld, MSGBOX_DEFAULT
	goto Basis_EventScript_KonsoleEnde
	end

Basis_EventScript_Leer:
	msgbox Basis_Text_Leer, MSGBOX_DEFAULT
	goto Basis_EventScript_KonsoleMenue
	end

Basis_EventScript_TeamVoll:
	msgbox Basis_Text_TeamVoll, MSGBOX_DEFAULT
	goto Basis_EventScript_KonsoleEnde
	end

Basis_EventScript_Zustand:
	special GetDaycareMonNicknames
	specialvar VAR_RESULT, GetDaycareState
	goto_if_eq VAR_RESULT, DAYCARE_NO_MONS, Basis_EventScript_Leer
	goto_if_eq VAR_RESULT, DAYCARE_ONE_MON, Basis_EventScript_ZustandEins
	msgbox Basis_Text_ZustandZwei, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	call Basis_EventScript_Gewachsen
	setvar VAR_0x8004, 1
	call Basis_EventScript_Gewachsen
	special GetDaycareMonNicknames
	special SetBasisCompatibilityString
	special ShowFieldMessageStringVar4
	waitmessage
	waitbuttonpress
	goto Basis_EventScript_KonsoleMenue
	end

Basis_EventScript_ZustandEins:
	msgbox Basis_Text_ZustandEins, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	call Basis_EventScript_Gewachsen
	goto Basis_EventScript_KonsoleMenue
	end

Basis_EventScript_Gewachsen:
	specialvar VAR_RESULT, GetNumLevelsGainedFromDaycare
	call_if_ne VAR_RESULT, 0, Basis_EventScript_GewachsenText
	return

Basis_EventScript_GewachsenText:
	msgbox Basis_Text_Gewachsen, MSGBOX_DEFAULT
	return

@ ---------------------------------------------------------------- ANALYSEGERÄT
Basis_EventScript_Analyse::
	lockall
	msgbox Basis_Text_AnalyseWelches, MSGBOX_DEFAULT
	special ChoosePartyMon
	goto_if_ge VAR_0x8004, PARTY_SIZE, Basis_EventScript_Ende
	special Basis_IstEi
	goto_if_eq VAR_RESULT, TRUE, Basis_EventScript_AnalyseEi
	bufferpartymonnick STR_VAR_1, VAR_0x8004
	playse SE_PC_ON
	msgbox Basis_Text_AnalyseStrahl, MSGBOX_DEFAULT
	playse SE_PC_LOGIN
	special Basis_Analyse
	special ShowFieldMessageStringVar4
	waitmessage
	waitbuttonpress
	closemessage
	releaseall
	end

Basis_EventScript_AnalyseEi:
	msgbox Basis_Text_AnalyseEi, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_Ende:
	releaseall
	end

@ ---------------------------------------------------------------- WESENSUMFORMER
Basis_EventScript_Umformer::
	lockall
	goto_if_unset FLAG_BASIS_UMFORMER, Basis_EventScript_UmformerSockel
	msgbox Basis_Text_UmformerIntro, MSGBOX_DEFAULT
	checkmoney 5000
	goto_if_eq VAR_RESULT, FALSE, Basis_EventScript_UmformerKeinGeld
	msgbox Basis_Text_UmformerWelches, MSGBOX_DEFAULT
	special ChoosePartyMon
	goto_if_ge VAR_0x8004, PARTY_SIZE, Basis_EventScript_Ende
	special Basis_IstEi
	goto_if_eq VAR_RESULT, TRUE, Basis_EventScript_UmformerEi
	bufferpartymonnick STR_VAR_1, VAR_0x8004
	message Basis_Text_UmformerWesen
	waitmessage
	dynmultichoice 16, 1, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, Basis_Text_W00, Basis_Text_W01, Basis_Text_W02, Basis_Text_W03, Basis_Text_W04, Basis_Text_W05, Basis_Text_W06, Basis_Text_W07, Basis_Text_W08, Basis_Text_W09, Basis_Text_W10, Basis_Text_W11, Basis_Text_W12, Basis_Text_W13, Basis_Text_W14, Basis_Text_W15, Basis_Text_W16, Basis_Text_W17, Basis_Text_W18, Basis_Text_W19, Basis_Text_W20, Basis_Text_W21, Basis_Text_W22, Basis_Text_W23, Basis_Text_W24
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, Basis_EventScript_UmformerAbbruch
	copyvar VAR_0x8005, VAR_RESULT
	showmoneybox 0, 0
	special Basis_WesenPruefen
	goto_if_eq VAR_RESULT, TRUE, Basis_EventScript_UmformerGleich
	msgbox Basis_Text_UmformerFrage, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Basis_EventScript_UmformerNein
	removemoney 5000
	updatemoneybox
	special Basis_WesenSetzen
	special Basis_WesenPruefen
	playse SE_M_THUNDERBOLT
	call Basis_EventScript_Blitz
	waitse
	hidemoneybox
	msgbox Basis_Text_UmformerFertig, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_Blitz:
	special Trittbrett_RotEin
	delay 20
	special Trittbrett_RotAus
	delay 40
	return

Basis_EventScript_UmformerNein:
	hidemoneybox
	msgbox Basis_Text_UmformerNein, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_UmformerAbbruch:
	closemessage
	releaseall
	end

Basis_EventScript_UmformerGleich:
	hidemoneybox
	msgbox Basis_Text_UmformerGleich, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_UmformerEi:
	msgbox Basis_Text_UmformerEi, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_UmformerKeinGeld:
	msgbox Basis_Text_UmformerKeinGeld, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_UmformerSockel:
	msgbox Basis_Text_UmformerSockel, MSGBOX_DEFAULT
	releaseall
	end

@ ---------------------------------------------------------------- BENNO baut ein
Basis_EventScript_Benno::
	lock
	faceplayer
	msgbox Basis_Text_Benno1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_BASIS_BENNO, Common_Movement_FaceUp
	waitmovement 0
	playse SE_M_ROCK_THROW
	delay 30
	playse SE_PC_ON
	call Basis_EventScript_UmformerKacheln
	special DrawWholeMapView
	setflag FLAG_BASIS_UMFORMER
	delay 20
	applymovement LOCALID_BASIS_BENNO, Common_Movement_FaceDown
	waitmovement 0
	msgbox Basis_Text_Benno2, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_BASIS_BENNO
	setflag FLAG_BASIS_BENNO
	fadescreen FADE_FROM_BLACK
	msgbox Basis_Text_BennoWeg, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Sockel, Kabel, Maschine
Basis_EventScript_Wandler::
	lockall
	goto_if_unset FLAG_BASIS_WANDLER, Basis_EventScript_WandlerSockel
	msgbox Basis_Text_WandlerIntro, MSGBOX_DEFAULT
	checkmoney 10000
	goto_if_eq VAR_RESULT, FALSE, Basis_EventScript_WandlerKeinGeld
	msgbox Basis_Text_WandlerWelches, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, Basis_EventScript_Ende
	special Basis_IstEi
	goto_if_eq VAR_RESULT, TRUE, Basis_EventScript_WandlerEi
	special Basis_FaehigkeitNamen
	message Basis_Text_WandlerWelche
	waitmessage
	dynmultichoice 14, 1, FALSE, 3, 0, DYN_MULTICHOICE_CB_NONE, Basis_Text_F1, Basis_Text_F2, Basis_Text_F3
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, Basis_EventScript_UmformerAbbruch
	copyvar VAR_0x8005, VAR_RESULT
	special Basis_FaehigkeitPruefen
	goto_if_eq VAR_RESULT, 1, Basis_EventScript_WandlerGleich
	goto_if_eq VAR_RESULT, 2, Basis_EventScript_WandlerLeer
	showmoneybox 0, 0
	msgbox Basis_Text_WandlerFrage, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Basis_EventScript_UmformerNein
	removemoney 10000
	updatemoneybox
	special Basis_FaehigkeitSetzen
	playse SE_M_THUNDERBOLT
	call Basis_EventScript_Blitz
	waitse
	hidemoneybox
	msgbox Basis_Text_WandlerFertig, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_WandlerSockel:
	msgbox Basis_Text_Wandler, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_WandlerKeinGeld:
	msgbox Basis_Text_WandlerKeinGeld, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_WandlerEi:
	msgbox Basis_Text_WandlerEi, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_WandlerGleich:
	msgbox Basis_Text_WandlerGleich, MSGBOX_DEFAULT
	releaseall
	end

Basis_EventScript_WandlerLeer:
	msgbox Basis_Text_WandlerLeer, MSGBOX_DEFAULT
	releaseall
	end

@ ---------------------------------------------------------------- v2.8: RIEKE baut den WANDLER ein
Basis_EventScript_Rieke::
	lock
	faceplayer
	msgbox Basis_Text_Rieke1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_BASIS_RIEKE, Common_Movement_FaceUp
	waitmovement 0
	playse SE_M_ROCK_THROW
	delay 30
	playse SE_M_ROCK_THROW
	delay 20
	playse SE_PC_ON
	call Basis_EventScript_WandlerKacheln
	special DrawWholeMapView
	setflag FLAG_BASIS_WANDLER
	delay 20
	applymovement LOCALID_BASIS_RIEKE, Common_Movement_FaceDown
	waitmovement 0
	msgbox Basis_Text_Rieke2, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_BASIS_RIEKE
	setflag FLAG_BASIS_RIEKE_WEG
	fadescreen FADE_FROM_BLACK
	msgbox Basis_Text_RiekeWeg, MSGBOX_DEFAULT
	release
	end

Basis_EventScript_Simulator::
	msgbox Basis_Text_Simulator, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------- abgehörtes FUNKGERÄT
@ Je Story-Abschnitt drei Funksprüche der TIEFE; der vierte Platz ist ein Hinweis auf einen offenen
@ Vermisstenauftrag (BENNO, JORK, KAI, WIEBKE), sonst wieder der erste Spruch.
Basis_EventScript_Funk::
	lockall
	playse SE_PC_ON
	msgbox Basis_Text_FunkAn, MSGBOX_DEFAULT
	random 4
	copyvar VAR_0x8006, VAR_RESULT
	goto_if_eq VAR_0x8006, 3, Basis_EventScript_FunkHinweis
Basis_EventScript_FunkNormal:
	goto_if_ge VAR_UNUSED_0x404E, 36, Basis_EventScript_FunkD
	goto_if_ge VAR_UNUSED_0x404E, 33, Basis_EventScript_FunkC
	goto_if_ge VAR_UNUSED_0x404E, 28, Basis_EventScript_FunkB
	switch VAR_0x8006
	case 1, Basis_EventScript_FunkA2
	case 2, Basis_EventScript_FunkA3
	msgbox Basis_Text_FunkA1, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkA2:
	msgbox Basis_Text_FunkA2, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkA3:
	msgbox Basis_Text_FunkA3, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkB:
	switch VAR_0x8006
	case 1, Basis_EventScript_FunkB2
	case 2, Basis_EventScript_FunkB3
	msgbox Basis_Text_FunkB1, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkB2:
	msgbox Basis_Text_FunkB2, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkB3:
	msgbox Basis_Text_FunkB3, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkC:
	switch VAR_0x8006
	case 1, Basis_EventScript_FunkC2
	case 2, Basis_EventScript_FunkC3
	msgbox Basis_Text_FunkC1, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkC2:
	msgbox Basis_Text_FunkC2, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkC3:
	msgbox Basis_Text_FunkC3, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkD:
	switch VAR_0x8006
	case 1, Basis_EventScript_FunkD2
	case 2, Basis_EventScript_FunkD3
	msgbox Basis_Text_FunkD1, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkD2:
	msgbox Basis_Text_FunkD2, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkD3:
	msgbox Basis_Text_FunkD3, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkHinweis:
	setvar VAR_0x8006, 0
	goto_if_ge VAR_UNUSED_0x404E, 33, Basis_EventScript_FunkHinweisAkt2
	goto_if_lt VAR_AUFTRAG_JORK, 2, Basis_EventScript_FunkJork
	goto_if_lt VAR_AUFTRAG_KAI, 2, Basis_EventScript_FunkKai
	goto Basis_EventScript_FunkNormal

Basis_EventScript_FunkHinweisAkt2:
	goto_if_lt VAR_AUFTRAG_BENNO, 2, Basis_EventScript_FunkBenno
	goto_if_lt VAR_UNUSED_0x404E, 35, Basis_EventScript_FunkNormal
	goto_if_lt VAR_AUFTRAG_WIEBKE, 3, Basis_EventScript_FunkWiebke
	goto Basis_EventScript_FunkNormal

Basis_EventScript_FunkJork:
	msgbox Basis_Text_FunkJork, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkKai:
	msgbox Basis_Text_FunkKai, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkBenno:
	msgbox Basis_Text_FunkBenno, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkWiebke:
	msgbox Basis_Text_FunkWiebke, MSGBOX_DEFAULT
	goto Basis_EventScript_FunkAus

Basis_EventScript_FunkAus:
	playse SE_PC_OFF
	releaseall
	end

@ ---------------------------------------------------------------- ERMITTLUNGSWAND
Basis_EventScript_Wand::
	lockall
	msgbox Basis_Text_WandIntro, MSGBOX_DEFAULT
Basis_EventScript_WandMenue:
	message Basis_Text_WandWas
	waitmessage
	special VaterMon_Puffern   @ v2.3.15: Thema heißt KRABBY oder KINGLER
	dynmultichoice 17, 1, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, Basis_Text_ThemaTiefe, Basis_Text_ThemaProphet, Basis_Text_ThemaVater, Basis_Text_ThemaMarin, Basis_Text_ThemaKrabby, Basis_Text_MenueZurueck
	switch VAR_RESULT
	case 0, Basis_EventScript_WandTiefe
	case 1, Basis_EventScript_WandProphet
	case 2, Basis_EventScript_WandVater
	case 3, Basis_EventScript_WandMarin
	case 4, Basis_EventScript_WandKrabby
	closemessage
	releaseall
	end

Basis_EventScript_WandTiefe:
	msgbox Basis_Text_Tiefe1, MSGBOX_DEFAULT
	call_if_ge VAR_UNUSED_0x404E, 27, Basis_EventScript_Tiefe2
	call_if_ge VAR_UNUSED_0x404E, 33, Basis_EventScript_Tiefe3
	goto Basis_EventScript_WandMenue

Basis_EventScript_Tiefe2:
	msgbox Basis_Text_Tiefe2, MSGBOX_DEFAULT
	return

Basis_EventScript_Tiefe3:
	msgbox Basis_Text_Tiefe3, MSGBOX_DEFAULT
	return

Basis_EventScript_WandProphet:
	msgbox Basis_Text_Prophet1, MSGBOX_DEFAULT
	msgbox Basis_Text_Prophet2, MSGBOX_DEFAULT
	call_if_ge VAR_UNUSED_0x404E, 33, Basis_EventScript_Prophet3
	call_if_ge VAR_UNUSED_0x404E, 37, Basis_EventScript_Prophet4
	goto Basis_EventScript_WandMenue

Basis_EventScript_Prophet3:
	msgbox Basis_Text_Prophet3, MSGBOX_DEFAULT
	return

Basis_EventScript_Prophet4:
	msgbox Basis_Text_Prophet4, MSGBOX_DEFAULT
	return

Basis_EventScript_WandVater:
	msgbox Basis_Text_Vater1, MSGBOX_DEFAULT
	call_if_ge VAR_UNUSED_0x404E, 39, Basis_EventScript_Vater2
	msgbox Basis_Text_Vater3, MSGBOX_DEFAULT
	goto Basis_EventScript_WandMenue

Basis_EventScript_Vater2:
	msgbox Basis_Text_Vater2, MSGBOX_DEFAULT
	return

Basis_EventScript_WandMarin:
	msgbox Basis_Text_Marin1, MSGBOX_DEFAULT
	call_if_ge VAR_UNUSED_0x404E, 32, Basis_EventScript_Marin2
	goto Basis_EventScript_WandMenue

Basis_EventScript_Marin2:
	msgbox Basis_Text_Marin2, MSGBOX_DEFAULT
	return

Basis_EventScript_WandKrabby:
	special VaterMon_Puffern
	goto_if_eq VAR_0x8009, SPECIES_KINGLER, Basis_EventScript_WandKingler
	msgbox Basis_Text_Krabby, MSGBOX_DEFAULT
	goto Basis_EventScript_WandMenue

Basis_EventScript_WandKingler:
	msgbox Basis_Text_Kingler, MSGBOX_DEFAULT
	goto Basis_EventScript_WandMenue

@ ---------------------------------------------------------------- Texte
Basis_Text_Hammern:
	.string "Aus dem hinteren Raum hörst du\n"
	.string "Hämmern. Jemand ist da unten.$"

Basis_Text_EiMeldung:
	.string "Die Konsole der Brutsäulen\n"
	.string "piept. Ein grünes Licht\l"
	.string "blinkt: EI BEREIT.$"

Basis_Text_Saeule1:
	.string "In der Säule schwebt\n"
	.string "{STR_VAR_1}. Die Augen zu,\l"
	.string "der Atem ruhig.$"

Basis_Text_Saeule2:
	.string "In der Säule schwebt\n"
	.string "{STR_VAR_2}. Die Augen zu,\l"
	.string "der Atem ruhig.$"

Basis_Text_SaeuleLeer:
	.string "Eine Glassäule voll grüner\n"
	.string "Flüssigkeit. Sie ist leer.\p"
	.string "Blasen steigen auf. Sonst\n"
	.string "nichts.$"

Basis_Text_KonsoleWas:
	.string "BRUTSÄULEN. Was tun?$"

Basis_Text_MenueEinsetzen:
	.string "EINSETZEN$"

Basis_Text_MenueHolen:
	.string "HERAUSNEHMEN$"

Basis_Text_MenueZustand:
	.string "ZUSTAND$"

Basis_Text_MenueZurueck:
	.string "ZURÜCK$"

Basis_Text_EiDa:
	.string "In der Schale zwischen den\n"
	.string "Säulen liegt ein EI!\p"
	.string "Herausnehmen?$"

Basis_Text_EiGenommen:
	.string "{PLAYER} nimmt das EI aus\n"
	.string "der Schale.$"

Basis_Text_EiWarm:
	.string "Es ist warm. Und es klebt\n"
	.string "ein bisschen.$"

Basis_Text_EiBleibt:
	.string "Das EI bleibt in der Schale.$"

Basis_Text_EiKeinPlatz:
	.string "Dein Team ist voll. Für das\n"
	.string "EI ist kein Platz.$"

Basis_Text_EiWartet:
	.string "Erst das EI aus der Schale\n"
	.string "nehmen.$"

Basis_Text_Welches:
	.string "Welches POKéMON soll in die\n"
	.string "Säule?$"

Basis_Text_Eingesetzt:
	.string "Die Klappe schließt sich.\n"
	.string "{STR_VAR_1} gleitet in die\l"
	.string "grüne Flüssigkeit.\p"
	.string "Die Säule hält es am Leben\n"
	.string "und trainiert es, solange\l"
	.string "du unterwegs bist.$"

Basis_Text_NochEins:
	.string "Eine Säule ist noch frei.\n"
	.string "Noch ein POKéMON einsetzen?$"

Basis_Text_Voll:
	.string "Beide Säulen sind belegt.$"

Basis_Text_NurEins:
	.string "Du hast nur ein POKéMON dabei.\n"
	.string "Allein gehst du nicht raus.$"

Basis_Text_NurZweiFit:
	.string "Dann bliebe dir nur ein\n"
	.string "kampffähiges POKéMON.\p"
	.string "Zu gefährlich da draußen.$"

Basis_Text_KeinerFit:
	.string "Dann hättest du kein POKéMON\n"
	.string "mehr, das kämpfen kann.$"

Basis_Text_WelcheSaeule:
	.string "Welches POKéMON herausnehmen?$"

Basis_Text_Kosten:
	.string "{STR_VAR_1} herausnehmen?\n"
	.string "Die Säule hat Strom für\l"
	.string "{STR_VAR_2} P verbraucht.$"

Basis_Text_Geholt:
	.string "Die Flüssigkeit läuft ab.\n"
	.string "{PLAYER} holt {STR_VAR_1}\l"
	.string "aus der Säule.$"

Basis_Text_AuchDasAndere:
	.string "Das andere auch herausnehmen?$"

Basis_Text_KeinGeld:
	.string "Du hast nicht genug Geld für\n"
	.string "den Strom.$"

Basis_Text_Leer:
	.string "Beide Säulen sind leer.$"

Basis_Text_TeamVoll:
	.string "Dein Team ist voll. Mach\n"
	.string "erst Platz.$"

Basis_Text_ZustandEins:
	.string "{STR_VAR_1} schwebt in der\n"
	.string "Säule. Die Anzeige ist grün.$"

Basis_Text_ZustandZwei:
	.string "{STR_VAR_1} und {STR_VAR_2}\n"
	.string "schweben in den Säulen.$"

Basis_Text_Gewachsen:
	.string "{STR_VAR_1} ist um\n"
	.string "{STR_VAR_2} Level gewachsen.$"

Basis_Text_AnalyseWelches:
	.string "ANALYSEGERÄT. Welches POKéMON\n"
	.string "durchleuchten?$"

Basis_Text_AnalyseStrahl:
	.string "Ein grüner Strahl tastet\n"
	.string "{STR_VAR_1} ab. Zahlen laufen\l"
	.string "über den Schirm.$"

Basis_Text_AnalyseEi:
	.string "Das Gerät zeigt bei einem EI\n"
	.string "nur Rauschen.$"

Basis_Text_UmformerSockel:
	.string "Ein leerer Sockel. Lose Kabel\n"
	.string "hängen heraus.\p"
	.string "Hier fehlt ein Gerät.$"

Basis_Text_UmformerIntro:
	.string "WESENSUMFORMER. Ein Zettel von\n"
	.string "BENNO klebt daran:\p"
	.string "“5.000 P je Umformung. Für\n"
	.string "Strom und Ersatzteile. B.”$"

Basis_Text_UmformerKeinGeld:
	.string "Du hast keine 5.000 P.\n"
	.string "Das Gerät bleibt still.$"

Basis_Text_UmformerWelches:
	.string "Welches POKéMON umformen?$"

Basis_Text_UmformerWesen:
	.string "Welches Wesen soll\n"
	.string "{STR_VAR_1} bekommen?$"

Basis_Text_UmformerGleich:
	.string "{STR_VAR_1} hat dieses Wesen\n"
	.string "schon.$"

Basis_Text_UmformerEi:
	.string "Ein EI lässt sich nicht\n"
	.string "umformen.$"

Basis_Text_UmformerFrage:
	.string "{STR_VAR_1}: aus {STR_VAR_3}\n"
	.string "wird {STR_VAR_2}.\l"
	.string "Für 5.000 P umformen?$"

Basis_Text_UmformerNein:
	.string "Du lässt es, wie es ist.$"

Basis_Text_UmformerFertig:
	.string "Es knistert. Es riecht nach\n"
	.string "verbranntem Fell.\p"
	.string "{STR_VAR_1} schüttelt sich.\n"
	.string "Es ist jetzt {STR_VAR_2}.$"

Basis_Text_W00:
	.string "Robust$"
Basis_Text_W01:
	.string "Solo (+ANG -VER)$"
Basis_Text_W02:
	.string "Mutig (+ANG -INIT)$"
Basis_Text_W03:
	.string "Hart (+ANG -SP.ANG)$"
Basis_Text_W04:
	.string "Frech (+ANG -SP.VER)$"
Basis_Text_W05:
	.string "Kühn (+VER -ANG)$"
Basis_Text_W06:
	.string "Sanft$"
Basis_Text_W07:
	.string "Locker (+VER -INIT)$"
Basis_Text_W08:
	.string "Pfiffig (+VER -SP.ANG)$"
Basis_Text_W09:
	.string "Lasch (+VER -SP.VER)$"
Basis_Text_W10:
	.string "Scheu (+INIT -ANG)$"
Basis_Text_W11:
	.string "Hastig (+INIT -VER)$"
Basis_Text_W12:
	.string "Ernst$"
Basis_Text_W13:
	.string "Froh (+INIT -SP.ANG)$"
Basis_Text_W14:
	.string "Naiv (+INIT -SP.VER)$"
Basis_Text_W15:
	.string "Mäßig (+SP.ANG -ANG)$"
Basis_Text_W16:
	.string "Mild (+SP.ANG -VER)$"
Basis_Text_W17:
	.string "Ruhig (+SP.ANG -INIT)$"
Basis_Text_W18:
	.string "Zaghaft$"
Basis_Text_W19:
	.string "Hitzig (+SP.ANG -SP.VER)$"
Basis_Text_W20:
	.string "Still (+SP.VER -ANG)$"
Basis_Text_W21:
	.string "Zart (+SP.VER -VER)$"
Basis_Text_W22:
	.string "Forsch (+SP.VER -INIT)$"
Basis_Text_W23:
	.string "Sacht (+SP.VER -SP.ANG)$"
Basis_Text_W24:
	.string "Kauzig$"

Basis_Text_Benno1:
	.string "BENNO: Da bist du ja. Ich\n"
	.string "hab den Strom von HINNERKs\l"
	.string "Leitung abgezweigt.\p"
	.string "Frag lieber nicht, wo die\n"
	.string "überall hinführt.\p"
	.string "Noch eine Schraube. Pass auf.$"

Basis_Text_Benno2:
	.string "BENNO: Fertig. Der WESENS-\n"
	.string "UMFORMER.\p"
	.string "Damals im Labor haben wir\n"
	.string "damit POKéMON zahm gemacht.\l"
	.string "Oder wild. Je nachdem, wer\l"
	.string "gezahlt hat.\p"
	.string "Ein Schlag Strom, und das\n"
	.string "Wesen kippt. Tut weh. Kurz.\p"
	.string "5.000 P pro Umformung. Für\n"
	.string "Strom und Ersatzteile.\p"
	.string "Ich geh jetzt. Ich war nie\n"
	.string "hier. Wie du.$"

Basis_Text_BennoWeg:
	.string "BENNO ist gegangen. Der\n"
	.string "WESENSUMFORMER summt.$"

Basis_Text_Wandler:
	.string "Ein leerer Sockel mit losen\n"
	.string "Kabeln. Hier könnte noch ein\l"
	.string "Gerät stehen.$"

Basis_Text_WandlerIntro:
	.string "FÄHIGKEITSWANDLER. RIEKE hat\n"
	.string "mit Kreide auf das Blech\l"
	.string "geschrieben:\p"
	.string "“10.000 P je Wandlung. Auch\n"
	.string "die versteckte. Strom ist\l"
	.string "teuer. R.”$"

Basis_Text_WandlerKeinGeld:
	.string "Du hast keine 10.000 P.\n"
	.string "Der WANDLER bleibt kalt.$"

Basis_Text_WandlerWelches:
	.string "Welches POKéMON wandeln?$"

Basis_Text_WandlerWelche:
	.string "Welche FÄHIGKEIT? Die dritte\n"
	.string "ist die versteckte.$"

Basis_Text_F1:
	.string "{STR_VAR_1}$"

Basis_Text_F2:
	.string "{STR_VAR_2}$"

Basis_Text_F3:
	.string "{STR_VAR_3} (V)$"

Basis_Text_WandlerGleich:
	.string "{STR_VAR_1} hat diese\n"
	.string "FÄHIGKEIT schon.$"

Basis_Text_WandlerLeer:
	.string "Diese FÄHIGKEIT gibt es für\n"
	.string "{STR_VAR_1} nicht.$"

Basis_Text_WandlerEi:
	.string "Ein EI lässt sich nicht\n"
	.string "wandeln.$"

Basis_Text_WandlerFrage:
	.string "{STR_VAR_1}: aus {STR_VAR_3}\n"
	.string "wird {STR_VAR_2}.\l"
	.string "Für 10.000 P wandeln?$"

Basis_Text_WandlerFertig:
	.string "Der WANDLER brummt. Das Licht\n"
	.string "flackert. Dann ist es still.\p"
	.string "{STR_VAR_1} hat jetzt\n"
	.string "{STR_VAR_2}.$"

Basis_Text_Rieke1:
	.string "RIEKE: Da bist du. Schöner\n"
	.string "Keller. Riecht nach HINNERK.\p"
	.string "Der Sockel da hinten passt,\n"
	.string "als hätte er auf mich\l"
	.string "gewartet. Moment.$"

Basis_Text_Rieke2:
	.string "So. Er läuft.\p"
	.string "Der WANDLER gibt einem POKéMON\n"
	.string "eine andere FÄHIGKEIT, die es\l"
	.string "von Natur aus haben kann.\p"
	.string "Auch die versteckte. Die TIEFE\n"
	.string "hat so ihre Taucher-POKéMON\l"
	.string "gemacht. Jetzt machst du\l"
	.string "damit, was du willst.\p"
	.string "Jede Wandlung frisst Strom.\n"
	.string "10.000 P. Nicht mein Preis,\l"
	.string "der vom Zähler.\p"
	.string "Ich geh zurück ins KLOSTER.\n"
	.string "Da fragt keiner, wer ich war.$"

Basis_Text_RiekeWeg:
	.string "RIEKE ist gegangen. Der\n"
	.string "FÄHIGKEITSWANDLER summt.$"

Basis_Text_Simulator:
	.string "Ein Bündel Kabel hängt aus\n"
	.string "der Wand. Daran ist nichts\l"
	.string "angeschlossen. Noch nicht.$"

Basis_Text_FunkAn:
	.string "HINNERKs Funkgerät. Die\n"
	.string "Frequenz ist fest verlötet.\p"
	.string "Rauschen. Dann eine Stimme.$"

Basis_Text_FunkA1:
	.string "“Moor, bitte kommen. Moor?\n"
	.string "Die Ladung für Neumond fehlt.”\p"
	.string "“Moor, melden!”\p"
	.string "Niemand antwortet.$"

Basis_Text_FunkA2:
	.string "“SALZHÖFT meldet: zwölf Helme,\n"
	.string "vierzig Faden Kette. Die\l"
	.string "Kisten stehen bereit.”\p"
	.string "“Abholung wie besprochen. G.”$"

Basis_Text_FunkA3:
	.string "“Wer in FENNHUSEN fragt,\n"
	.string "kriegt keine Antwort. Klar?”\p"
	.string "“Klar. Das Meer gibt zurück.”$"

Basis_Text_FunkB1:
	.string "“Neumond. Alle Feuer aus, die\n"
	.string "wir erreichen. Das Salzwerk\l"
	.string "zuerst.”$"

Basis_Text_FunkB2:
	.string "“Der Sieder hat die Tür\n"
	.string "aufgemacht. Für ein Kind.”\p"
	.string "“Dann holen wir uns beide.”$"

Basis_Text_FunkB3:
	.string "“Moor? Seit Tagen nichts. Der\n"
	.string "Alte war doch zuverlässig.”\p"
	.string "“Vergiss den Alten.”$"

Basis_Text_FunkC1:
	.string "“Ein Funkgerät liegt noch am\n"
	.string "Gradierwerk. Scheiße.”\p"
	.string "“Dann hören die jetzt mit.”\p"
	.string "“Sollen sie. Die verstehen\n"
	.string "eh nichts.”$"

Basis_Text_FunkC2:
	.string "“Wind kommt, Wind geht.”\p"
	.string "Die Männerstimme. Sofort\n"
	.string "danach wird abgeschaltet.$"

Basis_Text_FunkC3:
	.string "“Der Lieferant aus dem Moor\n"
	.string "ist tot, sagen sie. Unfall.”\p"
	.string "“Unfall. Klar.”\p"
	.string "Ein kurzes Lachen. Dann\n"
	.string "Rauschen.$"

Basis_Text_FunkD1:
	.string "“Die Funkhexe hat ihr Feuer\n"
	.string "wieder an.”\p"
	.string "“Egal. Das Licht blinkt\n"
	.string "trotzdem weiter.”$"

Basis_Text_FunkD2:
	.string "“Dreiundvierzig. Pause.\n"
	.string "Dreiundvierzig.”\p"
	.string "Jemand zählt. Ganz ruhig.$"

Basis_Text_FunkD3:
	.string "“Ohne den Lieferanten aus dem\n"
	.string "Moor reicht die Kraft nicht.”\p"
	.string "“Dann suchen wir neue\n"
	.string "Quellen. Größere.”$"

Basis_Text_FunkJork:
	.string "“Der Sieder im Lagerhaus hält\n"
	.string "immer noch die Klappe.”\p"
	.string "“Lass ihn an der Kette. Der\n"
	.string "redet schon noch.”$"

Basis_Text_FunkKai:
	.string "“KAI steht am Becken über den\n"
	.string "Klippen Wache.”\p"
	.string "“Der Idiot glaubt immer noch,\n"
	.string "er darf irgendwann heim.”$"

Basis_Text_FunkBenno:
	.string "“Der Elektriker hat uns an\n"
	.string "der Leitung gesehen.”\p"
	.string "“Der hockt irgendwo in der\n"
	.string "WINDHEIDE, unten am Kliff.”\p"
	.string "“Lass ihn. Der Wind erledigt\n"
	.string "das für uns.”$"

Basis_Text_FunkWiebke:
	.string "“Die Neue aus der FUNKHÖHE\n"
	.string "hört gut zu. Fast zu gut.”\p"
	.string "Eine Frauenstimme lacht leise.$"

Basis_Text_WandIntro:
	.string "Deine ERMITTLUNGSWAND. Fotos,\n"
	.string "Zettel, rote Fäden.$"

Basis_Text_WandWas:
	.string "Woran denkst du?$"

Basis_Text_ThemaTiefe:
	.string "DIE TIEFE$"

Basis_Text_ThemaProphet:
	.string "DER PROPHET$"

Basis_Text_ThemaVater:
	.string "VATER$"

Basis_Text_ThemaMarin:
	.string "MARIN$"

Basis_Text_ThemaKrabby:
	.string "{STR_VAR_1}$"

Basis_Text_Tiefe1:
	.string "DIE TIEFE. Graue Kutten. Sie\n"
	.string "opfern dem Meer POKéMON und\l"
	.string "die Sachen der Toten.\p"
	.string "In der Grotte lagen Hunderte\n"
	.string "Opfergaben. Ihr Boot fuhr\l"
	.string "ohne Licht nach Norden.\p"
	.string "Im Moor ihr Versteck. Auf\n"
	.string "der Seekarte: RUNGHOLT.\l"
	.string "Und: DIE GLOCKEN.$"

Basis_Text_Tiefe2:
	.string "Im Lagerhaus von SALZHÖFT:\n"
	.string "Taucherhelme. Ketten mit\l"
	.string "Fußschellen.\p"
	.string "Ein Zettel: “Abholung bei\n"
	.string "Neumond. - G.”$"

Basis_Text_Tiefe3:
	.string "G. ist GRETE, Kommandantin.\n"
	.string "Sie glaubt nicht ans Meer.\l"
	.string "Nur an Macht.$"

Basis_Text_Prophet1:
	.string "DER PROPHET. Auf der\n"
	.string "Versammlung nur eine Stimme\l"
	.string "aus dem Nebel.\p"
	.string "Ein Gesicht hat niemand\n"
	.string "gesehen.$"

Basis_Text_Prophet2:
	.string "Im Moor: FIETEs Stimme auf\n"
	.string "Band. Die Sekte benutzt die\l"
	.string "Stimmen der Toten.$"

Basis_Text_Prophet3:
	.string "Am Gradierwerk ein Funkgerät.\n"
	.string "Eine Männerstimme: “Wind\l"
	.string "kommt, Wind geht.”\p"
	.string "MARIN kennt die Stimme. Er\n"
	.string "weiß nur nicht, woher.$"

Basis_Text_Prophet4:
	.string "ILKA: Die Stimme sendet genau\n"
	.string "in den Pausen des singenden\l"
	.string "Wassers.$"

Basis_Text_Vater1:
	.string "VATER. Das Boot kam leer\n"
	.string "zurück. Im Logbuch die\l"
	.string "letzte Position.\p"
	.string "In der Grotte lag seine Mütze.\n"
	.string "Sein POKéDEX war von KLIPP\l"
	.string "geliehen.\p"
	.string "EDDA sah in der Nacht ein\n"
	.string "grünes Licht. 43 Sekunden an,\l"
	.string "43 aus.$"

Basis_Text_Vater2:
	.string "Das grüne Licht ist ein\n"
	.string "LANTURN. Jemand auf einem\l"
	.string "Boot lässt es leuchten.$"

Basis_Text_Vater3:
	.string "Keine Leiche. Kein Grab.\n"
	.string "Du suchst weiter.$"

Basis_Text_Marin1:
	.string "MARIN. Er glaubt, die TIEFE\n"
	.string "bringt seinen Onkel HAUKE\l"
	.string "zurück.\p"
	.string "Er trägt jetzt die graue\n"
	.string "Kutte. Im Moor hat er\l"
	.string "gekämpft wie einer von denen.$"

Basis_Text_Marin2:
	.string "In SALZHÖFT wieder. Dann hat\n"
	.string "er die Stimme gehört und ist\l"
	.string "weggerannt.$"

Basis_Text_Krabby:
	.string "KRABBY. Kam allein an den\n"
	.string "Strand. Vaters KRABBY.\p"
	.string "Hier unten hat es HINNERK\n"
	.string "getötet. Ohne Befehl.\p"
	.string "LORENZEN schrieb “Unfall”.\n"
	.string "Du weißt es besser.\p"
	.string "Manchmal sieht KRABBY dich\n"
	.string "an, als würde es warten.$"

Basis_Text_Kingler:
	.string "KRABBY. Kam allein an den\n"
	.string "Strand. Vaters KRABBY.\p"
	.string "Hier unten hat es HINNERK\n"
	.string "getötet. Ohne Befehl.\p"
	.string "LORENZEN schrieb “Unfall”.\n"
	.string "Du weißt es besser.\p"
	.string "Jetzt ist es ein KINGLER.\n"
	.string "Die Kerbe ist geblieben.\p"
	.string "Manchmal sieht KINGLER dich\n"
	.string "an, als würde es warten.$"
