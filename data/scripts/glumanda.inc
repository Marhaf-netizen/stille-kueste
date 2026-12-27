@ Die Stille Küste (v2.4.1): Easter Egg „Das zurückgelassene GLUMANDA“.
@ Am KLIPPENPFAD liegt in einer Nische im Fels (2,24) ein GLUMANDA mit 1 KP, daneben ein Zettel
@ von ULF. ULF steht in ANKERBRÜCK am Kai (20,22), ein ehemaliges Mitglied der TIEFE, Kutte noch an.
@ Nur mit dem POKéMON des Vaters im Team stellt ihn der Spieler zur Rede (sonst lacht ULF ihn aus);
@ nach dem Sieg schlägt das POKéMON des Vaters ULF nieder, GLUMANDAs Ball fällt heraus. Zurück am
@ KLIPPENPFAD nimmt der Spieler GLUMANDA damit auf (special Glumanda_Geben, src/glumanda.c).
@ Flags: FLAG_GLUMANDA_GEFUNDEN, _BALL, _WEG, FLAG_ULF_WEG, FLAG_GLUMANDA_SZENE (Szenenfiguren).

@ ---------------------------------------------------------------- KLIPPENPFAD
Glumanda_EventScript_Glumanda::
	lock
	goto_if_set FLAG_GLUMANDA_BALL, Glumanda_EventScript_Aufnehmen
	goto_if_set FLAG_GLUMANDA_GEFUNDEN, Glumanda_EventScript_Wieder
	playmoncry SPECIES_CHARMANDER, CRY_MODE_WEAK
	waitmoncry
	msgbox Glumanda_Text_Fund, MSGBOX_DEFAULT
	msgbox Glumanda_Text_Wunden, MSGBOX_DEFAULT
	msgbox Glumanda_Text_ZettelDaneben, MSGBOX_DEFAULT
	giveitem ITEM_ZETTEL_ULF
	setflag FLAG_GLUMANDA_GEFUNDEN
	msgbox Glumanda_Text_Zettel, MSGBOX_DEFAULT
	msgbox Glumanda_Text_ZettelDanach, MSGBOX_DEFAULT
	closemessage
	special VaterMon_ImTeam
	call_if_eq VAR_RESULT, TRUE, Glumanda_EventScript_VaterMon
	msgbox Glumanda_Text_OhneBall, MSGBOX_DEFAULT
	release
	end

@ Das POKéMON des Vaters kommt heraus und stupst GLUMANDA an.
@ Der Spieler steht auf (3,24) (schaut nach links) oder auf (2,25) (schaut nach oben).
Glumanda_EventScript_VaterMon:
	hidefollower
	delay 20
	special VaterMon_Figur
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	playse SE_BALL_OPEN
	addobject LOCALID_KLIPPEN_VATERMON
	waitse
	playmoncry VAR_0x8009, CRY_MODE_ENCOUNTER
	waitmoncry
	goto_if_eq VAR_TEMP_1, 25, Glumanda_EventScript_VaterMonVonUnten
	applymovement LOCALID_KLIPPEN_VATERMON, Glumanda_Movement_StupsenVonRechts
	goto Glumanda_EventScript_VaterMonWeiter
Glumanda_EventScript_VaterMonVonUnten:
	applymovement LOCALID_KLIPPEN_VATERMON, Glumanda_Movement_StupsenVonUnten
Glumanda_EventScript_VaterMonWeiter:
	waitmovement 0
	msgbox Glumanda_Text_Stupsen, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_CHARMANDER, CRY_MODE_WEAK
	waitmoncry
	applymovement LOCALID_KLIPPEN_VATERMON, Glumanda_Movement_Traurig
	waitmovement 0
	playmoncry VAR_0x8009, CRY_MODE_WEAK
	waitmoncry
	msgbox Glumanda_Text_Traurig, MSGBOX_DEFAULT
	closemessage
	delay 20
	playse SE_BALL_OPEN
	removeobject LOCALID_KLIPPEN_VATERMON
	waitse
	return

Glumanda_EventScript_Wieder:
	playmoncry SPECIES_CHARMANDER, CRY_MODE_WEAK
	waitmoncry
	msgbox Glumanda_Text_Wieder, MSGBOX_DEFAULT
	release
	end

Glumanda_EventScript_Aufnehmen:
	msgbox Glumanda_Text_BallHin, MSGBOX_DEFAULT
	special Glumanda_Geben
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Glumanda_EventScript_KeinPlatz
	copyvar VAR_TEMP_2, VAR_RESULT
	playse SE_BALL_OPEN
	removeobject LOCALID_KLIPPEN_GLUMANDA
	waitse
	removeitem ITEM_BALL_MIT_GLUMANDA
	removeitem ITEM_ZETTEL_ULF
	playfanfare MUS_OBTAIN_ITEM
	message Glumanda_Text_Aufgenommen
	waitmessage
	waitfanfare
	goto_if_eq VAR_TEMP_2, MON_GIVEN_TO_PC, Glumanda_EventScript_InDenPC
	msgbox Glumanda_Text_ImTeam, MSGBOX_DEFAULT
	release
	end

Glumanda_EventScript_InDenPC:
	msgbox Glumanda_Text_ImPC, MSGBOX_DEFAULT
	release
	end

Glumanda_EventScript_KeinPlatz:
	msgbox Glumanda_Text_KeinPlatz, MSGBOX_DEFAULT
	release
	end

Glumanda_Movement_StupsenVonRechts:
	walk_left
	face_up
	walk_in_place_fast_up
	walk_in_place_fast_up
	step_end

Glumanda_Movement_StupsenVonUnten:
	walk_up
	face_left
	walk_in_place_fast_left
	walk_in_place_fast_left
	step_end

Glumanda_Movement_Traurig:
	emote_heart
	delay_16
	delay_16
	step_end

@ ---------------------------------------------------------------- ANKERBRÜCK
Glumanda_EventScript_Ulf::
	lock
	faceplayer
	goto_if_unset FLAG_GLUMANDA_GEFUNDEN, Glumanda_EventScript_UlfOhneZettel
	special VaterMon_ImTeam
	goto_if_eq VAR_RESULT, FALSE, Glumanda_EventScript_UlfLacht
	msgbox Glumanda_Text_UlfZettel, MSGBOX_DEFAULT
	msgbox Glumanda_Text_UlfUnmensch, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_GRUNT_SEAFLOOR_CAVERN_1, Glumanda_Text_UlfNiederlage
	hidefollower
	msgbox Glumanda_Text_UlfNachKampf, MSGBOX_DEFAULT
	closemessage
	@ Das POKéMON des Vaters springt aus dem Ball, auf ein freies Feld neben ULF
	special VaterMon_Figur
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	goto_if_eq VAR_TEMP_0, 19, Glumanda_EventScript_UlfVonUnten
	setobjectxyperm LOCALID_ANKER_VATERMON, 19, 22
	setvar VAR_TEMP_3, 0
	goto Glumanda_EventScript_UlfSprung
Glumanda_EventScript_UlfVonUnten:
	setobjectxyperm LOCALID_ANKER_VATERMON, 20, 23
	setvar VAR_TEMP_3, 1
Glumanda_EventScript_UlfSprung:
	delay 20
	playse SE_BALL_OPEN
	addobject LOCALID_ANKER_VATERMON
	waitse
	playmoncry VAR_0x8009, CRY_MODE_ENCOUNTER
	waitmoncry
	call_if_eq VAR_TEMP_3, 0, Glumanda_EventScript_UlfSiehtLinks
	call_if_eq VAR_TEMP_3, 1, Glumanda_EventScript_UlfSiehtUnten
	msgbox Glumanda_Text_UlfWasDenn, MSGBOX_DEFAULT
	closemessage
	call_if_eq VAR_TEMP_3, 0, Glumanda_EventScript_SchlagVonLinks
	call_if_eq VAR_TEMP_3, 1, Glumanda_EventScript_SchlagVonUnten
	playse SE_M_MEGA_KICK
	fadescreenspeed FADE_TO_WHITE, 0
	removeobject LOCALID_ANKER_ULF
	addobject LOCALID_ANKER_ULF_LIEGT
	fadescreenspeed FADE_FROM_WHITE, 0
	waitse
	playse SE_M_STRENGTH
	waitse
	msgbox Glumanda_Text_UlfLiegt, MSGBOX_DEFAULT
	closemessage
	delay 30
	playse SE_BALL_BOUNCE_1
	waitse
	msgbox Glumanda_Text_BallRollt, MSGBOX_DEFAULT
	giveitem ITEM_BALL_MIT_GLUMANDA
	setflag FLAG_GLUMANDA_BALL
	closemessage
	special VaterMon_Puffern
	applymovement LOCALID_ANKER_VATERMON, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Glumanda_Text_VaterMonZurueck, MSGBOX_DEFAULT
	closemessage
	playse SE_BALL_OPEN
	removeobject LOCALID_ANKER_VATERMON
	waitse
	msgbox Glumanda_Text_ZurueckZuGlumanda, MSGBOX_DEFAULT
	release
	end

Glumanda_EventScript_UlfSiehtLinks:
	applymovement LOCALID_ANKER_ULF, Common_Movement_FaceLeft
	waitmovement 0
	return

Glumanda_EventScript_UlfSiehtUnten:
	applymovement LOCALID_ANKER_ULF, Common_Movement_FaceDown
	waitmovement 0
	return

Glumanda_EventScript_SchlagVonLinks:
	applymovement LOCALID_ANKER_VATERMON, Glumanda_Movement_SchlagRechts
	waitmovement 0
	return

Glumanda_EventScript_SchlagVonUnten:
	applymovement LOCALID_ANKER_VATERMON, Glumanda_Movement_SchlagOben
	waitmovement 0
	return

Glumanda_EventScript_UlfOhneZettel:
	msgbox Glumanda_Text_UlfOhneZettel, MSGBOX_DEFAULT
	release
	end

Glumanda_EventScript_UlfLacht:
	msgbox Glumanda_Text_UlfLacht, MSGBOX_DEFAULT
	special VaterMon_Puffern
	msgbox Glumanda_Text_UlfLachtDanach, MSGBOX_DEFAULT
	release
	end

Glumanda_EventScript_UlfAmBoden::
	msgbox Glumanda_Text_UlfAmBoden, MSGBOX_NPC
	end

Glumanda_Movement_SchlagRechts:
	face_right
	jump_in_place_right
	step_end

Glumanda_Movement_SchlagOben:
	face_up
	jump_in_place_up
	step_end

@ ---------------------------------------------------------------- Texte
Glumanda_Text_Fund:
	.string "Hinter dem hohen Gras, in einer\n"
	.string "Nische im Fels, liegt ein\l"
	.string "GLUMANDA.\p"
	.string "Es rührt sich kaum. Die Flamme\n"
	.string "an seinem Schwanz ist klein und\l"
	.string "blass. Sie flackert.$"

Glumanda_Text_Wunden:
	.string "Prellungen am Bauch und an den\n"
	.string "Beinen. Am Kopf, wo das Ohr\l"
	.string "sitzt, ist die Haut eingerissen.\p"
	.string "Das war kein Sturz. Jemand hat\n"
	.string "es getreten. Immer wieder.$"

Glumanda_Text_ZettelDaneben:
	.string "Neben GLUMANDA liegt ein\n"
	.string "zerknüllter Zettel.$"

Glumanda_Text_Zettel::
	.string "“Du nutzloses Vieh. Nicht mal\n"
	.string "ein Feuer kriegst du hin. Jeder\l"
	.string "Kampf eine Schande.\p"
	.string "Warte hier, bis du stärker bist.\n"
	.string "Dann hol ich dich vielleicht.”\p"
	.string "Unterschrieben: ULF.$"

Glumanda_Text_ZettelDanach:
	.string "Der Zettel ist noch nicht nass.\n"
	.string "Wer ihn geschrieben hat, ist\l"
	.string "noch nicht weit. ANKERBRÜCK?$"

Glumanda_Text_Stupsen:
	.string "{STR_VAR_1} stupst GLUMANDA\n"
	.string "vorsichtig mit der Schere an.\p"
	.string "GLUMANDA öffnet kurz die Augen\n"
	.string "und schließt sie wieder.$"

Glumanda_Text_Traurig:
	.string "{STR_VAR_1} bleibt dicht bei\n"
	.string "ihm und gibt einen leisen Laut\l"
	.string "von sich. So traurig hast du es\l"
	.string "noch nie gesehen.$"

Glumanda_Text_OhneBall:
	.string "GLUMANDA gehört noch jemandem.\n"
	.string "Ohne seinen BALL kannst du es\l"
	.string "nicht mitnehmen.$"

Glumanda_Text_Wieder:
	.string "GLUMANDA atmet flach. Die Flamme\n"
	.string "an seinem Schwanz flackert.\p"
	.string "Ohne seinen BALL kannst du es\n"
	.string "nicht mitnehmen. ULF hat ihn.$"

Glumanda_Text_BallHin:
	.string "Du hältst GLUMANDA seinen BALL\n"
	.string "hin. Es sieht dich lange an.\p"
	.string "Dann tippt es mit der Schnauze\n"
	.string "dagegen.$"

Glumanda_Text_Aufgenommen:
	.string "GLUMANDA ist jetzt bei dir!$"

Glumanda_Text_ImTeam:
	.string "Es hat nur noch 1 KP. Bring es\n"
	.string "schnell ins POKéMON-CENTER.$"

Glumanda_Text_ImPC:
	.string "Dein Team ist voll. GLUMANDA\n"
	.string "wurde in den PC geschickt.\p"
	.string "Dort kümmert man sich um seine\n"
	.string "Wunden.$"

Glumanda_Text_KeinPlatz:
	.string "Im Team und im PC ist kein Platz\n"
	.string "mehr. Mach erst Platz für\l"
	.string "GLUMANDA.$"

Glumanda_Text_UlfOhneZettel:
	.string "Was glotzt du so? Die Kutte?\p"
	.string "Die TIEFE hat mich rausgeworfen.\n"
	.string "Geht dich nichts an. Verpiss\l"
	.string "dich.$"

Glumanda_Text_UlfLacht:
	.string "Du hältst ULF den Zettel hin.\p"
	.string "ULF: Hahaha! Ein Zettel! Und?\n"
	.string "Kann jeder geschrieben haben.\p"
	.string "Lauf heim zu Mama, Kleiner,\n"
	.string "bevor ich ungemütlich werde.$"

Glumanda_Text_UlfLachtDanach:
	.string "Allein kommst du gegen ihn\n"
	.string "nicht an. Ohne {STR_VAR_1} traust\l"
	.string "du dich nicht.$"

Glumanda_Text_UlfZettel:
	.string "Du hältst ULF den Zettel hin.\p"
	.string "ULF: … Das Ding lebt noch?\n"
	.string "Zäh ist es ja, das muss man ihm\l"
	.string "lassen. Nur für sonst nichts.\p"
	.string "Ein Feuer-POKéMON, das kein\n"
	.string "Feuer kann. Da hab ich's\l"
	.string "liegen lassen. Na und?$"

Glumanda_Text_UlfUnmensch:
	.string "{PLAYER}: Was bist du für ein\n"
	.string "Unmensch?\p"
	.string "ULF: Unmensch? Pass auf, was du\n"
	.string "sagst, du Rotzlöffel.\p"
	.string "Willst du's spüren? Bitte.$"

Glumanda_Text_UlfNiederlage:
	.string "Scheiße… Gegen so ein Kind…$"

Glumanda_Text_UlfNachKampf:
	.string "ULF: Na und? Hast halt Glück\n"
	.string "gehabt.\p"
	.string "Schwache Viecher lässt man\n"
	.string "liegen. Das hat mir die TIEFE\l"
	.string "beigebracht, und da hatte sie\l"
	.string "recht.\p"
	.string "Daran ändert so ein Rotzlöffel\n"
	.string "wie du gar nichts.$"

Glumanda_Text_UlfWasDenn:
	.string "ULF: Was denn? Willst du jetzt\n"
	.string "dein Krebsvieh auf mich…$"

Glumanda_Text_UlfLiegt:
	.string "ULF sackt zusammen und bleibt\n"
	.string "liegen.\p"
	.string "Er atmet. Er ist nur bewusstlos.$"

Glumanda_Text_BallRollt:
	.string "Aus seiner Kutte rollt ein\n"
	.string "POKéBALL. Darauf ist mit\l"
	.string "Filzstift “GLUMANDA” gekritzelt.$"

Glumanda_Text_VaterMonZurueck:
	.string "{STR_VAR_1} sieht dich an, als\n"
	.string "wäre nichts gewesen.\p"
	.string "Dann geht es von selbst zurück\n"
	.string "in seinen Ball.$"

Glumanda_Text_ZurueckZuGlumanda:
	.string "Am KLIPPENPFAD wartet GLUMANDA.\n"
	.string "Bring ihm seinen BALL.$"

Glumanda_Text_UlfAmBoden:
	.string "ULF rührt sich nicht. Er atmet\n"
	.string "schwer.$"
