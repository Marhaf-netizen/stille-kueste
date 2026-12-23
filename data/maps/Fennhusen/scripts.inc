@ Fennhusen – Moordorf nördlich des Deichwegs (v1.5), Akt 1 Szene 3
@ VAR_UNUSED_0x404E: 16 = vom Deich das Moorlicht gesehen, 17 = in Fennhusen angekommen,
@                    18 = mit Hanne vor der Kapelle gesprochen
@ Seit v1.6 ist der Bohlenweg ins Irrlichtmoor offen; bei Stand 17 (Hanne noch nicht gesprochen)
@ schickt Okke den Spieler erst zu Hanne (Trigger auf 7-9,1).
@ Die Kapelle ist bis v1.7 nur von außen zu sehen; Hanne steht vor der Tür.

Fennhusen_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Fennhusen_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, Fennhusen_OnResume
	.byte 0

Fennhusen_OnTransition:
	call Grauwasser_EventScript_SetTime
	setflag FLAG_VISITED_FALLARBOR_TOWN
	@ Wer am Deich an der Fernsicht vorbeigelaufen ist, kommt mit Stand 15 an
	goto_if_ne VAR_UNUSED_0x404E, 15, Fennhusen_OnTransition_Ende
	setvar VAR_UNUSED_0x404E, 16
Fennhusen_OnTransition_Ende:
	end

Fennhusen_OnResume:
	call Grauwasser_EventScript_SetTime
	end

@ ---------------------------------------------------------------
@ Ankunft: das stille Dorf, der dunkle Turm
Fennhusen_EventScript_Ankunft::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	delay 30
	msgbox Fennhusen_Text_Ankunft, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_KRABBY, CRY_MODE_NORMAL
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
	goto_if_lt VAR_UNUSED_0x404E, 18, Fennhusen_EventScript_OkkeVorHanne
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
	msgbox Fennhusen_Text_Kapellentuer, MSGBOX_SIGN
	end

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
	.string "KRABBY drückt sich an deine\n"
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
	.string "Ich hab sie nicht wieder\n"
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
	.string "Sprich erst mit HANNE an der\n"
	.string "Kapelle. Keiner kennt das\l"
	.string "Moor so wie sie.$"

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
