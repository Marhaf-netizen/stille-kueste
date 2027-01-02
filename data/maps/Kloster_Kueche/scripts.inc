@ KLOSTERKÜCHE (v2.8): Schwester WALBURGA schenkt die SIMPLE TEESCHALE (FLAG_KL_SIMPLE_TEESCHALE), die EDLE
@ TEESCHALE liegt versteckt im Schrank oben links (1,1; FLAG_KL_EDLE_TEESCHALE). Novizin FRIEDA.

Kloster_Kueche_MapScripts::
	.byte 0

Kloster_EventScript_Walburga::
	lock
	faceplayer
	goto_if_set FLAG_KL_SIMPLE_TEESCHALE, Kloster_EventScript_WalburgaDanach
	msgbox Kloster_Text_Walburga, MSGBOX_DEFAULT
	giveitem ITEM_UNREMARKABLE_TEACUP
	goto_if_eq VAR_RESULT, FALSE, Kloster_EventScript_WalburgaVoll
	setflag FLAG_KL_SIMPLE_TEESCHALE
	msgbox Kloster_Text_WalburgaSchale, MSGBOX_DEFAULT
	release
	end

Kloster_EventScript_WalburgaVoll:
	msgbox Kloster_Text_WalburgaVoll, MSGBOX_DEFAULT
	release
	end

Kloster_EventScript_WalburgaDanach:
	msgbox Kloster_Text_WalburgaDanach, MSGBOX_DEFAULT
	release
	end

Kloster_EventScript_Novizin::
	msgbox Kloster_Text_Novizin, MSGBOX_NPC
	end

Kloster_Text_Walburga:
	.string "SCHWESTER WALBURGA: Ah, ein\n"
	.string "Gast! Hunger? Nein? Schade.\p"
	.string "Dann nimm wenigstens das hier\n"
	.string "mit. Steht eh nur rum.$"

Kloster_Text_WalburgaSchale:
	.string "Eine ganz simple Schale. Aus\n"
	.string "der hat MUTTER AGNES früher\l"
	.string "ihren Tee getrunken.\p"
	.string "Die gute Schale steht irgendwo\n"
	.string "im Schrank. Wenn du sie\l"
	.string "findest, behalt sie. Ich\l"
	.string "find sie eh nie.$"

Kloster_Text_WalburgaVoll:
	.string "Dein BEUTEL ist voll? Dann\n"
	.string "komm später wieder.$"

Kloster_Text_WalburgaDanach:
	.string "Die gute Schale? Irgendwo im\n"
	.string "Schrank, Kind. Irgendwo.$"

Kloster_Text_Novizin:
	.string "Ich bin seit dem Sommer hier.\n"
	.string "Meine Eltern sind bei der\l"
	.string "TIEFE. Sie wollten mich\l"
	.string "mitnehmen. Ich bin gerannt.$"
