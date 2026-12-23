@ Versteck der TIEFE im Irrlichtmoor (v1.6): eine Hütte, innen wie eine Schiffskajüte eingerichtet.
@ FLAG_UNUSED_0x036 = Funkgerät gehört, FLAG_UNUSED_0x037 = Seekarte gesehen; beides -> Story 21.

Irrlichtmoor_Versteck_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Irrlichtmoor_Versteck_OnFrame
	.byte 0

Irrlichtmoor_Versteck_OnFrame:
	map_script_2 VAR_TEMP_2, 0, Irrlichtmoor_Versteck_EventScript_Betreten
	.2byte 0

Irrlichtmoor_Versteck_EventScript_Betreten::
	setvar VAR_TEMP_2, 1
	goto_if_ne VAR_UNUSED_0x404E, 20, Irrlichtmoor_Versteck_Ende
	goto_if_set FLAG_UNUSED_0x036, Irrlichtmoor_Versteck_Ende
	goto_if_set FLAG_UNUSED_0x037, Irrlichtmoor_Versteck_Ende
	lockall
	msgbox Irrlichtmoor_Versteck_Text_Betreten, MSGBOX_DEFAULT
	releaseall
Irrlichtmoor_Versteck_Ende:
	end

Irrlichtmoor_Versteck_EventScript_Funkgeraet::
	lockall
	msgbox Irrlichtmoor_Versteck_Text_Funkgeraet, MSGBOX_DEFAULT
	setflag FLAG_UNUSED_0x036
	goto Irrlichtmoor_Versteck_EventScript_Pruefen

Irrlichtmoor_Versteck_EventScript_Seekarte::
	lockall
	msgbox Irrlichtmoor_Versteck_Text_Seekarte, MSGBOX_DEFAULT
	setflag FLAG_UNUSED_0x037
	goto Irrlichtmoor_Versteck_EventScript_Pruefen

Irrlichtmoor_Versteck_EventScript_Pruefen:
	goto_if_ne VAR_UNUSED_0x404E, 20, Irrlichtmoor_Versteck_Fertig
	goto_if_unset FLAG_UNUSED_0x036, Irrlichtmoor_Versteck_Fertig
	goto_if_unset FLAG_UNUSED_0x037, Irrlichtmoor_Versteck_Fertig
	msgbox Irrlichtmoor_Versteck_Text_Beides, MSGBOX_DEFAULT
	setvar VAR_UNUSED_0x404E, 21
Irrlichtmoor_Versteck_Fertig:
	releaseall
	end

Irrlichtmoor_Versteck_EventScript_Kasten::
	msgbox Irrlichtmoor_Versteck_Text_Kasten, MSGBOX_SIGN
	end

Irrlichtmoor_Versteck_EventScript_Modell::
	msgbox Irrlichtmoor_Versteck_Text_Modell, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------
Irrlichtmoor_Versteck_Text_Betreten:
	.string "Drinnen riecht es nach Teer\n"
	.string "und Salz. Die Hütte ist wie\l"
	.string "eine Kajüte eingerichtet.\p"
	.string "Auf dem Tisch liegt eine Karte.\n"
	.string "An der Wand rauscht ein\l"
	.string "Funkgerät.$"

Irrlichtmoor_Versteck_Text_Funkgeraet:
	.string "Ein Funkgerät. Es rauscht.\p"
	.string "Dann knackt es. Eine Frau\n"
	.string "spricht, kalt und ruhig:\p"
	.string "“… Moor ist sauber. Die\n"
	.string "Laterne bleibt aus, bis ER\l"
	.string "es anders sagt.\p"
	.string "Die nächste Lieferung holt ihr\n"
	.string "in SALZHÖFT. Kisten wie immer.\p"
	.string "Und wer quatscht, geht baden.\n"
	.string "Ende.”\p"
	.string "Es rauscht wieder.$"

Irrlichtmoor_Versteck_Text_Seekarte:
	.string "Eine Seekarte der Küste.\n"
	.string "Jemand hat mit Bleistift\l"
	.string "darauf gezeichnet.\p"
	.string "Vor dem Watt, wo nur Wasser\n"
	.string "sein sollte, steht eine Stadt:\l"
	.string "Straßen, ein Kirchturm, ein\l"
	.string "Name.\p"
	.string "RUNGHOLT.\p"
	.string "Daneben, dick unterstrichen:\n"
	.string "“DIE GLOCKEN.”$"

Irrlichtmoor_Versteck_Text_Beides:
	.string "Eine Stadt im Meer. Glocken.\n"
	.string "Eine Lieferung nach SALZHÖFT.\p"
	.string "Das muss jemand erfahren.\p"
	.string "HANNE vielleicht.\n"
	.string "Sie kennt das Moor.$"

Irrlichtmoor_Versteck_Text_Kasten:
	.string "Ein Kasten voller Drähte.\p"
	.string "Ein dickes Kabel läuft durch\n"
	.string "ein Loch in der Wand hinaus\l"
	.string "ins Moor.$"

Irrlichtmoor_Versteck_Text_Modell:
	.string "Das Modell eines Fischkutters.\p"
	.string "Jemand hat den Namen vom\n"
	.string "Rumpf gekratzt.$"
