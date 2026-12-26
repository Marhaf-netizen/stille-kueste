@ Fennhusen: Keller unter HINNERKs APOTHEKE (v2.3.8), Layout LAYOUT_HINNERK_KELLER
@ (tools/claude/gen_hinnerk_keller.py, Werft von Graphitport). Bei VAR_TRITTBRETT = 3 startet beim
@ Betreten die Szene: HINNERK, Kampf, KRABBY tötet ihn, LORENZEN kommt, deckt es als Unfall.
@ Ab 4 ist der Keller die BASIS: PC (0,5), Heilstation (9-10,6), HINNERKs Maschine (12-13,9),
@ Käfige leer und offen, Gitter zum Nebenraum offen. Der Spieler steht nach der Ankunft auf (9,2).
@ v2.3.9: rechts der Laborsaal mit Brutsäulen und Geräten (data/scripts/basis.inc).

Fennhusen_Keller_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Fennhusen_Keller_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Fennhusen_Keller_OnLoad
	map_script MAP_SCRIPT_ON_RESUME, Fennhusen_Keller_OnResume
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Fennhusen_Keller_OnFrame
	.byte 0

Fennhusen_Keller_OnTransition:
	special Vermisst_Figuren
	special VaterMon_Figur   @ v2.3.15: KRABBY oder KINGLER in der Szene
	call Basis_EventScript_Laden
	end

Fennhusen_Keller_OnResume:
	special Basis_Saeulen   @ v2.3.9: setzt nur Grafik und Flags der Säulen, VAR_RESULT bleibt
	end

Fennhusen_Keller_OnLoad:
	call_if_ge VAR_TRITTBRETT, 4, Fennhusen_Keller_EventScript_Offen
	call Basis_EventScript_Kacheln
	end

Fennhusen_Keller_OnFrame:
	map_script_2 VAR_TRITTBRETT, 3, Fennhusen_Keller_EventScript_Szene
	map_script_2 VAR_TEMP_1, 1, Basis_EventScript_Hammern
	map_script_2 VAR_TEMP_2, 1, Basis_EventScript_EiMeldung
	.2byte 0

Fennhusen_Keller_EventScript_Offen::
	setmetatile 19, 4, 0x229, FALSE
	setmetatile 19, 9, 0x229, FALSE
	setmetatile 6, 9, 0x212, FALSE
	setmetatile 6, 10, 0x208, FALSE
	return

@ ---------------------------------------------------------------- Die Szene
Fennhusen_Keller_EventScript_Szene::
	lockall
	hidefollower
	delay 30
	msgbox Fennhusen_Keller_Text_Ankunft, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Fennhusen_Keller_Movement_ZuHinnerk
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	delay 30
	applymovement LOCALID_KELLER_HINNERK, Common_Movement_FaceRight
	waitmovement 0
	msgbox Fennhusen_Keller_Text_Hinnerk1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KELLER_HINNERK, Common_Movement_FaceUp
	waitmovement 0
	delay 30
	applymovement LOCALID_KELLER_HINNERK, Common_Movement_FaceRight
	waitmovement 0
	msgbox Fennhusen_Keller_Text_Hinnerk2, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_GRUNT_MAGMA_HIDEOUT_2, Fennhusen_Keller_Text_HinnerkNiederlage
	hidefollower
	msgbox Fennhusen_Keller_Text_Hinnerk3, MSGBOX_DEFAULT
	closemessage
	@ KRABBY befreit sich selbst aus seinem Ball
	delay 20
	playse SE_BALL_OPEN
	addobject LOCALID_KELLER_KRABBY
	waitse
	special VaterMon_Puffern
	playmoncry VAR_0x8009, CRY_MODE_ENCOUNTER
	waitmoncry
	applymovement LOCALID_KELLER_HINNERK, Common_Movement_FaceDown
	waitmovement 0
	msgbox Fennhusen_Keller_Text_Hinnerk4, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KELLER_KRABBY, Fennhusen_Keller_Movement_KrabbyHin
	waitmovement 0
	playse SE_M_CUT
	special Trittbrett_RotEin
	delay 10
	removeobject LOCALID_KELLER_HINNERK
	addobject LOCALID_KELLER_LEICHE
	waitse
	msgbox Fennhusen_Keller_Text_Schrei, MSGBOX_DEFAULT
	closemessage
	special Trittbrett_RotAus
	delay 60
	msgbox Fennhusen_Keller_Text_Still, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KELLER_KRABBY, Common_Movement_FaceRight
	waitmovement 0
	delay 40
	playse SE_BALL_OPEN
	removeobject LOCALID_KELLER_KRABBY
	waitse
	msgbox Fennhusen_Keller_Text_Zurueck, MSGBOX_DEFAULT
	closemessage
	@ LORENZEN kommt die Treppe herunter
	delay 40
	playse SE_EXIT
	addobject LOCALID_KELLER_LORENZEN
	applymovement LOCALID_KELLER_LORENZEN, Fennhusen_Keller_Movement_Lorenzen
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	msgbox Fennhusen_Keller_Text_Lorenzen1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KELLER_LORENZEN, Fennhusen_Keller_Movement_Hinsehen
	waitmovement 0
	delay 60
	msgbox Fennhusen_Keller_Text_Unfall, MSGBOX_DEFAULT
	closemessage
	delay 40
	applymovement LOCALID_KELLER_LORENZEN, Common_Movement_FaceLeft
	waitmovement 0
	msgbox Fennhusen_Keller_Text_Lorenzen2, MSGBOX_DEFAULT
	closemessage
	@ Ausblende: LORENZEN kümmert sich um die Spuren
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_KELLER_LEICHE
	removeobject LOCALID_KELLER_LORENZEN
	removeobject LOCALID_KELLER_EVOLI
	removeobject LOCALID_KELLER_FUKANO
	removeobject LOCALID_KELLER_JELLE
	setflag FLAG_TRITT_HINNERK
	setvar VAR_TRITTBRETT, 4
	call Fennhusen_Keller_EventScript_Gefunden
	call Fennhusen_Keller_EventScript_Offen
	special DrawWholeMapView
	delay 60
	msgbox Fennhusen_Keller_Text_Spaeter, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_FROM_BLACK
	msgbox Fennhusen_Keller_Text_Basis, MSGBOX_DEFAULT
	releaseall
	end

@ Die Fälle vom Brett sind gelöst (Lohn bei den Familien)
Fennhusen_Keller_EventScript_Gefunden:
	call_if_lt VAR_AUFTRAG_JELLE, 2, Fennhusen_Keller_EventScript_JelleGefunden
	call_if_lt VAR_AUFTRAG_FLOCKE, 2, Fennhusen_Keller_EventScript_FlockeGefunden
	call_if_lt VAR_AUFTRAG_BRUNO, 2, Fennhusen_Keller_EventScript_BrunoGefunden
	return

Fennhusen_Keller_EventScript_JelleGefunden:
	setvar VAR_AUFTRAG_JELLE, 2
	return

Fennhusen_Keller_EventScript_FlockeGefunden:
	setvar VAR_AUFTRAG_FLOCKE, 2
	return

Fennhusen_Keller_EventScript_BrunoGefunden:
	setvar VAR_AUFTRAG_BRUNO, 2
	return

@ vom Treppenfuß (9,2) zu HINNERK an der Maschine (Spieler auf 14,10)
Fennhusen_Keller_Movement_ZuHinnerk:
	walk_down
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_left
	walk_left
	step_end

Fennhusen_Keller_Movement_KrabbyHin:
	walk_left
	face_up
	jump_in_place_up
	step_end

@ von der Treppe (9,1) bis neben den Spieler (15,10)
Fennhusen_Keller_Movement_Lorenzen:
	walk_down
	walk_down
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_left
	face_left
	step_end

Fennhusen_Keller_Movement_Hinsehen:
	face_up
	delay_16
	delay_16
	face_left
	delay_16
	delay_16
	delay_16
	step_end

@ ---------------------------------------------------------------- Figuren und Geräte
Fennhusen_Keller_EventScript_Hinnerk::
	end

Fennhusen_Keller_EventScript_Evoli::
	lock
	playmoncry SPECIES_EEVEE, CRY_MODE_WEAK
	msgbox Fennhusen_Keller_Text_Evoli, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Fennhusen_Keller_EventScript_Fukano::
	lock
	playmoncry SPECIES_GROWLITHE, CRY_MODE_WEAK
	msgbox Fennhusen_Keller_Text_Fukano, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Fennhusen_Keller_EventScript_Jelle::
	lock
	msgbox Fennhusen_Keller_Text_Jelle, MSGBOX_DEFAULT
	release
	end

Fennhusen_Keller_EventScript_Gitter::
	goto_if_ge VAR_TRITTBRETT, 4, Fennhusen_Keller_EventScript_GitterOffen
	msgbox Fennhusen_Keller_Text_Gitter, MSGBOX_SIGN
	end

Fennhusen_Keller_EventScript_GitterOffen:
	end

Fennhusen_Keller_EventScript_Kaefig::
	goto_if_ge VAR_TRITTBRETT, 4, Fennhusen_Keller_EventScript_KaefigLeer
	msgbox Fennhusen_Keller_Text_Kaefig, MSGBOX_SIGN
	end

Fennhusen_Keller_EventScript_KaefigLeer:
	msgbox Fennhusen_Keller_Text_KaefigLeer, MSGBOX_SIGN
	end

Fennhusen_Keller_EventScript_Maschine::
	goto_if_ge VAR_TRITTBRETT, 4, Fennhusen_Keller_EventScript_MaschineDanach
	msgbox Fennhusen_Keller_Text_Maschine, MSGBOX_SIGN
	end

Fennhusen_Keller_EventScript_MaschineDanach:
	msgbox Fennhusen_Keller_Text_MaschineDanach, MSGBOX_SIGN
	end

Fennhusen_Keller_EventScript_Heilstation::
	lockall
	goto_if_lt VAR_TRITTBRETT, 4, Fennhusen_Keller_EventScript_HeilstationVorher
	msgbox Fennhusen_Keller_Text_Heilstation, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Fennhusen_Keller_EventScript_HeilstationNein
	closemessage
	playse SE_PC_ON
	special HealPlayerParty
	playfanfare MUS_HEAL
	waitfanfare
	msgbox Fennhusen_Keller_Text_Geheilt, MSGBOX_DEFAULT
	releaseall
	end

Fennhusen_Keller_EventScript_HeilstationNein:
	closemessage
	releaseall
	end

Fennhusen_Keller_EventScript_HeilstationVorher:
	msgbox Fennhusen_Keller_Text_HeilstationVorher, MSGBOX_DEFAULT
	releaseall
	end

Fennhusen_Keller_EventScript_PC::
	goto_if_ge VAR_TRITTBRETT, 4, EventScript_PC
	msgbox Fennhusen_Keller_Text_PCVorher, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------- Texte
Fennhusen_Keller_Text_Ankunft:
	.string "Es riecht nach heißem Kabel.\n"
	.string "Und nach Angst.\p"
	.string "Irgendwo winselt etwas.$"

Fennhusen_Keller_Text_Hinnerk1:
	.string "HINNERK: Die APOTHEKE ist\n"
	.string "geschlossen. Steht doch dran.\p"
	.string "Ach. Du hast den Zettel. Den\n"
	.string "hab ich schon gesucht.\p"
	.string "Dann weißt du's ja.$"

Fennhusen_Keller_Text_Hinnerk2:
	.string "HINNERK: Jedes POKéMON trägt\n"
	.string "Kraft in sich. Strom, Hitze,\l"
	.string "Leben. Ich zapfe sie ab.\p"
	.string "Die Maschine sammelt, was\n"
	.string "rauskommt.\p"
	.string "Und der Junge? Hat zu viel\n"
	.string "gesehen. Pech gehabt.\p"
	.string "Das Dorf glaubt, die TIEFE\n"
	.string "holt seine Leute. Soll es.\p"
	.string "Niemand sucht im Keller vom\n"
	.string "Apotheker.\p"
	.string "Du schon. Schade. Dann kommst\n"
	.string "du eben in den nächsten Käfig.$"

Fennhusen_Keller_Text_HinnerkNiederlage:
	.string "Verdammt. Von einem Kind und\n"
	.string "seinem Krebs…$"

Fennhusen_Keller_Text_Hinnerk3:
	.string "HINNERK: Das ändert gar nichts.\p"
	.string "Hol sie raus, wenn du willst.\n"
	.string "Ich hol mir neue. Streuner\l"
	.string "gibt's genug. Kinder auch.\p"
	.string "Ich bin so nah dran. Noch ein\n"
	.string "paar Ladungen, dann gehört die\l"
	.string "Kraft mir.\p"
	.string "Dafür müssen sie halt sterben.\n"
	.string "Na und?\p"
	.string "Ich mach weiter. Morgen. Und\n"
	.string "übermorgen. Und du kannst gar\l"
	.string "nichts dagegen tun.$"

Fennhusen_Keller_Text_Hinnerk4:
	.string "Dein {STR_VAR_1} hat sich selbst\n"
	.string "aus dem Ball befreit.\p"
	.string "HINNERK: Was…? Ruf es zurück.\n"
	.string "Ruf das Vieh zurück!$"

Fennhusen_Keller_Text_Schrei:
	.string "HINNERK: Aaah…!$"

Fennhusen_Keller_Text_Still:
	.string "Ein Schnitt. Dann ist es still.\p"
	.string "HINNERK rührt sich nicht mehr.\n"
	.string "{STR_VAR_1}s Schere tropft.$"

Fennhusen_Keller_Text_Zurueck:
	.string "Ohne ein Wort von dir kehrt\n"
	.string "{STR_VAR_1} in seinen Ball zurück.$"

Fennhusen_Keller_Text_Lorenzen1:
	.string "LORENZEN: Ich hab den Schrei\n"
	.string "bis auf die Straße gehört.\p"
	.string "Ist das… HINNERK?$"

Fennhusen_Keller_Text_Unfall:
	.string "Du sagst ihm, es war ein\n"
	.string "Unfall.\p"
	.string "Du erzählst von den Käfigen,\n"
	.string "von der Maschine, von JELLE.\l"
	.string "Und von dem, was HINNERK\l"
	.string "vorhatte.$"

Fennhusen_Keller_Text_Lorenzen2:
	.string "LORENZEN: Ein Unfall.\p"
	.string "Er ist gestolpert. In seinem\n"
	.string "eigenen Keller, in seine\l"
	.string "eigenen Geräte.\p"
	.string "So steht's im Bericht. So und\n"
	.string "nicht anders.\p"
	.string "Glaub nicht, dass ich blind\n"
	.string "bin. Ich weiß, was ich seh.\p"
	.string "Scheiße. Zwanzig Jahre im\n"
	.string "Dienst, und dann das hier.\p"
	.string "Die POKéMON gehen heim. Den\n"
	.string "Jungen bring ich zu seiner\l"
	.string "Mutter.\p"
	.string "Und um die Spuren kümmer ich\n"
	.string "mich. Du warst nie hier.$"

Fennhusen_Keller_Text_Spaeter:
	.string "Schritte. Türen. Lange Zeit\n"
	.string "nichts.$"

Fennhusen_Keller_Text_Basis:
	.string "Du bist allein im Keller. Nur\n"
	.string "die Maschine brummt noch.\p"
	.string "HINNERK ist weg. Als wäre er\n"
	.string "nie hier gewesen.\p"
	.string "Du merkst, dass sich der Raum\n"
	.string "gut als Versteck eignen würde.\p"
	.string "Hinter den Käfigen liegt noch\n"
	.string "ein Saal voller Geräte.$"

Fennhusen_Keller_Text_Evoli:
	.string "Ein EVOLI. Ein Kabel ist an\n"
	.string "seinem Hals festgeklemmt.\l"
	.string "Es zittert.$"

Fennhusen_Keller_Text_Fukano:
	.string "Ein FUKANO, abgemagert. An den\n"
	.string "Pfoten hängen Kabel.$"

Fennhusen_Keller_Text_Jelle:
	.string "JELLE: Bitte… Ich will nach\n"
	.string "Hause. Ich sag auch nichts.$"

Fennhusen_Keller_Text_Gitter:
	.string "Ein Gitter, fest verschraubt.\n"
	.string "Dahinter kauert ein Junge.$"

Fennhusen_Keller_Text_Kaefig:
	.string "Ein Käfig aus Draht. Ein Kabel\n"
	.string "führt hinein.$"

Fennhusen_Keller_Text_KaefigLeer:
	.string "Der Käfig ist leer und offen.$"

Fennhusen_Keller_Text_Maschine:
	.string "Eine riesige Maschine. Kabel\n"
	.string "führen zu den Käfigen.$"

Fennhusen_Keller_Text_MaschineDanach:
	.string "HINNERKs Maschine. Kalt und\n"
	.string "dunkel. Irgendwas darin ist\l"
	.string "kaputt.\p"
	.string "An den Klemmen hängen noch\n"
	.string "Fellbüschel. Und etwas\l"
	.string "Dunkles, Eingetrocknetes.\p"
	.string "Einen Moment glaubst du, die\n"
	.string "Anzeige zuckt. Als würde sie\l"
	.string "dich ansehen.$"

Fennhusen_Keller_Text_HeilstationVorher:
	.string "Ein Gerät mit Schläuchen und\n"
	.string "Anzeigen. Es summt.$"

Fennhusen_Keller_Text_Heilstation:
	.string "Eines von HINNERKs Geräten.\n"
	.string "Verkehrt herum angeschlossen,\l"
	.string "gibt es Kraft ab.\p"
	.string "Dein Team anschließen?$"

Fennhusen_Keller_Text_Geheilt:
	.string "Dein Team ist wieder bei\n"
	.string "Kräften.$"

Fennhusen_Keller_Text_PCVorher:
	.string "HINNERKs PC. Auf dem Schirm\n"
	.string "Listen mit Namen und Zahlen.$"
