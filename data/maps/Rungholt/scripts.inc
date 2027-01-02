@ RUNGHOLT (v2.6) – die versunkene Stadt im Watt westlich von WATTENHAVEN. Nur bei Ebbe über die Furt am
@ Westrand des Watts erreichbar (Trigger in WATTENHAVEN, Stand ab 42). Karte aus tools/claude/gen_rungholt.py.
@ Stand 42: SMILLA hat im TAUCHERHAUS von der Furt erzählt; beim ersten Betreten Szene mit SMILLA (-> 43).
@ Stand 43: TEDE, der frühere Trainer von ZOBIRIS, erzählt von seiner Flucht und von TIEFHOLM (-> 44).
@ Stand 44: SMILLA öffnet die Kirchentür von innen (-> 45, v2.7); ab 45 ist die Tür (5,9) Warp in den
@ KIRCHTURM (Arena 5, MAP_RUNGHOLT_KIRCHTURM), SMILLA steht dort. Ausgang rechts (x 35, y 11-16) nach WATTENHAVEN.
@ Bälle: DÜSTERUMHANG, RISSIGE KANNE, LÖCHRIGE KANNE, SCHÖNSCHUPPE (FLAG_RUNG_*).

Rungholt_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Rungholt_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, Rungholt_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Rungholt_OnFrame
	.byte 0

Rungholt_OnLoad:
	call_if_ge VAR_UNUSED_0x404E, 45, Rungholt_EventScript_TuerAuf
	end

Rungholt_EventScript_TuerAuf::
	setmetatile 5, 9, 0x38C, FALSE
	return

Rungholt_OnTransition:
	call Grauwasser_EventScript_SetTime
	call_if_lt VAR_UNUSED_0x404E, 42, Rungholt_EventScript_SmillaVerstecken
	call_if_ge VAR_UNUSED_0x404E, 42, Rungholt_EventScript_SmillaZeigen
	call_if_ge VAR_UNUSED_0x404E, 45, Rungholt_EventScript_SmillaVerstecken
	call_if_eq VAR_UNUSED_0x404E, 42, Rungholt_EventScript_SmillaAnkunft
	end

Rungholt_EventScript_SmillaVerstecken::
	setflag FLAG_RUNG_SMILLA_WEG
	return

Rungholt_EventScript_SmillaZeigen::
	clearflag FLAG_RUNG_SMILLA_WEG
	return

Rungholt_EventScript_SmillaAnkunft::
	setobjectxyperm LOCALID_RUNG_SMILLA, 33, 12
	setobjectmovementtype LOCALID_RUNG_SMILLA, MOVEMENT_TYPE_FACE_LEFT
	return

Rungholt_OnFrame:
	map_script_2 VAR_UNUSED_0x404E, 42, Rungholt_EventScript_Ankunft
	.2byte 0

@ ---------------------------------------------------------------
@ Erste Ankunft mit SMILLA
Rungholt_EventScript_Ankunft::
	lockall
	delay 30
	msgbox Rungholt_Text_Ankunft1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	msgbox Rungholt_Text_Ankunft2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RUNG_SMILLA, Rungholt_Movement_SmillaGeht
	waitmovement 0
	removeobject LOCALID_RUNG_SMILLA
	setobjectxyperm LOCALID_RUNG_SMILLA, 6, 11
	setvar VAR_UNUSED_0x404E, 43
	releaseall
	end

Rungholt_Movement_SmillaGeht:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

@ ---------------------------------------------------------------
Rungholt_EventScript_Zurueck::
	lockall
	msgbox Rungholt_Text_Zurueck, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Rungholt_EventScript_Bleiben
	closemessage
	warp MAP_WATTENHAVEN, 2, 12
	waitstate
	releaseall
	end

Rungholt_EventScript_Bleiben:
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkLeft
	waitmovement 0
	releaseall
	end

Rungholt_EventScript_Smilla::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 44, Rungholt_EventScript_SmillaNachTede
	msgbox Rungholt_Text_Smilla, MSGBOX_DEFAULT
	release
	end

@ v2.7: SMILLA taucht durch das alte Kryptafenster und öffnet die Kirchentür von innen (-> 45)
Rungholt_EventScript_SmillaNachTede:
	msgbox Rungholt_Text_SmillaNachTede, MSGBOX_DEFAULT
	msgbox Rungholt_Text_SmillaFenster, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_RUNG_SMILLA
	setflag FLAG_RUNG_SMILLA_WEG
	playse SE_M_DIVE
	waitse
	delay 60
	playse SE_UNLOCK
	waitse
	call Rungholt_EventScript_TuerAuf
	special DrawWholeMapView
	setvar VAR_UNUSED_0x404E, 45
	fadescreen FADE_FROM_BLACK
	msgbox Rungholt_Text_TuerOffen, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------
@ TEDE, der frühere Trainer von ZOBIRIS
Rungholt_EventScript_Tede::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 44, Rungholt_EventScript_TedeDanach
	msgbox Rungholt_Text_Tede1, MSGBOX_DEFAULT
	msgbox Rungholt_Text_Tede2, MSGBOX_DEFAULT
	msgbox Rungholt_Text_Tede3, MSGBOX_DEFAULT
	special Trittbrett_HatKrabby
	call_if_eq VAR_RESULT, TRUE, Rungholt_EventScript_TedeKrabby
	msgbox Rungholt_Text_Tede4, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 44
	release
	end

Rungholt_EventScript_TedeKrabby::
	msgbox Rungholt_Text_TedeKrabby, MSGBOX_DEFAULT
	return

Rungholt_EventScript_TedeDanach:
	msgbox Rungholt_Text_TedeDanach, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------
@ Dinge in den Ruinen
Rungholt_EventScript_Kirchentuer::
	goto_if_ge VAR_UNUSED_0x404E, 45, Rungholt_EventScript_KirchentuerOffen
	msgbox Rungholt_Text_Kirchentuer, MSGBOX_SIGN
	end

Rungholt_EventScript_KirchentuerOffen:
	msgbox Rungholt_Text_KirchentuerOffen, MSGBOX_SIGN
	end

Rungholt_EventScript_Spuren::
	msgbox Rungholt_Text_Spuren, MSGBOX_SIGN
	end

Rungholt_EventScript_Kette::
	lockall
	msgbox Rungholt_Text_Kette, MSGBOX_DEFAULT
	special Trittbrett_HatKrabby
	call_if_eq VAR_RESULT, TRUE, Rungholt_EventScript_KetteKrabby
	releaseall
	end

Rungholt_EventScript_KetteKrabby::
	msgbox Rungholt_Text_KetteKrabby, MSGBOX_DEFAULT
	return

Rungholt_EventScript_Helm::
	msgbox Rungholt_Text_Helm, MSGBOX_SIGN
	end

Rungholt_EventScript_Mauer::
	msgbox Rungholt_Text_Mauer, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------
Rungholt_Text_Ankunft1:
	.string "SMILLA: Da. Siehst du?\p"
	.string "Die Furt hält. Mein Vater hat\n"
	.string "sie mir gezeigt, als ich noch\l"
	.string "ganz klein war.$"

Rungholt_Text_Ankunft2:
	.string "SMILLA: RUNGHOLT.\p"
	.string "Früher war hier nur Schlick\n"
	.string "und ein paar Steine. Jetzt\l"
	.string "ragt die halbe Stadt heraus.\p"
	.string "Das Meer zieht sich zurück.\n"
	.string "Seit dem grünen Licht.\p"
	.string "Ich seh mir den Kirchturm an.\n"
	.string "Schau du dich um. Aber bleib\l"
	.string "aus den Prielen raus.$"

Rungholt_Text_Zurueck:
	.string "Über die Furt zurück nach\n"
	.string "WATTENHAVEN?$"

Rungholt_Text_Smilla:
	.string "SMILLA: Die Tür ist zu.\n"
	.string "Von innen verriegelt.\p"
	.string "Wer verriegelt eine Kirche,\n"
	.string "die seit hundert Jahren unter\l"
	.string "Wasser war?\p"
	.string "Hier sind Stiefelspuren.\n"
	.string "Ganz frisch. Taucherstiefel.$"

Rungholt_Text_SmillaNachTede:
	.string "SMILLA: TEDE ist aus TIEFHOLM\n"
	.string "geflohen? Dann leben sie.\l"
	.string "Die Taucher leben!\p"
	.string "Ich bring den Turm auf.\n"
	.string "Und dann hol ich sie da raus.$"

Rungholt_Text_SmillaFenster:
	.string "SMILLA: Unter dem Turm ist\n"
	.string "ein altes Kryptafenster.\p"
	.string "Bei Ebbe komm ich da durch.\n"
	.string "Dann mach ich dir von innen\l"
	.string "auf. Warte hier.$"

Rungholt_Text_TuerOffen:
	.string "Hinter der Kirchentür wird ein\n"
	.string "schwerer Riegel zurückgezogen.\p"
	.string "SMILLA: Offen! Komm rein.\p"
	.string "Aber pass auf. Der Turm ist\n"
	.string "jetzt meine ARENA!$"

Rungholt_Text_KirchentuerOffen:
	.string "Die Kirchentür steht offen.\n"
	.string "Drinnen rauscht Wasser.$"

Rungholt_Text_Tede1:
	.string "Bleib weg! … Moment.\n"
	.string "Du trägst keine Kutte.\p"
	.string "Entschuldige. Ich bin TEDE.\n"
	.string "Fischer aus ANKERBRÜCK.\p"
	.string "Ich war auf einem der Boote.\n"
	.string "In der Nacht, als das Meer\l"
	.string "ganz still wurde.$"

Rungholt_Text_Tede2:
	.string "TEDE: Sie haben uns nicht\n"
	.string "ertränkt. Sie haben uns\l"
	.string "mitgenommen. Nach TIEFHOLM.\p"
	.string "Eine Insel im Nordwesten.\n"
	.string "Da steht ein Tempel.\p"
	.string "Jede Ebbe bringen sie uns\n"
	.string "her. In Ketten. Wir müssen\l"
	.string "in RUNGHOLT tauchen.\p"
	.string "Nach den Glocken. Sie wollen\n"
	.string "alle Glocken der Stadt.\p"
	.string "Beim letzten Mal ist meine\n"
	.string "Kette im Schlick gerissen.\l"
	.string "Ich bin gerannt.$"

Rungholt_Text_Tede3:
	.string "TEDE: Mein ZOBIRIS haben sie\n"
	.string "mir gleich weggenommen.\l"
	.string "Einfach ins Meer geworfen.\p"
	.string "Es trug eine Blechmarke mit\n"
	.string "meinem Namen. Hast du es …\p"
	.string "Du erzählst vom ZOBIRIS in\n"
	.string "der NEBELGROTTE.\p"
	.string "TEDE: Es lebt? Es hat … dich\n"
	.string "angegriffen. Ja. Das passt.\l"
	.string "Es hatte nur noch Angst.$"

Rungholt_Text_TedeKrabby:
	.string "TEDE starrt auf das POKéMON\n"
	.string "deines Vaters.\p"
	.string "TEDE: Das … das kenn ich.\n"
	.string "Die Kerbe in der Schere.\p"
	.string "Es war auf dem Boot. Mit uns.\n"
	.string "Mehr sag ich nicht. Nicht\l"
	.string "hier.$"

Rungholt_Text_Tede4:
	.string "TEDE: Die Kutten kommen mit\n"
	.string "der nächsten Ebbe wieder.\p"
	.string "Ich versteck mich hier, bis\n"
	.string "ich weiß, wem ich trauen kann.\p"
	.string "Sag niemandem, dass ich lebe.\n"
	.string "Außer SMILLA. Der vertrau ich.$"

Rungholt_Text_TedeDanach:
	.string "TEDE: Auf TIEFHOLM sind noch\n"
	.string "mehr von uns. Viele.\p"
	.string "Wenn du je dahin kommst:\n"
	.string "Sie schlafen unter dem Tempel.$"

Rungholt_Text_Kirchentuer:
	.string "Eine schwere Tür aus\n"
	.string "schwarzem Holz.\p"
	.string "Sie ist verriegelt.\n"
	.string "Von innen.$"

Rungholt_Text_Spuren:
	.string "Fußspuren im Schlick. Schwere\n"
	.string "Stiefel, viele.\p"
	.string "Sie sind noch nicht verlaufen.\n"
	.string "Die Flut war seitdem nicht da.$"

Rungholt_Text_Kette:
	.string "Eine Kette, halb im Schlick.\n"
	.string "Der alte Ring in der Mauer\l"
	.string "ist verrostet.\p"
	.string "Die Kette nicht. Sie ist neu.$"

Rungholt_Text_KetteKrabby:
	.string "Das POKéMON deines Vaters\n"
	.string "kommt heraus.\p"
	.string "Es packt die Kette mit der\n"
	.string "Schere und kneift zu, bis\l"
	.string "ein Glied knirschend bricht.\p"
	.string "Dann dreht es sich um und\n"
	.string "geht wortlos in den Ball.$"

Rungholt_Text_Helm:
	.string "Im Schlick liegt ein\n"
	.string "Taucherhelm. Die Scheibe ist\l"
	.string "gesprungen.\p"
	.string "Innen eingeritzt: ein Name.\n"
	.string "Er ist aus WATTENHAVEN.$"

Rungholt_Text_Mauer:
	.string "Die Reste einer Hauswand.\n"
	.string "Muscheln wachsen in den\l"
	.string "Fensterhöhlen.\p"
	.string "Irgendwer hat hier einmal\n"
	.string "gewohnt.$"
