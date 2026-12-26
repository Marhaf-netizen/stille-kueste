@ LINDENHAG (v2.3.14): VATER EIKs Haus, sein Schüler HOLUNDER
FortreeCity_House4_MapScripts::
	.byte 0

FortreeCity_House4_EventScript_Holunder::
	goto_if_defeated TRAINER_WINONA_1, FortreeCity_House4_EventScript_HolunderDanach
	goto Zufall_EventScript_LindenHolunder
	end

FortreeCity_House4_EventScript_HolunderDanach:
	lock
	faceplayer
	msgbox FortreeCity_House4_Text_HolunderDanach, MSGBOX_DEFAULT
	release
	end

FortreeCity_House4_Text_HolunderDanach:
	.string "HOLUNDER: Du hast die Prüfung\n"
	.string "bestanden? Du?\p"
	.string "Ich übe seit sieben Wintern.\n"
	.string "VATER EIK sagt, ich höre noch\l"
	.string "das Meer.\p"
	.string "Er hat recht. Ich träume\n"
	.string "davon. Jede Nacht.$"
