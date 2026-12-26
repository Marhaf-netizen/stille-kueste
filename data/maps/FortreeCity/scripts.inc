@ LINDENHAG – Baumdorf der HAINLEUTE hinter dem Uhlenwald (v2.3.14), freiwillig, kein Center.
@ Die Karte ist Baumhausen (MAP_FORTREE_CITY, unerreichbar) mit eigenem Layout LAYOUT_LINDENHAG
@ (tools/claude/gen_lindenhag.py). Links mit dem Uhlenwald verbunden (Versatz 0), Eingang auf Zeile 6-7.
@ Häuser: FortreeCity_House1-5 und FortreeCity_DecorationShop (Vorratshaus); Halle der Harmonie = FortreeCity_Gym.
@ CELEBI-Schrein links oben (Steinfigur, Objekt LOCALID_LINDEN_SCHREIN); das Fang-Ereignis kommt im Nachspiel (N6).
@ FLAG_UNUSED_0x1E3: Ankunft gesehen (VAR_TEMP_1 = 0 lässt die Trigger auf (0,6-7) laufen).
@ Kein FLAG_VISITED_FORTREE_CITY mehr setzen: das gehört seit v2.2 der Funkhöhe (Flugziel).

FortreeCity_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FortreeCity_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, FortreeCity_OnResume
	.byte 0

FortreeCity_OnTransition:
	call Grauwasser_EventScript_SetTime
	setvar VAR_TEMP_1, 1
	goto_if_set FLAG_UNUSED_0x1E3, FortreeCity_OnTransitionEnde
	setvar VAR_TEMP_1, 0
FortreeCity_OnTransitionEnde:
	end

FortreeCity_OnResume:
	setstepcallback STEP_CB_FORTREE_BRIDGE
	end

@ ---------------------------------------------------------------
@ Ankunft aus dem Uhlenwald (nur beim ersten Mal)
Lindenhag_EventScript_Ankunft::
	lockall
	setvar VAR_TEMP_1, 1
	setflag FLAG_UNUSED_0x1E3
	delay 20
	msgbox Lindenhag_Text_Ankunft, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

Lindenhag_EventScript_Schild::
	msgbox Lindenhag_Text_Schild, MSGBOX_SIGN
	end

Lindenhag_EventScript_Halle::
	msgbox Lindenhag_Text_Halle, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------
@ Der Schrein des CELEBI (Platz für das Ereignis im Nachspiel, N6)
Lindenhag_EventScript_Schrein::
	lockall
	msgbox Lindenhag_Text_Schrein, MSGBOX_DEFAULT
	goto_if_set FLAG_UNUSED_0x1E2, Lindenhag_EventScript_SchreinDanach
	msgbox Lindenhag_Text_SchreinStill, MSGBOX_DEFAULT
	releaseall
	end

Lindenhag_EventScript_SchreinDanach:
	msgbox Lindenhag_Text_SchreinDanach, MSGBOX_DEFAULT
	releaseall
	end

@ ---------------------------------------------------------------
Lindenhag_Text_Ankunft:
	.string "Nebel hängt zwischen den\n"
	.string "Stämmen. Über dir knarrt Holz.\p"
	.string "Oben in den Kronen stehen\n"
	.string "Häuser, verbunden mit Brücken\l"
	.string "aus Seilen und Brettern.\p"
	.string "Leute sehen auf dich herab.\n"
	.string "Keiner sagt etwas.\p"
	.string "Es riecht nach Harz und Rauch.\n"
	.string "Zum ersten Mal seit Wochen\l"
	.string "nicht nach Salz.$"

Lindenhag_Text_Schild:
	.string "LINDENHAG\n"
	.string "Sprich leise. Der Hain hört zu.$"

Lindenhag_Text_Halle:
	.string "HALLE DER HARMONIE\n"
	.string "Wer nichts nimmt, dem wird\l"
	.string "gegeben.$"

Lindenhag_Text_Schrein:
	.string "Eine Figur aus Stein, grün vor\n"
	.string "Moos. Ein kleines Wesen mit\l"
	.string "großen Augen und Flügeln wie\l"
	.string "Blätter.\p"
	.string "Zu ihren Füßen liegen Eicheln,\n"
	.string "Beeren und ein Kranz aus\l"
	.string "frischem Farn.\p"
	.string "Im Sockel steht, kaum noch zu\n"
	.string "lesen: CELEBI. DER ÜBER DIE\l"
	.string "ZEIT WACHT.$"

Lindenhag_Text_SchreinStill:
	.string "Für einen Moment ist es ganz\n"
	.string "still. Selbst der Nebel steht.$"

Lindenhag_Text_SchreinDanach:
	.string "Der Farn ist frisch. Jemand war\n"
	.string "eben noch hier.\p"
	.string "Du siehst dich um. Niemand.\n"
	.string "Nur ein Blatt dreht sich in der\l"
	.string "Luft, obwohl kein Wind geht.$"
