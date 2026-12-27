@ Zimmer des Spielers im Elternhaus in Grauwasser (v2.3.10).
@ Layout aus dem Zimmer in Wurzelheim; Deko-System aus Smaragd
@ (playerRoomDecorations, Puppen und Kissen als Objekte VAR_0..VAR_E).
@ Texte je nach Story-Stand VAR_UNUSED_0x404E.

Grauwasser_Zimmer_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Grauwasser_Zimmer_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, Grauwasser_Zimmer_OnWarp
	.byte 0

Grauwasser_Zimmer_OnTransition:
	call SecretBase_EventScript_SetDecorationFlags
	setvar VAR_SECRET_BASE_INITIALIZED, 0
	end

Grauwasser_Zimmer_OnWarp:
	map_script_2 VAR_SECRET_BASE_INITIALIZED, 0, SecretBase_EventScript_InitDecorations
	.2byte 0

Grauwasser_Zimmer_EventScript_PC::
	lockall
	setvar VAR_0x8004, PC_LOCATION_BRENDANS_HOUSE
	special DoPCTurnOnEffect
	playse SE_PC_ON
	msgbox gText_PlayerHouseBootPC, MSGBOX_DEFAULT
	special BedroomPC
	releaseall
	end

Grauwasser_Zimmer_EventScript_Tisch::
	msgbox Grauwasser_Zimmer_Text_Tisch, MSGBOX_SIGN
	end

Grauwasser_Zimmer_EventScript_Foto::
	lockall
	msgbox Grauwasser_Zimmer_Text_Foto, MSGBOX_DEFAULT
	goto_if_ge VAR_UNUSED_0x404E, 4, Grauwasser_Zimmer_EventScript_FotoSpaeter
	releaseall
	end

Grauwasser_Zimmer_EventScript_FotoSpaeter::
	msgbox Grauwasser_Zimmer_Text_FotoSpaeter, MSGBOX_DEFAULT
	releaseall
	end

Grauwasser_Zimmer_EventScript_Fenster::
	lockall
	goto_if_ge VAR_UNUSED_0x404E, 14, Grauwasser_Zimmer_EventScript_FensterLicht
	goto_if_ge VAR_UNUSED_0x404E, 6, Grauwasser_Zimmer_EventScript_FensterMarin
	goto_if_ge VAR_UNUSED_0x404E, 2, Grauwasser_Zimmer_EventScript_FensterAbend
	msgbox Grauwasser_Zimmer_Text_FensterTag, MSGBOX_DEFAULT
	releaseall
	end

Grauwasser_Zimmer_EventScript_FensterAbend::
	msgbox Grauwasser_Zimmer_Text_FensterAbend, MSGBOX_DEFAULT
	releaseall
	end

Grauwasser_Zimmer_EventScript_FensterMarin::
	msgbox Grauwasser_Zimmer_Text_FensterMarin, MSGBOX_DEFAULT
	releaseall
	end

Grauwasser_Zimmer_EventScript_FensterLicht::
	msgbox Grauwasser_Zimmer_Text_FensterLicht, MSGBOX_DEFAULT
	releaseall
	end

Grauwasser_Zimmer_EventScript_Fernseher::
	msgbox Grauwasser_Zimmer_Text_Fernseher, MSGBOX_SIGN
	end

Grauwasser_Zimmer_EventScript_Uhr::
	msgbox Grauwasser_Zimmer_Text_Uhr, MSGBOX_SIGN
	end

@ v2.4.4: Zettel mit den Künstlern der Kacheln (Seite „Danke“, später auch im Abspann)
Grauwasser_Zimmer_EventScript_Danke::
	msgbox Grauwasser_Zimmer_Text_Danke, MSGBOX_SIGN
	end

Grauwasser_Zimmer_EventScript_Bett::
	lockall
	msgbox Grauwasser_Zimmer_Text_Bett, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Grauwasser_Zimmer_EventScript_BettNein
	closemessage
	fadescreen FADE_TO_BLACK
	special HealPlayerParty
	playfanfare MUS_HEAL
	waitfanfare
	fadescreen FADE_FROM_BLACK
	msgbox Grauwasser_Zimmer_Text_Geschlafen, MSGBOX_DEFAULT
	releaseall
	end

Grauwasser_Zimmer_EventScript_BettNein::
	releaseall
	end

Grauwasser_Zimmer_Text_Tisch:
	.string "Eine Seekarte, die du als Kind\n"
	.string "gemalt hast.\p"
	.string "Grauwasser, der Leuchtturm,\n"
	.string "und ganz am Rand in Vaters\l"
	.string "Schrift: HIER FÄNGT ES AN.$"

Grauwasser_Zimmer_Text_Foto:
	.string "Ein Foto von deinem Vater auf\n"
	.string "seinem Boot.\p"
	.string "Er lacht. Hinter ihm nur\n"
	.string "Wasser und Himmel.\p"
	.string "Du hast es selbst gemacht.\n"
	.string "Am letzten Tag im Sommer.$"

Grauwasser_Zimmer_Text_FotoSpaeter:
	.string "Jetzt liegt das Boot leer am\n"
	.string "Steg. Niemand fasst es an.$"

Grauwasser_Zimmer_Text_FensterTag:
	.string "Hinter den Dächern das Meer.\n"
	.string "Grau und ganz still.\p"
	.string "Kein Boot draußen. Seit drei\n"
	.string "Wochen fährt keiner mehr raus.$"

Grauwasser_Zimmer_Text_FensterAbend:
	.string "Draußen wird es dunkel.\p"
	.string "Oben an den Klippen brennen\n"
	.string "Fackeln. Das ganze Dorf ist\l"
	.string "dort hinaufgegangen.$"

Grauwasser_Zimmer_Text_FensterMarin:
	.string "Das Meer liegt still da.\n"
	.string "Zu still.\p"
	.string "Irgendwo da draußen ist MARIN.\n"
	.string "Und irgendwo ist Vater.$"

Grauwasser_Zimmer_Text_FensterLicht:
	.string "Weit draußen, wo das Boot der\n"
	.string "Kutten verschwunden ist,\l"
	.string "ist nichts zu sehen.\p"
	.string "Du zählst trotzdem bis\n"
	.string "dreiundvierzig.$"

Grauwasser_Zimmer_Text_Fernseher:
	.string "Im Fernsehen läuft der\n"
	.string "Wetterbericht.\p"
	.string "Nebel an der ganzen Küste.\n"
	.string "Von See keine Meldungen.$"

Grauwasser_Zimmer_Text_Uhr:
	.string "Die Uhr tickt laut.\p"
	.string "Sonst hört man im Haus nichts\n"
	.string "mehr, seit er weg ist.$"

Grauwasser_Zimmer_Text_Bett:
	.string "Dein Bett. Willst du dich\n"
	.string "kurz hinlegen?$"

Grauwasser_Zimmer_Text_Geschlafen:
	.string "Geschlafen hast du kaum.\n"
	.string "Aber deine POKéMON sind\l"
	.string "ausgeruht.$"

Grauwasser_Zimmer_Text_Danke:
	.string "An der Wand hängt ein Zettel:\n"
	.string "DANKE!\p"
	.string "Kacheln im Stil von OMEGA\n"
	.string "RUBIN und ALPHA SAPHIR:\p"
	.string "leob0505, nach Vorlagen\n"
	.string "von TheDeadHeroAlistair.\p"
	.string "Bäume, Tannen und Büsche:\n"
	.string "FM und Zeikaro,\p"
	.string "für Smaragd umgesetzt von\n"
	.string "Rahtak.\p"
	.string "Beerenbusch und Felsen:\n"
	.string "Oomer.\p"
	.string "Alles aus Team Aqua's\n"
	.string "Asset Repo.\p"
	.string "Unterbau: pokeemerald-\n"
	.string "expansion (rh-hideout).$"
