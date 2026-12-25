@ Die Stille Küste (v2.3.5): Treppenfigur in allen Pokémon-Centern.
@ Vor EDDAs Orden sperrt sie die Treppe („Oben wird noch umgebaut.“). Beim ersten Besuch
@ eines Centers nach dem Orden (durch die Tür) läuft sie auf den Spieler zu und erklärt den
@ FUNKRAUM, dann geht sie zur Seite auf (2,5). FLAG_UNUSED_0x045 merkt sich die Szene.
@ Aufrufer setzen VAR_0x800A auf die local_id der Figur.

Funkraum_EventScript_TreppeLaden::
	goto_if_set FLAG_UNUSED_0x045, Funkraum_EventScript_TreppeFrei
	goto_if_unset FLAG_BADGE01_GET, Funkraum_EventScript_TreppeRet
	setvar VAR_TEMP_5, 1
	return

Funkraum_EventScript_TreppeFrei:
	setobjectxyperm VAR_0x800A, 2, 5
	setobjectmovementtype VAR_0x800A, MOVEMENT_TYPE_FACE_DOWN
Funkraum_EventScript_TreppeRet:
	return

Funkraum_EventScript_Einfuehrung::
	lockall
	setvar VAR_TEMP_5, 0
	getplayerxy VAR_0x8004, VAR_0x8005
	goto_if_ne VAR_0x8005, 8, Funkraum_EventScript_EinfuehrungEnde
	goto_if_lt VAR_0x8004, 4, Funkraum_EventScript_EinfuehrungEnde
	goto_if_gt VAR_0x8004, 9, Funkraum_EventScript_EinfuehrungEnde
	playse SE_PIN
	applymovement VAR_0x800A, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Funkraum_Text_Warte, MSGBOX_DEFAULT
	closemessage
	applymovement VAR_0x800A, Funkraum_Movement_Runter
	waitmovement 0
	setvar VAR_0x8006, 2
Funkraum_EventScript_EinfuehrungHin:
	applymovement VAR_0x800A, Funkraum_Movement_Rechts
	waitmovement 0
	addvar VAR_0x8006, 1
	goto_if_lt VAR_0x8006, VAR_0x8004, Funkraum_EventScript_EinfuehrungHin
	applymovement VAR_0x800A, Common_Movement_FaceDown
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	msgbox Funkraum_Text_Einfuehrung, MSGBOX_DEFAULT
	closemessage
Funkraum_EventScript_EinfuehrungZurueck:
	applymovement VAR_0x800A, Funkraum_Movement_Links
	waitmovement 0
	subvar VAR_0x8006, 1
	goto_if_gt VAR_0x8006, 2, Funkraum_EventScript_EinfuehrungZurueck
	applymovement VAR_0x800A, Funkraum_Movement_ZurSeite
	waitmovement 0
	setobjectxyperm VAR_0x800A, 2, 5
	setobjectmovementtype VAR_0x800A, MOVEMENT_TYPE_FACE_DOWN
	setflag FLAG_UNUSED_0x045
Funkraum_EventScript_EinfuehrungEnde:
	releaseall
	end

Funkraum_Movement_Runter:
	walk_down
	step_end

Funkraum_Movement_Rechts:
	walk_right
	step_end

Funkraum_Movement_Links:
	walk_left
	step_end

Funkraum_Movement_ZurSeite:
	walk_up
	walk_up
	face_down
	step_end

Funkraum_EventScript_Treppenfigur::
	goto_if_set FLAG_UNUSED_0x045, Funkraum_EventScript_TreppenfigurHinweis
	msgbox Funkraum_Text_Umbau, MSGBOX_NPC
	end

Funkraum_EventScript_TreppenfigurHinweis:
	msgbox Funkraum_Text_Hinweis, MSGBOX_NPC
	end

Funkraum_Text_Umbau:
	.string "Oben wird noch umgebaut.\p"
	.string "Da kommt gerade keiner hoch,\n"
	.string "tut mir leid.$"

Funkraum_Text_Warte:
	.string "He, warte mal!$"

Funkraum_Text_Einfuehrung:
	.string "Du bist {PLAYER}, oder?\n"
	.string "Der EDDA besiegt hat.\p"
	.string "Oben ist der Umbau fertig.\n"
	.string "Hör kurz zu.\p"
	.string "An der ganzen Küste werden\n"
	.string "Leute vermisst. Fischer, Kinder,\l"
	.string "jeden Monat mehr.\p"
	.string "Und DIE TIEFE wird jeden Tag\n"
	.string "dreister. Die holen sich Leute\l"
	.string "am hellen Tag.\p"
	.string "Darum ist oben in allen\n"
	.string "POKéMON-CENTERN jetzt ein\l"
	.string "FUNKRAUM.\p"
	.string "Mit dem Funkgerät bleiben die\n"
	.string "Orte in Kontakt. Tag und Nacht.\p"
	.string "Dort hängt auch das\n"
	.string "VERMISSTENBRETT. In jedem Ort\l"
	.string "hängen andere Zettel.\p"
	.string "Und der ATTACKEN-ERINNERER\n"
	.string "sitzt oben. Er bringt deinen\l"
	.string "POKéMON alte Attacken bei.\p"
	.string "Und TOMKE pflegt dort die\n"
	.string "POKéMON, die an die Küste\l"
	.string "gespült werden.\p"
	.string "Geh ruhig hoch. Und lies die\n"
	.string "Zettel. Vielleicht kennst du\l"
	.string "jemanden.$"

Funkraum_Text_Hinweis:
	.string "Oben ist der FUNKRAUM.\p"
	.string "Funkgerät, VERMISSTENBRETT und\n"
	.string "der ATTACKEN-ERINNERER.\p"
	.string "Und TOMKE mit den POKéMON,\n"
	.string "die das Meer angespült hat.\p"
	.string "Wenn du jemanden findest, der\n"
	.string "auf einem Zettel steht: Sag es\l"
	.string "uns. Bitte.$"
