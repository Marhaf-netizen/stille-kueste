#!/usr/bin/env python3
"""Aufräumen: übrige englische Menü- und Systemtexte in src/strings.c auf Deutsch.

Ersetzt den Inhalt von `const u8 NAME[] = _("...");` für alle Namen in T. Nur Texte, die in der
Demo vorkommen können (Menüs, Beutel, Team, Bericht, Trainerpass, Laden, PC, Pokédex, Items).
usage: tr_ui.py ROOT
"""
import re, sys
root = sys.argv[1]

T = {
    # Trainerpass, Speichern, allgemeine Wörter
    'gText_Player': 'SPIELER', 'gText_Pokedex': 'POKéDEX', 'gText_Time': 'ZEIT', 'gText_Badges': 'ORDEN',
    'gText_AButton': 'A-Knopf', 'gText_BButton': 'B-Knopf', 'gText_RButton': 'R-Knopf', 'gText_LButton': 'L-Knopf',
    'gText_ControlPad': '+ Steuerkreuz', 'gText_LButtonRButton': 'L-Knopf  R-Knopf', 'gText_Controls': 'STEUERUNG',
    'gText_PickOk': '{DPAD_UPDOWN}WÄHLEN {A_BUTTON}OK',
    'gText_PickNextCancel': '{DPAD_UPDOWN}WÄHLEN {A_BUTTON}WEITER {B_BUTTON}ZURÜCK',
    'gText_PickCancel': '{DPAD_UPDOWN}WÄHLEN {A_BUTTON}{B_BUTTON}ZURÜCK',
    'gText_AButtonExit': '{A_BUTTON}ENDE', 'gText_PickOKExit': '{DPAD_UPDOWN}WÄHLEN {A_BUTTON}OK {B_BUTTON}ENDE',
    'gText_CryOf': 'RUF VON', 'gText_SizeComparedTo': 'GRÖSSE IM VERGLEICH ZU ',
    'gText_Number': 'Nr. ', 'gText_Level': 'Lv. ', 'gText_IdNumberSlash': 'ID-Nr. /', 'gText_Name': 'NAME',
    'gText_IDNumber': 'ID-Nr.', 'gText_ConfirmStarterChoice': 'Möchtest du dieses POKéMON?',
    'gText_FlyToWhere': 'Wohin fliegen?', 'gMenuText_Confirm': 'OK', 'gText_None': 'KEINS',
    'gText_GoBackPrevMenu': 'Zurück zum\nvorigen Menü.', 'gText_WhatWouldYouLike': 'Was möchtest du tun?',
    'gText_Var1IsSelected': '{STR_VAR_1}\nist gewählt.', 'gText_NoPokemon': 'Hier ist\nkein POKéMON.',
    'gText_MoveVar1Where': 'Wohin mit\n{STR_VAR_1}?', 'gText_Var1CantBeHeld': '{STR_VAR_1} kann nicht getragen werden.',
    'gText_TossHowManyVar1s': 'Wie viele\n{STR_VAR_1} wegwerfen?',
    'gText_ThrewAwayVar2Var1s': '{STR_VAR_2}× {STR_VAR_1}\nweggeworfen.',
    'gText_ConfirmTossItems': 'Wirklich {STR_VAR_2}×\n{STR_VAR_1}\nwegwerfen?',
    'gText_DadsAdvice': 'Vaters Rat fällt dir ein…\n{PLAYER}, alles zu seiner\lZeit!{PAUSE_UNTIL_PRESS}',
    'gText_PlayerUsedVar2': '{PLAYER} setzt\n{STR_VAR_2} ein.{PAUSE_UNTIL_PRESS}',
    'gText_RepelEffectsLingered': 'Aber SCHUTZ wirkt\nnoch.{PAUSE_UNTIL_PRESS}',
    'gText_LureEffectsLingered': 'Aber der Lockstoff wirkt\nnoch.{PAUSE_UNTIL_PRESS}',
    'gText_BoxFull': 'Die BOX ist voll.{PAUSE_UNTIL_PRESS}',
    'gText_TheField': 'zum Feld', 'gText_TheBattle': 'zum Kampf', 'gText_ThePokemonList': 'zur POKéMON-LISTE',
    'gText_TheShop': 'zum Laden', 'gText_ThePC': 'zum PC', 'gText_ReturnToVar1': 'Zurück\n{STR_VAR_1}.',
    'gText_HP3': 'KP', 'gText_SpAtk3': 'SP. ANG', 'gText_SpDef3': 'SP. VER',
    # Team-Menü und Items
    'gText_WontHaveEffect': 'Das hat keine Wirkung.{PAUSE_UNTIL_PRESS}',
    'gText_NextFusionMon': 'Mit welchem {PKMN} fusionieren?',
    'gText_CantBeUsedOnPkmn': 'Das kann bei diesem\nPOKéMON nicht genutzt werden.{PAUSE_UNTIL_PRESS}',
    'gText_PkmnCantSwitchOut': '{STR_VAR_1} kann nicht\nausgewechselt werden!{PAUSE_UNTIL_PRESS}',
    'gText_PkmnAlreadyInBattle': '{STR_VAR_1} kämpft\nbereits!{PAUSE_UNTIL_PRESS}',
    'gText_PkmnAlreadySelected': '{STR_VAR_1} ist schon\ngewählt.{PAUSE_UNTIL_PRESS}',
    'gText_PkmnHasNoEnergy': '{STR_VAR_1} hat keine Kraft\nmehr zum Kämpfen!{PAUSE_UNTIL_PRESS}',
    'gText_EggCantBattle': 'Ein EI kann nicht kämpfen!{PAUSE_UNTIL_PRESS}',
    'gText_CantUseUntilNewBadge': 'Das geht erst mit einem\nneuen ORDEN.{PAUSE_UNTIL_PRESS}',
    'gText_NoMoreThanVar1Pkmn': 'Höchstens {STR_VAR_1} POKéMON\ndürfen teilnehmen.{PAUSE_UNTIL_PRESS}',
    'gText_PkmnNotHolding': '{STR_VAR_1} trägt\nnichts.{PAUSE_UNTIL_PRESS}',
    'gText_ReceivedItemFromPkmn': '{STR_VAR_2} von\n{STR_VAR_1} erhalten.{PAUSE_UNTIL_PRESS}',
    'gText_BagFullCouldNotRemoveItem': 'Der BEUTEL ist voll. Das Item\nbleibt beim POKéMON.{PAUSE_UNTIL_PRESS}',
    'gText_PkmnLearnedMove3': '{STR_VAR_1} erlernt\n{STR_VAR_2}!',
    'gText_PkmnLearnedMove4': '{STR_VAR_1} erlernt\n{STR_VAR_2}!{PAUSE_UNTIL_PRESS}',
    'gText_StopLearningMove2': '{STR_VAR_2}\nnicht erlernen?',
    'gText_MoveNotLearned': '{STR_VAR_1} hat\n{STR_VAR_2} nicht erlernt.{PAUSE_UNTIL_PRESS}',
    'gText_WhichMoveToForget': 'Welche Attacke vergessen?{PAUSE_UNTIL_PRESS}',
    'gText_PkmnAlreadyKnows': '{STR_VAR_1} kennt\n{STR_VAR_2} schon.{PAUSE_UNTIL_PRESS}',
    'gText_PkmnWokeUp2': '{STR_VAR_1} ist aufgewacht.{PAUSE_UNTIL_PRESS}',
    'gText_PkmnRegainhedHealth': '{STR_VAR_1} ist wieder fit.{PAUSE_UNTIL_PRESS}',
    'gText_PkmnBecameHealthy': '{STR_VAR_1} ist geheilt.{PAUSE_UNTIL_PRESS}',
    'gText_MovesPPIncreased': 'Die AP von {STR_VAR_1}\nsind gestiegen.{PAUSE_UNTIL_PRESS}',
    'gText_PkmnSnappedOutOfConfusion': '{STR_VAR_1} ist nicht mehr\nverwirrt.{PAUSE_UNTIL_PRESS}',
    'gText_PkmnGotOverInfatuation': '{STR_VAR_1} ist nicht mehr\nverliebt.{PAUSE_UNTIL_PRESS}',
    'gText_PkmnTransformed': '{STR_VAR_1} hat sich verwandelt!{PAUSE_UNTIL_PRESS}',
    'gText_ThrowAwayItem': '{STR_VAR_1}\nwegwerfen?',
    'gText_ItemThrownAway': '{STR_VAR_1}\nwurde weggeworfen.{PAUSE_UNTIL_PRESS}',
    'gText_TeachWhichPokemon2': 'Welches POKéMON lernt es?', 'gText_MoveToWhere': 'Wohin damit?',
    'gText_TeachWhichPokemon': 'Welches POKéMON lernt es?', 'gText_UseOnWhichPokemon': 'Bei welchem POKéMON?',
    'gText_GiveToWhichPokemon': 'Welchem POKéMON geben?', 'gText_DoWhatWithPokemon': 'Was tun mit dem POKéMON?',
    'gText_NothingToCut': 'Hier gibt es nichts zu zerschneiden.',
    'gText_CantSurfHere': 'Hier kannst du nicht surfen.', 'gText_AlreadySurfing': 'Du surfst schon.',
    'gText_CantUseHere': 'Das geht hier nicht.', 'gText_RestoreWhichMove': 'Welche Attacke auffüllen?',
    'gText_BoostPP': 'AP welcher Attacke erhöhen?', 'gText_DoWhatWithItem': 'Was tun mit dem Item?',
    'gText_NoPokemonForBattle': 'Kein POKéMON kampfbereit!', 'gText_NotEnoughHp': 'Nicht genug KP…',
    'gText_PokemonAreNeeded': '{STR_VAR_1} POKéMON werden gebraucht.',
    'gText_PokemonCantBeSame': 'Nicht zweimal dasselbe POKéMON.',
    'gText_NoIdenticalHoldItems': 'Keine gleichen Items tragen.',
    'gText_CurrentIsTooFast': 'Die Strömung ist zu stark!',
    'gText_ChoosePokemonCancel': 'POKéMON wählen oder ZURÜCK.',
    'gText_ChoosePokemonConfirm': 'POKéMON wählen und bestätigen.',
    'gText_SendWhichMonToPC': 'Welches POKéMON zum PC?', 'gText_MoveItemWhere': 'Wohin mit dem Item?',
    'gText_XsYAnd': '{STR_VAR_1}: {STR_VAR_2} und\n', 'gText_EnjoyCycling': 'Viel Spaß beim Radeln!',
    'gText_InUseAlready_PM': 'Das ist schon in Gebrauch.',
    'gText_AlreadyHoldingOne': '{STR_VAR_1} trägt schon\n{STR_VAR_2}.',
    'gText_NoUse': 'Keine Wirkung.', 'gText_Able': 'GEHT', 'gText_Able2': 'GEHT', 'gText_NotAble': 'GEHT NICHT',
    'gText_Able3': 'GEHT!', 'gText_NotAble2': 'GEHT NICHT!', 'gText_Learned': 'GELERNT', 'gText_Have': 'HAT',
    'gText_DontHave': 'HAT NICHT', 'gText_First_PM': 'ERSTES', 'gText_Second_PM': 'ZWEITES', 'gText_Third_PM': 'DRITTES',
    'gText_Fourth': 'VIERTES', 'gText_Fifth': 'FÜNFTES',
    'gText_PkmnCantParticipate': 'Dieses POKéMON darf nicht\nmitmachen.{PAUSE_UNTIL_PRESS}',
    'gText_CancelBattle': 'Kampf abbrechen?',
    'gText_EscapeFromHere': 'Von hier fliehen und\nnach {STR_VAR_1} zurück?',
    'gText_ReturnToHealingSpot': 'Zum letzten Heilort\nin {STR_VAR_1} zurück?',
    'gText_OnlyPkmnForBattle': 'Das ist dein einziges\nkampfbereites POKéMON.',
    'gText_ThatIsntAnEgg': 'Das ist kein EI.', 'gText_Register': 'REGISTR.',
    'gText_YourPartysFull': 'Dein Team ist voll!{PAUSE_UNTIL_PRESS}', 'gText_InParty': 'IM TEAM',
    'gText_BagIsFull': 'Der BEUTEL ist voll.{PAUSE_UNTIL_PRESS}',
    'gText_NoItems': 'Keine Items vorhanden.{PAUSE_UNTIL_PRESS}',
    # Bericht (Statuswerte)
    'gText_Attack3': 'ANGRIFF', 'gText_Defense3': 'VERT.', 'gText_SpAtk4': 'SP. ANG', 'gText_SpDef4': 'SP. VER',
    'gText_Speed2': 'INIT.', 'gText_HP4': 'KP', 'gText_OTSlash': 'OT/', 'gText_TypeSlash': 'TYP/',
    'gText_Power': 'STÄRKE', 'gText_Accuracy2': 'GENAUIGK.', 'gText_Status': 'STATUS', 'gText_NextLv': 'NÄCHSTES LV.',
    'gText_Events': 'EREIGNISSE', 'gText_PkmnInfo': 'POKéMON-INFO', 'gText_PkmnSkills': 'FÄHIGKEITEN',
    'gText_BattleMoves': 'ATTACKEN', 'gText_Info': 'INFO',
    'gText_EggWillTakeALongTime': 'Bis dieses EI schlüpft,\ndauert es noch lange.',
    'gText_EggWillTakeSomeTime': 'Was wohl schlüpfen wird?\nEs dauert noch etwas.',
    'gText_EggWillHatchSoon': 'Es bewegt sich ab und zu.\nBald schlüpft es.',
    'gText_EggAboutToHatch': 'Es macht Geräusche.\nGleich schlüpft es!',
    'gText_HMMovesCantBeForgotten2': 'VM-Attacken kann man\njetzt nicht vergessen.',
    'gText_MaxHP': 'MAX. KP', 'gText_Attack': 'ANGRIFF', 'gText_Defense': 'VERT.', 'gText_Speed': 'INIT.',
    'gText_SpAtk': 'SP. ANG', 'gText_SpDef': 'SP. VER',
    # PC
    'gText_SomeonesPC': 'PC VON JEMANDEM', 'gText_PlayersPC': 'PC VON {PLAYER}', 'gText_LogOff': 'AUSLOGGEN',
    'gText_LanettesPC': 'PC VON LANETTE', 'gText_BillsPc': 'PC VON BILL',
    'gText_PokemonCenter': 'POKéMON-CENTER', 'gText_Dad': 'VATER', 'gText_Mom': 'MUTTER',
    'gText_Information': 'INFORMATION',
    # Trainerpass
    'gText_TrainerCardName': 'NAME: ', 'gText_TrainerCardIDNo': 'ID-Nr.', 'gText_TrainerCardMoney': 'GELD',
    'gText_TrainerCardPokedex': 'POKéDEX', 'gText_TrainerCardTime': 'ZEIT', 'gText_Var1sTrainerCard': 'TRAINERPASS VON {STR_VAR_1}',
    # Speichern und Uhr
    'gText_SaveFailedCheckingBackup': 'Speichern fehlgeschlagen. Prüfe den\nSicherungsspeicher… Bitte warten.\n{COLOR RED}“Dauer: etwa 1 Minute”',
    'gText_CheckCompleted': 'Prüfung beendet.\nSpeichere erneut.\nBitte warten.',
    'gText_SaveCompletePressA': 'Gespeichert.\n{COLOR RED}“Bitte A-Knopf drücken.”',
    'gText_SaveCompleted': 'Gespeichert.', 'gText_SaveFailed': 'Speichern fehlgeschlagen…',
    'gText_DataWillBeSaved': 'Daten werden gespeichert.\nBitte warten.',
    'gText_SaveCompletedPressA': 'Gespeichert.\nBitte A-Knopf drücken.',
    'gText_ClearAllSaveData': 'Alle Spielstände löschen?', 'gText_ClearingData': 'Daten werden gelöscht…\nBitte warten.',
    'gText_IsThisTheCorrectTime': 'Stimmt diese Uhrzeit?', 'gText_Confirm3': 'OK',
    # Pokédex, Startmenü
    'gText_DexHoenn': 'REGION', 'gText_DexNational': 'NATIONAL', 'gText_Hoenn': 'REGION', 'gText_Kanto': 'KANTO',
    'gText_MenuPokedex': 'POKéDEX', 'gText_MenuPokemon': 'POKéMON', 'gText_MenuRetire': 'AUFGEBEN', 'gText_MenuRest': 'PAUSE',
    'gText_Summary': 'BERICHT', 'gText_Summary2': 'BERICHT', 'gText_Deselect': 'ABWÄHLEN',
    'gText_ExpShareOn': 'EP-TEILER ist jetzt an.{PAUSE_UNTIL_PRESS}', 'gText_ExpShareOff': 'EP-TEILER ist jetzt aus.{PAUSE_UNTIL_PRESS}',
    'gText_HatchedFromEgg': '{STR_VAR_1} ist aus dem EI geschlüpft!',
    'gText_NicknameHatchPrompt': 'Möchtest du dem geschlüpften\n{STR_VAR_1} einen Spitznamen geben?',
    'gText_TeachWhichMoveToPkmn': 'Welche {STR_VAR_3} soll\n{STR_VAR_1} lernen?',
    'gText_MoveRelearnerTeachMoveConfirm': '{STR_VAR_2} lernen?',
    'gText_MoveRelearnerPkmnLearnedMove': '{STR_VAR_1} erlernt\n{STR_VAR_2}!',
    'gText_MoveRelearnerStopTryingToTeachMove': '{STR_VAR_2}\nnicht erlernen?',
    'gText_MoveRelearnerPkmnForgotMoveAndLearnedNew': '{STR_VAR_1} hat {STR_VAR_3} vergessen.\pUnd…\p{STR_VAR_1} erlernt {STR_VAR_2}.',
    'gText_MoveRelearnedPkmnDidNotLearnMove': '{STR_VAR_1} hat\n{STR_VAR_2} nicht erlernt.',
    'gText_MoveRelearnerWhichMoveToForget': 'Welche Attacke soll\nvergessen werden?\p',
    'gText_MoveRelearnerBattleMoves': 'ATTACKEN', 'gText_MoveRelearnerType': 'TYP/', 'gText_MoveRelearnerPower': 'STÄRKE/',
    'gText_MoveRelearnerAccuracy': 'GENAUIGK./',
    'gText_Give': 'Geben', 'gText_NoNeed': 'Nicht nötig', 'gText_Upper': 'GROSS', 'gText_Lower': 'klein',
    'gText_Others': 'ANDERE', 'gText_Symbols': 'ZEICHEN', 'gText_Ok2': 'OK', 'gText_DelAll': 'ALLES LÖ.',
}

# Texte mit mehreren Zeilen, die im Original länger sind (exakt nach Originaltext ersetzt)
LANG = {
    'gText_PkmnAlreadyHoldingItemSwitch': '{STR_VAR_1} trägt schon\n{STR_VAR_2}.\pSollen die Items getauscht\nwerden?',
    'gText_PkmnCantLearnMove': '{STR_VAR_1} und {STR_VAR_2}\npassen nicht zusammen.\p{STR_VAR_2} kann nicht\nerlernt werden.{PAUSE_UNTIL_PRESS}',
    'gText_PkmnNeedsToReplaceMove': '{STR_VAR_1} möchte\n{STR_VAR_2} erlernen.\pAber {STR_VAR_1} kennt\nschon vier Attacken.\pSoll eine Attacke für\n{STR_VAR_2} vergessen werden?',
    'gText_12PoofForgotMove': '1, {PAUSE 15}2 und{PAUSE 15}… {PAUSE 15}… {PAUSE 15}… {PAUSE 15}{PLAY_SE SE_BALL_BOUNCE_1}Schwupp!\p{STR_VAR_1} hat\n{STR_VAR_2} vergessen.\pUnd…{PAUSE_UNTIL_PRESS}',
    'gText_XNatureMetAtYZ': 'Wesen: {DYNAMIC 0}{DYNAMIC 2}{DYNAMIC 1}{DYNAMIC 5},\ngetroffen mit {LV_2}{DYNAMIC 0}{DYNAMIC 3}{DYNAMIC 1},\n{DYNAMIC 0}{DYNAMIC 4}{DYNAMIC 1}.',
    'gText_XNatureHatchedAtYZ': 'Wesen: {DYNAMIC 0}{DYNAMIC 2}{DYNAMIC 1}{DYNAMIC 5},\ngeschlüpft mit {LV_2}{DYNAMIC 0}{DYNAMIC 3}{DYNAMIC 1},\n{DYNAMIC 0}{DYNAMIC 4}{DYNAMIC 1}.',
    'gText_XNature': 'Wesen: {DYNAMIC 0}{DYNAMIC 2}{DYNAMIC 1}{DYNAMIC 5}',
    'gText_MoveRelearnerPkmnTryingToLearnMove': '{STR_VAR_1} möchte\n{STR_VAR_2} erlernen.\pAber {STR_VAR_1} kennt\nschon vier Attacken.\pSoll eine Attacke für\n{STR_VAR_2} vergessen werden?',
    'gText_MoveRelearnerGiveUp': 'Aufgeben, {STR_VAR_1} eine\nneue Attacke beizubringen?',
    'gText_MoveRelearnerStop': 'Keine neuen Attacken für\n{STR_VAR_1} lernen?',
}

p = root + '/src/strings.c'; s = open(p).read()
fehlt = []
for name, de in {**T, **LANG}.items():
    pat = re.compile(r'(const u8 ' + re.escape(name) + r'\[\]\s*=\s*_\()"(?:[^"\\]|\\.)*"(\);)')
    m = pat.search(s)
    if not m: fehlt.append(name); continue
    s = s[:m.start()] + m.group(1) + '"' + de.replace('"', '\\"').replace('\n', '\\n').replace('\p', '\\p').replace('\l', '\\l') + '"' + m.group(2) + s[m.end():]
s = s.replace('_("{STR_VAR_1} fainted…\\p\\n")', '_("{STR_VAR_1} ist besiegt…\\p\\n")')
s = s.replace('_("{STR_VAR_1} survived the poisoning.\\nThe poison faded away!\\p")', '_("{STR_VAR_1} hat die Vergiftung\\nüberstanden!\\p")')
open(p, 'w').write(s)
print(len(T) + len(LANG) - len(fehlt), 'ersetzt; nicht gefunden:', fehlt)
