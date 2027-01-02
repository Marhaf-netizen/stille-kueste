# Spielstände für Tests

Echte Spielstände (128 KB Flash, wie „SICHERN“ im Spiel). Sie passen zu jeder neuen ROM,
anders als die Savestates (/tmp/*.state). Laden mit `spielstand.py` (`lade`, `sichere`).

| Datei | Ort | Story-Stand |
| --- | --- | --- |
| 01_vor_edda.sav | Leuchtturm, vor EDDA | 12 |
| 02_deichweg.sav | Deichweg, oben | 16 |
| 03_fennhusen.sav | Fennhusen, nach Okkes Hinweis (vor LORENZEN) | 18 |
| 04_salzhoeft.sav | Salzhöft, vor dem Siedehaus | 28 |
| 05_funkhoehe.sav | Funkhöhe, ILKA in der Station | 36 |
| 06_stand39.sav | Funkstation, nach dem Funkfeuer (Ende v2.3.14) | 39 |
| 07_vater_kingler.sav | wie 06, KINGLER mit Merkmal des Vaters (v2.3.15, aus `vater_test.py`) | 39 |
| 08_duellant.sav | Windheide (8,6) vor der Nische, DUELLANT TORBEN besiegt (v2.3.16, aus `duellant_test.py`) | 39 |
| 09_kerbe.sav | wie 07 (Funkstation), KINGLER des Vaters als KINGLER mit Kerbe (v2.3.17, aus `kerbe_test.py`) | 39 |
| 10_julian.sav | Uhlenwald (7,16) vor JULIANs Nische, JULIAN besiegt, BAUZ Lv 5 im Team (v2.3.18, aus `julian_christian_test.py` A) | 16 |
| 11_christian.sav | Funkhöhe (19,6) unter CHRISTIAN, CHRISTIAN besiegt (v2.3.18, aus `julian_christian_test.py` C) | 36 |
| 12_seeweg.sav | SEEWEG (18,4) vor der Hafeneinfahrt von WATTENHAVEN, surfend mit KLIPPs LAPRAS im Team, ONNO besiegt (v2.4, aus `seeweg_test.py`) | 40 |
| 13_glumanda.sav | KLIPPENPFAD (3,24) vor der leeren Nische, GLUMANDA Lv 5 (1 KP, OT ULF) im Team, ULF besiegt (v2.4.1, aus `glumanda_test.py` A, Start 01) | 12 |
| 14_strand.sav | GRAUWASSER-STRAND (10,6) unter der neuen Baumreihe, Abend (v2.4.2, aus `baum_test.py --sichern`, Start 13) | 12 |
| 15_turmspitze.sav | TURMSPITZE (14,10) auf der neuen Galerie nach der Szene, EDDA besiegt (v2.4.3, aus `leuchtturm_test.py --sichern`, Start 01) | 14 |
| 16_zimmer_danke.sav | Zimmer im Elternhaus (6,2) unter dem Zettel „DANKE“, nach dem Lesen (v2.4.4, aus `kacheln_test.py --sichern`, Start 14) | 12 |
| 17_wattenhaven.sav | WATTENHAVEN (20,13) vor der GEZEITENUHR, Flut, SMILLA getroffen, STERNENSTÜCK im Watt gefunden, KLIPPs LAPRAS im Team (v2.5, aus `wattenhaven_test.py`, Start 12) | 41 |
| 18_wanderduenen.sav | WATTENHAVEN (38,16) unter MAIK auf der Lichtung, MAIK besiegt, DÜNENKRAUT abgegeben (TM PSYCHOKINESE), SCHRIFTLESER im Beutel, DÜNENRUINE besucht (v2.5.1, aus `wanderduenen_test.py`, Start 17) | 41 |
| 19_regirock.sav | DÜNENRUINE (8,23) vor der offenen Pforte, REGIROCK von HARK und FENNA geraubt; KINGLER kann ZERTRÜMMERER (Attacke 1, von der Test-ROM gelehrt) (v2.5.2, aus `regirock_test.py`, Start 18) | 41 |
| 20_tiefe_zeichen.sav | SALZHÖFT-LAGERHAUS (2,4) über SÜNJE, SÜNJE erneut besiegt (Kampfübergang mit dem Zeichen der TIEFE) (v2.5.3, aus `tiefe_zeichen_test.py`, Start 04) | 28 |
| 21_entwicklungsitems.sav | DÜNENRUINE (4,29) unter dem FINSTERSTEIN, aufgehoben (v2.5.4, aus `entwicklungsitems_test.py` F, Start 19) | 41 |
| 22_ep_teiler.sav | KELLER der APOTHEKE (16,11) über dem Ball, Kellerszene erneut gespielt, EP-TEILER im Beutel (v2.5.5, aus `korrekturen_v255_test.py`, Start 04; Test-ROM) | 28 |
| 23_lagerhaus.sav | SALZHÖFT (17,14) vor der Siedehaustür, nach dem Klopfen; offene Kiste im LAGERHAUS angesehen (v2.5.6, aus `lagerhaus_hinweis_test.py`, Start 04) | 28 |
| 24_bergrand.sav | KLIPPENPFAD (5,2) vor dem Höhleneingang am Nordrand, nach dem Blick auf die neuen Bergränder in ANKERBRÜCK (v2.5.7, aus `bergrand_test.py`, Start 04; Test-ROM) | 28 |
| 25_irrlichtmoor.sav | IRRLICHTMOOR (11,20) vor der Hüttentür, MARIN 2 besiegt, Rätsel gelöst (mit Sturz), Versteck einmal betreten, aber nicht durchsucht (v2.5.8, aus `moor_test.py A --sichern`, Start 03) | 20 |
| 26_vor_bertold.sav | SIEDEHAUS (13,10) direkt vor BERTOLD, Salzsieder auf dem Weg besiegt, neue Levelkurve (v2.5.8.1, aus `salzhoeft_kurve_test.py --sichern`, Start 23) | 28 |
| 27_weckszene.sav | GRAUWASSER (8,9) vor dem Haus, neues Spiel mit Weckszene (Radio) und Startszene gespielt, KRABBY im Team, noch ohne POKéDEX (v2.5.10, aus `radio_test.py --sichern`, Start: neues Spiel) | 0 |
| 28_orden_karte.sav | LABOR in ANKERBRÜCK (8,2) am Tisch nach der Morgen-Szene mit KLIPPs neuer Erklärung zu Wärtern und ORDEN (v2.5.11, aus `orden_text_test.py --sichern`, Start 15) | 15 |
| 29_medaillon.sav | LABOR in ANKERBRÜCK (8,2) am Tisch nach der Morgen-Szene, VATERS MEDAILLON im Beutel (FLAG\_MEDAILLON) (v2.5.12, aus `medaillon_test.py --sichern`, Start 15) | 15 |
| 30_finale_leichter.sav | SALZHÖFT (10,9) am Morgen nach dem Akt-1-Finale mit der neuen, leichteren Kurve (MARIN 3 alle Lv 24, GRETE 24/25/26), BERTOLD, MARIN und GRETE besiegt, KRABBY Lv 23 wie vor BERTOLD (v2.5.12.1, aus `finale_kurve_test.py --sichern`, Start 26) | 33 |
| 31_lapras20.sav | SEEWEG (18,4) surfend vor der Hafeneinfahrt von WATTENHAVEN, KLIPPs LAPRAS mit Lv 20 im Team, ONNO besiegt (v2.5.12.2, aus `seeweg_test.py --neu`, Start 09) | 40 |
| 32_glutstube.sav | WINDHEIDE (17,16) vor HARDERs Hütte, Sturmnacht gespielt (HAUKE und TALKE besiegt), FEURIGEL Lv 20 im Team, PANFLAM und FLEMMLI bleiben in der Hütte (v2.5.13, aus `glutstube_test.py`, Start 08) | 39 |
| 33_funkstrand.sav | FUNKHÖHE (7,14) vor der Tür des verschobenen Centers (seit v2.5.13.4 Tür 7,13), Strand und Treppe einmal begangen (v2.5.13.1, erneuert in v2.5.13.4, aus `funkhoehe_strand_test.py`, Start 11) | 36 |
| 34_itemradar.sav | WANDERDÜNEN (33,26) vor dem versteckten Item, ITEMRADAR von SMILLA nachgereicht und einmal benutzt (v2.5.13.5, aus `itemradar_test.py` B, Start 18) | 41 |
| 35_salzgrotte.sav | FUNKHÖHE (11,9) vor der Station nach ILKAs Szene, SALZGROTTE durchquert (alle fünf Trainer besiegt, ILKA auf B3F gefunden), Tür offen (v2.5.13.2, erneuert in v2.5.13.9, aus `salzgrotte_test.py`, Start 30) | 36 |
| 36_duenen_seeweg.sav | WANDERDÜNEN (20,17) im glatten Sand, neue Figuren geladen, PUDERSAND, HYPERTRANK und TM SANDSTURM aufgehoben, GERRIT, TAMMO und ELSKE besiegt (v2.5.13.3, aus `seeweg_duenen_test.py` D, Start 34) | 41 |
| 37_freigestellt.sav | FUNKHÖHE (11,9) vor der Funkstation, Gebäude freigestellt (v2.5.13.4, aus `freistellen_test.py`, Start 33) | 36 |
| 38_kutten_weg.sav | IRRLICHTMOOR (14,10) auf HAUKEs Platz, HAUKE und TALEA besiegt und verschwunden (v2.5.13.10, aus `kutten_siedehaus_test.py A --sichern`, Start 04) | 28 |
| 39_salzgrotte_umbau.sav | SALZGROTTE 1F (31,30) unter der neuen Felsstufe, Umbau durchlaufen: ZAUBERWASSER im Wassergang, TM SCHAUFLER und AP-PLUS aus den Taschen; erstes POKéMON kann ZERTRÜMMERER und STÄRKE (Attacke 3 und 4, von der Test-ROM gelehrt), KLIPPs LAPRAS im Team (v2.5.13.9, aus `salzgrotte_umbau_test.py`, Start 35; Test-ROM) | 36 |
| 40_schrift_alten.sav | SALZGROTTE B1F (45,13) am Ende des Wassergangs über der offenen Nische, Punkt-Tafel (33,11) mit SCHRIFTLESER gelesen, still gestanden, GLÜCKS-EI aufgehoben; SCHRIFTLESER, ZERTRÜMMERER/STÄRKE (Attacke 3 und 4) und KLIPPs LAPRAS von der Test-ROM (v2.5.13.7, aus `schrift_alten_test.py` B, Start 35; Test-ROM) | 36 |
| 41_salzgrotte_wasserfall.sav | SALZGROTTE B1F (40,6) am Ufer über dem neuen See im Stil der Meteorfälle, Wasserfall angesehen (Text gelesen); SCHRIFTLESER, ZERTRÜMMERER/STÄRKE und KLIPPs LAPRAS wie in Stand 40 (v2.5.13.8, aus `meteor_salz_test.py`, Start 40) | 36 |
| 42_pflegestation.sav | WATTENHAVEN (28,24) vor der Tür der Pflegestation, falsche Pflegestation gelöst: KNUDSEN besiegt und abgeführt, HYDROPI Lv 20 im Team, TOMKE im FUNKRAUM hat erzählt (v2.5.14, aus `pflegestation_test.py`, Start 17) | 41 |
| 43_angeln.sav | WATTENHAVEN (24,24) über dem Anleger, ANGEL (per Speicher wie von HINRICH) und PROFIANGEL vom Angler, ein geangeltes KARPADOR im Team (v2.5.15, aus `angeln_test.py` B, Start 42) | 41 |
| 44_chanti.sav | UHLENWALD (16,10) auf der Lichtung unter CHANTIs Platz, CHANTI besiegt, EVOLI Lv 10 im Team (v2.5.16, aus `chanti_test.py`, Start 10) | 16 |
| 45_feenwald.sav | FEENWALD (20,13) auf dem Platz vor dem Teich unter CHANTI, BLÜTENPFAD mit allen fünf Trainern gespielt, CHANTI (Kampf 2, seit v2.5.17.1 mit QUAPSEL und TOGETIC) besiegt; Orden 2 und ZERSCHNEIDER (Attacke 1) vom Test gesetzt, FLAG\_CHANTI\_EVOLI gesetzt, aber kein EVOLI im Team (v2.5.17, aus `feenwald_test.py`, Start 03) | 18 |
| 46_kaumalat.sav | WANDERDÜNEN (20,17) im glatten Sand, CAMPER BENNO besiegt und Nachtext gelesen, wildes KAUMALAT Lv 22 gefangen (im Team, POKéDEX gefangen; per gesetztem Zufallswert) (v2.5.18, aus `kaumalat_test.py`, Start 36) | 41 |
| 47_schule.sav | WATTENHAVEN (36,7) vor der Tür der SCHULE, Quest von HERRN ZINTL ganz gespielt (beide Kämpfe, RAICHU, TM DONNERBLITZ im Beutel) (v2.5.19, aus `schule_test.py`, Start 43) | 41 |
| 48_fahrrad.sav | ANKERBRÜCK (10,20) auf dem FAHRRAD (registriert), Auftrag SCHWALBINI erledigt, FAHRRAD von ROLF im Beutel (v2.5.20, aus `fahrrad_test.py`, Start 24) | 28 |
| 49_safari.sav | FENNHUSEN (17,22) vor der Tür der MOOR-SAFARI, Eingangshaus einmal besucht (v2.5.21, aus `safari_test.py`, Start 03) | 18 |
| 50_rungholt.sav | WATTENHAVEN (2,12) am Westrand des Watts bei Ebbe, aus RUNGHOLT zurück: SMILLA kennt die Furt, Ankunftsszene gespielt, TEDE hat erzählt, DÜSTERUMHANG aufgehoben (v2.6, aus `rungholt_test.py`, Start 47) | 44 |
| 51_ilka_regirock.sav | WANDERDÜNEN (26,11) vor der Ruine nach ILKAs Abschied: ILKA am Eingang getroffen, Doppelkampf mit ILKA gegen HARK und FENNA gewonnen, REGIROCK geraubt (v2.6.2, aus `ilka_regirock_test.py` A, Start 18; Test-ROM, KINGLER kann ZERTRÜMMERER) | 41 |
| 52_kirchturm.sav | KIRCHTURM von RUNGHOLT (7,4) vor SMILLA nach dem Sieg: Kirchentür offen, alle drei Trainer besiegt, ZAUBERWASSER, GLOCKENORDEN, VM SURFER, Glockenlicht („6 von 8“), LAPRAS behalten (Originaltrainer = Spieler); Tide bei Flut (v2.7, aus `kirchturm_test.py`, Start 50; seit v2.8 neu erzeugt, vorher war das behaltene LAPRAS kaputt) | 47 |
| 53_kloster.sav | KLOSTER STILLWASSER (10,16) vor dem GÄSTEHAUS: KLOSTERWEG mit allen vier Trainern, alle sechs Items (OVALER STEIN, HYPERTRANK, DUFTBEUTEL, SAHNEHÄUBCHEN, LEUCHTSTEIN, beide TEESCHALEN), MUTTER AGNES hat erzählt, RIEKE hat zugesagt (kommt in die Basis, WANDLER noch nicht eingebaut) (v2.8, aus `kloster_test.py`, Start 52; der Weg RUNGHOLT → FUNKHÖHE ist per Spielstand übersprungen) | 48 |
| 54_kreuzgang.sav | KLOSTERKIRCHE (11,3) vor der Turmschwester: AGNES hat den KREUZGANG geöffnet (Antwort Ja), AGNES besiegt, SCHWEIGEORDEN (Orden 6), VM KASKADE, TM GEDANKENGUT, KLOSTERLICHT brennt (7 von 8); im KREUZGANG nur ALMUT besiegt, die übrigen sechs Trainer nicht (Rätsel per Spielstand übersprungen) (v2.9, aus `kreuzgang_test.py`, Start 53) | 50 |

Erzeugt am 26.12.2026 aus den Zuständen des vollen Durchlaufs von v2.3.14.
Jedes neue Paket legt am Ende seiner neuen Inhalte einen weiteren Stand an (nächste Nummer,
z. B. `07_wattenhaven.sav`) und trägt ihn hier ein. Ein Prüfpaket erneuert alle Stände
aus seinem vollen Durchlauf.
