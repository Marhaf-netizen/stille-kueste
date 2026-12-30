@ Siedehaus in Salzhöft (v1.9): Arena 3, BERTOLD, GESTEIN. Layout der Arena von Bad Lavastadt
@ (unerreichbar): Im Boden sind Soleschächte, die in den Pfannenkeller (B1F) führen; dort trägt
@ der Dampf aus den Ventilen den Spieler wieder genau über derselben Stelle nach oben.
@ Umverdrahtet: Das Ventil oben rechts im Keller (12,3) führt in BERTOLDs Raum (1F 12,12), der
@ Schacht dort (12,12) zurück in den Keller (13,17) beim Eingang. Lösung siehe SPIELBIBEL.md.
@ Trainer: EIKE = TRAINER_COLE, BRODER = TRAINER_AXLE (1F), MOMME = TRAINER_JACE,
@ TAMME = TRAINER_KEEGAN (B1F), BERTOLD = TRAINER_FLANNERY_1. Sie liegen im warmen Salz vergraben.
@ Story: 28 Siedehaus offen, 29 BERTOLD besiegt (Orden 3), 30 Siedefeuer brennt (in Salzhöft).
@ FLAG_UNUSED_0x03F = BERTOLD im Siedehaus versteckt (ab dem Sieg steht er draußen).

LavaridgeTown_Gym_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Siedehaus_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Siedehaus_OnFrame
	.byte 0

Siedehaus_OnTransition:
	goto_if_defeated TRAINER_COLE, Siedehaus_OnTransition_Broder
	setobjectmovementtype LOCALID_COLE, MOVEMENT_TYPE_BURIED
Siedehaus_OnTransition_Broder:
	goto_if_defeated TRAINER_AXLE, Siedehaus_OnTransition_Ende
	setobjectmovementtype LOCALID_AXLE, MOVEMENT_TYPE_BURIED
Siedehaus_OnTransition_Ende:
	end

Siedehaus_OnFrame:
	map_script_2 VAR_TEMP_2, 0, Siedehaus_EventScript_Betreten
	.2byte 0

@ v2.5.13.10: nur beim ersten Betreten (FLAG_UNUSED_0x2B1), nicht nach jedem Ventil aus dem Keller
Siedehaus_EventScript_Betreten::
	setvar VAR_TEMP_2, 1
	goto_if_set FLAG_UNUSED_0x2B1, Siedehaus_EventScript_BetretenEnde
	setflag FLAG_UNUSED_0x2B1
	goto_if_set FLAG_BADGE03_GET, Siedehaus_EventScript_BetretenEnde
	goto_if_defeated TRAINER_COLE, Siedehaus_EventScript_BetretenEnde
	lockall
	msgbox Siedehaus_Text_Betreten, MSGBOX_DEFAULT
	releaseall
Siedehaus_EventScript_BetretenEnde:
	end

@ ---------------------------------------------------------------- Salzsieder
Siedehaus_EventScript_Eike::
	trainerbattle_single TRAINER_COLE, Siedehaus_Text_Eike, Siedehaus_Text_EikeSieg
	goto Zufall_EventScript_SiedeEike
	end

Siedehaus_EventScript_Broder::
	trainerbattle_single TRAINER_AXLE, Siedehaus_Text_Broder, Siedehaus_Text_BroderSieg
	goto Zufall_EventScript_SiedeBroder
	end

@ ---------------------------------------------------------------- der alte Sieder am Eingang
Siedehaus_EventScript_Alter::
	lock
	faceplayer
	goto_if_set FLAG_BADGE03_GET, Siedehaus_EventScript_AlterDanach
	msgbox Siedehaus_Text_Alter, MSGBOX_DEFAULT
	release
	end

Siedehaus_EventScript_AlterDanach::
	msgbox Siedehaus_Text_AlterDanach, MSGBOX_DEFAULT
	release
	end

Siedehaus_EventScript_Pfanne::
	msgbox Siedehaus_Text_Pfanne, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------- BERTOLD
Siedehaus_EventScript_Bertold::
	trainerbattle_single TRAINER_FLANNERY_1, Siedehaus_Text_BertoldIntro, Siedehaus_Text_BertoldNiederlage, Siedehaus_EventScript_BertoldBesiegt, NO_MUSIC
	release
	end

Siedehaus_EventScript_BertoldBesiegt::
	message Siedehaus_Text_Orden
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_BADGE03_GET
	setflag FLAG_DEFEATED_LAVARIDGE_GYM
	msgbox Siedehaus_Text_OrdenInfo, MSGBOX_DEFAULT
	giveitem ITEM_TM_BRICK_BREAK
	call_if_eq VAR_RESULT, TRUE, Siedehaus_EventScript_TMErhalten
	msgbox Siedehaus_Text_Feuer, MSGBOX_DEFAULT
	closemessage
	setvar VAR_UNUSED_0x404E, 29
	setflag FLAG_UNUSED_0x03F
	warpsilent MAP_SALZHOEFT, 17, 15
	waitstate
	release
	end

Siedehaus_EventScript_TMErhalten::
	setflag FLAG_RECEIVED_TM_OVERHEAT
	msgbox Siedehaus_Text_TMInfo, MSGBOX_DEFAULT
	return

@ ---------------------------------------------------------------- Texte
Siedehaus_Text_Betreten:
	.string "Hitze schlägt dir entgegen.\n"
	.string "Die Luft schmeckt nach Salz.\p"
	.string "Im Boden klaffen offene\n"
	.string "Soleschächte. Von unten zischt\l"
	.string "heißer Dampf herauf.\p"
	.string "Irgendwo hinten brüllt BERTOLD:\p"
	.string "“Meine Sieder lassen keinen\n"
	.string "durch, der nicht kämpft!\p"
	.string "Und pass auf die Schächte auf.\n"
	.string "Was runterfällt, kommt mit dem\l"
	.string "Dampf wieder hoch.”$"

Siedehaus_Text_Alter:
	.string "Ich hab hier fünfzig Jahre\n"
	.string "Sole gesotten. Jetzt bin ich\l"
	.string "zu alt für die Schächte.\p"
	.string "Fällst du durch, landest du im\n"
	.string "Pfannenkeller. Da unten bläst\l"
	.string "der Dampf aus den Ventilen.\p"
	.string "Er trägt dich hoch, genau an\n"
	.string "die Stelle über dem Ventil.\p"
	.string "BERTOLDS Kammer hat keine Tür.\n"
	.string "Rein kommt man nur von unten,\l"
	.string "ganz hinten in der Ecke.\p"
	.string "Und seine Steine? Die mögen\n"
	.string "WASSER gar nicht. KAMPF auch\l"
	.string "nicht.$"

Siedehaus_Text_AlterDanach:
	.string "Er hat sich nie verziehen, dass\n"
	.string "er nicht gefragt hat.\p"
	.string "Jetzt fragt er. Spät, aber er\n"
	.string "fragt.$"

Siedehaus_Text_Pfanne:
	.string "Eine flache Pfanne aus Eisen.\n"
	.string "Die Sole darin ist eingekocht,\l"
	.string "am Rand glitzert Salz.$"

Siedehaus_Text_Eike:
	.string "Uff! Ich lieg hier im warmen\n"
	.string "Salz. Das hilft gegen Rücken.\p"
	.string "Und du trampelst mir drauf?$"

Siedehaus_Text_EikeSieg:
	.string "Au. Mein Rücken.$"

Siedehaus_Text_EikeDanach:
	.string "BERTOLD redet seit Tagen nicht.\n"
	.string "Er sitzt nur und starrt auf die\l"
	.string "Lieferscheine.$"

Siedehaus_Text_Broder:
	.string "Du willst zum Meister? Der hat\n"
	.string "gesagt, keiner kommt durch.\l"
	.string "Also kommt keiner durch!$"

Siedehaus_Text_BroderSieg:
	.string "Verdammt. Doch einer.$"

Siedehaus_Text_BroderDanach:
	.string "Die Kutten haben uns bar\n"
	.string "bezahlt. Mehr als je einer.\p"
	.string "Ich hab davon ein neues Dach\n"
	.string "gekauft. Scheiße, oder?$"

Siedehaus_Text_BertoldIntro:
	.string "BERTOLD: …Du warst im Lager.\p"
	.string "Vierzig Jahre siede ich Salz.\n"
	.string "Für Fisch, für Brot, für den\l"
	.string "Winter. Salz ist Salz, hab ich\l"
	.string "immer gesagt.\p"
	.string "Die Kutten haben bar bezahlt.\n"
	.string "Ich hab nie gefragt, wofür.\p"
	.string "Taucherhelme. Ketten. Und mein\n"
	.string "Salz in den Kisten dazu, damit\l"
	.string "nichts rostet.\p"
	.string "Für wen sind die Ketten, hm?\n"
	.string "Für Leute von unserer Küste.\p"
	.string "Das kann ich nicht ungeschehen\n"
	.string "machen. Aber ich will wissen,\l"
	.string "ob du die aufhalten kannst.\p"
	.string "Zeig mir, wie hart du bist!$"

Siedehaus_Text_BertoldNiederlage:
	.string "Hart wie Steinsalz.\n"
	.string "Gut. Sehr gut.$"

Siedehaus_Text_Orden:
	.string "{PLAYER} erhält von BERTOLD\n"
	.string "den SALZORDEN!$"

Siedehaus_Text_OrdenInfo:
	.string "BERTOLD: Der SALZORDEN. Mein\n"
	.string "Vater hat ihn aus dem ersten\l"
	.string "Salz geschnitten, das hier je\l"
	.string "gesotten wurde.\p"
	.string "Und nimm das hier. Für die\n"
	.string "harten Fälle.$"

Siedehaus_Text_TMInfo:
	.string "BERTOLD: DURCHBRUCH. Damit\n"
	.string "schlägt dein POKéMON durch\l"
	.string "Mauern und Schilde.\p"
	.string "So hab ich das Salz aus den\n"
	.string "Pfannen geschlagen. Jeden Tag.$"

Siedehaus_Text_Feuer:
	.string "BERTOLD: Das Siedefeuer oben\n"
	.string "auf dem Gradierwerk…\p"
	.string "Ich hab es ausgehen lassen. Im\n"
	.string "Dunkeln laden sie leichter, hat\l"
	.string "der Kerl mit dem Geld gesagt.\p"
	.string "Komm mit raus. Wir zünden es\n"
	.string "wieder an. Jetzt gleich.$"
