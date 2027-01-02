@ v2.5.19: Die Schule von HERRN ZINTL in WATTENHAVEN (freiwillige Nebenquest). Tür (36,6) in WATTENHAVEN.
@ Layout: Klassenraum aus Metarost (LAYOUT_RUSTBORO_CITY_POKEMON_SCHOOL). HERR ZINTL (OBJ_EVENT_GFX_ZINTL, Klasse
@ LEHRER) unterrichtet an einer Förderschule Kinder im Umgang mit POKéMON. Kampf 1 = TRAINER_FREDRICK,
@ Kampf 2 (mit RAICHU) = TRAINER_ED. Ablauf: Gespräch, Kampf 1, Geschichte vom DONNERSTEIN (Ja/Nein),
@ Stein abgeben -> PIKACHU wird vor der Klasse RAICHU (FLAG_ZINTL_STEIN), Kampf 2, TM DONNERBLITZ (FLAG_ZINTL_TM).
@ FLAG_ZINTL_RAICHU_WEG versteckt das RAICHU, solange FLAG_ZINTL_STEIN fehlt (ON_TRANSITION).

Wattenhaven_Schule_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Schule_OnTransition
	.byte 0

Schule_OnTransition:
	call_if_unset FLAG_ZINTL_STEIN, Schule_EventScript_RaichuVerstecken
	call_if_set FLAG_ZINTL_STEIN, Schule_EventScript_RaichuZeigen
	end

Schule_EventScript_RaichuVerstecken::
	setflag FLAG_ZINTL_RAICHU_WEG
	return

Schule_EventScript_RaichuZeigen::
	clearflag FLAG_ZINTL_RAICHU_WEG
	return

@ ---------------------------------------------------------------
Schule_EventScript_Zintl::
	lock
	faceplayer
	goto_if_set FLAG_ZINTL_TM, Schule_EventScript_ZintlDanach
	goto_if_defeated TRAINER_ED, Schule_EventScript_ZintlTM
	goto_if_set FLAG_ZINTL_STEIN, Schule_EventScript_ZintlKampf2
	goto_if_defeated TRAINER_FREDRICK, Schule_EventScript_ZintlStein
	msgbox Schule_Text_ZintlKinder, MSGBOX_DEFAULT
	msgbox Schule_Text_ZintlSpieler, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_FREDRICK, Schule_Text_ZintlIntro1, Schule_Text_ZintlDefeat1, Schule_EventScript_ZintlNachKampf1
	release
	end

Schule_EventScript_ZintlNachKampf1::
	lock
	faceplayer
	msgbox Schule_Text_ZintlGeld, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Schule_EventScript_ZintlNein
	msgbox Schule_Text_ZintlJa, MSGBOX_DEFAULT
	release
	end

Schule_EventScript_ZintlNein::
	msgbox Schule_Text_ZintlNein, MSGBOX_DEFAULT
	release
	end

Schule_EventScript_ZintlStein::
	checkitem ITEM_THUNDER_STONE
	goto_if_eq VAR_RESULT, FALSE, Schule_EventScript_ZintlOhneStein
	msgbox Schule_Text_ZintlHastStein, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Schule_EventScript_ZintlNein
	removeitem ITEM_THUNDER_STONE
	msgbox Schule_Text_ZintlJonteVor, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SCHULE_ZINTL, Common_Movement_FaceLeft
	waitmovement 0
	playmoncry SPECIES_PIKACHU, CRY_MODE_NORMAL
	waitmoncry
	playse SE_M_REFLECT
	fadescreenspeed FADE_TO_WHITE, 4
	removeobject LOCALID_SCHULE_PIKACHU
	setflag FLAG_ZINTL_STEIN
	clearflag FLAG_ZINTL_RAICHU_WEG
	addobject LOCALID_SCHULE_RAICHU
	delay 30
	fadescreenspeed FADE_FROM_WHITE, 4
	playmoncry SPECIES_RAICHU, CRY_MODE_NORMAL
	msgbox Schule_Text_Entwickelt, MSGBOX_DEFAULT
	waitmoncry
	msgbox Schule_Text_KinderJubeln, MSGBOX_DEFAULT
	applymovement LOCALID_SCHULE_ZINTL, Common_Movement_FacePlayer
	waitmovement 0
	goto Schule_EventScript_ZintlKampf2
	end

Schule_EventScript_ZintlOhneStein::
	msgbox Schule_Text_ZintlOhneStein, MSGBOX_DEFAULT
	release
	end

Schule_EventScript_ZintlKampf2::
	msgbox Schule_Text_ZintlNochmal, MSGBOX_DEFAULT
	trainerbattle_single TRAINER_ED, Schule_Text_ZintlIntro2, Schule_Text_ZintlDefeat2, Schule_EventScript_ZintlTM
	release
	end

Schule_EventScript_ZintlTM::
	lock
	faceplayer
	msgbox Schule_Text_ZintlLohn, MSGBOX_DEFAULT
	giveitem ITEM_TM_THUNDERBOLT
	goto_if_eq VAR_RESULT, FALSE, Schule_EventScript_ZintlVoll
	setflag FLAG_ZINTL_TM
	msgbox Schule_Text_ZintlDanke, MSGBOX_DEFAULT
	release
	end

Schule_EventScript_ZintlVoll::
	msgbox Schule_Text_ZintlVoll, MSGBOX_DEFAULT
	release
	end

Schule_EventScript_ZintlDanach::
	msgbox Schule_Text_ZintlDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------
@ Die Kinder und ihre POKéMON (sie kämpfen nicht)
Schule_EventScript_Jonte::
	lock
	faceplayer
	goto_if_set FLAG_ZINTL_STEIN, Schule_EventScript_JonteRaichu
	msgbox Schule_Text_Jonte, MSGBOX_DEFAULT
	release
	end

Schule_EventScript_JonteRaichu::
	msgbox Schule_Text_JonteRaichu, MSGBOX_DEFAULT
	release
	end

Schule_EventScript_Merle::
	msgbox Schule_Text_Merle, MSGBOX_NPC
	end

Schule_EventScript_Paul::
	msgbox Schule_Text_Paul, MSGBOX_NPC
	end

Schule_EventScript_Finja::
	msgbox Schule_Text_Finja, MSGBOX_NPC
	end

Schule_EventScript_Pikachu::
	lock
	playmoncry SPECIES_PIKACHU, CRY_MODE_NORMAL
	msgbox Schule_Text_Pikachu, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Schule_EventScript_Raichu::
	lock
	playmoncry SPECIES_RAICHU, CRY_MODE_NORMAL
	msgbox Schule_Text_Raichu, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Schule_EventScript_Fukano::
	lock
	playmoncry SPECIES_GROWLITHE, CRY_MODE_NORMAL
	msgbox Schule_Text_Fukano, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Schule_EventScript_Wolly::
	lock
	playmoncry SPECIES_MAREEP, CRY_MODE_NORMAL
	msgbox Schule_Text_Wolly, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Schule_EventScript_Bidiza::
	lock
	playmoncry SPECIES_BIDOOF, CRY_MODE_NORMAL
	msgbox Schule_Text_Bidiza, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Schule_EventScript_Tafel::
	msgbox Schule_Text_Tafel, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------
Schule_Text_ZintlKinder:
	.string "HERR ZINTL: So, ihr Lieben.\n"
	.string "Das habt ihr ganz toll gemacht.\p"
	.string "Immer schön ruhig sprechen,\n"
	.string "dann hört euer POKéMON zu.\p"
	.string "Und jetzt alle einmal sanft\n"
	.string "bürsten. Ja, genau so. Super!$"

Schule_Text_ZintlSpieler:
	.string "HERR ZINTL: … Und du? Kommst du\n"
	.string "vom Amt? Nein? Gut.\p"
	.string "Ich bin HERR ZINTL. Ich bringe\n"
	.string "den Kindern hier bei, wie man\l"
	.string "mit POKéMON umgeht.\p"
	.string "Füttern, bürsten, ruhig\n"
	.string "reden, kleine Kommandos.\p"
	.string "Boah, manchmal kapieren die\n"
	.string "echt gar nichts. Drei Wochen\l"
	.string "für “Sitz”. Drei Wochen!\p"
	.string "Aber dann sitzt es. Und dann\n"
	.string "strahlen die, das glaubst\l"
	.string "du nicht.\p"
	.string "Sag mal, du bist doch Trainer.\n"
	.string "Zeig den Kindern mal einen\l"
	.string "richtigen Kampf!$"

Schule_Text_ZintlIntro1:
	.string "Kinder, aufpassen! Jetzt wird\n"
	.string "gezeigt, wie das geht!$"

Schule_Text_ZintlDefeat1:
	.string "Verdammt. Aber gut gemacht.\n"
	.string "Die Kinder haben gejubelt.$"

Schule_Text_ZintlGeld:
	.string "HERR ZINTL: Weißt du, was mich\n"
	.string "richtig ankotzt?\p"
	.string "Die Schule kriegt kein Geld.\n"
	.string "Keinen Cent. Alles wird\l"
	.string "gestrichen, seit die Fischer\l"
	.string "weg sind.\p"
	.string "JONTE da hinten wünscht sich\n"
	.string "nichts mehr, als dass unser\l"
	.string "PIKACHU ein RAICHU wird.\p"
	.string "Dafür braucht es einen\n"
	.string "DONNERSTEIN. Und für den ist\l"
	.string "kein Geld da. Scheiß-Sparplan.\p"
	.string "… Du kommst ja viel rum.\n"
	.string "Hilfst du uns?$"

Schule_Text_ZintlJa:
	.string "HERR ZINTL: Echt? Danke.\n"
	.string "Sag JONTE noch nichts.\p"
	.string "Im Laden hier in WATTENHAVEN\n"
	.string "gibt es DONNERSTEINE.\l"
	.string "Kosten 3000. Leider.\p"
	.string "Oder du findest irgendwo\n"
	.string "einen. Bring ihn einfach her.$"

Schule_Text_ZintlNein:
	.string "HERR ZINTL: Schon gut. Ist ja\n"
	.string "nicht dein Problem.\p"
	.string "Wenn du es dir anders\n"
	.string "überlegst: Ich bin hier.\l"
	.string "Ich bin immer hier.$"

Schule_Text_ZintlOhneStein:
	.string "HERR ZINTL: Noch keinen\n"
	.string "DONNERSTEIN? Der Laden hier\l"
	.string "hat welche, für 3000.\p"
	.string "JONTE fragt jeden Tag, ob\n"
	.string "PIKACHU heute groß wird.$"

Schule_Text_ZintlHastStein:
	.string "HERR ZINTL: Moment. Ist das …\n"
	.string "ein DONNERSTEIN?\p"
	.string "Du hast wirklich einen für\n"
	.string "uns? Gibst du ihn uns?$"

Schule_Text_ZintlJonteVor:
	.string "HERR ZINTL: JONTE, komm mal her.\n"
	.string "Und bring PIKACHU mit.\p"
	.string "Halt ihm den Stein hin.\n"
	.string "Ganz ruhig. Genau so.$"

Schule_Text_Entwickelt:
	.string "PIKACHU hat sich zu RAICHU\n"
	.string "entwickelt!$"

Schule_Text_KinderJubeln:
	.string "JONTE: RAICHU! Es ist ein\n"
	.string "RAICHU! Guck mal, wie groß!\p"
	.string "MERLE: Wooow!\n"
	.string "PAUL: Darf ich es streicheln?\p"
	.string "HERR ZINTL: Ganz sanft, PAUL.\n"
	.string "Ja, so ist es gut.$"

Schule_Text_ZintlNochmal:
	.string "HERR ZINTL: Danke. Ehrlich.\n"
	.string "Das vergessen die nie.\p"
	.string "Und jetzt will ich wissen,\n"
	.string "was unser RAICHU kann.\l"
	.string "Noch ein Kampf!$"

Schule_Text_ZintlIntro2:
	.string "Kinder, RAICHU kämpft!\n"
	.string "Alle schön anfeuern!$"

Schule_Text_ZintlDefeat2:
	.string "Verloren. Aber schaut euch\n"
	.string "an, wie stark RAICHU ist!$"

Schule_Text_ZintlLohn:
	.string "HERR ZINTL: Hier. Das hab\n"
	.string "ich mal von einem alten\l"
	.string "Freund bekommen. Nimm du es.$"

Schule_Text_ZintlDanke:
	.string "HERR ZINTL: Mit DONNERBLITZ\n"
	.string "macht dein Team ordentlich\l"
	.string "Krach.\p"
	.string "Komm ruhig mal wieder vorbei.\n"
	.string "Die Kinder reden nur noch\l"
	.string "von dir.$"

Schule_Text_ZintlVoll:
	.string "HERR ZINTL: Dein Beutel ist\n"
	.string "voll? Dann hol es dir später\l"
	.string "ab.$"

Schule_Text_ZintlDanach:
	.string "HERR ZINTL: Nicht rennen, FINJA!\n"
	.string "… Ach, hallo.\p"
	.string "Es läuft. Kein Geld, zu\n"
	.string "wenig Zeit, zu viel Lärm.\p"
	.string "Aber JONTE hat gestern ganz\n"
	.string "allein RAICHU gefüttert.\l"
	.string "Das war es wert.$"

Schule_Text_Jonte:
	.string "JONTE: Das ist PIKACHU.\n"
	.string "Ich füttere es jeden Tag.\p"
	.string "Irgendwann wird es ein RAICHU.\n"
	.string "Das weiß ich ganz genau.$"

Schule_Text_JonteRaichu:
	.string "JONTE: Guck! RAICHU! Mein\n"
	.string "RAICHU! Also, unser RAICHU.\p"
	.string "Danke, dass du den Stein\n"
	.string "gebracht hast!$"

Schule_Text_Merle:
	.string "MERLE: FUKANO ist mein\n"
	.string "bester Freund.\p"
	.string "Wenn ich traurig bin, legt es\n"
	.string "den Kopf auf meinen Schoß.$"

Schule_Text_Paul:
	.string "PAUL: WOLLY ist ganz weich.\n"
	.string "Aber manchmal zwickt es.\p"
	.string "Dann muss man ruhig bleiben.\n"
	.string "Sagt HERR ZINTL.$"

Schule_Text_Finja:
	.string "FINJA: BIDIZA kann schon\n"
	.string "“Sitz”!\p"
	.string "Also fast. Es sitzt, wenn\n"
	.string "es müde ist.$"

Schule_Text_Pikachu:
	.string "PIKACHU: Pika pi!$"

Schule_Text_Raichu:
	.string "RAICHU: Rai-chu!$"

Schule_Text_Fukano:
	.string "FUKANO: Wuff!$"

Schule_Text_Wolly:
	.string "WOLLY: Wooolly!$"

Schule_Text_Bidiza:
	.string "BIDIZA: Bidi?$"

Schule_Text_Tafel:
	.string "An der Tafel steht in großer,\n"
	.string "krakeliger Schrift:\p"
	.string "HEUTE: BÜRSTEN.\n"
	.string "GANZ SANFT. NICHT SCHREIEN.$"
