@ NEBELGANG (02.01.2027, Wunsch des Nutzers): nebliger Gang zwischen BLÜTENPFAD und FEENWALD (tools/claude/gen_zauberwald.py).

Nebelgang_MapScripts::
	.byte 0

Nebelgang_EventScript_SchildWest::
	msgbox Nebelgang_Text_SchildWest, MSGBOX_SIGN
	end

Nebelgang_Text_SchildWest:
	.string "Westen: BLÜTENPFAD$"

Nebelgang_EventScript_SchildOst::
	msgbox Nebelgang_Text_SchildOst, MSGBOX_SIGN
	end

Nebelgang_Text_SchildOst:
	.string "Osten: FEENWALD$"
