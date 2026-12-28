@ HALLE DER HARMONIE in LINDENHAG (v2.3.14): Prüfung des wahren Glaubens, freiwillig.
@ Layout und Drehtür-Rätsel der Arena von Baumhausen (MAP_FORTREE_CITY_GYM, unverändert).
@ Drei Stationen: STILLE (4,14), EINKLANG (10,10), GABE (1,10); Flags FLAG_UNUSED_0x1DF / 0x1E0 / 0x1E1.
@ Hüter: ERLE = TRAINER_HUMBERTO, HOLM = TRAINER_ASHLEY, TANNE = TRAINER_EDWARDO (Klassen HAINHÜTERIN/HAINHÜTER).
@ VATER EIK = TRAINER_WINONA_1 (Klasse HAINVATER) kämpft erst nach allen drei Stationen; nach dem Sieg wählt
@ der Spieler BISASAM, GECKARBOR, CHELAST oder ENDIVIE (Lv 10, givemon); FLAG_UNUSED_0x1E2 = Starter erhalten.
@ NOTE: Das Drehtür-Rätsel benutzt VAR_TEMP_0 bis VAR_TEMP_3.

FortreeCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FortreeCity_Gym_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, FortreeCity_Gym_OnWarp
	.byte 0

FortreeCity_Gym_OnTransition:
	special RotatingGate_InitPuzzle
	setflag FLAG_TEMP_HIDE_FOLLOWER @ Mitläufer versteckt, wegen der Drehtüren
	end

FortreeCity_Gym_OnWarp:
	map_script_2 VAR_TEMP_0, VAR_TEMP_0, FortreeCity_Gym_EventScript_InitRotatingGates
	.2byte 0

FortreeCity_Gym_EventScript_InitRotatingGates::
	special RotatingGate_InitPuzzleAndGraphics
	end

FortreeCity_Gym_EventScript_Figur::
	msgbox FortreeCity_Gym_Text_Figur, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------- GINSTER am Eingang
FortreeCity_Gym_EventScript_Ginster::
	lock
	faceplayer
	goto_if_set FLAG_UNUSED_0x1E2, FortreeCity_Gym_EventScript_GinsterDanach
	goto_if_unset FLAG_UNUSED_0x1DF, FortreeCity_Gym_EventScript_GinsterAnfang
	goto_if_unset FLAG_UNUSED_0x1E0, FortreeCity_Gym_EventScript_GinsterNochNicht
	goto_if_unset FLAG_UNUSED_0x1E1, FortreeCity_Gym_EventScript_GinsterNochNicht
	msgbox FortreeCity_Gym_Text_GinsterAlle, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_GinsterAnfang:
	msgbox FortreeCity_Gym_Text_GinsterAnfang, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_GinsterNochNicht:
	msgbox FortreeCity_Gym_Text_GinsterNochNicht, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_GinsterDanach:
	msgbox FortreeCity_Gym_Text_GinsterDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Station 1: STILLE
FortreeCity_Gym_EventScript_Stille::
	lock
	faceplayer
	goto_if_set FLAG_UNUSED_0x1DF, FortreeCity_Gym_EventScript_StilleDanach
	msgbox FortreeCity_Gym_Text_Stille1, MSGBOX_DEFAULT
	closemessage
	delay 60
	msgbox FortreeCity_Gym_Text_Stille2, MSGBOX_DEFAULT
	message FortreeCity_Gym_Text_StilleFrage
	waitmessage
	dynmultichoice 19, 1, FALSE, 3, 0, DYN_MULTICHOICE_CB_NONE, FortreeCity_Gym_Text_WahlMeer, FortreeCity_Gym_Text_WahlWald, FortreeCity_Gym_Text_WahlNichts
	switch VAR_RESULT
	case 0, FortreeCity_Gym_EventScript_StilleMeer
	case 1, FortreeCity_Gym_EventScript_StilleWald
	case 2, FortreeCity_Gym_EventScript_StilleNichts
	msgbox FortreeCity_Gym_Text_SpaeterWieder, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_StilleMeer:
	msgbox FortreeCity_Gym_Text_StilleMeer, MSGBOX_DEFAULT
	closemessage
	cleartrainerflag TRAINER_ALMUT
	trainerbattle_no_intro TRAINER_ALMUT, FortreeCity_Gym_Text_AlmutNiederlage
	msgbox FortreeCity_Gym_Text_StilleNachKampf, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_StilleWald:
	msgbox FortreeCity_Gym_Text_StilleWald, MSGBOX_DEFAULT
	goto FortreeCity_Gym_EventScript_StilleBestanden

FortreeCity_Gym_EventScript_StilleNichts:
	msgbox FortreeCity_Gym_Text_StilleNichts, MSGBOX_DEFAULT
FortreeCity_Gym_EventScript_StilleBestanden:
	setflag FLAG_UNUSED_0x1DF
	bufferstring STR_VAR_1, FortreeCity_Gym_Text_NameStille
	goto FortreeCity_Gym_EventScript_Bestanden

FortreeCity_Gym_EventScript_StilleDanach:
	msgbox FortreeCity_Gym_Text_StilleDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Station 2: EINKLANG
FortreeCity_Gym_EventScript_Einklang::
	lock
	faceplayer
	goto_if_set FLAG_UNUSED_0x1E0, FortreeCity_Gym_EventScript_EinklangDanach
	bufferleadmonspeciesname STR_VAR_1
	msgbox FortreeCity_Gym_Text_Einklang1, MSGBOX_DEFAULT
	specialvar VAR_RESULT, GetLeadMonFriendshipScore
	goto_if_ge VAR_RESULT, 5, FortreeCity_Gym_EventScript_EinklangSehrGut
	goto_if_ge VAR_RESULT, 3, FortreeCity_Gym_EventScript_EinklangGut
	msgbox FortreeCity_Gym_Text_EinklangNeu, MSGBOX_DEFAULT
	goto FortreeCity_Gym_EventScript_EinklangFrage

FortreeCity_Gym_EventScript_EinklangGut:
	msgbox FortreeCity_Gym_Text_EinklangGut, MSGBOX_DEFAULT
	goto FortreeCity_Gym_EventScript_EinklangFrage

FortreeCity_Gym_EventScript_EinklangSehrGut:
	msgbox FortreeCity_Gym_Text_EinklangSehrGut, MSGBOX_DEFAULT
FortreeCity_Gym_EventScript_EinklangFrage:
	message FortreeCity_Gym_Text_EinklangFrage
	waitmessage
	dynmultichoice 19, 1, FALSE, 3, 0, DYN_MULTICHOICE_CB_NONE, FortreeCity_Gym_Text_WahlFangen, FortreeCity_Gym_Text_WahlHeilen, FortreeCity_Gym_Text_WahlLiegen
	switch VAR_RESULT
	case 0, FortreeCity_Gym_EventScript_EinklangFangen
	case 1, FortreeCity_Gym_EventScript_EinklangHeilen
	case 2, FortreeCity_Gym_EventScript_EinklangLiegen
	msgbox FortreeCity_Gym_Text_SpaeterWieder, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_EinklangFangen:
	msgbox FortreeCity_Gym_Text_EinklangFangen, MSGBOX_DEFAULT
	goto FortreeCity_Gym_EventScript_EinklangKampf

FortreeCity_Gym_EventScript_EinklangLiegen:
	msgbox FortreeCity_Gym_Text_EinklangLiegen, MSGBOX_DEFAULT
FortreeCity_Gym_EventScript_EinklangKampf:
	closemessage
	cleartrainerflag TRAINER_BODO
	trainerbattle_no_intro TRAINER_BODO, FortreeCity_Gym_Text_BodoNiederlage
	msgbox FortreeCity_Gym_Text_EinklangNachKampf, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_EinklangHeilen:
	msgbox FortreeCity_Gym_Text_EinklangHeilen, MSGBOX_DEFAULT
	setflag FLAG_UNUSED_0x1E0
	bufferstring STR_VAR_1, FortreeCity_Gym_Text_NameEinklang
	goto FortreeCity_Gym_EventScript_Bestanden

FortreeCity_Gym_EventScript_EinklangDanach:
	msgbox FortreeCity_Gym_Text_EinklangDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Station 3: GABE
FortreeCity_Gym_EventScript_Gabe::
	lock
	faceplayer
	goto_if_set FLAG_UNUSED_0x1E1, FortreeCity_Gym_EventScript_GabeDanach
	msgbox FortreeCity_Gym_Text_Gabe1, MSGBOX_DEFAULT
FortreeCity_Gym_EventScript_GabeFrage:
	message FortreeCity_Gym_Text_GabeFrage
	waitmessage
	dynmultichoice 19, 1, FALSE, 3, 0, DYN_MULTICHOICE_CB_NONE, FortreeCity_Gym_Text_WahlTrank, FortreeCity_Gym_Text_WahlSalz, FortreeCity_Gym_Text_WahlPokemon
	switch VAR_RESULT
	case 0, FortreeCity_Gym_EventScript_GabeTrank
	case 1, FortreeCity_Gym_EventScript_GabeSalz
	case 2, FortreeCity_Gym_EventScript_GabePokemon
	msgbox FortreeCity_Gym_Text_SpaeterWieder, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_GabeSalz:
	msgbox FortreeCity_Gym_Text_GabeSalz, MSGBOX_DEFAULT
	goto FortreeCity_Gym_EventScript_GabeKampf

FortreeCity_Gym_EventScript_GabePokemon:
	msgbox FortreeCity_Gym_Text_GabePokemon, MSGBOX_DEFAULT
FortreeCity_Gym_EventScript_GabeKampf:
	closemessage
	cleartrainerflag TRAINER_WILMA
	trainerbattle_no_intro TRAINER_WILMA, FortreeCity_Gym_Text_WilmaNiederlage
	msgbox FortreeCity_Gym_Text_GabeNachKampf, MSGBOX_DEFAULT
	release
	end

@ Ein Trank: der billigste, den der Spieler hat (TRANK, SUPERTRANK, HYPERTRANK)
FortreeCity_Gym_EventScript_GabeTrank:
	setvar VAR_0x8004, ITEM_POTION
	checkitem ITEM_POTION
	goto_if_eq VAR_RESULT, TRUE, FortreeCity_Gym_EventScript_GabeGeben
	setvar VAR_0x8004, ITEM_SUPER_POTION
	checkitem ITEM_SUPER_POTION
	goto_if_eq VAR_RESULT, TRUE, FortreeCity_Gym_EventScript_GabeGeben
	setvar VAR_0x8004, ITEM_HYPER_POTION
	checkitem ITEM_HYPER_POTION
	goto_if_eq VAR_RESULT, TRUE, FortreeCity_Gym_EventScript_GabeGeben
	msgbox FortreeCity_Gym_Text_GabeKeinTrank, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_GabeGeben:
	removeitem VAR_0x8004
	bufferitemname STR_VAR_2, VAR_0x8004
	msgbox FortreeCity_Gym_Text_GabeGegeben, MSGBOX_DEFAULT
	setflag FLAG_UNUSED_0x1E1
	bufferstring STR_VAR_1, FortreeCity_Gym_Text_NameGabe
	goto FortreeCity_Gym_EventScript_Bestanden

FortreeCity_Gym_EventScript_GabeDanach:
	msgbox FortreeCity_Gym_Text_GabeDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Station bestanden (STR_VAR_1 = Name)
FortreeCity_Gym_EventScript_Bestanden:
	playse SE_SUCCESS
	msgbox FortreeCity_Gym_Text_Bestanden, MSGBOX_DEFAULT
	call FortreeCity_Gym_EventScript_Zaehlen
	goto_if_eq VAR_0x8005, 3, FortreeCity_Gym_EventScript_AlleDrei
	release
	end

FortreeCity_Gym_EventScript_AlleDrei:
	msgbox FortreeCity_Gym_Text_AlleDrei, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_Zaehlen:
	setvar VAR_0x8005, 0
	call_if_set FLAG_UNUSED_0x1DF, FortreeCity_Gym_EventScript_Plus
	call_if_set FLAG_UNUSED_0x1E0, FortreeCity_Gym_EventScript_Plus
	call_if_set FLAG_UNUSED_0x1E1, FortreeCity_Gym_EventScript_Plus
	return

FortreeCity_Gym_EventScript_Plus:
	addvar VAR_0x8005, 1
	return

@ ---------------------------------------------------------------- Hüter (Trainer)
FortreeCity_Gym_EventScript_Erle::
	trainerbattle_single TRAINER_HUMBERTO, FortreeCity_Gym_Text_ErleIntro, FortreeCity_Gym_Text_ErleDefeat
	goto Zufall_EventScript_HalleErle
	end

FortreeCity_Gym_EventScript_Holm::
	trainerbattle_single TRAINER_ASHLEY, FortreeCity_Gym_Text_HolmIntro, FortreeCity_Gym_Text_HolmDefeat
	goto Zufall_EventScript_HalleHolm
	end

FortreeCity_Gym_EventScript_Tanne::
	trainerbattle_single TRAINER_EDWARDO, FortreeCity_Gym_Text_TanneIntro, FortreeCity_Gym_Text_TanneDefeat
	goto Zufall_EventScript_HalleTanne
	end

@ ---------------------------------------------------------------- VATER EIK
FortreeCity_Gym_EventScript_Eik::
	lock
	faceplayer
	goto_if_defeated TRAINER_WINONA_1, FortreeCity_Gym_EventScript_EikWahl
	call FortreeCity_Gym_EventScript_Zaehlen
	goto_if_lt VAR_0x8005, 3, FortreeCity_Gym_EventScript_EikZuFrueh
	msgbox FortreeCity_Gym_Text_EikVorKampf, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_WINONA_1, FortreeCity_Gym_Text_EikDefeat
	msgbox FortreeCity_Gym_Text_EikSieg, MSGBOX_DEFAULT
	goto FortreeCity_Gym_EventScript_EikWahl2

FortreeCity_Gym_EventScript_EikZuFrueh:
	msgbox FortreeCity_Gym_Text_EikZuFrueh, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_EikWahl:
	goto_if_set FLAG_UNUSED_0x1E2, FortreeCity_Gym_EventScript_EikDanach
	msgbox FortreeCity_Gym_Text_EikNochmal, MSGBOX_DEFAULT
FortreeCity_Gym_EventScript_EikWahl2:
	message FortreeCity_Gym_Text_EikWelches
	waitmessage
	dynmultichoice 17, 1, FALSE, 5, 0, DYN_MULTICHOICE_CB_NONE, FortreeCity_Gym_Text_Bisasam, FortreeCity_Gym_Text_Geckarbor, FortreeCity_Gym_Text_Chelast, FortreeCity_Gym_Text_Endivie, FortreeCity_Gym_Text_Spaeter
	switch VAR_RESULT
	case 0, FortreeCity_Gym_EventScript_WahlBisasam
	case 1, FortreeCity_Gym_EventScript_WahlGeckarbor
	case 2, FortreeCity_Gym_EventScript_WahlChelast
	case 3, FortreeCity_Gym_EventScript_WahlEndivie
	msgbox FortreeCity_Gym_Text_EikSpaeter, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_WahlBisasam:
	setvar VAR_0x8004, SPECIES_BULBASAUR
	goto FortreeCity_Gym_EventScript_WahlZeigen
FortreeCity_Gym_EventScript_WahlGeckarbor:
	setvar VAR_0x8004, SPECIES_TREECKO
	goto FortreeCity_Gym_EventScript_WahlZeigen
FortreeCity_Gym_EventScript_WahlChelast:
	setvar VAR_0x8004, SPECIES_TURTWIG
	goto FortreeCity_Gym_EventScript_WahlZeigen
FortreeCity_Gym_EventScript_WahlEndivie:
	setvar VAR_0x8004, SPECIES_CHIKORITA
FortreeCity_Gym_EventScript_WahlZeigen:
	bufferspeciesname STR_VAR_1, VAR_0x8004
	showmonpic VAR_0x8004, 10, 3
	playmoncry VAR_0x8004, CRY_MODE_NORMAL
	msgbox FortreeCity_Gym_Text_WahlFrage, MSGBOX_YESNO
	hidemonpic
	waitmoncry
	goto_if_eq VAR_RESULT, NO, FortreeCity_Gym_EventScript_EikWahl2
	givemon VAR_0x8004, 10
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, FortreeCity_Gym_EventScript_KeinPlatz
	copyvar VAR_0x8007, VAR_RESULT
	copyvar VAR_TEMP_TRANSFERRED_SPECIES, VAR_0x8004
	setflag FLAG_UNUSED_0x1E2
	bufferspeciesname STR_VAR_1, VAR_0x8004
	playfanfare MUS_OBTAIN_ITEM
	message FortreeCity_Gym_Text_Erhalten
	waitmessage
	waitfanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FortreeCity_Gym_EventScript_OhneName
	goto_if_eq VAR_0x8007, MON_GIVEN_TO_PC, FortreeCity_Gym_EventScript_NameBox
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	goto FortreeCity_Gym_EventScript_OhneName
	end

FortreeCity_Gym_EventScript_NameBox:
	call Common_EventScript_NameReceivedBoxMon
FortreeCity_Gym_EventScript_OhneName:
	call_if_eq VAR_0x8007, MON_GIVEN_TO_PC, Common_EventScript_TransferredToPC
	msgbox FortreeCity_Gym_Text_EikAbschied, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_KeinPlatz:
	msgbox FortreeCity_Gym_Text_KeinPlatz, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_EikDanach:
	msgbox FortreeCity_Gym_Text_EikDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Texte
FortreeCity_Gym_Text_Figur:
	.string "Eine Figur aus Stein: CELEBI.\n"
	.string "Darunter eingeschnitzt:\p"
	.string "“Wer nichts nimmt,\n"
	.string "dem wird gegeben.”$"

FortreeCity_Gym_Text_GinsterAnfang:
	.string "GINSTER: Ein Kind des Salzes.\n"
	.string "In der Halle der Harmonie.\p"
	.string "Du willst die Prüfung des\n"
	.string "wahren Glaubens ablegen?\l"
	.string "So nennen es die Alten.\p"
	.string "Drei Alte warten in der Halle:\n"
	.string "die Alte der STILLE, der Alte\l"
	.string "des EINKLANGS und die Alte\l"
	.string "der GABE.\p"
	.string "Geh zu allen dreien. Danach zu\n"
	.string "VATER EIK, ganz oben.\p"
	.string "Die Türen drehen sich, wenn du\n"
	.string "dagegen gehst. Merk dir, wie.\l"
	.string "Wer sich verläuft, geht hinaus\l"
	.string "und fängt von vorn an.$"

FortreeCity_Gym_Text_GinsterNochNicht:
	.string "GINSTER: Noch nicht alle drei.\n"
	.string "Der Wald hat Zeit. Du auch.$"

FortreeCity_Gym_Text_GinsterAlle:
	.string "GINSTER: Alle drei Alten haben\n"
	.string "dich gesehen.\p"
	.string "Geh hinauf zu VATER EIK.$"

FortreeCity_Gym_Text_GinsterDanach:
	.string "GINSTER: Ein Kind des Waldes\n"
	.string "geht jetzt mit dir ans Meer.\p"
	.string "Pass gut darauf auf. Es kennt\n"
	.string "das Wasser nicht.$"

FortreeCity_Gym_Text_WahlMeer:
	.string "Das Meer$"
FortreeCity_Gym_Text_WahlWald:
	.string "Den Wald$"
FortreeCity_Gym_Text_WahlNichts:
	.string "Nichts$"
FortreeCity_Gym_Text_WahlFangen:
	.string "Fangen$"
FortreeCity_Gym_Text_WahlHeilen:
	.string "Heilen$"
FortreeCity_Gym_Text_WahlLiegen:
	.string "Liegen lassen$"
FortreeCity_Gym_Text_WahlTrank:
	.string "Einen TRANK$"
FortreeCity_Gym_Text_WahlSalz:
	.string "Salz vom Meer$"
FortreeCity_Gym_Text_WahlPokemon:
	.string "Ein POKéMON$"

FortreeCity_Gym_Text_SpaeterWieder:
	.string "Komm wieder, wenn du so weit\n"
	.string "bist.$"

FortreeCity_Gym_Text_Stille1:
	.string "ALTE: Setz dich. Sag nichts.\p"
	.string "Hör hin.$"

FortreeCity_Gym_Text_Stille2:
	.string "…\p"
	.string "……\p"
	.string "Irgendwo knackt ein Ast.\n"
	.string "Blätter reiben aneinander.\l"
	.string "Dein Herz schlägt.$"

FortreeCity_Gym_Text_StilleFrage:
	.string "ALTE: Was hast du gehört?$"

FortreeCity_Gym_Text_StilleMeer:
	.string "ALTE: Das Meer? Hier oben?\p"
	.string "…Dann trägst du es in dir.\n"
	.string "Lass hören, wie laut es ist!$"

FortreeCity_Gym_Text_StilleWald:
	.string "ALTE: Den Wald. Ja.\p"
	.string "Er redet immer. Man muss ihn\n"
	.string "nur lassen.$"

FortreeCity_Gym_Text_StilleNichts:
	.string "ALTE: Nichts. Gut.\p"
	.string "Wer nichts hört, hört alles.$"

FortreeCity_Gym_Text_StilleDanach:
	.string "ALTE: …\p"
	.string "Sie schweigt. Aber sie nickt.$"

FortreeCity_Gym_Text_Einklang1:
	.string "ALTER: Zeig mir dein POKéMON.\n"
	.string "Das, das neben dir geht.\p"
	.string "Er sieht {STR_VAR_1} lange an.$"

FortreeCity_Gym_Text_EinklangNeu:
	.string "ALTER: Ihr kennt euch noch\n"
	.string "nicht lange. Es wartet noch,\l"
	.string "ob du bleibst.$"

FortreeCity_Gym_Text_EinklangGut:
	.string "ALTER: Es mag dich. Es dreht\n"
	.string "sich nach dir um, wenn du\l"
	.string "zurückbleibst.$"

FortreeCity_Gym_Text_EinklangSehrGut:
	.string "ALTER: Ihr seid eins. Es würde\n"
	.string "für dich ins Wasser gehen.\p"
	.string "Lass es nie so weit kommen.$"

FortreeCity_Gym_Text_EinklangFrage:
	.string "ALTER: Im Wald liegt ein\n"
	.string "verletztes POKéMON. Ein\l"
	.string "wildes. Was tust du?$"

FortreeCity_Gym_Text_EinklangFangen:
	.string "ALTER: Fangen. Weil es sich\n"
	.string "nicht wehren kann?\p"
	.string "…Nein. Dann wehr du dich mal!$"

FortreeCity_Gym_Text_EinklangLiegen:
	.string "ALTER: Der Wald sorgt für die\n"
	.string "Seinen, das stimmt.\p"
	.string "Aber jetzt bist du im Wald.\n"
	.string "Mal sehen, wie du dich hältst!$"

FortreeCity_Gym_Text_EinklangHeilen:
	.string "ALTER: Ja. Und dann geht ihr\n"
	.string "ein Stück zusammen, bis es\l"
	.string "allein laufen kann.\p"
	.string "Das ist EINKLANG.$"

FortreeCity_Gym_Text_EinklangDanach:
	.string "ALTER: Geh weiter. Die Alte der\n"
	.string "GABE wartet nicht gern.$"

FortreeCity_Gym_Text_Gabe1:
	.string "ALTE: Am Meer werfen sie Dinge\n"
	.string "ins Wasser und nennen es Opfer.\p"
	.string "Hier gibt man auch. Aber\n"
	.string "anders.$"

FortreeCity_Gym_Text_GabeFrage:
	.string "ALTE: Was gibst du dem Wald?$"

FortreeCity_Gym_Text_GabeSalz:
	.string "ALTE: Salz! Nimm das weg.\p"
	.string "Wo Salz liegt, wächst nichts\n"
	.string "mehr. Nie wieder.\p"
	.string "Das treib ich dir aus!$"

FortreeCity_Gym_Text_GabePokemon:
	.string "ALTE: Ein Leben?\p"
	.string "…So reden die am Meer. Die in\n"
	.string "den grauen Kutten.\p"
	.string "Der Wald nimmt kein Leben.\n"
	.string "Aber er wehrt sich!$"

FortreeCity_Gym_Text_GabeKeinTrank:
	.string "Du hast keinen TRANK dabei.\p"
	.string "ALTE: Dann komm wieder, wenn\n"
	.string "du einen hast.$"

FortreeCity_Gym_Text_GabeGegeben:
	.string "Du legst einen {STR_VAR_2}\n"
	.string "zwischen die Wurzeln.\p"
	.string "ALTE: Etwas, das heilt. Für\n"
	.string "einen, den du nicht kennst.\p"
	.string "Das ist die GABE.$"

FortreeCity_Gym_Text_GabeDanach:
	.string "ALTE: Der TRANK ist fort. Ein\n"
	.string "verletztes Tier hat ihn\l"
	.string "gefunden. So ist es richtig.$"

FortreeCity_Gym_Text_NameStille:
	.string "STILLE$"
FortreeCity_Gym_Text_NameEinklang:
	.string "EINKLANG$"
FortreeCity_Gym_Text_NameGabe:
	.string "GABE$"

FortreeCity_Gym_Text_Bestanden:
	.string "Station {STR_VAR_1} bestanden.$"

FortreeCity_Gym_Text_AlleDrei:
	.string "Irgendwo oben knarrt eine Tür.\n"
	.string "VATER EIK erwartet dich.$"

FortreeCity_Gym_Text_ErleIntro:
	.string "ERLE: Ein Fremder in der Halle.\n"
	.string "Zeig mir, wie du kämpfst.$"

FortreeCity_Gym_Text_ErleDefeat:
	.string "Laut. Aber ehrlich.$"

FortreeCity_Gym_Text_HolmIntro:
	.string "HOLM: Halt. Erst ich, dann\n"
	.string "die STILLE.$"

FortreeCity_Gym_Text_HolmDefeat:
	.string "Der Wald ist dir gnädig.$"

FortreeCity_Gym_Text_TanneIntro:
	.string "TANNE: Du hast Salz an den\n"
	.string "Schuhen. Wisch es ab. Kämpf!$"

FortreeCity_Gym_Text_TanneDefeat:
	.string "Gut. Geh zum EINKLANG.$"

FortreeCity_Gym_Text_EikZuFrueh:
	.string "VATER EIK: Du bist zu schnell,\n"
	.string "Kind des Salzes.\p"
	.string "Drei Alte warten in dieser\n"
	.string "Halle. Noch haben dich nicht\l"
	.string "alle gesehen.$"

FortreeCity_Gym_Text_EikVorKampf:
	.string "VATER EIK: Die STILLE. Der\n"
	.string "EINKLANG. Die GABE.\p"
	.string "Lange hat keiner mehr alle\n"
	.string "drei bestanden.\p"
	.string "Unsere Ahnen kamen in einer\n"
	.string "kalten Nacht in diesen Wald.\l"
	.string "Das Meer war still.\p"
	.string "Warum, weiß keiner mehr. Nur,\n"
	.string "dass man ihm nicht trauen darf.\p"
	.string "Du kommst vom Meer. Zeig mir,\n"
	.string "ob der Wald dir trauen kann.$"

FortreeCity_Gym_Text_EikDefeat:
	.string "Die Wurzeln halten. Auch\n"
	.string "gegen die Flut.$"

FortreeCity_Gym_Text_EikSieg:
	.string "VATER EIK: Du kämpfst wie\n"
	.string "einer, der etwas sucht.\p"
	.string "Nicht für dich. Für einen,\n"
	.string "der fehlt.\p"
	.string "Der Hain gibt dir ein Kind\n"
	.string "des Waldes mit. Es soll mit\l"
	.string "dir gehen, wohin du gehst.$"

FortreeCity_Gym_Text_EikNochmal:
	.string "VATER EIK: Du bist zurück.\n"
	.string "Das Kind des Waldes wartet.$"

FortreeCity_Gym_Text_EikWelches:
	.string "Welches wählst du?$"

FortreeCity_Gym_Text_Bisasam:
	.string "BISASAM$"
FortreeCity_Gym_Text_Geckarbor:
	.string "GECKARBOR$"
FortreeCity_Gym_Text_Chelast:
	.string "CHELAST$"
FortreeCity_Gym_Text_Endivie:
	.string "ENDIVIE$"
FortreeCity_Gym_Text_Spaeter:
	.string "Später$"

FortreeCity_Gym_Text_WahlFrage:
	.string "VATER EIK: {STR_VAR_1}.\n"
	.string "Willst du es mitnehmen?$"

FortreeCity_Gym_Text_EikSpaeter:
	.string "VATER EIK: Lass dir Zeit. Der\n"
	.string "Wald läuft nicht weg.$"

FortreeCity_Gym_Text_Erhalten:
	.string "{PLAYER} erhält {STR_VAR_1}!$"

FortreeCity_Gym_Text_KeinPlatz:
	.string "VATER EIK: Du trägst zu viele\n"
	.string "bei dir. Auch im Kasten ist\l"
	.string "kein Platz mehr.\p"
	.string "Komm wieder, wenn eins von\n"
	.string "ihnen frei ist.$"

FortreeCity_Gym_Text_EikAbschied:
	.string "VATER EIK: Geh jetzt.\p"
	.string "Und wenn das Meer wieder kalt\n"
	.string "und still wird, denk an das\l"
	.string "Lied unserer Kinder.\p"
	.string "Geh in die Bäume.$"

FortreeCity_Gym_Text_EikDanach:
	.string "VATER EIK: Der Wald vergisst\n"
	.string "nichts. Nur wir vergessen.\p"
	.string "Pass auf dein Kind des Waldes\n"
	.string "auf. Und auf dich.$"

@ Stille Kueste (28.12.2026, Wunsch des Nutzers): falsche Antwort -> Kampf gegen die ALTE / den ALTEN
@ (ALMUT = TRAINER_DAISUKE, BODO = TRAINER_HEIDI, WILMA = TRAINER_BEAU, Klasse ÄLTESTE; bei jeder
@ falschen Antwort neu, die Station bleibt offen)
FortreeCity_Gym_Text_AlmutNiederlage:
	.string "Still. Jetzt ist es still.$"

FortreeCity_Gym_Text_StilleNachKampf:
	.string "ALTE: Hörst du? Jetzt ist es\n"
	.string "leiser in dir.\p"
	.string "Setz dich wieder zu mir und\n"
	.string "hör noch einmal hin.$"

FortreeCity_Gym_Text_BodoNiederlage:
	.string "Gut. Ihr zwei haltet\n"
	.string "zusammen.$"

FortreeCity_Gym_Text_EinklangNachKampf:
	.string "ALTER: Kämpfen kannst du.\n"
	.string "Das war nicht die Frage.\p"
	.string "Denk noch einmal nach. Dann\n"
	.string "frag ich dich wieder.$"

FortreeCity_Gym_Text_WilmaNiederlage:
	.string "Na schön. Du gibst nicht auf.\n"
	.string "Das ist auch eine Gabe.$"

FortreeCity_Gym_Text_GabeNachKampf:
	.string "ALTE: Geh, und denk darüber\n"
	.string "nach. Dann frag mich noch\l"
	.string "einmal.$"
