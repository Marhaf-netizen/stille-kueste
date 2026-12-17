import sys,re
root=sys.argv[1]
T={
'src/strings.c':[
('_("BOY")','_("JUNGE")'),('_("GIRL")','_("MÄDCHEN")'),
('_("This is what we call a “POKéMON.”{PAUSE 96}\\p")','_("Das hier ist ein POKéMON.{PAUSE 96}\\p")'),
('_("YES")','_("JA")'),('_("NO")','_("NEIN")'),('_("YES\\nNO")','_("JA\\nNEIN")'),
('_("USE")','_("NUTZEN")'),('_("TOSS")','_("WEGWERFEN")'),('_("REGISTER")','_("REGISTR.")'),('_("GIVE")','_("GEBEN")'),
('_("CANCEL")','_("ZURÜCK")'),('_("CLOSE BAG")','_("SCHLIESSEN")'),('_("Choose a POKéMON.")','_("Wähle ein POKéMON.")'),
('_("SUMMARY")','_("BERICHT")'),('_("SWITCH")','_("TAUSCH")'),
('_("BAG")','_("BEUTEL")'),('_("SAVE")','_("SICHERN")'),('_("OPTION")','_("OPTIONEN")'),('_("EXIT")','_("ZURÜCK")'),
('_("POKé BALLS")','_("BÄLLE")'),('_("BERRIES")','_("BEEREN")'),
('_("{A_BUTTON}NEXT")','_("{A_BUTTON}WEITER")'),('_("{A_BUTTON}NEXT {B_BUTTON}BACK")','_("{A_BUTTON}WEITER {B_BUTTON}ZURÜCK")'),
('_("{DPAD_UPDOWN}PICK {A_BUTTON}OK {B_BUTTON}CANCEL")','_("{DPAD_UPDOWN}WAHL {A_BUTTON}OK {B_BUTTON}ZURÜCK")'),
('_("SAVING…\\nDON\'T TURN OFF THE POWER.")','_("SPEICHERN…\\nNICHT AUSSCHALTEN!")'),
],
'src/item_menu.c':[],
'data/text/obtain_item.inc':[
('"Obtained the {STR_VAR_2}!$"','"{STR_VAR_2} erhalten!$"'),
('"The BAG is full…$"','"Der BEUTEL ist voll…$"'),
('"{PLAYER} put away the {STR_VAR_2}\\n"\n\t.string "in the {STR_VAR_3} POCKET.$"','"{PLAYER} verstaut {STR_VAR_2}\\n"\n\t.string "in der Tasche {STR_VAR_3}.$"'),
('"{PLAYER} found one {STR_VAR_2}!$"','"{PLAYER} hat {STR_VAR_2} gefunden!$"'),
('"Too bad!\\n"\n\t.string "The BAG is full…$"','"Schade!\\n"\n\t.string "Der BEUTEL ist voll…$"'),
('"{PLAYER} put away the {STR_VAR_2}\\n"\n\t.string "in the BAG.$"','"{PLAYER} verstaut {STR_VAR_2}\\n"\n\t.string "im BEUTEL.$"'),
('"Obtained {STR_VAR_1} {STR_VAR_2}!$"','"{STR_VAR_1}x {STR_VAR_2} erhalten!$"'),
('"{PLAYER} found {STR_VAR_1} {STR_VAR_2}!$"','"{PLAYER} hat {STR_VAR_1}x {STR_VAR_2}\\n"\n\t.string "gefunden!$"'),
('"{PLAYER} found\\n"\n\t.string "{STR_VAR_1} {STR_VAR_2}(s)!$"','"{PLAYER} hat {STR_VAR_1}x\\n"\n\t.string "{STR_VAR_2} gefunden!$"'),
],
'data/text/save.inc':[
('"Would you like to save the game?$"','"Möchtest du das Spiel sichern?$"'),
('"There is already a saved file.\\n"\n\t.string "Is it okay to overwrite it?$"','"Es gibt bereits einen Spielstand.\\n"\n\t.string "Überschreiben?$"'),
('"SAVING…\\n"\n\t.string "DON\'T TURN OFF THE POWER.$"','"SPEICHERN…\\n"\n\t.string "NICHT AUSSCHALTEN!$"'),
('"{PLAYER} saved the game.$"','"{PLAYER} hat das Spiel gesichert.$"'),
],
'data/text/pkmn_center_nurse.inc':[
('"Hello, and welcome to\\n"\n\t.string "the POKéMON CENTER.\\p"','"Hallo und willkommen im\\n"\n\t.string "POKéMON-CENTER.\\p"'),
('"We restore your tired POKéMON\\n"\n\t.string "to full health.\\p"','"Wir pflegen deine erschöpften\\n"\n\t.string "POKéMON wieder gesund.\\p"'),
('"Would you like to rest your POKéMON?$"','"Sollen sich deine POKéMON\\n"\n\t.string "ausruhen?$"'),
('"Okay, I\'ll take your POKéMON\\n"\n\t.string "for a few seconds.$"','"Gut, gib mir deine POKéMON\\n"\n\t.string "für einen Moment.$"'),
('"Thank you for waiting.\\p"','"Danke fürs Warten.\\p"'),
('"We\'ve restored your POKéMON\\n"\n\t.string "to full health.$"','"Deine POKéMON sind wieder\\n"\n\t.string "topfit.$"'),
('"We hope to see you again!$"','"Bis zum nächsten Mal!$"'),
],
'src/naming_screen.c':[('COMPOUND_STRING("YOUR NAME?")','COMPOUND_STRING("DEIN NAME?")'),('COMPOUND_STRING("{STR_VAR_1}\'s nickname?")','COMPOUND_STRING("Spitzname für {STR_VAR_1}?")'),('COMPOUND_STRING("BOX NAME?")','COMPOUND_STRING("BOXNAME?")')],
'src/item_menu.c':[],
'src/strings.c#pockets':[],
'src/data/items.h':[('ITEM_NAME("Potion")','ITEM_NAME("Trank")'),('ITEM_NAME("Super Potion")','ITEM_NAME("Supertrank")'),('ITEM_NAME("Hyper Potion")','ITEM_NAME("Hypertrank")'),('ITEM_NAME("Antidote")','ITEM_NAME("Gegengift")'),('ITEM_NAME("Paralyze Heal")','ITEM_NAME("Para-Heiler")'),('ITEM_NAME("Awakening")','ITEM_NAME("Aufwecker")'),('ITEM_NAME("Burn Heal")','ITEM_NAME("Feuerheiler")'),('ITEM_NAME("Ice Heal")','ITEM_NAME("Eisheiler")'),('ITEM_NAME("Full Heal")','ITEM_NAME("Hyperheiler")'),('ITEM_NAME("Revive")','ITEM_NAME("Beleber")'),('ITEM_NAME("Repel")','ITEM_NAME("Schutz")'),('ITEM_NAME("Escape Rope")','ITEM_NAME("Fluchtseil")'),('ITEM_NAME("Great Ball")','ITEM_NAME("Superball")'),('ITEM_NAME("Oran Berry")','ITEM_NAME("Sinelbeere")'),('ITEM_NAME("Pecha Berry")','ITEM_NAME("Pirsifbeere")')],
}
miss=[]
for f,pairs in T.items():
    if '#' in f or not pairs: continue
    p=root+'/'+f; s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        n=s.count(a)
        if n==0: miss.append((f,a[:50]))
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
# pockets in item_menu / wherever
import subprocess
print("MISSING:",*miss,sep="\n ")
