#!/usr/bin/env python3
"""Aufräumen: Zufallstexte für Figuren, die nicht kämpfen (und für besiegte Trainer).

Jede Figur bekommt einen Satz an passenden Texten; beim Ansprechen wählt das Spiel einen davon
zufällig (`random`). Story-abhängige Figuren haben je Story-Stand (VAR_UNUSED_0x404E) einen
eigenen Satz. Das Skript schreibt data/scripts/zufallstexte.inc und trägt die neuen Skripte in
die map.json-Dateien (bzw. die Trainer-Skripte am Klippenpfad) ein.

Text-Schreibweise: '|' = neue Textbox, Zeilen werden automatisch auf 30 Zeichen umbrochen.
usage: npc_texte.py ROOT
"""
import sys, json, re, textwrap
root = sys.argv[1]
STORY = 'VAR_UNUSED_0x404E'

# Figur: (Karte, Name im map.json-Skript oder None, Schrei, {ab Story: [Texte]})
F = {}
def fig(name, karte, alt, saetze, schrei=None, kampf=False, moebel=False):
    F[name] = dict(karte=karte, alt=alt, saetze=saetze, schrei=schrei, kampf=kampf, moebel=moebel)

# Moebel und Fernseher: ersetzen die Smaragd-Skripte (Label `alt`, Datei `karte`) durch goto
def moebel(name, datei, alt, texte):
    fig(name, datei, alt, {0: texte}, moebel=True)

# ---------------------------------------------------------------- Grauwasser
fig('GrauwasserFrau', 'Grauwasser', 'Grauwasser_EventScript_Woman', {0: [
    'Seit das Boot weg ist, fährt keiner mehr raus.|Die Männer sitzen nur noch am Steg und starren aufs Wasser.|Der alte PEERS ist letzte Woche hinterhergeschwommen. Angespült hat\'s ihn nicht.',
    'Ich habe heute Morgen Brot gebacken. Für sechs.|Dabei sind wir nur noch drei.',
    'Die Möwen kommen nicht mehr bis ins Dorf. Früher haben sie uns die Fische geklaut.|Ich vermisse sogar das.',
    'Deine Mutter ist stark. Stärker als wir alle.|Pass trotzdem auf sie auf.',
]})
fig('GrauwasserFischer', 'Grauwasser', 'Grauwasser_EventScript_Fisher', {0: [
    'Drei Wochen. Kein Wrack, keine Planke, gar nichts.|Als hätte das Meer sie einfach verschluckt.|Die Frauen kochen noch für sie. Jeden Abend. Keiner traut sich, was zu sagen.',
    'Ich flicke Netze, die keiner mehr auswirft.|Was soll ich sonst mit meinen Händen machen?',
    'Das Wasser hat die falsche Farbe. Zu dunkel für diese Jahreszeit.',
    'Dein Vater hat nie ein Wetter falsch gelesen. Nie.|Es war kein Sturm, das sage ich dir.',
]})
fig('GrauwasserJunge', 'Grauwasser', 'Grauwasser_EventScript_Boy', {0: [
    'Meine Schwester sagt, oben an den Klippen treffen sich die Leute in den grauen Kutten.|Ich darf da nicht hin.',
    'Ich habe am Strand eine Muschel gefunden. Wenn man reinhört, ist es ganz still.|Sonst rauscht es doch immer.',
    'Wenn ich groß bin, werde ich Leuchtturmwärter. Dann geht keiner mehr verloren.',
    'Spielst du mit mir Fangen? Nein? Keiner will mehr spielen.',
]})
fig('StrandFischer', 'GrauwasserStrand', 'GrauwasserStrand_EventScript_Fisher', {0: [
    'Seit drei Wochen beißt kein einziger Fisch mehr an.|Und nachts… da singt das Wasser. Ich schwör\'s dir.|Wer zu lange zuhört, geht irgendwann rein. Einfach so. Mit den Stiefeln an.',
    'Ich sitze hier jeden Tag. Vielleicht spült das Meer noch etwas an.|Irgendwas. Irgendwen.',
    'Im hohen Gras laufen wilde POKéMON herum. Ein bisschen Training schadet deinem {VATER} nicht.',
    'Hörst du das? Nein?|Genau. Keine einzige Welle.',
]})

# ---------------------------------------------------------------- Marins Haus
fig('MarinVater', 'DewfordTown_House1', 'DewfordTown_House1_EventScript_Man', {
    0: ['Mein Bruder ist mit deinem Vater rausgefahren.|Marins Onkel. Ich hätte mitfahren sollen.',
        'Ich war heute schon dreimal am Steg. Als ob das was ändert.',
        'Marin redet kaum noch mit mir. Nur noch über das Meer.'],
    1: ['Diese Kutten versprechen den Leuten, was sie hören wollen.|Und Marin hört ihnen zu.',
        'Wenn du ihn siehst, sag ihm, dass ich nicht böse bin.|Er soll nur heimkommen.'],
    6: ['Marin ist mit ihnen gegangen? Mit den Kutten?|…Danke, dass du es mir sagst.',
        'Ich habe seinen Teller trotzdem hingestellt.'],
})
fig('MarinMutter', 'DewfordTown_House1', 'DewfordTown_House1_EventScript_Woman', {
    0: ['MARINS MUTTER: Marin ist wieder unten am Strand.|Jeden Tag steht er dort, wo sie das KRABBY gefunden haben.',
        'MARINS MUTTER: Möchtest du Tee? Er ist kalt geworden. Ich vergesse ihn ständig.',
        'MARINS MUTTER: Ihr zwei wart früher unzertrennlich. Bleib bei ihm, ja?'],
    1: ['MARINS MUTTER: Marin ist nicht nach Hause gekommen.|Bitte bring ihn zurück, bevor er etwas Dummes tut.',
        'MARINS MUTTER: Er hat sein Holzboot mitgenommen. Das vom Onkel.|Warum nur?'],
    6: ['MARINS MUTTER: Ich lasse die Tür offen. Jede Nacht.',
        'MARINS MUTTER: Wenn du ihn findest, sag ihm, dass wir warten.'],
})
fig('Zigzachs', 'DewfordTown_House1', 'DewfordTown_House1_EventScript_Zigzagoon', {0: [
    'ZIGZACHS: Guguuh!',
    'ZIGZACHS schnüffelt an deinen Schuhen. Sie riechen nach Meer.',
    'ZIGZACHS legt sich vor die Tür. Es wartet auf jemanden.',
]}, schrei='SPECIES_ZIGZAGOON')

# ---------------------------------------------------------------- Pokémon-Center Grauwasser
fig('CenterGrauwasserFrau', 'DewfordTown_PokemonCenter_1F', 'DewfordTown_PokemonCenter_1F_EventScript_PokefanF', {0: [
    'Früher war es hier voll mit Fischern und ihren POKéMON.|Jetzt kommen nur noch die, die am Strand angespült werden.',
    'Die Schwester schläft kaum noch. Sie hört nachts das Wasser.',
    'Ich komme nur her, weil es hier warm ist. Und hell.',
]})
fig('CenterGrauwasserMann', 'DewfordTown_PokemonCenter_1F', 'DewfordTown_PokemonCenter_1F_EventScript_Man', {0: [
    'Die Schwester sagt, die POKéMON aus dem Meer sind seltsam still.|Als hätten sie vor etwas Angst.',
    'Wenn dein {VATER} müde ist, bring es her. Die Schwester nimmt nichts dafür.',
    'Ich warte auf meinen WINGULL. Es ist vorgestern nicht heimgekommen.',
]})

# ---------------------------------------------------------------- Ankerbrück
fig('AnkerAlter', 'Ankerbrueck', 'Ankerbrueck_EventScript_OldMan', {0: [
    'Vier alte Schiffsanker halten unsere Brücke. Daher der Name.|Hundert Jahre lang hat sie in jeder Nacht geknarrt.|Jetzt höre ich nichts mehr. Ich kann nicht schlafen.',
    'Mein Großvater hat erzählt, das Meer hätte schon einmal geschwiegen.|Damals kamen die Fischer auch nicht zurück.',
    'Junge Leute rennen heute immer. Schau dir lieber an, wohin du läufst.',
]})
fig('AnkerFischer', 'Ankerbrueck', 'Ankerbrueck_EventScript_Fisher', {0: [
    'Die Kutten haben gestern ein Boot gekauft. Bar bezahlt.|Die Scheine waren nass.|Keiner hier fährt noch raus. Und die kaufen ein Boot.',
    'Meine Angel liegt seit Tagen im Wasser. Nicht mal ein Zupfen.',
    'Das Wasser am Kai ist so klar, dass man bis auf den Grund sieht.|Da unten bewegt sich nichts.',
]})
fig('AnkerMaedchen', 'Ankerbrueck', 'Ankerbrueck_EventScript_Girl', {0: [
    'Bei den Kutten war ein Junge. Er hat aufs Wasser gestarrt.|Er hat immer dasselbe gesagt: “Er kommt zurück.”|Wen hat er denn gemeint?',
    'Ich zähle die Schiffe im Hafen. Es sind immer dieselben.',
    'Prof. KLIPP misst jeden Tag das Wasser. Er sagt, es wird kälter.|Ich hab meinen Schal schon an.',
]})
fig('AnkerFrau', 'Ankerbrueck', 'Ankerbrueck_EventScript_Woman', {0: [
    'EDDA war seit dem Unglück nicht mehr unten.|Ich stelle ihr das Essen vor die Tür. Sie sagt nie etwas.|Nur das Licht brennt. Immer. Sogar am Tag.',
    'Der Laden hat kaum noch Ware. Es fährt ja kein Schiff mehr.',
    'Wenn du in den Leuchtturm gehst, grüß JOST von mir.|Er putzt die Linsen, als hinge sein Leben daran.',
]}, )
fig('AnkerWingull', 'Ankerbrueck', 'Ankerbrueck_EventScript_Wingull', {0: [
    'WINGULL: Kriii…|Es schaut aufs Meer hinaus, aber es fliegt nicht los.',
    'WINGULL: Kriii!|Es putzt sich die Federn und schaut dich schief an.',
    'WINGULL: …|Es duckt sich, als würde draußen ein Sturm aufziehen.',
]}, schrei='SPECIES_WINGULL')
fig('Nils', 'Ankerbrueck_Labor', 'Ankerbrueck_Labor_EventScript_Nils', {0: [
    'NILS: Wir pflegen hier POKéMON, die angespült wurden.|Sie schlafen viel. Aber alle dreiundvierzig Sekunden heben sie den Kopf.|Alle. Zur selben Zeit.',
    'NILS: Der Professor schläft im Labor. Ich bringe ihm Kaffee.|Er trinkt ihn nie.',
    'NILS: Ich habe die Messkurven neu gezeichnet. Sie sehen aus wie Atemzüge.',
]})

# ---------------------------------------------------------------- Ankerbrück innen
fig('CenterAnkerMatrose', 'SlateportCity_PokemonCenter_1F', 'SlateportCity_PokemonCenter_1F_EventScript_Sailor', {0: [
    'Mein Schiff liegt seit drei Wochen fest. Kein Kapitän will hinaus.|Bei Windstille singt das Wasser. Ich schwöre es dir.',
    'Auf See lernt man, dem Wasser zu vertrauen.|Ich weiß nicht mehr, ob ich das noch kann.',
    'Das Funkgerät oben rauscht nur noch. Ich habe es abgeschaltet.',
]})
fig('CenterAnkerFrau', 'SlateportCity_PokemonCenter_1F', 'SlateportCity_PokemonCenter_1F_EventScript_Woman', {0: [
    'EDDAS POKéMON kommen von oben. Mein Team hat sie kaum berührt.|Gestein oder Elektro hilft gegen alles, was fliegt.',
    'Nimm genug Tränke mit in den Turm. EDDA macht keine halben Sachen.',
    'Die Spiegel im Leuchtturm? JOST weiß, wie sie gehen. Frag ihn.',
]})
fig('LadenKaempfer', 'SlateportCity_Mart', 'SlateportCity_Mart_EventScript_BlackBelt', {0: [
    'Die Kutten haben alle Seile und Laternen gekauft. Alle.|Wozu braucht man so viel Seil?',
    'Ich trainiere jeden Morgen am Kai. Das Wasser ist so still, dass man sich darin sieht.',
    'Ein Supertrank zur rechten Zeit hat schon manchen Kampf gedreht.',
]})
fig('LadenMann', 'SlateportCity_Mart', 'SlateportCity_Mart_EventScript_Man', {0: [
    'Ein SUPERBALL fängt besser als ein POKéBALL.|Ich decke mich ein. Wer weiß, wann die nächste Lieferung kommt.',
    'Schutz hält wilde POKéMON fern. Nützlich, wenn man nur schnell durch will.',
    'Die Preise sind gestiegen. Kein Schiff, keine Ware.',
]})
fig('WiebkesTochter', 'SlateportCity_House', 'SlateportCity_House_EventScript_Girl', {0: [
    'Papa hat gesagt, er findet immer heim, wenn der Turm leuchtet.|Der Turm leuchtet doch.',
    'Ich male ein Bild für Papa. Ein Boot mit ganz vielen Lichtern.',
    'Mama weint, wenn sie denkt, dass ich schlafe.',
]})

# ---------------------------------------------------------------- besiegte Trainer am Klippenpfad
fig('Hinnerk', 'Klippenpfad', 'Klippenpfad_Text_HinnerkPost', {0: [
    'BROER: Dein Vater und ich haben zwanzig Jahre gefischt.|Nie war das Meer so still.',
    'BROER: Letzte Woche trieb ein Ölzeug vorbei. Leer.|Ich hab\'s nicht rausgeholt. Ich wollte den Namen im Kragen nicht lesen.',
    'BROER: Ich angle hier oben, weil unten nichts mehr beißt. Hier oben auch nicht.',
    'BROER: Wenn du deinen Vater findest, sag ihm, er schuldet mir noch ein Bier.',
]}, kampf=True)
fig('Ole', 'Klippenpfad', 'Klippenpfad_Text_OlePost', {0: [
    'OLE: Mein WUFFELS hat keine Angst vor Vögeln. Gestein ist gut gegen alles, was fliegt.|Im Gras hier oben leben wilde. Fang dir eins, es hilft dir.',
    'OLE: Ich wandere jeden Tag bis zur Grotte und zurück. Weiter traue ich mich nicht.',
    'OLE: Oben am Pfad liegt manchmal etwas Nützliches im Gras. Halt die Augen offen.',
]}, kampf=True)
fig('Novize', 'Klippenpfad', 'Klippenpfad_Text_NovizePost', {0: [
    'Sie haben gesagt, ich sehe meinen Bruder wieder.|Sie haben ihn nie gefunden. Keinen Körper, kein Grab.|Also lebt er noch. Oder? Ich muss nur genug geben.',
    'Scheiße, warum hab ich verloren? Jetzt denken die, ich glaub nicht genug.|Die werfen mich raus. Oder ins Wasser.',
    'Die Kutte kratzt. Aber man gewöhnt sich daran, sagen sie.',
    'Der Prophet spricht nie laut. Trotzdem hört man ihn überall.',
]}, kampf=True)

# ---------------------------------------------------------------- Deichweg (v1.4)
fig('Harm', 'Deichweg', 'Deichweg_EventScript_Harm', {0: [
    'HARM: Ich bin der Schäfer hier. Vierzig Jahre auf diesem Deich.|Pass auf meine WOLLY auf.',
    'HARM: Letzte Woche fehlten zwei Schafe. Am Morgen lag nur Wolle am Wasser.|Graue Wolle. Grauer als meine.',
    'HARM: Die WOLLY wollen nicht mehr ans Watt. Sie stehen nur noch am Zaun und gucken nach Norden.',
    'HARM: Früher hat das Moorlicht von FENNHUSEN die ganze Nacht gebrannt. Man konnte danach die Uhr stellen.',
]})
fig('Klaas', 'Deichweg', 'Deichweg_Text_KlaasPost', {0: [
    'KLAAS: Das Watt da draußen war voller Leben. Jetzt ist es tot.',
    'KLAAS: Bei Ebbe hört man manchmal Glocken. Weit draußen. Ich hab mir das nicht eingebildet.',
    'KLAAS: Scheiß Kutten. Die kaufen jedes Boot, das schwimmt.',
]}, kampf=True)
fig('Frieda', 'Deichweg', 'Deichweg_Text_FriedaPost', {0: [
    'FRIEDA: Entschuldige. Ich sehe überall nur noch graue Kutten.',
    'FRIEDA: Mein VOLTILAMM leuchtet nachts. Dann haben die Schafe weniger Angst.',
    'FRIEDA: Opa HARM sagt, wenn das Moorlicht wieder brennt, kommen auch die Möwen zurück.',
]}, kampf=True)
fig('Gerd', 'Deichweg', 'Deichweg_Text_GerdPost', {0: [
    'GERD: Meine Vögel schauen nur noch nach Norden. Zum Moor.',
    'GERD: Ein MEIKRO fürchtet sich vor nichts. Aber aufs Meer fliegt es nicht mehr.',
]}, kampf=True)
fig('Jan', 'Deichweg', 'Deichweg_Text_JanPost', {0: [
    'JAN: Mein Vater sagt, die TIEFE sind Arschlöcher. Stimmt das?',
    'JAN: Ich geh doch nicht zur TIEFE. Die nehmen einem die POKéMON weg, sagt meine Mutter.',
]}, kampf=True)

# ---------------------------------------------------------------- Fennhusen (v1.5)
fig('FennFrau', 'Fennhusen', 'Zufall_EventScript_FennFrau', {0: [
    'Du willst zur Kapelle? Vergiss es. HANNE lässt seit Wochen keinen rein.',
    'Nachts ruft es draußen im Moor. Dann machen wir die Läden zu und beten, dass es nicht unseren Namen ruft.',
    'Früher kamen die Leute von weit her, um das Moorlicht zu sehen. Jetzt kommt keiner mehr. Nur du.',
], 22: [
    'Ein Tonband? Die ganze Zeit war das ein Tonband?|Ich hab drei Wochen lang die Läden zugenagelt.',
    'HANNE hat die Kapelle aufgemacht. Zum ersten Mal seit Wochen. Drinnen ist es aber stockdunkel.',
], 24: [
    'Die Laterne brennt! Heute Nacht mach ich die Läden auf. Alle.',
    'Ich hab vorhin aus dem Fenster geschaut, und das Moor war nur noch ein Moor. Kein Rufen. Nur Frösche.',
]})
fig('FennAlter', 'Fennhusen', 'Zufall_EventScript_FennAlter', {0: [
    'Irrlichter gab es im Moor schon immer. Aber früher hat die Laterne sie verscheucht.',
    'Ein Licht vorne, eins hinten und dazwischen der Graben. So ertrinkt man im Moor. Merk dir das.',
    'Kurz bevor das Licht ausging, sind die Kutten durchs Dorf gezogen. Zufall? Ich bin alt, nicht blöd.',
], 24: [
    'Siehst du die Irrlichter? Sie bleiben draußen. Die Laterne hält sie fern, wie früher.',
    'Ein Tonband und ein Lautsprecher. So einfach kriegt man ein ganzes Dorf klein.|Merk dir das, Kind.',
]})
fig('FennMaedchen', 'Fennhusen', 'Zufall_EventScript_FennMaedchen', {0: [
    'Ich hab ein Irrlicht gesehen! Es war grün! Nein, blau. Oder beides.',
    'Mama sagt, ich darf nicht bis zum Moor. Da wohnt der Torfmann und holt Kinder.',
    'HANNE war mal lustig. Sie hat Geistergeschichten erzählt. Jetzt erzählt sie gar nichts mehr.',
], 24: [
    'Die Laterne ist an! Mama sagt, jetzt darf ich wieder bis zum Zaun.',
    'HANNE hat mir zugewinkt. Richtig gewinkt! Mit der ganzen Hand!',
]})
fig('Hanne', 'Fennhusen', 'Zufall_EventScript_Hanne', {0: [
    'HANNE: Du bist ja immer noch da. Geh nach Hause, solange du eins hast.',
    'HANNE: Er ruft nur nachts. Tagsüber ist es still. Das ist fast schlimmer.',
    'HANNE: FIETE hatte immer Angst vor dem Moor. Schon als Kind.|Warum ruft er ausgerechnet von da draußen?',
], 24: [
    'HANNE: Die Laterne bleibt an. Jede Nacht. Bis FIETE heimkommt. Oder bis ich weiß, wo er ist.',
    'HANNE: Das Tonband hab ich im Moor versenkt. Mit einem Stein dran. Das hat gutgetan.',
    'HANNE: SALZHÖFT liegt hinterm Moor. OKKE sagt, die Bohlen brauchen noch ein bisschen.',
]})
fig('CenterFennTorf', 'FallarborTown_PokemonCenter_1F', 'Zufall_EventScript_CenterFennTorf', {0: [
    'Torf stechen ist Knochenarbeit. Aber seit dem Rufen geht keiner mehr raus ins Moor.',
    'Mein FELINO findet im Moor jeden Weg. Aber nachts will auch FELINO nicht mehr raus.',
    'Im Moor leben GEIST-POKéMON. NORMAL-Attacken gehen durch die durch wie durch Nebel.',
]})
fig('CenterFennFrau', 'FallarborTown_PokemonCenter_1F', 'Zufall_EventScript_CenterFennFrau', {0: [
    'HANNE kämpft mit GEIST-POKéMON. UNLICHT- und GEIST-Attacken treffen die hart.',
    'Ich wollte eigentlich nach SALZHÖFT. Aber nicht durchs Moor. Nicht für alles Salz der Welt.',
], 24: [
    'Die Laterne brennt wieder. Vielleicht wage ich es doch noch nach SALZHÖFT. Sobald OKKE fertig ist.',
]})
fig('LadenFennMann', 'FallarborTown_Mart', 'Zufall_EventScript_LadenFennMann', {0: [
    'Fluchtseile gehen gerade gut. Wer ins Moor will, will meistens auch schnell wieder raus.',
    'Seit die Fischer weg sind, kommt kein Fisch mehr ins Dorf. Wir essen Kartoffeln. Jeden verdammten Tag.',
]})
fig('LadenFennFrau', 'FallarborTown_Mart', 'Zufall_EventScript_LadenFennFrau', {0: [
    'Die Kutten haben hier alle Kerzen gekauft. Und das ganze Lampenöl.|Wozu, wenn sie das Licht ausmachen?',
    'SCHUTZ hält wilde POKéMON fern. Gegen Irrlichter hilft er dir aber nicht.',
]})

# ---------------------------------------------------------------- Salzhöft (v1.8)
fig('Telse', 'Salzhoeft', 'Zufall_EventScript_Telse', {0: [
    'TELSE: Helme? Ketten? Fußschellen?|Scheiße. Und wir haben ihnen das Salz auch noch in Kisten gepackt.',
    'TELSE: BERTOLD muss das hören. Aber er macht keinem auf. Mir auch nicht.',
    'TELSE: Neumond ist bald. Dann kommen sie wieder und holen alles ab.',
], 28: [
    'TELSE: Er hat dir aufgemacht? Dir? Mir macht er seit drei Wochen nicht auf.',
    'TELSE: Im Siedehaus ist es heiß wie in einem Ofen. Und die Schächte sind offen. Pass auf, wo du hintrittst.',
], 30: [
    'TELSE: Das Siedefeuer brennt! Ich hab es dreißig Jahre jede Nacht gesehen.|Erst jetzt merke ich, wie sehr es mir gefehlt hat.',
    'TELSE: Neumond ist bald. Die Leute schärfen schon die Mistgabeln.|Mit Kutten, die bar zahlen, ist es vorbei.',
    'TELSE: BERTOLD hat das Geld von den Kutten in den Brunnen geschmissen. Alles.|Ein Idiot. Aber ein ehrlicher.',
], 33: [
    'TELSE: Die Sole-Bonbons? Reiner Aberglaube. Hat aber geholfen, oder?',
    'TELSE: Die Hälfte vom Dorf stand mit Mistgabeln im Nachthemd da. Ich hab noch nie so gelacht. Und so gezittert.',
    'TELSE: Diese GRETE. Die hat nicht mal geblinzelt. So kalt ist nicht mal das Meer.',
]})
fig('SalzSieder', 'Salzhoeft', 'Zufall_EventScript_SalzSieder', {0: [
    'Die Sole kommt aus dem Berg, läuft durch die Dornen, und der Wind macht den Rest.|Ohne Wind kein Salz. Und seit Wochen weht kaum was.',
    'Das Siedefeuer oben hat nie gebrannt, um zu heizen. Es war ein Zeichen für die Schiffe.',
    'Früher kamen die Fischer aus GRAUWASSER und haben Salz für den Fang geholt. Jetzt kommt keiner mehr.',
], 27: [
    'Taucherhelme, sagst du? Im Lager? Ich hab nichts gehört. Ich will auch nichts hören.',
    'BERTOLD hat immer gesagt: Salz ist Salz. Wer es kauft, ist egal.|Ich glaub, das sagt er jetzt nicht mehr.',
], 30: [
    'Siehst du das Feuer? Jetzt finden die Schiffe wieder her. Wenn noch welche fahren.',
    'Die Kisten für die Kutten bleiben im Lager. Wir laden nichts mehr. Sollen sie doch kommen.',
], 33: [
    'Ich hab sie gesehen, letzte Nacht. Vom Fenster aus. Ich hab mich nicht rausgetraut.|Du schon. Respekt.',
    'Die haben Sole ins Feuer gekippt. Sole! Ins Siedefeuer! Das ist, wie wenn man einem Fisch Wasser bringt.',
]})
fig('SalzKind', 'Salzhoeft', 'Zufall_EventScript_SalzKind', {0: [
    'Wenn man an den Dornen leckt, schmeckt es nach Meer! Mama sagt, das ist eklig.',
    'Mein Opa hat ein GEOSALI. Das frisst Salz direkt vom Gradierwerk!',
    'Die Kutten haben mir einen Kandis geschenkt. Mama hat ihn weggeworfen und geweint.',
], 33: [
    'Mama hat mich heute Nacht unters Bett gesteckt. Da war es staubig. Aber sicher.',
    'Bist du der, der die Kutten verhauen hat? Wenn ich groß bin, mach ich das auch!',
]})
fig('SalzAlte', 'Salzhoeft', 'Zufall_EventScript_SalzAlte', {0: [
    'Ich habe das Siedefeuer brennen sehen, seit ich ein Mädchen war. Jede Nacht.|Jetzt ist es dunkel da oben. Wie ein ausgestochenes Auge.',
    'BERTOLD war ein guter Junge. Er hat nur nie gefragt, wofür. Das ist sein Fehler.',
    'Im hohen Gras sind POKéMON aus Stein und Salz. WASSER-Attacken mögen die gar nicht.',
], 30: [
    'Das Auge ist wieder offen. Jetzt kann ich ruhig schlafen.|Oder auch nicht. Bei Neumond schlafe ich nie.',
    'BERTOLD hat geweint, als das Feuer brannte. Ich hab es gesehen. Sag es ihm nicht.',
], 33: [
    'Neumond. Ich hab es dir gesagt. Bei Neumond schlafe ich nie.|Und diesmal hatte ich recht.',
    'Die Frau in der dunklen Kutte kenne ich nicht. Aber ich kenne den Blick. So schauen Leute, die nichts mehr verlieren können.',
]})
# v2.0: BERTOLDs Objekt ruft Salzhoeft_EventScript_Bertold (Frage nach der Neumondnacht bei Stand 30),
# das bei jedem anderen Stand hierher springt; darum kein Umhängen in map.json (alt = '-').
fig('Bertold', 'Salzhoeft', '-', {0: [
    'BERTOLD: Abholung bei Neumond. Wenn die kommen, steh ich mit der Schaufel am Tor.',
    'BERTOLD: Vierzig Jahre Salz. Und erst jetzt frage ich, wofür. Merk dir das, ja? Frag früher.',
    'BERTOLD: Die Kisten gehen nirgendwohin. Und das Feuer geht nicht mehr aus. Nicht, solange ich lebe.',
], 33: [
    'BERTOLD: Sole in meinen Feuerkorb. Die haben keine Ahnung von Salz.',
    'BERTOLD: Dein Freund, der MARIN. Der hat ausgesehen, als hätte er ein Gespenst gehört.',
    'BERTOLD: Die laufen nach Norden. Ich weiß nicht, was da oben ist. Aber ich weiß, dass es nicht gut ist.',
    'BERTOLD: Oben auf der Klippe ist die FUNKHÖHE. Die ILKA hört alles, was übers Wasser kommt. Bring ihr das Funkgerät.',
]})
fig('SiedeEike', 'LavaridgeTown_Gym_1F', 'Siedehaus_Text_EikeDanach', {0: [
    'EIKE: BERTOLD redet seit Tagen nicht. Er sitzt nur und starrt auf die Lieferscheine.',
    'EIKE: Warmes Salz ist gut für den Rücken. Probier es mal aus.',
]}, kampf=True)
fig('SiedeBroder', 'LavaridgeTown_Gym_1F', 'Siedehaus_Text_BroderDanach', {0: [
    'BRODER: Die Kutten haben bar bezahlt. Mehr als je einer.|Ich hab davon ein neues Dach gekauft. Scheiße, oder?',
    'BRODER: Fällst du in einen Schacht, ist das keine Schande. Ich falle jeden Tag rein.',
]}, kampf=True)
fig('SiedeMomme', 'LavaridgeTown_Gym_B1F', 'Pfannenkeller_Text_MommeDanach', {0: [
    'MOMME: Stell dich aufs Ventil. Der Dampf schießt dich hoch, genau an dieselbe Stelle oben.',
    'MOMME: Hier unten kocht die Sole in den Pfannen. Wasser trinken nicht vergessen!',
]}, kampf=True)
fig('SiedeTamme', 'LavaridgeTown_Gym_B1F', 'Pfannenkeller_Text_TammeDanach', {0: [
    'TAMME: Das letzte Ventil da hinten oben bläst direkt in die Kammer vom Meister.',
    'TAMME: Der Meister hat immer gesagt, wir fragen nicht. Jetzt fragt er selber. Komisch.',
]}, kampf=True)
fig('CenterSalzMann', 'VerdanturfTown_PokemonCenter_1F', 'Zufall_EventScript_CenterSalzMann', {0: [
    'Ich bin Bergmann. Wir holen die Sole aus dem Stollen. Seit dem grünen Licht schmeckt sie bitter.',
    'BERTOLD kämpft mit GESTEIN-POKéMON. WASSER, PFLANZE, KAMPF, BODEN und STAHL helfen gegen die.',
]})
fig('CenterSalzFrau', 'VerdanturfTown_PokemonCenter_1F', 'Zufall_EventScript_CenterSalzFrau', {0: [
    'Mein Mann fährt die Salzkisten nachts zum Strand. Er sagt, er sieht nie, wer sie abholt.|Er schaut einfach nicht hin.',
    'Du kommst aus FENNHUSEN? Brennt die Moorlaterne wirklich wieder? Dann gibt es ja noch Hoffnung.',
]})
fig('LadenSalzMann', 'VerdanturfTown_Mart', 'Zufall_EventScript_LadenSalzMann', {0: [
    'Hypertränke. Teuer, aber gegen BERTOLDS Steinbrocken brauchst du die.',
    'Die Kutten haben letzte Woche alle Seile gekauft. Alle. Was machen die mit so viel Seil?',
]})
fig('LadenSalzFrau', 'VerdanturfTown_Mart', 'Zufall_EventScript_LadenSalzFrau', {0: [
    'Salz haben wir genug. Alles andere wird knapp, seit keine Boote mehr kommen.',
    'BELEBER holen ein besiegtes POKéMON zurück. Nimm lieber zwei mit, wenn du zu BERTOLD willst.',
]})

# ---------------------------------------------------------------- Windheide und Funkhöhe (v2.2)
fig('Piet', 'Windheide', 'Windheide_Text_PietPost', {0: [
    'PIET: Ich wandere jeden Tag zur Klippe und zurück. Seit dem grünen Licht schlafe ich schlecht.',
    'PIET: Oben bei der Station brummen die Drähte. Früher hat das Funkfeuer nachts geblinkt.',
    'PIET: PAMPULI frisst hier oben alles. Sogar meine Schnürsenkel.',
]}, kampf=True)
fig('Malte', 'Windheide', 'Windheide_Text_MaltePost', {0: [
    'MALTE: Ich zähle Vögel. Letztes Jahr dreihundert am Tag. Heute vier.',
    'MALTE: Ein PANZAERON hält jeden Sturm aus. Aber aufs Meer fliegt es nicht.',
]}, kampf=True)
fig('Sven', 'Windheide', 'Windheide_Text_SvenPost', {0: [
    'SVEN: Die ILKA da oben sagt, das Meer singt nachts. Ich hab versucht, es nachzuspielen.|Klingt scheiße.',
    'SVEN: Mein PACHIRISU mag keinen Regen. Hier oben regnet es immer.',
]}, kampf=True)
# v2.3.16 Easter Egg: DUELLANT TORBEN in der Nische oben links
fig('Duellant', 'Windheide', 'Windheide_Text_DuellantPost', {0: [
    'TORBEN: Meine Lebenspunkte sind auf null. Ich muss jetzt eine Runde aussetzen.|Oder zwei.',
    'TORBEN: Du hast nicht mal eine Karte gezogen! Wie hast du das gemacht?',
    'TORBEN: Ich lege drei Karten verdeckt und beende meinen Zug.|… Du bist dran. Hallo?',
    'TORBEN: Mein D. MAGIER trägt den Hut nicht zum Spaß. Darunter ist er vor dem Wind sicher.',
    'TORBEN: Hier oben auf der Heide ist das Spielfeld groß genug. Nur der Wind klaut die Karten.',
    'TORBEN: Der weiße Drache kommt zurück, wenn das Meer wieder ist wie früher. Das sagt mir mein Deck.|Komm dann wieder zu mir!',
]}, kampf=True)
# v2.3.18: TISCHTENNISSPIELER CHRISTIAN auf der Funkhöhe (oben rechts)
fig('Christian', 'Funkhoehe', 'Funkhoehe_Text_ChristianPost', {0: [
    'CHRISTIAN: Mein RELAXO steht an der Platte wie eine Wand.|Wenn es schläft, ist es eine Wand.',
    'CHRISTIAN: Satzball! … Ach nein, ich rede wieder mit mir selbst.',
    'CHRISTIAN: Beim Aufschlag muss der Ball erst auf meiner Seite aufkommen.|Bei RELAXO kommt er danach nie wieder hoch.',
    'CHRISTIAN: Hier oben auf der Klippe nimmt der Wind jeden Ball mit. Das gibt Drall.|Und dann liegt er im Meer.',
    'CHRISTIAN: RELAXO ist der beste Trainingspartner. Er bringt jeden Ball zurück, wenn er wach ist.|Er ist selten wach.',
]}, kampf=True)
# ---------------------------------------------------------------- Uhlenwald (v2.3.13)
# v2.3.18: ASS-TRAINER JULIAN in der Nische links
fig('Julian', 'Uhlenwald', 'Uhlenwald_Text_JulianPost', {0: [
    'JULIAN: Ein POKé-ASS trainiert jeden Tag. Auch im Nebel.|Gerade im Nebel.',
    'JULIAN: Mein ARBORETOSS hat sich gestern im Teich gesehen und eine Stunde lang die Federn gerichtet.',
    'JULIAN: Uhlen heißt Eulen, wusstest du das? Deshalb trainiere ich hier.',
    'JULIAN: Ich hab mal versucht, die BAUZ stubenrein zu kriegen.|Hat nicht geklappt.',
    'JULIAN: Wenn du das BAUZ siehst, sag ihm, dass ich es vermisse.|Meine Wohnung nicht.',
]}, kampf=True)
fig('Lasse', 'Uhlenwald', 'Uhlenwald_Text_LassePost', {0: [
    'LASSE: Mein Opa sagt, im Wünschelwald verläuft man sich nicht. Der Wald verläuft sich um einen herum.',
    'LASSE: Ganz hinten wohnen Leute in den Bäumen. Echt jetzt. Die reden mit keinem.',
    'LASSE: HORNLIU sticht. Aber nur, wenn man es an der Nase packt. Frag nicht.',
]}, kampf=True)
fig('Jasper', 'Uhlenwald', 'Uhlenwald_Text_JasperPost', {0: [
    'JASPER: Zu Hause redet keiner mehr. Seit Papa nicht vom Fischen zurück ist.|Hier zirpt wenigstens was.',
    'JASPER: VOLBEAT leuchten, wenn es dunkel wird. Im Nebel sieht man sie trotzdem. Als würden sie wen suchen.',
]}, kampf=True)
fig('Mattis', 'Uhlenwald', 'Uhlenwald_Text_MattisPost', {0: [
    'MATTIS: Beim alten Uhlenbaum ist es hell. Nur da. Als ob der Wald Luft holt.',
    'MATTIS: Die Leute aus dem Hain sagen, das Meer lügt.|Mehr sagen sie nicht. Nie.',
]}, kampf=True)
# ---------------------------------------------------------------- Lindenhag (v2.3.14), Baumdorf der HAINLEUTE
fig('LindenEspe', 'FortreeCity', '-', {0: [
    'ESPE: Das ist CELEBI. Der Hüter des Hains. Er wacht über die Zeit, sagen die Alten.|Gesehen hat ihn keiner von uns. Aber der Farn am Stein ist jeden Morgen frisch.',
    'ESPE: Wir bringen ihm Eicheln und Beeren. Dem Meer bringt man nichts.|Das Meer nimmt sich, was es will.',
    'ESPE: Eines Tages zeigt er sich wieder, heißt es. Wenn einer kommt, der nichts nimmt.',
]})
fig('LindenHasel', 'FortreeCity', '-', {0: [
    'HASEL: Salbei, Waldmeister, Bärlauch. Alles, was hier wächst, heilt. Nichts davon kommt vom Meer.',
    'HASEL: Du riechst nach Salz. Wasch dir die Hände am Bach, bevor du in ein Haus gehst. Das ist hier Sitte.',
    'HASEL: Die KNOFENSA fressen mir die Beete leer. Ich lass sie. Sie waren zuerst da.',
]})
fig('LindenUlme', 'FortreeCity', '-', {0: [
    'ULME: Meine Großmutter sagte, wir kamen von der Küste. Vor langer Zeit.|Warum wir gegangen sind, wusste sie selbst nicht mehr.',
    'ULME: Unten am Wasser gibt es Leute in grauen Kutten. Zwei waren hier. Sie wollten wissen, wie alt unsere Lieder sind.|VATER EIK hat sie weggeschickt. Sie kamen nicht wieder.',
    'ULME: Fremde kommen selten. Und wenn, dann suchen sie etwas.|Was suchst du?',
]})
fig('LindenAhorn', 'FortreeCity', '-', {0: [
    'AHORN: Von hier oben sieht man das Meer nicht. Darum haben die Ahnen so hoch gebaut, sagt man.|Ich glaube, sie hatten Angst vor etwas, das aus dem Wasser kommt.',
    'AHORN: Unsere Brücken halten. Sie haben immer gehalten. Nur bei Wind von See knarren sie, als würden sie reden.',
]})
fig('LindenWeide', 'FortreeCity', '-', {0: [
    'WEIDE: Wenn der Nebel vom Meer her kommt, geht keiner hinunter. Nie. So war es immer.',
    'WEIDE: Das Lied, das unsere Kinder singen, ist älter als jeder Baum hier.|Keiner weiß mehr, was es bedeutet. Wir singen es trotzdem.',
]})
fig('LindenFarn', 'FortreeCity', '-', {0: [
    'FARN: Ich sing dir das Lied vor! “Wird das Wasser kalt und still, geh in die Bäume, wer leben will.”|Weiter weiß ich nicht. Keiner weiß weiter.',
    'FARN: Ich war noch nie am Meer. Mama sagt, da gehen Leute hinein und kommen nicht wieder.',
]})
fig('LindenMistel', 'FortreeCity', '-', {0: [
    'MISTEL: Warst du schon in der Halle? Da drin drehen sich die Türen, wenn man dagegen läuft!',
    'MISTEL: Die KÄFER-POKéMON hier sind lieb. Nur HORNLIU nicht. Das sticht.',
]})
fig('LindenEibe', 'FortreeCity', '-', {0: [
    'EIBE: Das ist die Halle der Harmonie. VATER EIK nimmt dort die Prüfung des wahren Glaubens ab.|Keiner muss sie ablegen. Wer sie besteht, dem schenkt der Hain ein Kind des Waldes.',
    'EIBE: Drei Stationen: STILLE, EINKLANG, GABE. Danach VATER EIK.|Seine POKéMON sind alt wie der Wald. Und sie mögen kein Wasser.',
]})
fig('LindenBuche', 'FortreeCity_House1', '-', {0: [
    'BUCHE: Nimm dir, was dort liegt. Der Hain gibt gern.|Er will nur nichts zurück, was einem anderen gehört.',
    'BUCHE: Mein Mann hat früher Holz an die Küste gebracht. Seit die Kutten da sind, geht keiner mehr hinunter.',
]})
fig('LindenLinde', 'FortreeCity_House2', '-', {0: [
    'LINDE: In meiner Truhe liegt die Chronik des Hains. Die ersten Seiten sind leer.|Nicht verblichen. Leer. Als hätte jemand beschlossen, es nicht aufzuschreiben.',
    'LINDE: Die Ahnen kamen in einer kalten Nacht. Das Meer war still, ganz still.|Das steht auf der ersten Seite, die beschrieben ist. Mehr nicht.',
    'LINDE: Kalt und still. So war es damals. Und jetzt erzählen die Kinder, unten an der Küste ist es wieder so.',
]})
fig('LindenEsche', 'FortreeCity_House3', '-', {0: [
    'ESCHE: Ich schnitze CELEBI für die Kinder. Jedes bekommt eins, sobald es laufen kann.',
    'ESCHE: Die Wurzel da drüben nimm ruhig mit. Sie hält einen fest, sagt man. Damit einen nichts fortträgt.',
]})
fig('LindenHolunder', 'FortreeCity_House4', '-', {0: [
    'HOLUNDER: Das ist VATER EIKs Haus. Er ist in der Halle. Er ist fast immer in der Halle.',
    'HOLUNDER: VATER EIK ist der Älteste. Er erinnert sich an Dinge, an die sich sonst keiner erinnert.|Sagt er jedenfalls.',
]})
fig('LindenKnud', 'FortreeCity_House5', '-', {0: [
    'KNUD: Ich war Fischer. Unten an der Küste, lange vor deiner Zeit.|Eines Morgens hab ich das Netz liegen lassen und bin in den Wald gegangen. Die hier haben mich aufgenommen.',
    'KNUD: Unten sagen sie, das Meer gibt zurück. Hier oben sagen sie, das Meer lügt.|Ich weiß nicht, wer recht hat. Ich geh nicht mehr hinunter.',
]})
fig('LindenKiefer', 'FortreeCity_DecorationShop', '-', {0: [
    'KIEFER: Das ist das Vorratshaus. Honig, Nüsse, getrocknete Beeren. Für den Winter.',
    'KIEFER: Salz haben wir keins. Wir essen nichts, was vom Meer kommt.',
]})
# Halle der Harmonie (FortreeCity_Gym): Hüter nach dem Kampf
fig('HalleErle', 'FortreeCity_Gym', 'FortreeCity_Gym_Text_ErlePost', {0: [
    'ERLE: Du kämpfst laut. Das Meer ist auch laut.|Die STILLE wartet weiter hinten.',
    'ERLE: Hast du gemerkt, wie die Türen knarren? Das ist der Wald, der lacht.',
]}, kampf=True)
fig('HalleHolm', 'FortreeCity_Gym', 'FortreeCity_Gym_Text_HolmPost', {0: [
    'HOLM: Mein MYRAPLA hat noch nie einen Krebs gesehen. Jetzt weiß es, wie die zwicken.',
    'HOLM: Beim EINKLANG fragt der Alte, was du tust. Nicht, was du denkst.',
]}, kampf=True)
fig('HalleTanne', 'FortreeCity_Gym', 'FortreeCity_Gym_Text_TannePost', {0: [
    'TANNE: Die GABE ist die schwerste Station. Die meisten geben das Falsche.',
    'TANNE: VATER EIK wartet ganz oben. Er wartet schon sehr lange.',
]}, kampf=True)
fig('FunkHinrich', 'Funkhoehe', '-', {0: [
    'HINRICH: Ich mach hier oben das Wetter. Also, ich messe es. Machen tut es keiner.',
    'HINRICH: Der Mast fürs Funkfeuer steht wie immer. Strom ist auch da. Und trotzdem bleibt er dunkel.',
    'HINRICH: ILKA redet seit Wochen nur mit ihren Bändern. Sei nicht beleidigt, wenn sie dich anschnauzt.',
], 36: [
    'HINRICH: ILKA hat sich eingeschlossen. Das macht sie nur, wenn sie was gefunden hat.',
    'HINRICH: Eine Stimme auf ihrer Frequenz? Dann ist das kein Zufall. Auf die hört sonst keiner.',
    'HINRICH: Wenn ILKA so weit ist, will sie kämpfen. ELEKTRO-POKéMON. BODEN-POKéMON helfen dagegen.',
], 39: [
    'HINRICH: Das Funkfeuer blinkt wieder. Ich hab es eine Stunde lang angestarrt. Wie ein Kind.',
    'HINRICH: Ein grünes LANTURN? ILKA spinnt nicht. Wenn sie sagt, es ist ein LANTURN, dann ist es eins.',
    'HINRICH: Aufs Wasser kommst du nur mit einem Boot. Oder mit einem POKéMON, das dich trägt.',
]})
fig('FunkGesa', 'Funkhoehe', '-', {0: [
    'GESA: Von hier oben hab ich früher die Boote gezählt. Jetzt zähle ich die Tage.',
    'GESA: Nachts, wenn der Wind still ist, hört man das Wasser unten summen. Wie ein Lied ohne Worte.',
    'GESA: Im Norden kommt das Watt. Bei Ebbe läuft man bis zur alten Kirche. Sagen die Alten.',
], 39: [
    'GESA: Das rote Licht da oben! Mein Mann hat immer gesagt: Solange das blinkt, findet er heim.',
    'GESA: Heute Nacht hab ich das grüne Licht auch gesehen. Ich hab das Fenster zugemacht.',
]})
fig('StationJonte', 'MauvilleCity_Gym', 'Funkstation_Text_JonteDanach', {0: [
    'JONTE: Die Bänder hören Musik, sagt ILKA. Darum spiele ich ihnen was vor. Glaub ich jedenfalls.',
    'JONTE: Nachts, wenn das Meer singt, spiele ich nicht. Da hört man nur noch zu.',
]}, kampf=True)
fig('StationMareike', 'MauvilleCity_Gym', 'Funkstation_Text_MareikeDanach', {0: [
    'MAREIKE: Wer über ein Kabel stolpert, reißt ILKA den Kopf ab. Meinen auch.',
    'MAREIKE: ILKA war früher Funkerin auf einem Frachter. Die hört Sachen, die keiner hört.',
]}, kampf=True)
fig('StationFinn', 'MauvilleCity_Gym', 'Funkstation_Text_FinnDanach', {0: [
    'FINN: Wenn ich groß bin, baue ich auch einen Mast. Einen höheren!',
    'FINN: ILKA sagt, Strom ist wie das Meer. Er geht immer den leichtesten Weg.',
]}, kampf=True)
fig('StationKalle', 'MauvilleCity_Gym', 'Funkstation_Text_KalleDanach', {0: [
    'KALLE: Die Schalter im Boden hat ILKA selbst gelötet. Einer davon brummt falsch. Hör mal hin.',
    'KALLE: Seit das Funkfeuer aus ist, sind wir alle hier drin. Draußen ist es zu still.',
]}, kampf=True)
fig('StationArne', 'MauvilleCity_Gym', 'Funkstation_Text_ArneDanach', {0: [
    'ARNE: WATTZAPF klettert in die Geräte und frisst den Strom. ILKA hasst das.',
    'ARNE: Das AKKUP ist eine Batterie mit Beinen. Ich lade damit nachts mein Radio.',
]}, kampf=True)
fig('CenterFunkMann', 'FortreeCity_PokemonCenter_1F', '-', {0: [
    'Ich war Funker auf einem Fischkutter. Jetzt sitze ich hier und höre nichts mehr.',
    'Gegen ELEKTRO-POKéMON helfen BODEN-POKéMON. In der WINDHEIDE laufen PAMPULI herum.',
]})
fig('CenterFunkFrau', 'FortreeCity_PokemonCenter_1F', '-', {0: [
    'Mein Mann fährt nicht mehr raus. Er sitzt nur am Radio und wartet auf eine Stimme, die nicht kommt.',
    'Die Leute aus dem Norden erzählen, im Watt läuten nachts Glocken. Unsinn, oder?',
]})
fig('LadenFunkMann', 'FortreeCity_Mart', '-', {0: [
    'Hier oben kauft man Para-Heiler kistenweise. Die Elektro-Viecher kitzeln ganz schön.',
    'Hyperbälle gibt es hier auch. Für die PANZAERON am Weg brauchst du die.',
]})

# ---------------------------------------------------------------- Möbel, Regale, Fernseher (in allen Häusern)
moebel('Bilderbuecher', 'data/scripts/check_furniture.inc', 'EventScript_PictureBookShelf', [
    'Bilderbücher über POKéMON. Auf einem Buch steht: “Das Meer und seine Kinder”.',
    'Ein Bilderbuch über einen Leuchtturm, der nie ausgeht. Die Seiten sind abgegriffen.',
    'Bilderbücher. In einem ist ein KRABBY mit Bleistift dazugemalt.',
])
moebel('Buecher', 'data/scripts/check_furniture.inc', 'EventScript_BookShelf', [
    'Bücher über Knoten, Gezeiten und Wetterzeichen.',
    'Ein altes Logbuch. Die letzten Seiten sind leer.',
    '“Sagen der Stillen Küste”. Ein Lesezeichen steckt beim Kapitel über das singende Wasser.',
    'Ein Kochbuch. Fast jedes Rezept beginnt mit: “Man nehme einen frischen Fisch.”',
])
moebel('CenterRegal', 'data/scripts/check_furniture.inc', 'EventScript_PokemonCenterBookShelf', [
    'Zeitschriften. “KÜSTENBOTE: Kein Fang seit drei Wochen”.',
    'Ein Ratgeber: “Erste Hilfe für angespülte POKéMON”.',
    'Alte Hefte über Kämpfe. Auf einem Titelbild jubelt EDDA mit ihrem PELIPPER.',
])
moebel('Vase', 'data/scripts/check_furniture.inc', 'EventScript_Vase', [
    'Eine Vase mit getrockneten Strandblumen.',
    'In der Vase stecken Möwenfedern statt Blumen.',
])
moebel('Muelleimer', 'data/scripts/check_furniture.inc', 'EventScript_EmptyTrashCan', [
    'Der Mülleimer ist leer.',
    'Im Mülleimer liegt nur ein zerrissener Zettel: “…KOMM HEIM…”',
])
moebel('LadenRegal', 'data/scripts/check_furniture.inc', 'EventScript_ShopShelf', [
    'Die Regale sind halb leer. Es kommt kaum noch Ware.',
    'Ganz hinten im Regal liegen noch ein paar Tränke.',
    'Ein Schild: “Seile und Laternen ausverkauft.”',
])
moebel('Bauplan', 'data/scripts/check_furniture.inc', 'EventScript_Blueprint', [
    'Ein Bauplan für ein Boot. Jemand hat “NIE FERTIG” darüber geschrieben.',
    'Ein Plan der Küste mit vielen Kreuzen auf dem Wasser.',
])
moebel('Fernseher', 'data/scripts/tv.inc', 'EventScript_TV', [
    'Im Fernsehen: “Weiter keine Spur von den vermissten Fischern aus GRAUWASSER.”',
    'Im Fernsehen läuft der Wetterbericht: “Windstille an der ganzen Küste. Wie seit Wochen.”',
    'Ein Quiz im Fernsehen. Die Frage: “Wie viele Arme hat ein TENTACOOL?” Keiner weiß es.',
    'Rauschen. Dann ganz kurz eine Stimme: “…das Meer gibt zurück…” Dann wieder Rauschen.',
    'Eine Kochsendung. Heute ohne Fisch.',
])

# ---------------------------------------------------------------- Ausgabe
# {VATER} = Name des POKéMON des Vaters (v2.3.15, KRABBY oder KINGLER, Special VaterMon_Puffern
# setzt STR_VAR_1); umbrochen wird mit der längeren Form KINGLER.
def wrap(t, w=30):
    t = t.replace('{VATER}', 'QQQQQQQ')
    seiten = []
    for s in t.split('|'):
        zeilen = textwrap.wrap(s, w, break_long_words=False)
        out = zeilen[0]
        for i, z in enumerate(zeilen[1:]): out += ('\\n' if i == 0 else '\\l') + z
        seiten.append(out)
    return '\\p'.join(seiten).replace('QQQQQQQ', '{STR_VAR_1}')
def string(t):
    s = wrap(t) + '$'
    return ''.join(f'\t.string "{p}"\n' for p in re.split(r'(?<=\\[npl])', s) if p)

out = ['@ Erzeugt von tools/claude/npc_texte.py (Aufräumen). Nicht von Hand ändern.\n']
for name, f in F.items():
    L = f'Zufall_EventScript_{name}'
    if f['moebel']: out.append(f'{L}::\n\tlockall\n')
    else: out.append(f'{L}::\n\tlock\n\tfaceplayer\n')
    if f['schrei']: out.append(f'\tplaymoncry {f["schrei"]}, CRY_MODE_NORMAL\n')
    if any('{VATER}' in t for ts in f['saetze'].values() for t in ts): out.append('\tspecial VaterMon_Puffern\n')
    stufen = sorted(f['saetze'], reverse=True)
    for st in stufen:
        if st: out.append(f'\tgoto_if_ge {STORY}, {st}, {L}_ab{st}\n')
        else: out.append(f'\tgoto {L}_ab0\n')
    for st in stufen:
        texte = f['saetze'][st]
        out.append(f'{L}_ab{st}:\n\trandom {len(texte)}\n')
        for i in range(1, len(texte)): out.append(f'\tgoto_if_eq VAR_RESULT, {i}, {L}_ab{st}_{i}\n')
        for i in range(len(texte)):
            out.append(f'{L}_ab{st}_{i}:\n' if i else '')
            out.append(f'\tmsgbox Zufall_Text_{name}_{st}_{i}, MSGBOX_DEFAULT\n')
            if f['schrei']: out.append('\twaitmoncry\n')
            if f['alt'] == 'EventScript_TV': out.append('\tspecial TurnOffTVScreen\n')
            out.append('\treleaseall\n\tend\n' if f['moebel'] else '\trelease\n\tend\n')
    out.append('\n')
for name, f in F.items():
    for st, texte in f['saetze'].items():
        for i, t in enumerate(texte):
            for z in re.split(r'\\[npl]', wrap(t).replace('{STR_VAR_1}', 'KINGLER')):
                assert len(z) <= 32, (name, z)
            out.append(f'Zufall_Text_{name}_{st}_{i}:\n{string(t)}\n')
open(root + '/data/scripts/zufallstexte.inc', 'w').write(''.join(out))

# Karten und Trainer-Skripte umhängen
for name, f in F.items():
    if f['moebel']:
        p = f'{root}/{f["karte"]}'; s = open(p).read(); kopf = f'{f["alt"]}::\n'
        neu = f'{kopf}\tgoto Zufall_EventScript_{name}\n'
        if neu not in s:
            assert kopf in s, f['alt']; s = s.replace(kopf, neu, 1); open(p, 'w').write(s)
        continue
    if f['kampf']:
        p = f'{root}/data/maps/{f["karte"]}/scripts.inc'; s = open(p).read()
        alt = f'\tmsgbox {f["alt"]}, MSGBOX_AUTOCLOSE\n'
        if alt in s: s = s.replace(alt, f'\tgoto Zufall_EventScript_{name}\n'); open(p, 'w').write(s)
        continue
    p = f'{root}/data/maps/{f["karte"]}/map.json'; j = json.load(open(p))
    for o in j['object_events']:
        if o['script'] == f['alt']: o['script'] = f'Zufall_EventScript_{name}'
    open(p, 'w').write(json.dumps(j, indent=2) + '\n')
es = root + '/data/event_scripts.s'; s = open(es).read()
if 'zufallstexte.inc' not in s:
    s = s.replace('\t.include "data/maps/Leuchtturmspitze/scripts.inc"\n', '\t.include "data/maps/Leuchtturmspitze/scripts.inc"\n\t.include "data/scripts/zufallstexte.inc"\n')
    assert 'zufallstexte.inc' in s
    open(es, 'w').write(s)
print(len(F), 'Figuren,', sum(len(t) for f in F.values() for t in f['saetze'].values()), 'Texte')
