@ Fennhusen – Moordorf nördlich des Deichwegs (v1.5), Akt 1 Szene 3
@ VAR_UNUSED_0x404E: 16 = vom Deich das Moorlicht gesehen, 17 = in Fennhusen angekommen,
@                    18 = mit Hanne vor der Kapelle gesprochen
@ Seit v1.6 ist der Bohlenweg ins Irrlichtmoor offen; bei Stand 17 (Hanne noch nicht gesprochen)
@ schickt Okke den Spieler erst zu Hanne (Trigger auf 7-9,1).
@ v1.7: 21 = Versteck durchsucht -> Hanne findet das Tonband (22, Kapelle offen, Hanne drinnen),
@       23 = Hanne besiegt (Orden 2), 24 = Szene "Moorlaterne brennt" gesehen.
@ FLAG_UNUSED_0x03A = Hanne vor der Kapelle versteckt (nur Stand 22; der Sieg in der Kapelle löscht es,
@ in der Laternen-Szene wird sie per hideobjectat/showobjectat versteckt). Die Kapellentür (17,7) ist ein
@ Warp; bis Stand 22 legt ON_LOAD Kollision darauf. Ab Stand 24 brennt die Laterne (setmetatile).

Fennhusen_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Fennhusen_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Fennhusen_OnResume
	map_script MAP_SCRIPT_ON_LOAD, Fennhusen_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Fennhusen_OnFrame
	.byte 0

Fennhusen_OnLoad:
	call_if_lt VAR_UNUSED_0x404E, 22, Fennhusen_EventScript_TuerZu
	call_if_ge VAR_UNUSED_0x404E, 24, Fennhusen_EventScript_LaterneAn
	call_if_lt VAR_TRITTBRETT, 2, Trittbrett_EventScript_TuerZu   @ v2.3.8: APOTHEKE erst mit dem Zettel
	end

Fennhusen_OnFrame:
	map_script_2 VAR_UNUSED_0x404E, 23, Fennhusen_EventScript_Laterne
	.2byte 0

Fennhusen_EventScript_TuerZu::
	setmetatile 17, 7, 0x38C, TRUE
	return

@ Brennende Moorlaterne und helle Fenster (Metatiles aus gen_fennhusen.py)
Fennhusen_EventScript_LaterneAn::
	setmetatile 17, 2, 0x38F, TRUE
	setmetatile 17, 3, 0x390, TRUE
	setmetatile 17, 4, 0x391, TRUE
	setmetatile 17, 5, 0x392, TRUE
	setmetatile 15, 6, 0x393, TRUE
	setmetatile 16, 6, 0x394, TRUE
	setmetatile 18, 6, 0x395, TRUE
	setmetatile 19, 6, 0x396, TRUE
	setmetatile 15, 7, 0x397, TRUE
	setmetatile 16, 7, 0x398, TRUE
	setmetatile 18, 7, 0x399, TRUE
	setmetatile 19, 7, 0x39A, TRUE
	return

Fennhusen_OnTransition:
	special Vermisst_Figuren   @ v2.3.7: Figuren der Vermisstenaufträge
	call Grauwasser_EventScript_SetTime
	setflag FLAG_VISITED_FALLARBOR_TOWN
	@ Wer am Deich an der Fernsicht vorbeigelaufen ist, kommt mit Stand 15 an
	goto_if_ne VAR_UNUSED_0x404E, 15, Fennhusen_OnTransition_Ende
	setvar VAR_UNUSED_0x404E, 16
Fennhusen_OnTransition_Ende:
	call_if_eq VAR_UNUSED_0x404E, 23, Fennhusen_EventScript_Abend
	call_if_ge VAR_UNUSED_0x404E, 24, Fennhusen_EventScript_HanneDaneben
	call Trittbrett_EventScript_Laden   @ v2.3.8: LORENZEN sperrt den Weg ins Moor (VAR_TEMP_2)
	end

@ Ab Stand 24 steht Hanne neben der Kapellentür, damit der Weg hinein frei ist
Fennhusen_EventScript_HanneDaneben::
	setobjectxyperm LOCALID_FENN_HANNE, 18, 8
	return

Fennhusen_OnResume:
	call Grauwasser_EventScript_SetTime
	call_if_eq VAR_UNUSED_0x404E, 23, Fennhusen_EventScript_Abend
	end

@ Die Laterne wird am Abend angezündet
Fennhusen_EventScript_Abend::
	setvar VAR_0x8004, 20
	special SetStoryHoursOverride
	return

@ ---------------------------------------------------------------
@ Ankunft: das stille Dorf, der dunkle Turm
Fennhusen_EventScript_Ankunft::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	delay 30
	msgbox Fennhusen_Text_Ankunft, MSGBOX_DEFAULT
	closemessage
	special VaterMon_Puffern
	playmoncry VAR_0x8009, CRY_MODE_NORMAL
	msgbox Fennhusen_Text_AnkunftKrabby, MSGBOX_DEFAULT
	waitmoncry
	setvar VAR_UNUSED_0x404E, 17
	releaseall
	end

@ ---------------------------------------------------------------
@ Hanne vor der Kapelle
Fennhusen_EventScript_Hanne::
	lock
	faceplayer
	goto_if_eq VAR_UNUSED_0x404E, 21, Fennhusen_EventScript_Tonband
	goto_if_ge VAR_UNUSED_0x404E, 18, Zufall_EventScript_Hanne
	msgbox Fennhusen_Text_Hanne1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FENN_HANNE, Common_Movement_FaceUp
	waitmovement 0
	delay 40
	msgbox Fennhusen_Text_Hanne2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FENN_HANNE, Common_Movement_FaceDown
	waitmovement 0
	msgbox Fennhusen_Text_Hanne3, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 18
	release
	end

@ ---------------------------------------------------------------
@ Okke am Weg ins Moor: vor Hanne schickt er den Spieler zur Kapelle, danach gibt er den Hinweis
Fennhusen_EventScript_Okke::
	lock
	faceplayer
	goto_if_unset FLAG_BADGE02_GET, Fennhusen_EventScript_OkkeWeiter
	goto_if_unset FLAG_RECEIVED_HM_CUT, VM_EventScript_Okke     @ v2.3.12: ZERSCHNEIDER
Fennhusen_EventScript_OkkeWeiter:
	goto_if_lt VAR_UNUSED_0x404E, 18, Fennhusen_EventScript_OkkeVorHanne
	goto_if_ge VAR_UNUSED_0x404E, 24, Trittbrett_EventScript_Okke
	goto_if_ge VAR_UNUSED_0x404E, 20, Fennhusen_EventScript_OkkeDanach
	msgbox Fennhusen_Text_OkkeHinweis, MSGBOX_DEFAULT
	release
	end

Fennhusen_EventScript_OkkeVorHanne:
	msgbox Fennhusen_Text_Okke, MSGBOX_DEFAULT
	release
	end

Fennhusen_EventScript_OkkeDanach:
	msgbox Fennhusen_Text_OkkeDanach, MSGBOX_DEFAULT
	release
	end

Fennhusen_EventScript_OkkeBohlen::
	msgbox Fennhusen_Text_OkkeBohlen, MSGBOX_DEFAULT
	release
	end

Fennhusen_EventScript_Gesperrt::
	lockall
	applymovement LOCALID_FENN_OKKE, Common_Movement_FaceRight
	waitmovement 0
	msgbox Fennhusen_Text_Okke, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkDown
	waitmovement 0
	releaseall
	end

@ ---------------------------------------------------------------
@ Schilder und Türen
Fennhusen_EventScript_Ortsschild::
	msgbox Fennhusen_Text_Ortsschild, MSGBOX_SIGN
	end

Fennhusen_EventScript_KapellenSchild::
	msgbox Fennhusen_Text_KapellenSchild, MSGBOX_SIGN
	end

Fennhusen_EventScript_HanneTuer::
	msgbox Fennhusen_Text_HanneTuer, MSGBOX_SIGN
	end

Fennhusen_EventScript_OkkeTuer::
	msgbox Fennhusen_Text_OkkeTuer, MSGBOX_SIGN
	end

Fennhusen_EventScript_Kapellentuer::
	goto_if_ge VAR_UNUSED_0x404E, 22, Fennhusen_EventScript_KapelleOffen
	msgbox Fennhusen_Text_Kapellentuer, MSGBOX_SIGN
	end

Fennhusen_EventScript_KapelleOffen::
	end

@ ---------------------------------------------------------------
@ v1.7: Hanne folgt dem Kabel und findet das Tonband
Fennhusen_EventScript_Tonband::
	msgbox Fennhusen_Text_Tonband1, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special VaterMon_Puffern
	msgbox Fennhusen_Text_TonbandWarten, MSGBOX_DEFAULT
	closemessage
	delay 30
	fadescreen FADE_FROM_BLACK
	msgbox Fennhusen_Text_Tonband2, MSGBOX_DEFAULT
	closemessage
	playse SE_PC_ON
	waitse
	delay 30
	msgbox Fennhusen_Text_Tonband3, MSGBOX_DEFAULT
	closemessage
	playse SE_PC_OFF
	waitse
	delay 40
	msgbox Fennhusen_Text_Tonband4, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FENN_HANNE, Common_Movement_FaceUp
	waitmovement 0
	playse SE_UNLOCK
	setmetatile 17, 7, 0x38C, FALSE
	special DrawWholeMapView
	waitse
	applymovement LOCALID_FENN_HANNE, Fennhusen_Movement_HanneHinein
	waitmovement 0
	playse SE_EXIT
	removeobject LOCALID_FENN_HANNE
	setflag FLAG_UNUSED_0x03A
	setvar VAR_UNUSED_0x404E, 22
	release
	end

Fennhusen_Movement_HanneHinein:
	walk_up
	step_end

@ ---------------------------------------------------------------
@ v1.7: Szene "Moorlaterne brennt" (nach dem Sieg über Hanne, Spieler steht auf 17,10)
Fennhusen_EventScript_Laterne::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	hideobjectat LOCALID_FENN_HANNE, MAP_FENNHUSEN
	setobjectxy LOCALID_FENN_HANNE, 17, 7
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Fennhusen_Movement_KameraHoch
	waitmovement 0
	delay 40
	msgbox Fennhusen_Text_Laterne1, MSGBOX_DEFAULT
	closemessage
	delay 30
	playse SE_M_EMBER
	waitse
	call Fennhusen_EventScript_LaterneAn
	special DrawWholeMapView
	setvar VAR_0x8005, 1
	call Leuchtfeuer_EventScript_Entzuendet
	msgbox Fennhusen_Text_Laterne2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CAMERA, Fennhusen_Movement_KameraRunter
	waitmovement 0
	special RemoveCameraObject
	showobjectat LOCALID_FENN_HANNE, MAP_FENNHUSEN
	playse SE_EXIT
	applymovement LOCALID_FENN_HANNE, Fennhusen_Movement_HanneRaus
	waitmovement 0
	msgbox Fennhusen_Text_Laterne3, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FENN_HANNE, Fennhusen_Movement_HanneZurueck
	waitmovement 0
	setobjectxyperm LOCALID_FENN_HANNE, 18, 8
	setvar VAR_UNUSED_0x404E, 24
	releaseall
	end

Fennhusen_Movement_KameraHoch:
	walk_slow_up
	walk_slow_up
	walk_slow_up
	walk_slow_up
	step_end

Fennhusen_Movement_KameraRunter:
	walk_down
	walk_down
	walk_down
	walk_down
	step_end

Fennhusen_Movement_HanneRaus:
	walk_down
	walk_down
	step_end

Fennhusen_Movement_HanneZurueck:
	walk_right
	walk_up
	face_down
	step_end

@ ---------------------------------------------------------------
Fennhusen_Text_Ankunft:
	.string "FENNHUSEN. Ein Dorf auf dem\n"
	.string "Moor, halb im braunen Torf\l"
	.string "versunken.\p"
	.string "Die Fensterläden sind zu.\n"
	.string "Auf den Wegen ist niemand.\p"
	.string "Über den Dächern steht der\n"
	.string "Turm der Kapelle. Er ist dunkel.$"

Fennhusen_Text_AnkunftKrabby:
	.string "{STR_VAR_1} drückt sich an deine\n"
	.string "Beine. Es zittert.$"

Fennhusen_Text_Hanne1:
	.string "Die Kapelle ist zu.\n"
	.string "Für alle. Auch für dich.\p"
	.string "…Du bist nicht von hier.\n"
	.string "Von der Küste, was?\p"
	.string "Du erzählst von deinem Vater,\n"
	.string "vom Boot und vom grünen Licht.\p"
	.string "HANNE: Das Boot.\p"
	.string "Mein Bruder FIETE war an Bord.\n"
	.string "Ich hab ihm vom Deich aus\l"
	.string "gewunken. Er hat nicht\l"
	.string "zurückgewunken. Der Idiot.$"

Fennhusen_Text_Hanne2:
	.string "HANNE: Seit der Nacht ruft er.\n"
	.string "Jede Nacht. Aus dem Moor.\p"
	.string "Meinen Namen. Immer nur\n"
	.string "meinen Namen.\p"
	.string "Die Moorlaterne ist in der\n"
	.string "Nacht ausgegangen, in der er\l"
	.string "zum ersten Mal rief.\p"
	.string "Ich bin ja nicht blöd. Ich\n"
	.string "weiß, dass er tot ist. Das\l"
	.string "Meer gibt keinen her.\p"
	.string "Aber ich hab sie nicht wieder\n"
	.string "angezündet. Wenn er im Dunkeln\l"
	.string "ruft, will ich ihn hören.$"

Fennhusen_Text_Hanne3:
	.string "HANNE: Ja, ich bin hier die\n"
	.string "ARENALEITERIN. Ich weiß.\p"
	.string "Aber solange FIETE da draußen\n"
	.string "ruft, kämpfe ich gegen keinen.\l"
	.string "Die Tür bleibt zu.\p"
	.string "Und geh nicht ins Moor. Die\n"
	.string "Irrlichter führen jeden in den\l"
	.string "Graben, der ihnen nachläuft.$"

Fennhusen_Text_Okke:
	.string "OKKE: Halt! Da geht's ins Moor.\p"
	.string "Die neuen Bohlen liegen. Aber\n"
	.string "allein lass ich da keinen rein.\p"
	.string "Sprich erst mit HANNE. Sie\n"
	.string "steht vorn an der Kapelle,\l"
	.string "direkt vor der Tür.\p"
	.string "Keiner kennt das Moor so wie\n"
	.string "sie.$"

Fennhusen_Text_OkkeHinweis:
	.string "OKKE: Ins Moor willst du?\n"
	.string "Dann hör gut zu.\p"
	.string "Der Bohlenweg gabelt sich.\n"
	.string "Über jedem Zweig hängt ein\l"
	.string "Licht.\p"
	.string "Irrlichter tanzen. Immer.\n"
	.string "Die wollen dich im Graben\l"
	.string "sehen.\p"
	.string "Und ein Licht, das stillhält?\n"
	.string "Das ist kein Irrlicht. Das\l"
	.string "hat jemand hingestellt.$"

Fennhusen_Text_OkkeDanach:
	.string "OKKE: Eine Hütte im Moor?\n"
	.string "Und Kutten?\p"
	.string "Verdammt. Ich hab da draußen\n"
	.string "nachts Stimmen gehört und\l"
	.string "gedacht, das sind die Toten.$"

Fennhusen_Text_OkkeBohlen:
	.string "OKKE: Die Laterne brennt!\n"
	.string "Da arbeitet's sich gleich\l"
	.string "besser.\p"
	.string "Hinter der Hütte im Moor leg\n"
	.string "ich neue Bohlen, bis rauf zur\l"
	.string "Salzstraße nach SALZHÖFT.\p"
	.string "Ein paar Tage noch. Das Moor\n"
	.string "lässt sich nicht hetzen.$"

Fennhusen_Text_Ortsschild:
	.string "FENNHUSEN\n"
	.string "Das Dorf am Moor\p"
	.string "Norden: IRRLICHTMOOR\n"
	.string "Süden: DEICHWEG$"

Fennhusen_Text_KapellenSchild:
	.string "MOORKAPELLE FENNHUSEN\n"
	.string "POKéMON-ARENA\p"
	.string "Leiterin: HANNE\n"
	.string "“Ein Licht für die Verirrten.”$"

Fennhusen_Text_HanneTuer:
	.string "Die Tür ist verschlossen.\p"
	.string "Auf dem Klingelschild steht:\n"
	.string "HANNE und FIETE.$"

Fennhusen_Text_OkkeTuer:
	.string "Die Tür ist verschlossen.\p"
	.string "Drinnen flüstert jemand:\n"
	.string "“Geh weg. Es wird bald dunkel.”$"

Fennhusen_Text_Kapellentuer:
	.string "Die Kapellentür ist verriegelt.$"

Fennhusen_Text_Tonband1:
	.string "HANNE: Du warst im Moor?\n"
	.string "Und lebst noch. Respekt.\p"
	.string "Du erzählst von der Hütte,\n"
	.string "vom Funkgerät und von dem\l"
	.string "Kabel, das ins Moor läuft.\p"
	.string "HANNE: Ein Kabel.\n"
	.string "Ins Moor.\p"
	.string "…Bleib hier.$"

Fennhusen_Text_TonbandWarten:
	.string "HANNE stapft ins Moor, dem\n"
	.string "Kabel nach.\p"
	.string "Es wird sehr still.\n"
	.string "{STR_VAR_1} klappert leise mit\l"
	.string "den Scheren.$"

Fennhusen_Text_Tonband2:
	.string "HANNE kommt zurück, nass bis\n"
	.string "zu den Knien.\p"
	.string "Sie trägt einen Kasten mit\n"
	.string "zwei Spulen. Ein Tonbandgerät.\p"
	.string "HANNE: Am Ende vom Kabel.\n"
	.string "Ein Lautsprecher unter den\l"
	.string "Bulten, gleich hinterm Graben.\p"
	.string "Und eine Uhr, die das Ding\n"
	.string "jede Nacht anstellt.\p"
	.string "Hör zu.$"

Fennhusen_Text_Tonband3:
	.string "Es rauscht. Dann eine Stimme,\n"
	.string "dünn und blechern:\p"
	.string "“…HANNE…”\p"
	.string "“…HANNE…”\p"
	.string "“…HANNE…”$"

Fennhusen_Text_Tonband4:
	.string "HANNE: Das ist FIETE.\p"
	.string "Das hat er mir letzten Sommer\n"
	.string "aufs Band gesprochen. “HANNE,\l"
	.string "ich komm später, wart nicht.”\p"
	.string "Die haben nur meinen Namen\n"
	.string "rausgeschnitten. Immer wieder.\p"
	.string "Er ruft nicht.\n"
	.string "Er hat nie gerufen.\p"
	.string "Drei Wochen hab ich im Dunkeln\n"
	.string "gesessen. Für ein Scheißband.\p"
	.string "Und FIETE liegt irgendwo da\n"
	.string "draußen auf dem Grund, und\l"
	.string "die benutzen seine Stimme.\p"
	.string "Und die Wichser wollten genau\n"
	.string "das. Die Laterne aus. Und ich\l"
	.string "hab sie für sie aus gelassen.\p"
	.string "…Gut.\p"
	.string "Ich zünde sie wieder an.\n"
	.string "Aber erst will ich sehen, ob\l"
	.string "du im Dunkeln den Weg findest.\p"
	.string "Komm in die Kapelle.$"

Fennhusen_Text_Laterne1:
	.string "Oben im Turm bewegt sich ein\n"
	.string "Schatten. HANNE.\p"
	.string "Ein Streichholz flammt auf.$"

Fennhusen_Text_Laterne2:
	.string "Weit im Süden, hinter dem\n"
	.string "Deich, blinkt ein Licht\l"
	.string "zurück. Dreimal.\p"
	.string "Ankerbrück. EDDA hat es\n"
	.string "gesehen.$"

Fennhusen_Text_Laterne3:
	.string "HANNE: Sie brennt.\p"
	.string "FIETE hätte gesagt: “Endlich\n"
	.string "mal was Vernünftiges,\l"
	.string "Schwesterherz.”\p"
	.string "Die Kutten werden das sehen.\n"
	.string "Sollen sie.\p"
	.string "Die Lieferung, von der das\n"
	.string "Funkgerät gesprochen hat…\l"
	.string "Die geht nach SALZHÖFT.\p"
	.string "Das Salzwerk liegt hinterm\n"
	.string "Moor, im Norden. OKKE legt\l"
	.string "neue Bohlen bis dahin.\p"
	.string "Wenn der Weg frei ist, geh.\n"
	.string "Und komm wieder, hörst du?$"

@ v2.5.21: Schild vor dem Eingangshaus der MOOR-SAFARI
Fennhusen_EventScript_SafariSchild::
	msgbox Fennhusen_Text_SafariSchild, MSGBOX_SIGN
	end

Fennhusen_Text_SafariSchild:
	.string "MOOR-SAFARI\n"
	.string "Fangen im echten Moor!\p"
	.string "Darunter ein Zettel:\n"
	.string "WEGEN UMBAU GESCHLOSSEN.$"
