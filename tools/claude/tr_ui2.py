#!/usr/bin/env python3
"""Aufräumen: englische Texte direkt in den Quelldateien (PC-Lagerung, Beutel, Team, Bericht,
Pokédex, Optionen, Items benutzen). Ersetzt exakte Zeichenketten in _("…") und COMPOUND_STRING("…").
usage: tr_ui2.py ROOT
"""
import re, sys
root = sys.argv[1]
DATEIEN = 'pokemon_storage_system.c party_menu.c item_menu.c player_pc.c pokemon_summary_screen.c pokedex.c item_use.c ' \
          'pokedex_area_screen.c option_menu.c naming_screen.c data/party_menu.h battle_controller_player.c'.split()
T = {
    # PC-Lagerung
    'There is just one POKéMON with you.': 'Du hast nur ein POKéMON dabei.', 'Your party is full!': 'Dein Team ist voll!',
    'BOX': 'BOX', 'WITHDRAW POKéMON': 'POKéMON HOLEN', 'Move POKéMON stored in BOXES to\\nyour party.': 'POKéMON aus den BOXEN ins\\nTeam holen.',
    'DEPOSIT POKéMON': 'POKéMON ABLEGEN', 'Store POKéMON in your party in BOXES.': 'POKéMON aus dem Team in BOXEN ablegen.',
    'MOVE POKéMON': 'POKéMON BEWEGEN', 'Organize the POKéMON in BOXES and\\nin your party.': 'POKéMON in BOXEN und Team\\nordnen.',
    'MOVE ITEMS': 'ITEMS BEWEGEN', 'Move items held by any POKéMON\\nin a BOX or your party.': 'Getragene Items in BOXEN und\\nTeam umräumen.',
    'SEE YA!': 'TSCHÜSS!', 'Return to the previous menu.': 'Zurück zum vorigen Menü.',
    '{DYNAMIC 0} is selected.': '{DYNAMIC 0} ist gewählt.', 'Exit from the BOX?': 'BOX verlassen?',
    'What do you want to do?': 'Was möchtest du tun?', 'Please pick a theme.': 'Wähle ein Thema.',
    'Pick the wallpaper.': 'Wähle ein Hintergrundbild.', 'Jump to which BOX?': 'Zu welcher BOX?',
    'Deposit in which BOX?': 'In welche BOX ablegen?', '{DYNAMIC 0} was deposited.': '{DYNAMIC 0} wurde abgelegt.',
    'The BOX is full.': 'Die BOX ist voll.', 'Release this POKéMON?': 'Dieses POKéMON freilassen?',
    '{DYNAMIC 0} was released.': '{DYNAMIC 0} wurde freigelassen.', 'Bye-bye, {DYNAMIC 0}!': 'Leb wohl, {DYNAMIC 0}!',
    'Mark your POKéMON.': 'POKéMON markieren.', "That's your last POKéMON!": 'Das ist dein letztes POKéMON!',
    "You're holding a POKéMON!": 'Du hältst ein POKéMON!', 'Which one will you take?': 'Welches nimmst du?',
    "You can't release an EGG.": 'Ein EI kann man nicht freilassen.', "Can't release a fused POKéMON.": 'Fusionierte POKéMON bleiben.',
    'Continue BOX operations?': 'Weiter in der BOX?', '{DYNAMIC 0} came back!': '{DYNAMIC 0} ist zurückgekommen!',
    'Was it worried about you?': 'Hat es sich Sorgen gemacht?', 'Please remove the MAIL.': 'Bitte erst den BRIEF abnehmen.',
    'GIVE to a POKéMON?': 'Einem POKéMON geben?', 'Placed item in the BAG.': 'Item in den BEUTEL gelegt.',
    'The BAG is full.': 'Der BEUTEL ist voll.', 'Put this item in the BAG?': 'Item in den BEUTEL legen?',
    '{DYNAMIC 0} is now held.': '{DYNAMIC 0} wird jetzt getragen.', 'Changed to {DYNAMIC 0}.': 'Getauscht gegen {DYNAMIC 0}.',
    "MAIL can't be stored!": 'BRIEFE kann man nicht ablegen!',
    'GIVE': 'GEBEN', 'CANCEL': 'ZURÜCK', 'STORE': 'ABLEGEN', 'WITHDRAW': 'HOLEN', 'MOVE': 'BEWEGEN', 'SHIFT': 'TAUSCHEN',
    'PLACE': 'SETZEN', 'SUMMARY': 'BERICHT', 'RELEASE': 'FREILASSEN', 'MARK': 'MARKIEREN', 'JUMP': 'SPRINGEN',
    'WALLPAPER': 'HINTERGRUND', 'NAME': 'NAME', 'TAKE': 'NEHMEN', 'SWITCH': 'TAUSCH', 'BAG': 'BEUTEL', 'INFO': 'INFO',
    'SCENERY 1': 'LANDSCHAFT 1', 'SCENERY 2': 'LANDSCHAFT 2', 'SCENERY 3': 'LANDSCHAFT 3', 'ETCETERA': 'SONSTIGES',
    'FRIENDS': 'FREUNDE', 'FOREST': 'WALD', 'CITY': 'STADT', 'DESERT': 'WÜSTE', 'SAVANNA': 'SAVANNE', 'CRAG': 'FELS',
    'VOLCANO': 'VULKAN', 'SNOW': 'SCHNEE', 'CAVE': 'HÖHLE', 'BEACH': 'STRAND', 'SEAFLOOR': 'MEERESGRUND', 'RIVER': 'FLUSS',
    'SKY': 'HIMMEL', 'POLKA-DOT': 'PUNKTE', 'POKéCENTER': 'POKéCENTER', 'MACHINE': 'MASCHINE', 'SIMPLE': 'SCHLICHT',
    'SELECT': 'WÄHLEN',
    # Team
    "Would you like to change {STR_VAR_1}'s\\nability to {STR_VAR_2}?": 'Soll {STR_VAR_1} die Fähigkeit\\n{STR_VAR_2} bekommen?',
    "{STR_VAR_1}'s ability became\\n{STR_VAR_2}!{PAUSE_UNTIL_PRESS}": '{STR_VAR_1} hat jetzt die Fähigkeit\\n{STR_VAR_2}!{PAUSE_UNTIL_PRESS}',
    "{STR_VAR_1}'s base points\\nwere all reset to zero!{PAUSE_UNTIL_PRESS}": 'Die Fleißpunkte von {STR_VAR_1}\\nsind wieder null!{PAUSE_UNTIL_PRESS}',
    "Cannot send that mon to the box,\\nbecause it knows a HM move.{PAUSE_UNTIL_PRESS}": 'Es kennt eine VM und kann nicht\\nin die BOX.{PAUSE_UNTIL_PRESS}',
    "Cannot send a mon that doesn't\\nbelong to you to the box.{PAUSE_UNTIL_PRESS}": 'Fremde POKéMON können nicht\\nin die BOX.{PAUSE_UNTIL_PRESS}',
    "It might affect {STR_VAR_1}'s stats.\\nAre you sure you want to use it?": 'Das kann die Werte von {STR_VAR_1}\\nändern. Wirklich benutzen?',
    "{STR_VAR_1}'s stats may have changed due\\nto the effects of the {STR_VAR_2}!{PAUSE_UNTIL_PRESS}": 'Die Werte von {STR_VAR_1} haben sich\\ndurch {STR_VAR_2} vielleicht geändert!{PAUSE_UNTIL_PRESS}',
    "{STR_VAR_1}'s {STR_VAR_2}\\lwere swapped!{PAUSE_UNTIL_PRESS}": '{STR_VAR_1}: {STR_VAR_2}\\lgetauscht!{PAUSE_UNTIL_PRESS}',
    'You have no POKéMON.': 'Du hast keine POKéMON.', 'ITEM': 'ITEM', 'MAIL': 'BRIEF', 'SEND OUT': 'IN DEN KAMPF',
    'ENTER': 'TEILNEHMEN', 'NO ENTRY': 'NICHT DABEI', 'TRADE': 'TAUSCHEN', 'Change form': 'Form ändern',
    'Change Ability': 'Fähigkeit ändern',
    # Beutel und Item-PC
    "The {STR_VAR_1} can't be held\\nhere.": '{STR_VAR_1} kann hier\\nnicht getragen werden.',
    'Deposit how many\\n{STR_VAR_1}?': 'Wie viele\\n{STR_VAR_1} ablegen?', 'Deposited {STR_VAR_2}\\n{STR_VAR_1}.': '{STR_VAR_2}× {STR_VAR_1}\\nabgelegt.',
    "There's no room to\\nstore items.": 'Kein Platz mehr\\nfür Items.', "Important items\\ncan't be stored in\\nthe PC!": 'Wichtige Items\\nbleiben im\\nBEUTEL!',
    "There's nothing to sort!": 'Hier gibt es nichts zu sortieren!', 'CHECK': 'ANSEHEN', 'WALK': 'LAUFEN', 'DESELECT': 'ABWÄHLEN',
    'CHECK TAG': 'ETIKETT', 'SHOW': 'ZEIGEN', 'Name': 'Name', 'Type': 'Art', 'Amount': 'Anzahl', 'Index': 'Nummer',
    'Sort items how?': 'Wie sortieren?', 'Items sorted by {STR_VAR_1}!': 'Nach {STR_VAR_1} sortiert!',
    'name': 'Name', 'type': 'Art', 'amount': 'Anzahl', 'index': 'Nummer',
    'WITHDRAW ITEM': 'ITEM HOLEN', 'DEPOSIT ITEM': 'ITEM ABLEGEN', 'TOSS ITEM': 'ITEM WEGWERFEN', 'MAILBOX': 'BRIEFFACH',
    'Withdraw how many\\n{STR_VAR_1}?': 'Wie viele\\n{STR_VAR_1} holen?', 'Withdrew {STR_VAR_2}\\n{STR_VAR_1}.': '{STR_VAR_2}× {STR_VAR_1}\\ngeholt.',
    'There is no more\\nroom in the BAG.': 'Im BEUTEL ist\\nkein Platz mehr.', "That's much too\\nimportant to toss\\nout!": 'Das ist viel zu\\nwichtig zum\\nWegwerfen!',
    'Take out items from the PC.': 'Items aus dem PC holen.', 'Store items in the PC.': 'Items im PC ablegen.',
    'Throw away items stored in the PC.': 'Items im PC wegwerfen.', 'ITEM STORAGE': 'ITEM-LAGER', 'DECORATION': 'DEKORATION',
    'TURN OFF': 'AUSSCHALTEN', 'READ': 'LESEN', 'MOVE TO BAG': 'IN DEN BEUTEL',
    # Bericht
    '{START_BUTTON} RELEARN': '{START_BUTTON} WIEDER LERNEN', 'NONE': 'KEINS', 'STATS': 'WERTE', 'RENAME': 'UMBENENNEN',
    # Pokédex
    '????.? lbs.': '????,? kg', 'HOENN region\'s POKéDEX': 'POKéDEX der Region', 'HOENN DEX': 'REGIONAL',
    'National edition POKéDEX': 'Nationaler POKéDEX', 'NATIONAL DEX': 'NATIONAL',
    'POKéMON are listed according to their\\nnumber.': 'POKéMON nach ihrer Nummer\\nsortiert.', 'NUMERICAL MODE': 'NACH NUMMER',
    'Spotted and owned POKéMON are listed\\nalphabetically.': 'Gesehene und gefangene POKéMON\\nnach dem Alphabet.', 'A TO Z MODE': 'VON A BIS Z',
    'Owned POKéMON are listed from the\\nheaviest to the lightest.': 'Gefangene POKéMON vom\\nschwersten zum leichtesten.', 'HEAVIEST MODE': 'SCHWERSTE ZUERST',
    'Owned POKéMON are listed from the\\nlightest to the heaviest.': 'Gefangene POKéMON vom\\nleichtesten zum schwersten.', 'LIGHTEST MODE': 'LEICHTESTE ZUERST',
    'Owned POKéMON are listed from the\\ntallest to the smallest.': 'Gefangene POKéMON vom\\ngrößten zum kleinsten.', 'TALLEST MODE': 'GRÖSSTE ZUERST',
    'Owned POKéMON are listed from the\\nsmallest to the tallest.': 'Gefangene POKéMON vom\\nkleinsten zum größten.', 'SMALLEST MODE': 'KLEINSTE ZUERST',
    'RED': 'ROT', 'BLUE': 'BLAU', 'YELLOW': 'GELB', 'GREEN': 'GRÜN', 'BLACK': 'SCHWARZ', 'BROWN': 'BRAUN', 'PURPLE': 'LILA',
    'GRAY': 'GRAU', 'WHITE': 'WEISS', 'PINK': 'ROSA',
    '{DPAD_UPDOWN} MORNING': '{DPAD_UPDOWN} MORGEN', '{DPAD_UPDOWN} DAY': '{DPAD_UPDOWN} TAG', '{DPAD_UPDOWN} EVENING': '{DPAD_UPDOWN} ABEND',
    '{DPAD_UPDOWN} NIGHT': '{DPAD_UPDOWN} NACHT', 'AREA UNKNOWN': 'FUNDORT UNBEKANNT',
    # Items benutzen
    "You can't dismount your BIKE here.{PAUSE_UNTIL_PRESS}": 'Hier kannst du nicht absteigen.{PAUSE_UNTIL_PRESS}',
    "Huh?\\nThe ITEMFINDER's responding!\\pThere's an item buried around here!{PAUSE_UNTIL_PRESS}": 'Oh?\\nDer DETEKTOR schlägt an!\\pHier ist etwas vergraben!{PAUSE_UNTIL_PRESS}',
    "Oh!\\nThe ITEMFINDER's shaking wildly!{PAUSE_UNTIL_PRESS}": 'Oh!\\nDer DETEKTOR zittert wild!{PAUSE_UNTIL_PRESS}',
    "… … … …Nope!\\nThere's no response.{PAUSE_UNTIL_PRESS}": '… … … …Nichts!\\nKeine Reaktion.{PAUSE_UNTIL_PRESS}',
    'Booted up a TM.': 'Eine TM wird gestartet.', 'Booted up an HM.': 'Eine VM wird gestartet.',
    'It contained\\n{STR_VAR_1}.\\pTeach {STR_VAR_1}\\nto a POKéMON?': 'Sie enthält\\n{STR_VAR_1}.\\p{STR_VAR_1} einem\\nPOKéMON beibringen?',
    '{PLAYER} used the\\n{STR_VAR_2}.\\pWild POKéMON will be lured.{PAUSE_UNTIL_PRESS}': '{PLAYER} setzt\\n{STR_VAR_2} ein.\\pWilde POKéMON werden angelockt.{PAUSE_UNTIL_PRESS}',
    '{PLAYER} used the\\n{STR_VAR_2}.\\pWild POKéMON will be repelled.{PAUSE_UNTIL_PRESS}': '{PLAYER} setzt\\n{STR_VAR_2} ein.\\pWilde POKéMON bleiben fern.{PAUSE_UNTIL_PRESS}',
    # Optionen und Namen
    'OPTION': 'OPTIONEN', '{COLOR GREEN}{SHADOW LIGHT_GREEN}SLOW': '{COLOR GREEN}{SHADOW LIGHT_GREEN}LANGSAM',
    '{COLOR GREEN}{SHADOW LIGHT_GREEN}MID': '{COLOR GREEN}{SHADOW LIGHT_GREEN}MITTEL', '{COLOR GREEN}{SHADOW LIGHT_GREEN}FAST': '{COLOR GREEN}{SHADOW LIGHT_GREEN}SCHNELL',
    '{COLOR GREEN}{SHADOW LIGHT_GREEN}OFF': '{COLOR GREEN}{SHADOW LIGHT_GREEN}AUS', '{COLOR GREEN}{SHADOW LIGHT_GREEN}SHIFT': '{COLOR GREEN}{SHADOW LIGHT_GREEN}WECHSEL',
    '{COLOR GREEN}{SHADOW LIGHT_GREEN}SET': '{COLOR GREEN}{SHADOW LIGHT_GREEN}FEST', '{COLOR GREEN}{SHADOW LIGHT_GREEN}STEREO': '{COLOR GREEN}{SHADOW LIGHT_GREEN}STEREO',
    '{COLOR GREEN}{SHADOW LIGHT_GREEN}TYPE': '{COLOR GREEN}{SHADOW LIGHT_GREEN}TYP', '{COLOR GREEN}{SHADOW LIGHT_GREEN}NORMAL': '{COLOR GREEN}{SHADOW LIGHT_GREEN}NORMAL',
    'TEXT SPEED': 'TEXTTEMPO', 'BATTLE SCENE': 'KAMPFANIMATION', 'BATTLE STYLE': 'KAMPFSTIL', 'SOUND': 'TON',
    'BUTTON MODE': 'TASTEN', 'FRAME': 'RAHMEN',
    "RIVAL's NAME?": 'NAME DES FREUNDES?', '{DPAD_NONE}MOVE  {A_BUTTON}OK  {B_BUTTON}BACK': '{DPAD_NONE}WÄHLEN  {A_BUTTON}OK  {B_BUTTON}ZURÜCK',
    'BOXNAME?': 'BOXNAME?',
    # Kampf-Infofeld
    'CAT: ': 'KAT: ', 'PWR: ': 'STÄ: ', 'ACC: ': 'GEN: ', 'Partner will use:\\n': 'Partner setzt ein:\\n',
}
n = 0
for f in DATEIEN:
    p = f'{root}/src/{f}'; s = open(p).read()
    for en, de in T.items():
        for pre in ('_("', 'COMPOUND_STRING("'):
            a, b = pre + en + '")', pre + de + '")'
            if a in s: n += s.count(a); s = s.replace(a, b)
    open(p, 'w').write(s)
print(n, 'Stellen ersetzt')
