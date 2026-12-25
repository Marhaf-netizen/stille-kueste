# v2.3.2: Texte von Demo, Akt 1 und Akt-2-Anfang im Ton von SPIELBIBEL_VOLL.md nachschärfen.
# Aufruf: python3 tools/claude/ton_v232.py ROOT   (darf wiederholt laufen: schon eingesetzte Texte werden übersprungen;
# bricht ab, wenn ein alter Text nicht genau einmal passt)
import sys, re
ROOT = sys.argv[1]

def S(*zeilen):
    """Baut .string-Zeilen; Zeilenende-Steuerzeichen stehen im Text."""
    return ''.join(f'\t.string "{z}"\n' for z in zeilen)

E = {}   # Datei -> [(alt, neu)]
def ers(datei, alt, neu):
    E.setdefault(datei, []).append((alt, neu))

KP = 'data/maps/Klippenpfad/scripts.inc'
ers(KP, S('Da ist jemand! Ohne Kutte!\\p', 'Das KRABBY… Das Meer hat es\\n', 'ausgespuckt. Gib es zurück!$'),
        S('Scheiße, da ist jemand!\\n', 'Ohne Kutte!\\p', 'Das KRABBY… Das Meer hat es\\n',
          'ausgespuckt. Gib\'s zurück, du\\l', 'kleiner Dieb!$'))
ers(KP, S('Es wehrt sich…?$'), S('Verdammt… es wehrt sich?$'))
ers(KP, S('Geh beiseite, RUNE.\\p', 'Wer das Meer bestiehlt, den\\n', 'holt es sich selbst!$'),
        S('Geh beiseite, RUNE, du\\n', 'Jammerlappen.\\p', 'Wer das Meer bestiehlt, den\\n',
          'zieht es runter. Ich hab\\l', 'gesehen, wie das aussieht.\\p', 'Die Augen bleiben offen.$'))
ers(KP, S('Das wirst du bereuen.$'), S('Du kleines Arschloch.\\n', 'Das wirst du bereuen.$'))
ers(KP, S('Du hast alles kaputt gemacht.\\p'), S('Du hast alles kaputt gemacht,\\n', 'verdammt!\\p'))

GS = 'data/maps/GrauwasserStrand/scripts.inc'
ers(GS, S('Ich weiß, wie das klingt.\\n', 'Aber was, wenn sie recht haben?\\p'),
        S('Ich weiß, wie das klingt.\\n', 'Aber was, wenn sie recht haben?\\p',
          'Was, wenn er noch da unten\\n', 'ist und auf uns wartet? Und\\l', 'keiner holt ihn?\\p'))

GW = 'data/maps/Grauwasser/scripts.inc'
ers(GW, S('Ich kann da nicht hin.\\n', 'Nicht zu denen.\\p'),
        S('Ich kann da nicht hin.\\n', 'Nicht zu diesen Aasgeiern.\\p'))
ers(GW, S('Ich bringe es nicht über mich,\\n', 'es anzusehen. Vielleicht du…$'),
        S('Drei Wochen hab ich auf das\\n', 'Boot gewartet. Jetzt ist es\\l', 'da. Und er nicht.\\p',
          'Ich bringe es nicht über mich,\\n', 'es anzusehen. Vielleicht du…$'))

NG = 'data/maps/Nebelgrotte/scripts.inc'
ers(NG, S('Und POKéBÄLLE. Alle offen.\\n', 'Alle leer.\\p'),
        S('Und POKéBÄLLE. Alle offen.\\n', 'Alle leer.\\p',
          'Was mit den POKéMON passiert\\n', 'ist, steht nirgends.\\p'))
ers(NG, S('Ein Ohr ist ganz dünn. Jemand\\n', 'hat sie oft daran gehalten.$'),
        S('Ein Ohr ist ganz dünn. Jemand\\n', 'hat sie oft daran gehalten.\\p',
          'Ein Kind gibt so etwas nicht\\n', 'her. Nicht, solange es lebt.$'))
ers(NG, S('Auch ZOBIRIS war ein Opfer.$'),
        S('Auch ZOBIRIS war ein Opfer.\\p', 'Wer es hier ausgesetzt hat,\\n', 'hat nicht damit gerechnet,\\l',
          'dass es überlebt.$'))

LT = 'data/maps/Leuchtturm/scripts.inc'
ers(LT, S('Am Morgen lag das KRABBY\\n', 'allein am Strand.\\p'),
        S('Ich hab gesehen, wie die\\n', 'Laterne am Boot darauf\\l', 'zufuhr. Dann ging sie aus.\\p',
          'Am Morgen lag das KRABBY\\n', 'allein am Strand.\\p'))
ers(LT, S('Ich habe es keinem erzählt.\\n', 'Wer glaubt schon einer Frau,\\l'),
        S('Ich habe es keinem erzählt.\\n', 'Feige war das. Verdammt feige.\\p', 'Wer glaubt schon einer Frau,\\n'))

FH = 'data/maps/Fennhusen/scripts.inc'
ers(FH, S('Ich hab sie nicht wieder\\n', 'angezündet. Wenn er im Dunkeln\\l', 'ruft, will ich ihn hören.$'),
        S('Ich bin ja nicht blöd. Ich\\n', 'weiß, dass er tot ist. Das\\l', 'Meer gibt keinen her.\\p',
          'Aber ich hab sie nicht wieder\\n', 'angezündet. Wenn er im Dunkeln\\l', 'ruft, will ich ihn hören.$'))
ers(FH, S('Drei Wochen hab ich im Dunkeln\\n', 'gesessen. Für ein Scheißband.\\p'),
        S('Drei Wochen hab ich im Dunkeln\\n', 'gesessen. Für ein Scheißband.\\p',
          'Und FIETE liegt irgendwo da\\n', 'draußen auf dem Grund, und\\l', 'die benutzen seine Stimme.\\p'))

IM = 'data/maps/Irrlichtmoor/scripts.inc'
ers(IM, S('Du stürzt in den Graben.\\n', 'Das Wasser ist eiskalt und\\l', 'schwarz wie Teer.$'),
        S('Du stürzt in den Graben.\\n', 'Das Wasser ist eiskalt und\\l', 'schwarz wie Teer.\\p',
          'Unten streift etwas dein Bein.\\n', 'Ein Ast? Ein Stiefel?\\l', 'Eine Hand?$'))
ers(IM, S('MARIN: Glaubst du, ich weiß\\n', 'nicht, wie das aussieht?\\p'),
        S('MARIN: Hör auf, mich so\\n', 'anzuglotzen, verdammt!\\p',
          'Glaubst du, ich weiß nicht,\\n', 'wie das aussieht?\\p'))

SL = 'data/maps/Salzhoeft_Lagerhaus/scripts.inc'
ers(SL, S('SÜNJE: Bald sind die Glocken\\n', 'wach. Dann braucht keiner mehr\\l', 'Salz. Und keine Leuchtfeuer.$'),
        S('SÜNJE: Bald sind die Glocken\\n', 'wach. Dann braucht keiner mehr\\l', 'Salz. Und keine Leuchtfeuer.\\p',
          'Die Ketten? Keine Sorge.\\n', 'Die sind nicht für dich.\\p', 'Noch nicht.$'))
ers(SL, S('An den Enden Schellen. Gerade\\n', 'groß genug für ein Fußgelenk.$'),
        S('An den Enden Schellen. Gerade\\n', 'groß genug für ein Fußgelenk.\\p',
          'An einer Schelle klebt etwas\\n', 'Dunkles, längst getrocknet.\\l', 'Kein Rost.$'))

SH = 'data/maps/Salzhoeft/scripts.inc'
ers(SH, S('He! Verpiss dich, Kleiner.\\n', 'Das Lager gehört der TIEFE.$'),
        S('He! Verpiss dich, Kleiner.\\n', 'Das Lager gehört der TIEFE.\\p',
          'Oder willst du wissen, wie\\n', 'tief das Becken am Kai ist?\\l', 'Mit \'nem Stein am Bein?$'))
ers(SH, S('Scheiße…$'), S('Scheiße…\\n', 'Du verdammter Hurensohn.$'))
ers(SH, S('Die ist nicht so nett wie ich.$'),
        S('Die ist nicht so nett wie ich.\\p', 'Der Letzte, der ihr dumm kam,\\n',
          'liegt jetzt im Becken. Der\\l', 'kam nicht wieder hoch.$'))
ers(SH, S('MARIN: Lass ihn, GRETE. Das\\n', 'mach ich.\\p', 'Ich hab dir gesagt, du sollst\\n', 'nach Hause gehen.\\p'),
        S('MARIN: Lass ihn, GRETE. Das\\n', 'mach ich.\\p', 'Verdammt, {PLAYER}! Ich hab\\n',
          'dir gesagt, du sollst nach\\l', 'Hause gehen!\\p'))
ers(SH, S('MARIN: Das ändert nichts. Gar\\n', 'nichts.$'),
        S('MARIN: Das ändert nichts. Gar\\n', 'nichts.\\p', 'Hör auf, mich zu retten.\\n',
          'Ich bin nicht dein\\l', 'Scheißprojekt.$'))
ers(SH, S('GRETE: Erbärmlich, MARIN.\\p', 'Geh mir aus dem Weg.$'),
        S('GRETE: Erbärmlich, MARIN.\\p', 'Heul woanders. Geh mir aus\\n', 'dem Weg, du Rotzlöffel.$'))
ers(SH, S('Und du funktionierst nicht\\n', 'mehr lange.$'),
        S('Und du funktionierst nicht\\n', 'mehr lange.\\p', 'Leute wie dich hab ich schon\\n',
          'ins Wasser gestoßen. Die\\l', 'singen jetzt auch nicht mehr.$'))

WH = 'data/maps/Windheide/scripts.inc'
ers(WH, S('Siehst du die Möwen? Nein?\\n', 'Eben. Keine einzige.\\p'),
        S('Siehst du die Möwen? Nein?\\n', 'Eben. Keine einzige.\\p',
          'Die liegen unten im Watt.\\n', 'Dutzende. Keiner weiß, warum.\\p'))

FK = 'data/maps/Funkhoehe/scripts.inc'
ers(FK, S('diese Stimme. Ich dachte\\l', 'schon, ich werd verrückt.\\p'),
        S('diese Stimme. Ich dachte\\l', 'schon, ich werd verrückt.\\p',
          'Einmal hat da draußen jemand\\n', 'geschrien. Dann war\'s still.\\p',
          'Das Band hab ich noch. Ich\\n', 'kann es nur nicht noch mal\\l', 'anhören.\\p'))

for datei, liste in E.items():
    p = f'{ROOT}/{datei}'
    t = open(p, encoding='utf-8').read()
    for alt, neu in liste:
        if neu in t:
            continue                      # schon eingesetzt
        n = t.count(alt)
        assert n == 1, (datei, n, alt)
        t = t.replace(alt, neu)
    open(p, 'w', encoding='utf-8').write(t)
    print(datei, len(liste), 'Änderungen')
