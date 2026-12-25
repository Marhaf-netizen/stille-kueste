gText_PkmnTransferredSomeonesPC::
	.string "{STR_VAR_2} wurde auf\n"
	.string "JEMANDES PC übertragen.\p"
	.string "Es ist jetzt in\n"
	.string "BOX “{STR_VAR_1}”.$"

gText_PkmnTransferredLanettesPC::
	.string "{STR_VAR_2} wurde auf\n"
#if IS_FRLG
	.string "BILLS PC übertragen.\p"
#else
	.string "LANETTES PC übertragen.\p"
#endif
	.string "Es ist jetzt in\n"
	.string "BOX “{STR_VAR_1}”.$"

gText_PkmnTransferredSomeonesPCBoxFull::
	.string "BOX “{STR_VAR_3}” auf\n"
	.string "JEMANDES PC war voll.\p"
	.string "{STR_VAR_2} ist jetzt in\n"
	.string "BOX “{STR_VAR_1}”.$"

gText_PkmnTransferredLanettesPCBoxFull::
	.string "BOX “{STR_VAR_3}” auf\n"
#if IS_FRLG
	.string "BILLS PC war voll.\p"
#else
	.string "LANETTES PC war voll.\p"
#endif
	.string "{STR_VAR_2} ist jetzt in\n"
	.string "BOX “{STR_VAR_1}”.$"

gText_PkmnSentToPCAfterCatch::
	.string "{STR_VAR_2} wurde auf\n"
	.string "{B_PC_CREATOR_NAME} PC gesendet.\p"
	.string "Es ist jetzt in\n"
	.string "BOX “{STR_VAR_1}”.$"

gText_PlayerObtainedTheMon::
	.string "{PLAYER} erhält\n"
	.string "{STR_VAR_1}!$"

gText_NoMoreRoomForPokemon::
	.string "Kein Platz mehr für POKéMON!\p"
	.string "Die POKéMON-BOXEN sind voll\n"
	.string "und nehmen keine mehr auf!$"

gText_NicknameThisPokemon::
	.string "Möchtest du {STR_VAR_1}\n"
	.string "einen Spitznamen geben?$"
