@ BLÜTENPFAD (v2.5.17) – freiwillige Route östlich von FENNHUSEN (hinter Gestrüpp, ZERSCHNEIDER ab Orden 2),
@ führt in den FEENWALD. Karte aus tools/claude/gen_feenwald.py (Tileset gTileset_Feenwald, rosa Bäume).
@ Trainer: PAULA = TRAINER_DIANA_2 (PICKNICKER), MIA & LEA = TRAINER_MIU_AND_YUKI (ZWILLINGE),
@ ROSI = TRAINER_VANESSA (POKéFAN), ELFI = TRAINER_JESSICA_1 (SCHÖNHEIT), FINE = TRAINER_PAT (ZÜCHTERIN).
@ Bälle: SUPERTRANK (21,2) FLAG_BLUETEN_SUPERTRANK, HONIG (33,21) FLAG_BLUETEN_HONIG.

Bluetenpfad_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Bluetenpfad_OnTransition
	.byte 0

Bluetenpfad_OnTransition:
	call Grauwasser_EventScript_SetTime
	@ 02.01.2027 (Entscheidung des Nutzers): zwei Felsbrocken hinter dem Gestrüpp (5,8-9), erst mit STÄRKE
	@ (Orden 3) zu schieben. Steht der Spieler schon weiter drinnen (Spielstand, aus dem NEBELGANG), sind
	@ sie weg, damit niemand eingesperrt ist.
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	goto_if_lt VAR_TEMP_0, 6, Bluetenpfad_OnTransitionEnde
	setflag FLAG_TEMP_13
	setflag FLAG_TEMP_14
Bluetenpfad_OnTransitionEnde:
	end

Bluetenpfad_EventScript_Paula::
	trainerbattle_single TRAINER_DIANA_2, Bluetenpfad_Text_PaulaIntro, Bluetenpfad_Text_PaulaDefeat
	msgbox Bluetenpfad_Text_PaulaDanach, MSGBOX_AUTOCLOSE
	end

Bluetenpfad_EventScript_Zwillinge::
	trainerbattle_single TRAINER_MIU_AND_YUKI, Bluetenpfad_Text_ZwillingeIntro, Bluetenpfad_Text_ZwillingeDefeat
	msgbox Bluetenpfad_Text_ZwillingeDanach, MSGBOX_AUTOCLOSE
	end

Bluetenpfad_EventScript_Rosi::
	trainerbattle_single TRAINER_VANESSA, Bluetenpfad_Text_RosiIntro, Bluetenpfad_Text_RosiDefeat
	msgbox Bluetenpfad_Text_RosiDanach, MSGBOX_AUTOCLOSE
	end

Bluetenpfad_EventScript_Elfi::
	trainerbattle_single TRAINER_JESSICA_1, Bluetenpfad_Text_ElfiIntro, Bluetenpfad_Text_ElfiDefeat
	msgbox Bluetenpfad_Text_ElfiDanach, MSGBOX_AUTOCLOSE
	end

Bluetenpfad_EventScript_Fine::
	trainerbattle_single TRAINER_PAT, Bluetenpfad_Text_FineIntro, Bluetenpfad_Text_FineDefeat
	msgbox Bluetenpfad_Text_FineDanach, MSGBOX_AUTOCLOSE
	end

@ ---------------------------------------------------------------
Bluetenpfad_Text_PaulaIntro:
	.string "Riechst du das? Überall\n"
	.string "Blüten! Hier picknick ich\l"
	.string "am liebsten.\p"
	.string "Aber erst wird gekämpft!$"

Bluetenpfad_Text_PaulaDefeat:
	.string "Och. Mein Kuchen ist\n"
	.string "auch schon kalt.$"

Bluetenpfad_Text_PaulaDanach:
	.string "Hinter FENNHUSEN ist alles\n"
	.string "grau und nass. Aber hier?\p"
	.string "Hier ist es, als hätte\n"
	.string "jemand den Frühling versteckt.$"

Bluetenpfad_Text_ZwillingeIntro:
	.string "MIA: Wir sind zu zweit!\n"
	.string "LEA: Und unsere POKéMON auch!\p"
	.string "MIA: Das ist gemein!\n"
	.string "LEA: Nein, das ist süß!$"

Bluetenpfad_Text_ZwillingeDefeat:
	.string "MIA: Verloren …\n"
	.string "LEA: Aber zusammen!$"

Bluetenpfad_Text_ZwillingeDanach:
	.string "LEA: Im Wald da hinten sind\n"
	.string "die Bäume rosa!\p"
	.string "MIA: Mama sagt, da wohnen\n"
	.string "Feen. Echte!$"

Bluetenpfad_Text_RosiIntro:
	.string "Ist mein SNUBBULL nicht\n"
	.string "zum Knuddeln? Sag ja!$"

Bluetenpfad_Text_RosiDefeat:
	.string "Du hast ja gar nicht ja\n"
	.string "gesagt!$"

Bluetenpfad_Text_RosiDanach:
	.string "SNUBBULL sieht grimmig aus,\n"
	.string "aber es ist ganz lieb.\p"
	.string "Man darf nicht nur nach\n"
	.string "dem Aussehen gehen.$"

Bluetenpfad_Text_ElfiIntro:
	.string "Die Blüten hier passen so\n"
	.string "gut zu meinem Kleid.\p"
	.string "Zerdrück bitte keine davon!$"

Bluetenpfad_Text_ElfiDefeat:
	.string "Na gut. Aber nur, weil du\n"
	.string "so höflich gekämpft hast.$"

Bluetenpfad_Text_ElfiDanach:
	.string "Vorhin ist ein Mädchen mit\n"
	.string "Schirm hier vorbeigerannt.\p"
	.string "Sie hat die ganze Zeit nur\n"
	.string "süß, süß, süß gemurmelt.$"

Bluetenpfad_Text_FineIntro:
	.string "Ich ziehe hier POKéMON groß.\n"
	.string "Die Luft tut ihnen gut.\p"
	.string "Zeig mal, wie gut du deine\n"
	.string "pflegst!$"

Bluetenpfad_Text_FineDefeat:
	.string "Deine sind ja prächtig!$"

Bluetenpfad_Text_FineDanach:
	.string "Im FEENWALD gibt es POKéMON,\n"
	.string "die man sonst nirgends sieht.\p"
	.string "Sie sind scheu. Aber wer\n"
	.string "leise ist, sieht sie.$"

Bluetenpfad_EventScript_SchildWeg::
	msgbox Bluetenpfad_Text_SchildWeg, MSGBOX_SIGN
	end

Bluetenpfad_Text_SchildWeg:
	.string "Osten: NEBELGANG, FEENWALD$"
