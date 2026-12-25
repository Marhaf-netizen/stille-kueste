@ v2.3.12: Wer gibt welche VM (Orden-Bedingungen in src/field_move.c)?
@   ZERSCHNEIDER  OKKE in Fennhusen, ab Orden 2 (Gestrüpp am Deich und im Moor)
@   ZERTRÜMMERER  ein Salzsieder in Salzhöft (MAN_4 am Gradierwerk), ab Orden 3 (rissiger Fels in der Windheide)
@   STÄRKE        BERTOLD in Salzhöft, ab Stand 33 (Findling in der Windheide)
@   BLITZ         ILKA in der Funkhöhe, ab Stand 39 (dunkle Höhlen, kommen später)
@   FLIEGEN       EDDA per Funk über ILKAs Empfänger, ihr PELIPPER bringt die VM (ab Stand 39)
@   SURFER, TAUCHER, KASKADE kommen mit ihren Paketen (v2.4 ff.).
@ Flags: Smaragd-Einträge FLAG_RECEIVED_HM_* (deren Karten sind unerreichbar).

@ ---------------------------------------------------------------- OKKE: ZERSCHNEIDER
VM_EventScript_Okke::
	msgbox VM_Text_Okke1, MSGBOX_DEFAULT
	giveitem ITEM_HM_CUT
	goto_if_eq VAR_RESULT, FALSE, VM_EventScript_Ende
	setflag FLAG_RECEIVED_HM_CUT
	msgbox VM_Text_Okke2, MSGBOX_DEFAULT
	release
	end

VM_EventScript_Ende::
	release
	end

@ ---------------------------------------------------------------- Salzsieder: ZERTRÜMMERER
VM_EventScript_Sieder::
	lock
	faceplayer
	goto_if_unset FLAG_BADGE03_GET, Zufall_EventScript_SalzSieder
	goto_if_set FLAG_RECEIVED_HM_ROCK_SMASH, Zufall_EventScript_SalzSieder
	msgbox VM_Text_Sieder1, MSGBOX_DEFAULT
	giveitem ITEM_HM_ROCK_SMASH
	goto_if_eq VAR_RESULT, FALSE, VM_EventScript_Ende
	setflag FLAG_RECEIVED_HM_ROCK_SMASH
	msgbox VM_Text_Sieder2, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- BERTOLD: STÄRKE (ab Stand 33)
VM_EventScript_Bertold::
	goto_if_set FLAG_RECEIVED_HM_STRENGTH, Zufall_EventScript_Bertold
	msgbox VM_Text_Bertold1, MSGBOX_DEFAULT
	giveitem ITEM_HM_STRENGTH
	goto_if_eq VAR_RESULT, FALSE, VM_EventScript_Ende
	setflag FLAG_RECEIVED_HM_STRENGTH
	msgbox VM_Text_Bertold2, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- ILKA: BLITZ, dann EDDA per Funk: FLIEGEN
VM_EventScript_Ilka::
	goto_if_set FLAG_RECEIVED_HM_FLASH, VM_EventScript_Edda
	msgbox VM_Text_Ilka1, MSGBOX_DEFAULT
	giveitem ITEM_HM_FLASH
	goto_if_eq VAR_RESULT, FALSE, VM_EventScript_Ende
	setflag FLAG_RECEIVED_HM_FLASH
	msgbox VM_Text_Ilka2, MSGBOX_DEFAULT
	closemessage
VM_EventScript_Edda::
	goto_if_set FLAG_RECEIVED_HM_FLY, Funkhoehe_EventScript_IlkaZuletztText
	goto_if_unset FLAG_BADGE04_GET, Funkhoehe_EventScript_IlkaZuletztText
	delay 20
	playse SE_POKENAV_CALL
	waitse
	msgbox VM_Text_Funk1, MSGBOX_DEFAULT
	closemessage
	delay 10
	playse SE_SELECT
	msgbox VM_Text_Edda1, MSGBOX_DEFAULT
	closemessage
	delay 30
	playmoncry SPECIES_PELIPPER, CRY_MODE_NORMAL
	msgbox VM_Text_Pelipper, MSGBOX_DEFAULT
	waitmoncry
	giveitem ITEM_HM_FLY
	goto_if_eq VAR_RESULT, FALSE, VM_EventScript_Ende
	setflag FLAG_RECEIVED_HM_FLY
	msgbox VM_Text_Edda2, MSGBOX_DEFAULT
	closemessage
	playse SE_SELECT
	msgbox VM_Text_Funk2, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Texte
VM_Text_Okke1:
	.string "OKKE: Das ist HANNES ORDEN.\n"
	.string "Dann hat sie dich anerkannt.\p"
	.string "Hör zu. Im Moor wuchert das\n"
	.string "Gestrüpp über die alten\l"
	.string "Bohlen. Ich komm mit dem\l"
	.string "Spaten nicht mehr hinterher.\p"
	.string "Nimm das. Damit schneidet\n"
	.string "sich ein POKéMON durch.$"

VM_Text_Okke2:
	.string "OKKE: ZERSCHNEIDER. Dein KRABBY\n"
	.string "hat Scheren, das reicht.\p"
	.string "Unten rechts im Moor liegt\n"
	.string "die alte Torfinsel. Da war\l"
	.string "seit Jahren keiner drüben.\p"
	.string "Und am Deich, im Wäldchen\n"
	.string "kurz vor ANKERBRÜCK, ist ein\l"
	.string "Pfad zugewachsen.\p"
	.string "Was da liegt? Keine Ahnung.\n"
	.string "Ich wollt's nie wissen.$"

VM_Text_Sieder1:
	.string "SIEDER: Du hast BERTOLD\n"
	.string "geschlagen? Respekt.\p"
	.string "Oben in der WINDHEIDE liegen\n"
	.string "Felsen mit tiefen Rissen. Mit\l"
	.string "bloßen Händen kommst du da\l"
	.string "nicht durch.\p"
	.string "Hier. Damit hauen wir die\n"
	.string "Salzbrocken klein.$"

VM_Text_Sieder2:
	.string "SIEDER: ZERTRÜMMERER. Mit\n"
	.string "BERTOLDS ORDEN macht dein\l"
	.string "POKéMON das auch draußen.\p"
	.string "Pass auf deine Finger auf.\n"
	.string "Ich hab nur noch neun.$"

VM_Text_Bertold1:
	.string "BERTOLD: Du gehst nach Norden.\n"
	.string "In die WINDHEIDE.\p"
	.string "Da oben liegen Findlinge, groß\n"
	.string "wie Kühe. Das Eis hat sie\l"
	.string "hingeschoben, sagen die Alten.\p"
	.string "Nimm die. Wer Solefässer\n"
	.string "schleppt, braucht sie jeden\l"
	.string "Tag.$"

VM_Text_Bertold2:
	.string "BERTOLD: STÄRKE. Damit schiebt\n"
	.string "dein POKéMON jeden Brocken\l"
	.string "beiseite. Mein ORDEN reicht.\p"
	.string "Und komm heil wieder. Hier\n"
	.string "hat schon genug gefehlt.$"

VM_Text_Ilka1:
	.string "ILKA: Warte. Bevor du gehst.\p"
	.string "Wo du hinmusst, ist es\n"
	.string "dunkel. Alte Gänge, Höhlen,\l"
	.string "vielleicht unter Wasser.\p"
	.string "Nimm das. Mein LAMPI macht\n"
	.string "damit die Station hell, wenn\l"
	.string "der Strom wieder weg ist.$"

VM_Text_Ilka2:
	.string "ILKA: BLITZ. Mit meinem ORDEN\n"
	.string "geht das bei jedem POKéMON,\l"
	.string "das es lernen kann.$"

VM_Text_Funk1:
	.string "Der Empfänger piept.\p"
	.string "ILKA: Moment. Da ruft wer.\n"
	.string "Aus ANKERBRÜCK. Für dich.$"

VM_Text_Edda1:
	.string "EDDA: …hörst du mich? Hier\n"
	.string "ist EDDA. Der Leuchtturm.\p"
	.string "KLIPP hat seine Karte der\n"
	.string "Küste fertig. Die hängt jetzt\l"
	.string "in jedem POKéMON-CENTER.\p"
	.string "Und ich hab dir was\n"
	.string "geschickt. Mit meinem\l"
	.string "PELIPPER. Müsste gleich da\l"
	.string "sein.$"

VM_Text_Pelipper:
	.string "Ein PELIPPER landet neben dir\n"
	.string "und lässt ein Päckchen aus\l"
	.string "dem Schnabel fallen.$"

VM_Text_Edda2:
	.string "EDDA: Das ist FLIEGEN. Mein\n"
	.string "Vater hat es mir beigebracht.\p"
	.string "Ein Flug-POKéMON bringt dich\n"
	.string "in jeden Ort mit CENTER, in\l"
	.string "dem du schon warst.\p"
	.string "Mit ILKAS ORDEN gehorcht dir\n"
	.string "dein POKéMON dabei.\p"
	.string "Ich lass das Licht brennen.\n"
	.string "Jede Nacht. Damit du\l"
	.string "heimfindest. EDDA, Ende.$"

VM_Text_Funk2:
	.string "ILKA: EDDA funkt sonst nie.\n"
	.string "Nur bei Sturm.$"
