@ Die Stille Küste (v2.3.8): Nebenquest „Der Trittbrettfahrer“ in Fennhusen (Pflicht).
@ VAR_TRITTBRETT: 0 LORENZEN nicht gesprochen, 1 gesprochen, 2 ZETTEL MIT CODE, 3 Kellertür offen,
@ 4 Kellerszene vorbei (HINNERK tot, Keller = BASIS). Ab Stand 24 (Moorlaterne) steht LORENZEN in
@ Fennhusen; bei Stand 24 sperrt er den Weg ins Moor (VAR_TEMP_2 = 1 aus ON_TRANSITION, Trigger 7-9,1).
@ Fälle am Brett: JELLE (Mutter ANTJE), FLOCKE (EVOLI von SÖNKE), BRUNO (FUKANO von OKKE),
@ VAR_AUFTRAG_*: 0 unbekannt, 1 Zettel genommen, 2 gefunden (nach der Kellerszene), 3 Lohn abgeholt.
@ Figuren: special Trittbrett_Figuren (src/trittbrett.c, aufgerufen aus Vermisst_Figuren).

@ ---------------------------------------------------------------- LORENZEN in Fennhusen

@ aus Fennhusen_OnTransition
Trittbrett_EventScript_Laden::
	setvar VAR_TEMP_2, 0
	goto_if_ne VAR_UNUSED_0x404E, 24, Trittbrett_EventScript_LadenEnde
	goto_if_ge VAR_TRITTBRETT, 4, Trittbrett_EventScript_LadenEnde
	setvar VAR_TEMP_2, 1
Trittbrett_EventScript_LadenEnde:
	return

@ Trigger am Weg ins Moor (7-9,1)
Trittbrett_EventScript_Sperre::
	lockall
	applymovement LOCALID_FENN_LORENZEN, Common_Movement_FaceLeft
	waitmovement 0
	playse SE_PIN
	applymovement LOCALID_FENN_LORENZEN, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	goto_if_eq VAR_TRITTBRETT, 0, Trittbrett_EventScript_SperreErst
	msgbox Trittbrett_Text_Sperre, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkDown
	waitmovement 0
	releaseall
	end

Trittbrett_EventScript_SperreErst:
	call Trittbrett_EventScript_Vorstellung
	call Trittbrett_EventScript_ZettelGeben
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkDown
	waitmovement 0
	releaseall
	end

Trittbrett_EventScript_Lorenzen::
	lock
	faceplayer
	goto_if_ge VAR_TRITTBRETT, 2, Trittbrett_EventScript_LorenzenHinweis
	call_if_eq VAR_TRITTBRETT, 0, Trittbrett_EventScript_Vorstellung
	call Trittbrett_EventScript_ZettelGeben
	release
	end

Trittbrett_EventScript_LorenzenHinweis:
	msgbox Trittbrett_Text_Hinweis, MSGBOX_DEFAULT
	release
	end

Trittbrett_EventScript_Vorstellung:
	msgbox Trittbrett_Text_Vorstellung, MSGBOX_DEFAULT
	setvar VAR_TRITTBRETT, 1
	return

@ Den Zettel gibt es nur mit dem POKéMON des Vaters (KRABBY oder KINGLER) im Team
Trittbrett_EventScript_ZettelGeben:
	msgbox Trittbrett_Text_Rezept, MSGBOX_DEFAULT
	special Trittbrett_HatKrabby
	goto_if_eq VAR_RESULT, FALSE, Trittbrett_EventScript_OhneKrabby
	special VaterMon_Puffern
	msgbox Trittbrett_Text_MitKrabby, MSGBOX_DEFAULT
	giveitem ITEM_ZETTEL_CODE
	setvar VAR_TRITTBRETT, 2
	setmetatile 19, 15, 0x2A5, FALSE   @ Tür der APOTHEKE ab jetzt offen
	special DrawWholeMapView
	msgbox Trittbrett_Text_NachZettel, MSGBOX_DEFAULT
	return

Trittbrett_EventScript_OhneKrabby:
	special VaterMon_Puffern
	msgbox Trittbrett_Text_OhneKrabby, MSGBOX_DEFAULT
	return

@ Tür der APOTHEKE (19,15): vor dem Zettel verschlossen (ON_LOAD legt Kollision darauf)
Trittbrett_EventScript_ApothekeTuer::
	goto_if_ge VAR_TRITTBRETT, 2, Trittbrett_EventScript_TuerOffen
	msgbox Trittbrett_Text_ApothekeZu, MSGBOX_SIGN
	end

Trittbrett_EventScript_TuerOffen:
	end

Trittbrett_EventScript_TuerZu::
	setmetatile 19, 15, 0x2FE, TRUE
	return

@ ---------------------------------------------------------------- Familien in Fennhusen

Trittbrett_EventScript_Antje::
	lock
	faceplayer
	goto_if_ge VAR_AUFTRAG_JELLE, 3, Trittbrett_EventScript_AntjeDanach
	goto_if_eq VAR_AUFTRAG_JELLE, 2, Trittbrett_EventScript_AntjeLohn
	msgbox Trittbrett_Text_AntjeWarten, MSGBOX_DEFAULT
	release
	end

Trittbrett_EventScript_AntjeLohn:
	msgbox Trittbrett_Text_AntjeLohn, MSGBOX_DEFAULT
	giveitem ITEM_HYPER_POTION, 2
	removeitem ITEM_ZETTEL_JELLE
	setvar VAR_AUFTRAG_JELLE, 3
	msgbox Trittbrett_Text_AntjeEnde, MSGBOX_DEFAULT
	release
	end

Trittbrett_EventScript_AntjeDanach:
	msgbox Trittbrett_Text_AntjeDanach, MSGBOX_DEFAULT
	release
	end

Trittbrett_EventScript_JelleHeim::
	lock
	faceplayer
	msgbox Trittbrett_Text_JelleHeim, MSGBOX_DEFAULT
	release
	end

Trittbrett_EventScript_Soenke::
	lock
	faceplayer
	goto_if_ge VAR_AUFTRAG_FLOCKE, 3, Trittbrett_EventScript_SoenkeDanach
	goto_if_eq VAR_AUFTRAG_FLOCKE, 2, Trittbrett_EventScript_SoenkeLohn
	msgbox Trittbrett_Text_SoenkeWarten, MSGBOX_DEFAULT
	release
	end

Trittbrett_EventScript_SoenkeLohn:
	msgbox Trittbrett_Text_SoenkeLohn, MSGBOX_DEFAULT
	addmoney 1500
	playse SE_SHOP
	msgbox Trittbrett_Text_SoenkeGeld, MSGBOX_DEFAULT
	removeitem ITEM_ZETTEL_FLOCKE
	setvar VAR_AUFTRAG_FLOCKE, 3
	release
	end

Trittbrett_EventScript_SoenkeDanach:
	msgbox Trittbrett_Text_SoenkeDanach, MSGBOX_DEFAULT
	release
	end

Trittbrett_EventScript_FlockeHeim::
	lock
	playmoncry SPECIES_EEVEE, CRY_MODE_NORMAL
	msgbox Trittbrett_Text_FlockeHeim, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Trittbrett_EventScript_BrunoHeim::
	lock
	playmoncry SPECIES_GROWLITHE, CRY_MODE_NORMAL
	msgbox Trittbrett_Text_BrunoHeim, MSGBOX_DEFAULT
	waitmoncry
	release
	end

@ aus Fennhusen_EventScript_Okke (ab Stand 24)
Trittbrett_EventScript_Okke::
	goto_if_eq VAR_AUFTRAG_BRUNO, 2, Trittbrett_EventScript_OkkeLohn
	goto_if_ge VAR_AUFTRAG_BRUNO, 3, Fennhusen_EventScript_OkkeBohlen
	msgbox Trittbrett_Text_OkkeBruno, MSGBOX_DEFAULT
	goto Fennhusen_EventScript_OkkeBohlen

Trittbrett_EventScript_OkkeLohn:
	msgbox Trittbrett_Text_OkkeLohn, MSGBOX_DEFAULT
	giveitem ITEM_FIRE_STONE
	removeitem ITEM_ZETTEL_BRUNO
	setvar VAR_AUFTRAG_BRUNO, 3
	msgbox Trittbrett_Text_OkkeEnde, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Brett im FUNKRAUM Fennhusen

Trittbrett_EventScript_Brett::
	setvar VAR_0x8004, ITEM_ZETTEL_JELLE
	goto_if_ge VAR_AUFTRAG_JELLE, 3, Trittbrett_EventScript_BrettJelleFertig
	goto_if_ge VAR_AUFTRAG_JELLE, 1, Trittbrett_EventScript_BrettJelleLeer
	msgbox Funkraum_Text_FennJelle, MSGBOX_DEFAULT
	call Vermisst_EventScript_Abnehmen
	call_if_eq VAR_RESULT, TRUE, Trittbrett_EventScript_JelleGenommen
	goto Trittbrett_EventScript_BrettFlocke

Trittbrett_EventScript_BrettJelleLeer:
	call Vermisst_EventScript_Leer
	goto Trittbrett_EventScript_BrettFlocke

Trittbrett_EventScript_BrettJelleFertig:
	msgbox Trittbrett_Text_StempelJelle, MSGBOX_DEFAULT
	goto Trittbrett_EventScript_BrettFlocke

Trittbrett_EventScript_JelleGenommen:
	setvar VAR_AUFTRAG_JELLE, 1
	return

Trittbrett_EventScript_BrettFlocke:
	setvar VAR_0x8004, ITEM_ZETTEL_FLOCKE
	goto_if_ge VAR_AUFTRAG_FLOCKE, 3, Trittbrett_EventScript_BrettFlockeFertig
	goto_if_ge VAR_AUFTRAG_FLOCKE, 1, Trittbrett_EventScript_BrettFlockeLeer
	msgbox Funkraum_Text_FennFlocke, MSGBOX_DEFAULT
	call Vermisst_EventScript_Abnehmen
	call_if_eq VAR_RESULT, TRUE, Trittbrett_EventScript_FlockeGenommen
	goto Trittbrett_EventScript_BrettBruno

Trittbrett_EventScript_BrettFlockeLeer:
	call Vermisst_EventScript_Leer
	goto Trittbrett_EventScript_BrettBruno

Trittbrett_EventScript_BrettFlockeFertig:
	msgbox Trittbrett_Text_StempelFlocke, MSGBOX_DEFAULT
	goto Trittbrett_EventScript_BrettBruno

Trittbrett_EventScript_FlockeGenommen:
	setvar VAR_AUFTRAG_FLOCKE, 1
	return

Trittbrett_EventScript_BrettBruno:
	setvar VAR_0x8004, ITEM_ZETTEL_BRUNO
	goto_if_ge VAR_AUFTRAG_BRUNO, 3, Trittbrett_EventScript_BrettBrunoFertig
	goto_if_ge VAR_AUFTRAG_BRUNO, 1, Vermisst_EventScript_Leer
	msgbox Funkraum_Text_FennBruno, MSGBOX_DEFAULT
	call Vermisst_EventScript_Abnehmen
	call_if_eq VAR_RESULT, TRUE, Trittbrett_EventScript_BrunoGenommen
	return

Trittbrett_EventScript_BrettBrunoFertig:
	msgbox Trittbrett_Text_StempelBruno, MSGBOX_DEFAULT
	return

Trittbrett_EventScript_BrunoGenommen:
	setvar VAR_AUFTRAG_BRUNO, 1
	return

@ ---------------------------------------------------------------- Texte

Trittbrett_Text_Vorstellung:
	.string "Moment. Wohin so eilig?\p"
	.string "KOMMISSAR LORENZEN, Polizei\n"
	.string "ANKERBRÜCK.\p"
	.string "In diesem Dorf verschwinden\n"
	.string "Leute. Ein Junge, JELLE, neun\l"
	.string "Jahre alt. Und zwei POKéMON.\p"
	.string "Alle sagen: die TIEFE. Das Meer\n"
	.string "holt sich, was es will.\p"
	.string "Scheiß aufs Meer. Das Meer\n"
	.string "schließt keine Türen ab.\p"
	.string "Da nutzt einer die Angst aus\n"
	.string "und versteckt sich hinter der\l"
	.string "Sekte.\p"
	.string "Bis das geklärt ist, verlässt\n"
	.string "keiner FENNHUSEN. Du auch nicht.\p"
	.string "Die Fälle hängen am Brett im\n"
	.string "FUNKRAUM, oben im Center.$"

Trittbrett_Text_Rezept:
	.string "Das hier lag am Bohlenweg. Da\n"
	.string "hat man JELLE zuletzt gesehen.\p"
	.string "Ein Rezept von der APOTHEKE,\n"
	.string "zerknüllt. Am Rand vier Zahlen.\p"
	.string "Keine Ahnung, wozu die gehören.\n"
	.string "Du kennst dich hier besser aus.$"

Trittbrett_Text_OhneKrabby:
	.string "Wo ist dein {STR_VAR_1}?\p"
	.string "Nimm dein {STR_VAR_1} mit, es hat\n"
	.string "eine gute Nase. Dann reden wir.$"

Trittbrett_Text_MitKrabby:
	.string "Nimm dein {STR_VAR_1} mit, es hat\n"
	.string "eine gute Nase.$"

Trittbrett_Text_NachZettel:
	.string "LORENZEN: Und wenn du was\n"
	.string "findest: Mach nichts Dummes.$"

Trittbrett_Text_Hinweis:
	.string "LORENZEN: Vier Zahlen. Irgendwo\n"
	.string "in diesem Dorf gibt es ein\l"
	.string "Schloss dazu.\p"
	.string "Die APOTHEKE hat seit Tagen zu.\n"
	.string "Komisch, oder?$"

Trittbrett_Text_Sperre:
	.string "LORENZEN: Niemand verlässt das\n"
	.string "Dorf. Erst wird das geklärt.$"

Trittbrett_Text_ApothekeZu:
	.string "APOTHEKE FENNHUSEN\n"
	.string "Inhaber: HINNERK\p"
	.string "Die Tür ist verschlossen.\n"
	.string "Ein Zettel: “Heute zu.”$"

Trittbrett_Text_CodeZettel::
	.string "Ein zerknülltes Rezept der\n"
	.string "APOTHEKE FENNHUSEN.\p"
	.string "“Baldrian, dreimal täglich.\n"
	.string "Für ANTJE. H.”\p"
	.string "Am Rand, mit Bleistift:\n"
	.string "7 3 0 9$"

Trittbrett_Text_AntjeWarten:
	.string "ANTJE: Hast du meinen JELLE\n"
	.string "gesehen? Klein, rote Mütze.\p"
	.string "Er wollte nur Medizin holen.\n"
	.string "Für mich. Für mich!$"

Trittbrett_Text_AntjeLohn:
	.string "ANTJE: Du hast ihn gefunden.\n"
	.string "Du hast ihn wirklich gefunden.\p"
	.string "Er redet kaum. Aber er ist da.\n"
	.string "Er ist da.$"

Trittbrett_Text_AntjeEnde:
	.string "ANTJE: Mehr hab ich nicht.\n"
	.string "Danke. Danke.$"

Trittbrett_Text_AntjeDanach:
	.string "ANTJE: Er schläft jetzt bei mir.\n"
	.string "Mit Licht. Die ganze Nacht.$"

Trittbrett_Text_JelleHeim:
	.string "JELLE: …\p"
	.string "Der Mann aus dem Keller.\n"
	.string "Der kommt nicht wieder, oder?$"

Trittbrett_Text_SoenkeWarten:
	.string "SÖNKE: FLOCKE ist weg. Mein\n"
	.string "EVOLI. Mama sagt, das Meer…\p"
	.string "Aber wir wohnen doch gar nicht\n"
	.string "am Meer!$"

Trittbrett_Text_SoenkeLohn:
	.string "SÖNKE: FLOCKE! Du hast sie\n"
	.string "wiedergebracht!\p"
	.string "Hier. Mein ganzes Erspartes.$"

Trittbrett_Text_SoenkeGeld:
	.string "{PLAYER} erhält 1.500 P.$"

Trittbrett_Text_SoenkeDanach:
	.string "SÖNKE: FLOCKE lässt mich nicht\n"
	.string "mehr aus den Augen.$"

Trittbrett_Text_FlockeHeim:
	.string "FLOCKE drückt sich an SÖNKE.\n"
	.string "Am Hals ist das Fell kahl.$"

Trittbrett_Text_BrunoHeim:
	.string "BRUNO wedelt. An den Pfoten\n"
	.string "sind noch Brandstellen.$"

Trittbrett_Text_OkkeBruno:
	.string "OKKE: Mein BRUNO ist auch weg.\n"
	.string "Mein FUKANO. Drei Nächte schon.\p"
	.string "Der hat im Moor nie Angst\n"
	.string "gehabt. Nie.$"

Trittbrett_Text_OkkeLohn:
	.string "OKKE: BRUNO, alter Junge!\p"
	.string "Hätt nicht gedacht, dass ich\n"
	.string "dich noch mal seh.\p"
	.string "Hier, nimm. Der lag bei mir\n"
	.string "rum, seit ich jung war.$"

Trittbrett_Text_OkkeEnde:
	.string "OKKE: Und dass das HINNERK war…\n"
	.string "Der hat mir die Gicht-Salbe\l"
	.string "gemacht. Zwanzig Jahre lang.$"

Funkraum_Text_FennJelle::
	.string "VERMISST: JELLE\n"
	.string "Junge, 9 Jahre, FENNHUSEN.\p"
	.string "Wollte Medizin holen für seine\n"
	.string "Mutter. Kam nicht heim.\p"
	.string "Es sucht: ANTJE, seine Mutter.\p"
	.string "“Komm heim, JELLE. Ich bin\n"
	.string "nicht böse.”\p"
	.string "Belohnung: 2 HYPERTRÄNKE.$"

Funkraum_Text_FennFlocke::
	.string "VERMISST: FLOCKE\n"
	.string "ein EVOLI aus FENNHUSEN.\p"
	.string "Weißes Band mit Glöckchen.\n"
	.string "Schläft immer am Ofen.\p"
	.string "Es sucht: SÖNKE, 8 Jahre.\p"
	.string "“Ich hab auch keine Angst mehr\n"
	.string "vorm Dunkeln. Ehrlich.”\p"
	.string "Finderlohn: 1.500 P.$"

Funkraum_Text_FennBruno::
	.string "VERMISST: BRUNO\n"
	.string "ein FUKANO, Torfhund.\p"
	.string "Hört auf Pfiff. Beißt nicht.\n"
	.string "Meistens.\p"
	.string "Es sucht: OKKE, Torfstecher.\p"
	.string "Belohnung: ein FEUERSTEIN.$"

Trittbrett_Text_StempelJelle:
	.string "VERMISST: JELLE.\p"
	.string "Quer darüber ein Stempel in\n"
	.string "roter Farbe: GEFUNDEN.$"

Trittbrett_Text_StempelFlocke:
	.string "VERMISST: FLOCKE, ein EVOLI.\p"
	.string "Quer darüber ein Stempel in\n"
	.string "roter Farbe: GEFUNDEN.$"

Trittbrett_Text_StempelBruno:
	.string "VERMISST: BRUNO, ein FUKANO.\p"
	.string "Quer darüber ein Stempel in\n"
	.string "roter Farbe: GEFUNDEN.$"
