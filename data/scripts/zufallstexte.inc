@ Erzeugt von tools/claude/npc_texte.py (Aufräumen). Nicht von Hand ändern.
Zufall_EventScript_GrauwasserFrau::
	lock
	faceplayer
	goto Zufall_EventScript_GrauwasserFrau_ab0
Zufall_EventScript_GrauwasserFrau_ab0:
	random 4
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_GrauwasserFrau_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_GrauwasserFrau_ab0_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_GrauwasserFrau_ab0_3
	msgbox Zufall_Text_GrauwasserFrau_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_GrauwasserFrau_ab0_1:
	msgbox Zufall_Text_GrauwasserFrau_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_GrauwasserFrau_ab0_2:
	msgbox Zufall_Text_GrauwasserFrau_0_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_GrauwasserFrau_ab0_3:
	msgbox Zufall_Text_GrauwasserFrau_0_3, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_GrauwasserFischer::
	lock
	faceplayer
	goto Zufall_EventScript_GrauwasserFischer_ab0
Zufall_EventScript_GrauwasserFischer_ab0:
	random 4
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_GrauwasserFischer_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_GrauwasserFischer_ab0_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_GrauwasserFischer_ab0_3
	msgbox Zufall_Text_GrauwasserFischer_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_GrauwasserFischer_ab0_1:
	msgbox Zufall_Text_GrauwasserFischer_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_GrauwasserFischer_ab0_2:
	msgbox Zufall_Text_GrauwasserFischer_0_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_GrauwasserFischer_ab0_3:
	msgbox Zufall_Text_GrauwasserFischer_0_3, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_GrauwasserJunge::
	lock
	faceplayer
	goto Zufall_EventScript_GrauwasserJunge_ab0
Zufall_EventScript_GrauwasserJunge_ab0:
	random 4
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_GrauwasserJunge_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_GrauwasserJunge_ab0_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_GrauwasserJunge_ab0_3
	msgbox Zufall_Text_GrauwasserJunge_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_GrauwasserJunge_ab0_1:
	msgbox Zufall_Text_GrauwasserJunge_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_GrauwasserJunge_ab0_2:
	msgbox Zufall_Text_GrauwasserJunge_0_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_GrauwasserJunge_ab0_3:
	msgbox Zufall_Text_GrauwasserJunge_0_3, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_StrandFischer::
	lock
	faceplayer
	special VaterMon_Puffern
	goto Zufall_EventScript_StrandFischer_ab0
Zufall_EventScript_StrandFischer_ab0:
	random 4
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_StrandFischer_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_StrandFischer_ab0_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_StrandFischer_ab0_3
	msgbox Zufall_Text_StrandFischer_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_StrandFischer_ab0_1:
	msgbox Zufall_Text_StrandFischer_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_StrandFischer_ab0_2:
	msgbox Zufall_Text_StrandFischer_0_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_StrandFischer_ab0_3:
	msgbox Zufall_Text_StrandFischer_0_3, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_MarinVater::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 6, Zufall_EventScript_MarinVater_ab6
	goto_if_ge VAR_UNUSED_0x404E, 1, Zufall_EventScript_MarinVater_ab1
	goto Zufall_EventScript_MarinVater_ab0
Zufall_EventScript_MarinVater_ab6:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_MarinVater_ab6_1
	msgbox Zufall_Text_MarinVater_6_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_MarinVater_ab6_1:
	msgbox Zufall_Text_MarinVater_6_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_MarinVater_ab1:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_MarinVater_ab1_1
	msgbox Zufall_Text_MarinVater_1_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_MarinVater_ab1_1:
	msgbox Zufall_Text_MarinVater_1_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_MarinVater_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_MarinVater_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_MarinVater_ab0_2
	msgbox Zufall_Text_MarinVater_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_MarinVater_ab0_1:
	msgbox Zufall_Text_MarinVater_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_MarinVater_ab0_2:
	msgbox Zufall_Text_MarinVater_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_MarinMutter::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 6, Zufall_EventScript_MarinMutter_ab6
	goto_if_ge VAR_UNUSED_0x404E, 1, Zufall_EventScript_MarinMutter_ab1
	goto Zufall_EventScript_MarinMutter_ab0
Zufall_EventScript_MarinMutter_ab6:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_MarinMutter_ab6_1
	msgbox Zufall_Text_MarinMutter_6_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_MarinMutter_ab6_1:
	msgbox Zufall_Text_MarinMutter_6_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_MarinMutter_ab1:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_MarinMutter_ab1_1
	msgbox Zufall_Text_MarinMutter_1_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_MarinMutter_ab1_1:
	msgbox Zufall_Text_MarinMutter_1_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_MarinMutter_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_MarinMutter_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_MarinMutter_ab0_2
	msgbox Zufall_Text_MarinMutter_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_MarinMutter_ab0_1:
	msgbox Zufall_Text_MarinMutter_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_MarinMutter_ab0_2:
	msgbox Zufall_Text_MarinMutter_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Zigzachs::
	lock
	faceplayer
	playmoncry SPECIES_ZIGZAGOON, CRY_MODE_NORMAL
	goto Zufall_EventScript_Zigzachs_ab0
Zufall_EventScript_Zigzachs_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Zigzachs_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Zigzachs_ab0_2
	msgbox Zufall_Text_Zigzachs_0_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end
Zufall_EventScript_Zigzachs_ab0_1:
	msgbox Zufall_Text_Zigzachs_0_1, MSGBOX_DEFAULT
	waitmoncry
	release
	end
Zufall_EventScript_Zigzachs_ab0_2:
	msgbox Zufall_Text_Zigzachs_0_2, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Zufall_EventScript_CenterGrauwasserFrau::
	lock
	faceplayer
	goto Zufall_EventScript_CenterGrauwasserFrau_ab0
Zufall_EventScript_CenterGrauwasserFrau_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_CenterGrauwasserFrau_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_CenterGrauwasserFrau_ab0_2
	msgbox Zufall_Text_CenterGrauwasserFrau_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterGrauwasserFrau_ab0_1:
	msgbox Zufall_Text_CenterGrauwasserFrau_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterGrauwasserFrau_ab0_2:
	msgbox Zufall_Text_CenterGrauwasserFrau_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_CenterGrauwasserMann::
	lock
	faceplayer
	special VaterMon_Puffern
	goto Zufall_EventScript_CenterGrauwasserMann_ab0
Zufall_EventScript_CenterGrauwasserMann_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_CenterGrauwasserMann_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_CenterGrauwasserMann_ab0_2
	msgbox Zufall_Text_CenterGrauwasserMann_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterGrauwasserMann_ab0_1:
	msgbox Zufall_Text_CenterGrauwasserMann_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterGrauwasserMann_ab0_2:
	msgbox Zufall_Text_CenterGrauwasserMann_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_AnkerAlter::
	lock
	faceplayer
	goto Zufall_EventScript_AnkerAlter_ab0
Zufall_EventScript_AnkerAlter_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_AnkerAlter_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_AnkerAlter_ab0_2
	msgbox Zufall_Text_AnkerAlter_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_AnkerAlter_ab0_1:
	msgbox Zufall_Text_AnkerAlter_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_AnkerAlter_ab0_2:
	msgbox Zufall_Text_AnkerAlter_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_AnkerFischer::
	lock
	faceplayer
	goto Zufall_EventScript_AnkerFischer_ab0
Zufall_EventScript_AnkerFischer_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_AnkerFischer_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_AnkerFischer_ab0_2
	msgbox Zufall_Text_AnkerFischer_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_AnkerFischer_ab0_1:
	msgbox Zufall_Text_AnkerFischer_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_AnkerFischer_ab0_2:
	msgbox Zufall_Text_AnkerFischer_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_AnkerMaedchen::
	lock
	faceplayer
	goto Zufall_EventScript_AnkerMaedchen_ab0
Zufall_EventScript_AnkerMaedchen_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_AnkerMaedchen_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_AnkerMaedchen_ab0_2
	msgbox Zufall_Text_AnkerMaedchen_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_AnkerMaedchen_ab0_1:
	msgbox Zufall_Text_AnkerMaedchen_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_AnkerMaedchen_ab0_2:
	msgbox Zufall_Text_AnkerMaedchen_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_AnkerFrau::
	lock
	faceplayer
	goto Zufall_EventScript_AnkerFrau_ab0
Zufall_EventScript_AnkerFrau_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_AnkerFrau_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_AnkerFrau_ab0_2
	msgbox Zufall_Text_AnkerFrau_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_AnkerFrau_ab0_1:
	msgbox Zufall_Text_AnkerFrau_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_AnkerFrau_ab0_2:
	msgbox Zufall_Text_AnkerFrau_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_AnkerWingull::
	lock
	faceplayer
	playmoncry SPECIES_WINGULL, CRY_MODE_NORMAL
	goto Zufall_EventScript_AnkerWingull_ab0
Zufall_EventScript_AnkerWingull_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_AnkerWingull_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_AnkerWingull_ab0_2
	msgbox Zufall_Text_AnkerWingull_0_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end
Zufall_EventScript_AnkerWingull_ab0_1:
	msgbox Zufall_Text_AnkerWingull_0_1, MSGBOX_DEFAULT
	waitmoncry
	release
	end
Zufall_EventScript_AnkerWingull_ab0_2:
	msgbox Zufall_Text_AnkerWingull_0_2, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Zufall_EventScript_Nils::
	lock
	faceplayer
	goto Zufall_EventScript_Nils_ab0
Zufall_EventScript_Nils_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Nils_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Nils_ab0_2
	msgbox Zufall_Text_Nils_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Nils_ab0_1:
	msgbox Zufall_Text_Nils_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Nils_ab0_2:
	msgbox Zufall_Text_Nils_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_CenterAnkerMatrose::
	lock
	faceplayer
	goto Zufall_EventScript_CenterAnkerMatrose_ab0
Zufall_EventScript_CenterAnkerMatrose_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_CenterAnkerMatrose_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_CenterAnkerMatrose_ab0_2
	msgbox Zufall_Text_CenterAnkerMatrose_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterAnkerMatrose_ab0_1:
	msgbox Zufall_Text_CenterAnkerMatrose_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterAnkerMatrose_ab0_2:
	msgbox Zufall_Text_CenterAnkerMatrose_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_CenterAnkerFrau::
	lock
	faceplayer
	goto Zufall_EventScript_CenterAnkerFrau_ab0
Zufall_EventScript_CenterAnkerFrau_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_CenterAnkerFrau_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_CenterAnkerFrau_ab0_2
	msgbox Zufall_Text_CenterAnkerFrau_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterAnkerFrau_ab0_1:
	msgbox Zufall_Text_CenterAnkerFrau_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterAnkerFrau_ab0_2:
	msgbox Zufall_Text_CenterAnkerFrau_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LadenKaempfer::
	lock
	faceplayer
	goto Zufall_EventScript_LadenKaempfer_ab0
Zufall_EventScript_LadenKaempfer_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LadenKaempfer_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_LadenKaempfer_ab0_2
	msgbox Zufall_Text_LadenKaempfer_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LadenKaempfer_ab0_1:
	msgbox Zufall_Text_LadenKaempfer_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LadenKaempfer_ab0_2:
	msgbox Zufall_Text_LadenKaempfer_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LadenMann::
	lock
	faceplayer
	goto Zufall_EventScript_LadenMann_ab0
Zufall_EventScript_LadenMann_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LadenMann_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_LadenMann_ab0_2
	msgbox Zufall_Text_LadenMann_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LadenMann_ab0_1:
	msgbox Zufall_Text_LadenMann_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LadenMann_ab0_2:
	msgbox Zufall_Text_LadenMann_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_WiebkesTochter::
	lock
	faceplayer
	goto Zufall_EventScript_WiebkesTochter_ab0
Zufall_EventScript_WiebkesTochter_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_WiebkesTochter_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_WiebkesTochter_ab0_2
	msgbox Zufall_Text_WiebkesTochter_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_WiebkesTochter_ab0_1:
	msgbox Zufall_Text_WiebkesTochter_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_WiebkesTochter_ab0_2:
	msgbox Zufall_Text_WiebkesTochter_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Hinnerk::
	lock
	faceplayer
	goto Zufall_EventScript_Hinnerk_ab0
Zufall_EventScript_Hinnerk_ab0:
	random 4
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Hinnerk_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Hinnerk_ab0_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_Hinnerk_ab0_3
	msgbox Zufall_Text_Hinnerk_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Hinnerk_ab0_1:
	msgbox Zufall_Text_Hinnerk_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Hinnerk_ab0_2:
	msgbox Zufall_Text_Hinnerk_0_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Hinnerk_ab0_3:
	msgbox Zufall_Text_Hinnerk_0_3, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Ole::
	lock
	faceplayer
	goto Zufall_EventScript_Ole_ab0
Zufall_EventScript_Ole_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Ole_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Ole_ab0_2
	msgbox Zufall_Text_Ole_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Ole_ab0_1:
	msgbox Zufall_Text_Ole_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Ole_ab0_2:
	msgbox Zufall_Text_Ole_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Novize::
	lock
	faceplayer
	goto Zufall_EventScript_Novize_ab0
Zufall_EventScript_Novize_ab0:
	random 4
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Novize_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Novize_ab0_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_Novize_ab0_3
	msgbox Zufall_Text_Novize_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Novize_ab0_1:
	msgbox Zufall_Text_Novize_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Novize_ab0_2:
	msgbox Zufall_Text_Novize_0_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Novize_ab0_3:
	msgbox Zufall_Text_Novize_0_3, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Harm::
	lock
	faceplayer
	goto Zufall_EventScript_Harm_ab0
Zufall_EventScript_Harm_ab0:
	random 4
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Harm_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Harm_ab0_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_Harm_ab0_3
	msgbox Zufall_Text_Harm_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Harm_ab0_1:
	msgbox Zufall_Text_Harm_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Harm_ab0_2:
	msgbox Zufall_Text_Harm_0_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Harm_ab0_3:
	msgbox Zufall_Text_Harm_0_3, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Klaas::
	lock
	faceplayer
	goto Zufall_EventScript_Klaas_ab0
Zufall_EventScript_Klaas_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Klaas_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Klaas_ab0_2
	msgbox Zufall_Text_Klaas_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Klaas_ab0_1:
	msgbox Zufall_Text_Klaas_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Klaas_ab0_2:
	msgbox Zufall_Text_Klaas_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Frieda::
	lock
	faceplayer
	goto Zufall_EventScript_Frieda_ab0
Zufall_EventScript_Frieda_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Frieda_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Frieda_ab0_2
	msgbox Zufall_Text_Frieda_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Frieda_ab0_1:
	msgbox Zufall_Text_Frieda_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Frieda_ab0_2:
	msgbox Zufall_Text_Frieda_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Gerd::
	lock
	faceplayer
	goto Zufall_EventScript_Gerd_ab0
Zufall_EventScript_Gerd_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Gerd_ab0_1
	msgbox Zufall_Text_Gerd_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Gerd_ab0_1:
	msgbox Zufall_Text_Gerd_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Jan::
	lock
	faceplayer
	goto Zufall_EventScript_Jan_ab0
Zufall_EventScript_Jan_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Jan_ab0_1
	msgbox Zufall_Text_Jan_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Jan_ab0_1:
	msgbox Zufall_Text_Jan_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_FennFrau::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 24, Zufall_EventScript_FennFrau_ab24
	goto_if_ge VAR_UNUSED_0x404E, 22, Zufall_EventScript_FennFrau_ab22
	goto Zufall_EventScript_FennFrau_ab0
Zufall_EventScript_FennFrau_ab24:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_FennFrau_ab24_1
	msgbox Zufall_Text_FennFrau_24_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennFrau_ab24_1:
	msgbox Zufall_Text_FennFrau_24_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennFrau_ab22:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_FennFrau_ab22_1
	msgbox Zufall_Text_FennFrau_22_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennFrau_ab22_1:
	msgbox Zufall_Text_FennFrau_22_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennFrau_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_FennFrau_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_FennFrau_ab0_2
	msgbox Zufall_Text_FennFrau_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennFrau_ab0_1:
	msgbox Zufall_Text_FennFrau_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennFrau_ab0_2:
	msgbox Zufall_Text_FennFrau_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_FennAlter::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 24, Zufall_EventScript_FennAlter_ab24
	goto Zufall_EventScript_FennAlter_ab0
Zufall_EventScript_FennAlter_ab24:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_FennAlter_ab24_1
	msgbox Zufall_Text_FennAlter_24_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennAlter_ab24_1:
	msgbox Zufall_Text_FennAlter_24_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennAlter_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_FennAlter_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_FennAlter_ab0_2
	msgbox Zufall_Text_FennAlter_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennAlter_ab0_1:
	msgbox Zufall_Text_FennAlter_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennAlter_ab0_2:
	msgbox Zufall_Text_FennAlter_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_FennMaedchen::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 24, Zufall_EventScript_FennMaedchen_ab24
	goto Zufall_EventScript_FennMaedchen_ab0
Zufall_EventScript_FennMaedchen_ab24:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_FennMaedchen_ab24_1
	msgbox Zufall_Text_FennMaedchen_24_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennMaedchen_ab24_1:
	msgbox Zufall_Text_FennMaedchen_24_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennMaedchen_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_FennMaedchen_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_FennMaedchen_ab0_2
	msgbox Zufall_Text_FennMaedchen_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennMaedchen_ab0_1:
	msgbox Zufall_Text_FennMaedchen_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FennMaedchen_ab0_2:
	msgbox Zufall_Text_FennMaedchen_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Hanne::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 24, Zufall_EventScript_Hanne_ab24
	goto Zufall_EventScript_Hanne_ab0
Zufall_EventScript_Hanne_ab24:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Hanne_ab24_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Hanne_ab24_2
	msgbox Zufall_Text_Hanne_24_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Hanne_ab24_1:
	msgbox Zufall_Text_Hanne_24_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Hanne_ab24_2:
	msgbox Zufall_Text_Hanne_24_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Hanne_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Hanne_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Hanne_ab0_2
	msgbox Zufall_Text_Hanne_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Hanne_ab0_1:
	msgbox Zufall_Text_Hanne_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Hanne_ab0_2:
	msgbox Zufall_Text_Hanne_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_CenterFennTorf::
	lock
	faceplayer
	goto Zufall_EventScript_CenterFennTorf_ab0
Zufall_EventScript_CenterFennTorf_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_CenterFennTorf_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_CenterFennTorf_ab0_2
	msgbox Zufall_Text_CenterFennTorf_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterFennTorf_ab0_1:
	msgbox Zufall_Text_CenterFennTorf_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterFennTorf_ab0_2:
	msgbox Zufall_Text_CenterFennTorf_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_CenterFennFrau::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 24, Zufall_EventScript_CenterFennFrau_ab24
	goto Zufall_EventScript_CenterFennFrau_ab0
Zufall_EventScript_CenterFennFrau_ab24:
	random 1
	msgbox Zufall_Text_CenterFennFrau_24_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterFennFrau_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_CenterFennFrau_ab0_1
	msgbox Zufall_Text_CenterFennFrau_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterFennFrau_ab0_1:
	msgbox Zufall_Text_CenterFennFrau_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LadenFennMann::
	lock
	faceplayer
	goto Zufall_EventScript_LadenFennMann_ab0
Zufall_EventScript_LadenFennMann_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LadenFennMann_ab0_1
	msgbox Zufall_Text_LadenFennMann_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LadenFennMann_ab0_1:
	msgbox Zufall_Text_LadenFennMann_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LadenFennFrau::
	lock
	faceplayer
	goto Zufall_EventScript_LadenFennFrau_ab0
Zufall_EventScript_LadenFennFrau_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LadenFennFrau_ab0_1
	msgbox Zufall_Text_LadenFennFrau_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LadenFennFrau_ab0_1:
	msgbox Zufall_Text_LadenFennFrau_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Telse::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 33, Zufall_EventScript_Telse_ab33
	goto_if_ge VAR_UNUSED_0x404E, 30, Zufall_EventScript_Telse_ab30
	goto_if_ge VAR_UNUSED_0x404E, 28, Zufall_EventScript_Telse_ab28
	goto Zufall_EventScript_Telse_ab0
Zufall_EventScript_Telse_ab33:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Telse_ab33_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Telse_ab33_2
	msgbox Zufall_Text_Telse_33_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Telse_ab33_1:
	msgbox Zufall_Text_Telse_33_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Telse_ab33_2:
	msgbox Zufall_Text_Telse_33_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Telse_ab30:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Telse_ab30_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Telse_ab30_2
	msgbox Zufall_Text_Telse_30_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Telse_ab30_1:
	msgbox Zufall_Text_Telse_30_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Telse_ab30_2:
	msgbox Zufall_Text_Telse_30_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Telse_ab28:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Telse_ab28_1
	msgbox Zufall_Text_Telse_28_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Telse_ab28_1:
	msgbox Zufall_Text_Telse_28_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Telse_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Telse_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Telse_ab0_2
	msgbox Zufall_Text_Telse_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Telse_ab0_1:
	msgbox Zufall_Text_Telse_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Telse_ab0_2:
	msgbox Zufall_Text_Telse_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_SalzSieder::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 33, Zufall_EventScript_SalzSieder_ab33
	goto_if_ge VAR_UNUSED_0x404E, 30, Zufall_EventScript_SalzSieder_ab30
	goto_if_ge VAR_UNUSED_0x404E, 27, Zufall_EventScript_SalzSieder_ab27
	goto Zufall_EventScript_SalzSieder_ab0
Zufall_EventScript_SalzSieder_ab33:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SalzSieder_ab33_1
	msgbox Zufall_Text_SalzSieder_33_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzSieder_ab33_1:
	msgbox Zufall_Text_SalzSieder_33_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzSieder_ab30:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SalzSieder_ab30_1
	msgbox Zufall_Text_SalzSieder_30_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzSieder_ab30_1:
	msgbox Zufall_Text_SalzSieder_30_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzSieder_ab27:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SalzSieder_ab27_1
	msgbox Zufall_Text_SalzSieder_27_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzSieder_ab27_1:
	msgbox Zufall_Text_SalzSieder_27_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzSieder_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SalzSieder_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_SalzSieder_ab0_2
	msgbox Zufall_Text_SalzSieder_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzSieder_ab0_1:
	msgbox Zufall_Text_SalzSieder_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzSieder_ab0_2:
	msgbox Zufall_Text_SalzSieder_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_SalzKind::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 33, Zufall_EventScript_SalzKind_ab33
	goto Zufall_EventScript_SalzKind_ab0
Zufall_EventScript_SalzKind_ab33:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SalzKind_ab33_1
	msgbox Zufall_Text_SalzKind_33_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzKind_ab33_1:
	msgbox Zufall_Text_SalzKind_33_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzKind_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SalzKind_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_SalzKind_ab0_2
	msgbox Zufall_Text_SalzKind_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzKind_ab0_1:
	msgbox Zufall_Text_SalzKind_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzKind_ab0_2:
	msgbox Zufall_Text_SalzKind_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_SalzAlte::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 33, Zufall_EventScript_SalzAlte_ab33
	goto_if_ge VAR_UNUSED_0x404E, 30, Zufall_EventScript_SalzAlte_ab30
	goto Zufall_EventScript_SalzAlte_ab0
Zufall_EventScript_SalzAlte_ab33:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SalzAlte_ab33_1
	msgbox Zufall_Text_SalzAlte_33_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzAlte_ab33_1:
	msgbox Zufall_Text_SalzAlte_33_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzAlte_ab30:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SalzAlte_ab30_1
	msgbox Zufall_Text_SalzAlte_30_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzAlte_ab30_1:
	msgbox Zufall_Text_SalzAlte_30_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzAlte_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SalzAlte_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_SalzAlte_ab0_2
	msgbox Zufall_Text_SalzAlte_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzAlte_ab0_1:
	msgbox Zufall_Text_SalzAlte_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SalzAlte_ab0_2:
	msgbox Zufall_Text_SalzAlte_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Bertold::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 33, Zufall_EventScript_Bertold_ab33
	goto Zufall_EventScript_Bertold_ab0
Zufall_EventScript_Bertold_ab33:
	random 4
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Bertold_ab33_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Bertold_ab33_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_Bertold_ab33_3
	msgbox Zufall_Text_Bertold_33_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Bertold_ab33_1:
	msgbox Zufall_Text_Bertold_33_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Bertold_ab33_2:
	msgbox Zufall_Text_Bertold_33_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Bertold_ab33_3:
	msgbox Zufall_Text_Bertold_33_3, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Bertold_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Bertold_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Bertold_ab0_2
	msgbox Zufall_Text_Bertold_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Bertold_ab0_1:
	msgbox Zufall_Text_Bertold_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Bertold_ab0_2:
	msgbox Zufall_Text_Bertold_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_SiedeEike::
	lock
	faceplayer
	goto Zufall_EventScript_SiedeEike_ab0
Zufall_EventScript_SiedeEike_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SiedeEike_ab0_1
	msgbox Zufall_Text_SiedeEike_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SiedeEike_ab0_1:
	msgbox Zufall_Text_SiedeEike_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_SiedeBroder::
	lock
	faceplayer
	goto Zufall_EventScript_SiedeBroder_ab0
Zufall_EventScript_SiedeBroder_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SiedeBroder_ab0_1
	msgbox Zufall_Text_SiedeBroder_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SiedeBroder_ab0_1:
	msgbox Zufall_Text_SiedeBroder_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_SiedeMomme::
	lock
	faceplayer
	goto Zufall_EventScript_SiedeMomme_ab0
Zufall_EventScript_SiedeMomme_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SiedeMomme_ab0_1
	msgbox Zufall_Text_SiedeMomme_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SiedeMomme_ab0_1:
	msgbox Zufall_Text_SiedeMomme_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_SiedeTamme::
	lock
	faceplayer
	goto Zufall_EventScript_SiedeTamme_ab0
Zufall_EventScript_SiedeTamme_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_SiedeTamme_ab0_1
	msgbox Zufall_Text_SiedeTamme_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_SiedeTamme_ab0_1:
	msgbox Zufall_Text_SiedeTamme_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_CenterSalzMann::
	lock
	faceplayer
	goto Zufall_EventScript_CenterSalzMann_ab0
Zufall_EventScript_CenterSalzMann_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_CenterSalzMann_ab0_1
	msgbox Zufall_Text_CenterSalzMann_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterSalzMann_ab0_1:
	msgbox Zufall_Text_CenterSalzMann_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_CenterSalzFrau::
	lock
	faceplayer
	goto Zufall_EventScript_CenterSalzFrau_ab0
Zufall_EventScript_CenterSalzFrau_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_CenterSalzFrau_ab0_1
	msgbox Zufall_Text_CenterSalzFrau_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterSalzFrau_ab0_1:
	msgbox Zufall_Text_CenterSalzFrau_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LadenSalzMann::
	lock
	faceplayer
	goto Zufall_EventScript_LadenSalzMann_ab0
Zufall_EventScript_LadenSalzMann_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LadenSalzMann_ab0_1
	msgbox Zufall_Text_LadenSalzMann_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LadenSalzMann_ab0_1:
	msgbox Zufall_Text_LadenSalzMann_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LadenSalzFrau::
	lock
	faceplayer
	goto Zufall_EventScript_LadenSalzFrau_ab0
Zufall_EventScript_LadenSalzFrau_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LadenSalzFrau_ab0_1
	msgbox Zufall_Text_LadenSalzFrau_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LadenSalzFrau_ab0_1:
	msgbox Zufall_Text_LadenSalzFrau_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Piet::
	lock
	faceplayer
	goto Zufall_EventScript_Piet_ab0
Zufall_EventScript_Piet_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Piet_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Piet_ab0_2
	msgbox Zufall_Text_Piet_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Piet_ab0_1:
	msgbox Zufall_Text_Piet_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Piet_ab0_2:
	msgbox Zufall_Text_Piet_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Malte::
	lock
	faceplayer
	goto Zufall_EventScript_Malte_ab0
Zufall_EventScript_Malte_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Malte_ab0_1
	msgbox Zufall_Text_Malte_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Malte_ab0_1:
	msgbox Zufall_Text_Malte_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Sven::
	lock
	faceplayer
	goto Zufall_EventScript_Sven_ab0
Zufall_EventScript_Sven_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Sven_ab0_1
	msgbox Zufall_Text_Sven_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Sven_ab0_1:
	msgbox Zufall_Text_Sven_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Duellant::
	lock
	faceplayer
	goto Zufall_EventScript_Duellant_ab0
Zufall_EventScript_Duellant_ab0:
	random 6
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Duellant_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Duellant_ab0_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_Duellant_ab0_3
	goto_if_eq VAR_RESULT, 4, Zufall_EventScript_Duellant_ab0_4
	goto_if_eq VAR_RESULT, 5, Zufall_EventScript_Duellant_ab0_5
	msgbox Zufall_Text_Duellant_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Duellant_ab0_1:
	msgbox Zufall_Text_Duellant_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Duellant_ab0_2:
	msgbox Zufall_Text_Duellant_0_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Duellant_ab0_3:
	msgbox Zufall_Text_Duellant_0_3, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Duellant_ab0_4:
	msgbox Zufall_Text_Duellant_0_4, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Duellant_ab0_5:
	msgbox Zufall_Text_Duellant_0_5, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Christian::
	lock
	faceplayer
	goto Zufall_EventScript_Christian_ab0
Zufall_EventScript_Christian_ab0:
	random 5
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Christian_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Christian_ab0_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_Christian_ab0_3
	goto_if_eq VAR_RESULT, 4, Zufall_EventScript_Christian_ab0_4
	msgbox Zufall_Text_Christian_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Christian_ab0_1:
	msgbox Zufall_Text_Christian_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Christian_ab0_2:
	msgbox Zufall_Text_Christian_0_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Christian_ab0_3:
	msgbox Zufall_Text_Christian_0_3, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Christian_ab0_4:
	msgbox Zufall_Text_Christian_0_4, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Julian::
	lock
	faceplayer
	goto Zufall_EventScript_Julian_ab0
Zufall_EventScript_Julian_ab0:
	random 5
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Julian_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Julian_ab0_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_Julian_ab0_3
	goto_if_eq VAR_RESULT, 4, Zufall_EventScript_Julian_ab0_4
	msgbox Zufall_Text_Julian_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Julian_ab0_1:
	msgbox Zufall_Text_Julian_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Julian_ab0_2:
	msgbox Zufall_Text_Julian_0_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Julian_ab0_3:
	msgbox Zufall_Text_Julian_0_3, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Julian_ab0_4:
	msgbox Zufall_Text_Julian_0_4, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Lasse::
	lock
	faceplayer
	goto Zufall_EventScript_Lasse_ab0
Zufall_EventScript_Lasse_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Lasse_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Lasse_ab0_2
	msgbox Zufall_Text_Lasse_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Lasse_ab0_1:
	msgbox Zufall_Text_Lasse_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Lasse_ab0_2:
	msgbox Zufall_Text_Lasse_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Jasper::
	lock
	faceplayer
	goto Zufall_EventScript_Jasper_ab0
Zufall_EventScript_Jasper_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Jasper_ab0_1
	msgbox Zufall_Text_Jasper_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Jasper_ab0_1:
	msgbox Zufall_Text_Jasper_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Mattis::
	lock
	faceplayer
	goto Zufall_EventScript_Mattis_ab0
Zufall_EventScript_Mattis_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Mattis_ab0_1
	msgbox Zufall_Text_Mattis_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_Mattis_ab0_1:
	msgbox Zufall_Text_Mattis_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenEspe::
	lock
	faceplayer
	goto Zufall_EventScript_LindenEspe_ab0
Zufall_EventScript_LindenEspe_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenEspe_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_LindenEspe_ab0_2
	msgbox Zufall_Text_LindenEspe_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenEspe_ab0_1:
	msgbox Zufall_Text_LindenEspe_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenEspe_ab0_2:
	msgbox Zufall_Text_LindenEspe_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenHasel::
	lock
	faceplayer
	goto Zufall_EventScript_LindenHasel_ab0
Zufall_EventScript_LindenHasel_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenHasel_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_LindenHasel_ab0_2
	msgbox Zufall_Text_LindenHasel_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenHasel_ab0_1:
	msgbox Zufall_Text_LindenHasel_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenHasel_ab0_2:
	msgbox Zufall_Text_LindenHasel_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenUlme::
	lock
	faceplayer
	goto Zufall_EventScript_LindenUlme_ab0
Zufall_EventScript_LindenUlme_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenUlme_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_LindenUlme_ab0_2
	msgbox Zufall_Text_LindenUlme_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenUlme_ab0_1:
	msgbox Zufall_Text_LindenUlme_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenUlme_ab0_2:
	msgbox Zufall_Text_LindenUlme_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenAhorn::
	lock
	faceplayer
	goto Zufall_EventScript_LindenAhorn_ab0
Zufall_EventScript_LindenAhorn_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenAhorn_ab0_1
	msgbox Zufall_Text_LindenAhorn_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenAhorn_ab0_1:
	msgbox Zufall_Text_LindenAhorn_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenWeide::
	lock
	faceplayer
	goto Zufall_EventScript_LindenWeide_ab0
Zufall_EventScript_LindenWeide_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenWeide_ab0_1
	msgbox Zufall_Text_LindenWeide_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenWeide_ab0_1:
	msgbox Zufall_Text_LindenWeide_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenFarn::
	lock
	faceplayer
	goto Zufall_EventScript_LindenFarn_ab0
Zufall_EventScript_LindenFarn_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenFarn_ab0_1
	msgbox Zufall_Text_LindenFarn_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenFarn_ab0_1:
	msgbox Zufall_Text_LindenFarn_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenMistel::
	lock
	faceplayer
	goto Zufall_EventScript_LindenMistel_ab0
Zufall_EventScript_LindenMistel_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenMistel_ab0_1
	msgbox Zufall_Text_LindenMistel_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenMistel_ab0_1:
	msgbox Zufall_Text_LindenMistel_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenEibe::
	lock
	faceplayer
	goto Zufall_EventScript_LindenEibe_ab0
Zufall_EventScript_LindenEibe_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenEibe_ab0_1
	msgbox Zufall_Text_LindenEibe_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenEibe_ab0_1:
	msgbox Zufall_Text_LindenEibe_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenBuche::
	lock
	faceplayer
	goto Zufall_EventScript_LindenBuche_ab0
Zufall_EventScript_LindenBuche_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenBuche_ab0_1
	msgbox Zufall_Text_LindenBuche_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenBuche_ab0_1:
	msgbox Zufall_Text_LindenBuche_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenLinde::
	lock
	faceplayer
	goto Zufall_EventScript_LindenLinde_ab0
Zufall_EventScript_LindenLinde_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenLinde_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_LindenLinde_ab0_2
	msgbox Zufall_Text_LindenLinde_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenLinde_ab0_1:
	msgbox Zufall_Text_LindenLinde_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenLinde_ab0_2:
	msgbox Zufall_Text_LindenLinde_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenEsche::
	lock
	faceplayer
	goto Zufall_EventScript_LindenEsche_ab0
Zufall_EventScript_LindenEsche_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenEsche_ab0_1
	msgbox Zufall_Text_LindenEsche_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenEsche_ab0_1:
	msgbox Zufall_Text_LindenEsche_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenHolunder::
	lock
	faceplayer
	goto Zufall_EventScript_LindenHolunder_ab0
Zufall_EventScript_LindenHolunder_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenHolunder_ab0_1
	msgbox Zufall_Text_LindenHolunder_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenHolunder_ab0_1:
	msgbox Zufall_Text_LindenHolunder_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenKnud::
	lock
	faceplayer
	goto Zufall_EventScript_LindenKnud_ab0
Zufall_EventScript_LindenKnud_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenKnud_ab0_1
	msgbox Zufall_Text_LindenKnud_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenKnud_ab0_1:
	msgbox Zufall_Text_LindenKnud_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LindenKiefer::
	lock
	faceplayer
	goto Zufall_EventScript_LindenKiefer_ab0
Zufall_EventScript_LindenKiefer_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LindenKiefer_ab0_1
	msgbox Zufall_Text_LindenKiefer_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LindenKiefer_ab0_1:
	msgbox Zufall_Text_LindenKiefer_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_HalleErle::
	lock
	faceplayer
	goto Zufall_EventScript_HalleErle_ab0
Zufall_EventScript_HalleErle_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_HalleErle_ab0_1
	msgbox Zufall_Text_HalleErle_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_HalleErle_ab0_1:
	msgbox Zufall_Text_HalleErle_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_HalleHolm::
	lock
	faceplayer
	goto Zufall_EventScript_HalleHolm_ab0
Zufall_EventScript_HalleHolm_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_HalleHolm_ab0_1
	msgbox Zufall_Text_HalleHolm_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_HalleHolm_ab0_1:
	msgbox Zufall_Text_HalleHolm_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_HalleTanne::
	lock
	faceplayer
	goto Zufall_EventScript_HalleTanne_ab0
Zufall_EventScript_HalleTanne_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_HalleTanne_ab0_1
	msgbox Zufall_Text_HalleTanne_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_HalleTanne_ab0_1:
	msgbox Zufall_Text_HalleTanne_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_FunkHinrich::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 39, Zufall_EventScript_FunkHinrich_ab39
	goto_if_ge VAR_UNUSED_0x404E, 36, Zufall_EventScript_FunkHinrich_ab36
	goto Zufall_EventScript_FunkHinrich_ab0
Zufall_EventScript_FunkHinrich_ab39:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_FunkHinrich_ab39_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_FunkHinrich_ab39_2
	msgbox Zufall_Text_FunkHinrich_39_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FunkHinrich_ab39_1:
	msgbox Zufall_Text_FunkHinrich_39_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FunkHinrich_ab39_2:
	msgbox Zufall_Text_FunkHinrich_39_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FunkHinrich_ab36:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_FunkHinrich_ab36_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_FunkHinrich_ab36_2
	msgbox Zufall_Text_FunkHinrich_36_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FunkHinrich_ab36_1:
	msgbox Zufall_Text_FunkHinrich_36_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FunkHinrich_ab36_2:
	msgbox Zufall_Text_FunkHinrich_36_2, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FunkHinrich_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_FunkHinrich_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_FunkHinrich_ab0_2
	msgbox Zufall_Text_FunkHinrich_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FunkHinrich_ab0_1:
	msgbox Zufall_Text_FunkHinrich_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FunkHinrich_ab0_2:
	msgbox Zufall_Text_FunkHinrich_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_FunkGesa::
	lock
	faceplayer
	goto_if_ge VAR_UNUSED_0x404E, 39, Zufall_EventScript_FunkGesa_ab39
	goto Zufall_EventScript_FunkGesa_ab0
Zufall_EventScript_FunkGesa_ab39:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_FunkGesa_ab39_1
	msgbox Zufall_Text_FunkGesa_39_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FunkGesa_ab39_1:
	msgbox Zufall_Text_FunkGesa_39_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FunkGesa_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_FunkGesa_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_FunkGesa_ab0_2
	msgbox Zufall_Text_FunkGesa_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FunkGesa_ab0_1:
	msgbox Zufall_Text_FunkGesa_0_1, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_FunkGesa_ab0_2:
	msgbox Zufall_Text_FunkGesa_0_2, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_StationJonte::
	lock
	faceplayer
	goto Zufall_EventScript_StationJonte_ab0
Zufall_EventScript_StationJonte_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_StationJonte_ab0_1
	msgbox Zufall_Text_StationJonte_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_StationJonte_ab0_1:
	msgbox Zufall_Text_StationJonte_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_StationMareike::
	lock
	faceplayer
	goto Zufall_EventScript_StationMareike_ab0
Zufall_EventScript_StationMareike_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_StationMareike_ab0_1
	msgbox Zufall_Text_StationMareike_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_StationMareike_ab0_1:
	msgbox Zufall_Text_StationMareike_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_StationFinn::
	lock
	faceplayer
	goto Zufall_EventScript_StationFinn_ab0
Zufall_EventScript_StationFinn_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_StationFinn_ab0_1
	msgbox Zufall_Text_StationFinn_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_StationFinn_ab0_1:
	msgbox Zufall_Text_StationFinn_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_StationKalle::
	lock
	faceplayer
	goto Zufall_EventScript_StationKalle_ab0
Zufall_EventScript_StationKalle_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_StationKalle_ab0_1
	msgbox Zufall_Text_StationKalle_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_StationKalle_ab0_1:
	msgbox Zufall_Text_StationKalle_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_StationArne::
	lock
	faceplayer
	goto Zufall_EventScript_StationArne_ab0
Zufall_EventScript_StationArne_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_StationArne_ab0_1
	msgbox Zufall_Text_StationArne_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_StationArne_ab0_1:
	msgbox Zufall_Text_StationArne_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_CenterFunkMann::
	lock
	faceplayer
	goto Zufall_EventScript_CenterFunkMann_ab0
Zufall_EventScript_CenterFunkMann_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_CenterFunkMann_ab0_1
	msgbox Zufall_Text_CenterFunkMann_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterFunkMann_ab0_1:
	msgbox Zufall_Text_CenterFunkMann_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_CenterFunkFrau::
	lock
	faceplayer
	goto Zufall_EventScript_CenterFunkFrau_ab0
Zufall_EventScript_CenterFunkFrau_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_CenterFunkFrau_ab0_1
	msgbox Zufall_Text_CenterFunkFrau_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_CenterFunkFrau_ab0_1:
	msgbox Zufall_Text_CenterFunkFrau_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_LadenFunkMann::
	lock
	faceplayer
	goto Zufall_EventScript_LadenFunkMann_ab0
Zufall_EventScript_LadenFunkMann_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LadenFunkMann_ab0_1
	msgbox Zufall_Text_LadenFunkMann_0_0, MSGBOX_DEFAULT
	release
	end
Zufall_EventScript_LadenFunkMann_ab0_1:
	msgbox Zufall_Text_LadenFunkMann_0_1, MSGBOX_DEFAULT
	release
	end

Zufall_EventScript_Bilderbuecher::
	lockall
	goto Zufall_EventScript_Bilderbuecher_ab0
Zufall_EventScript_Bilderbuecher_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Bilderbuecher_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Bilderbuecher_ab0_2
	msgbox Zufall_Text_Bilderbuecher_0_0, MSGBOX_DEFAULT
	releaseall
	end
Zufall_EventScript_Bilderbuecher_ab0_1:
	msgbox Zufall_Text_Bilderbuecher_0_1, MSGBOX_DEFAULT
	releaseall
	end
Zufall_EventScript_Bilderbuecher_ab0_2:
	msgbox Zufall_Text_Bilderbuecher_0_2, MSGBOX_DEFAULT
	releaseall
	end

Zufall_EventScript_Buecher::
	lockall
	goto Zufall_EventScript_Buecher_ab0
Zufall_EventScript_Buecher_ab0:
	random 4
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Buecher_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Buecher_ab0_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_Buecher_ab0_3
	msgbox Zufall_Text_Buecher_0_0, MSGBOX_DEFAULT
	releaseall
	end
Zufall_EventScript_Buecher_ab0_1:
	msgbox Zufall_Text_Buecher_0_1, MSGBOX_DEFAULT
	releaseall
	end
Zufall_EventScript_Buecher_ab0_2:
	msgbox Zufall_Text_Buecher_0_2, MSGBOX_DEFAULT
	releaseall
	end
Zufall_EventScript_Buecher_ab0_3:
	msgbox Zufall_Text_Buecher_0_3, MSGBOX_DEFAULT
	releaseall
	end

Zufall_EventScript_CenterRegal::
	lockall
	goto Zufall_EventScript_CenterRegal_ab0
Zufall_EventScript_CenterRegal_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_CenterRegal_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_CenterRegal_ab0_2
	msgbox Zufall_Text_CenterRegal_0_0, MSGBOX_DEFAULT
	releaseall
	end
Zufall_EventScript_CenterRegal_ab0_1:
	msgbox Zufall_Text_CenterRegal_0_1, MSGBOX_DEFAULT
	releaseall
	end
Zufall_EventScript_CenterRegal_ab0_2:
	msgbox Zufall_Text_CenterRegal_0_2, MSGBOX_DEFAULT
	releaseall
	end

Zufall_EventScript_Vase::
	lockall
	goto Zufall_EventScript_Vase_ab0
Zufall_EventScript_Vase_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Vase_ab0_1
	msgbox Zufall_Text_Vase_0_0, MSGBOX_DEFAULT
	releaseall
	end
Zufall_EventScript_Vase_ab0_1:
	msgbox Zufall_Text_Vase_0_1, MSGBOX_DEFAULT
	releaseall
	end

Zufall_EventScript_Muelleimer::
	lockall
	goto Zufall_EventScript_Muelleimer_ab0
Zufall_EventScript_Muelleimer_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Muelleimer_ab0_1
	msgbox Zufall_Text_Muelleimer_0_0, MSGBOX_DEFAULT
	releaseall
	end
Zufall_EventScript_Muelleimer_ab0_1:
	msgbox Zufall_Text_Muelleimer_0_1, MSGBOX_DEFAULT
	releaseall
	end

Zufall_EventScript_LadenRegal::
	lockall
	goto Zufall_EventScript_LadenRegal_ab0
Zufall_EventScript_LadenRegal_ab0:
	random 3
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_LadenRegal_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_LadenRegal_ab0_2
	msgbox Zufall_Text_LadenRegal_0_0, MSGBOX_DEFAULT
	releaseall
	end
Zufall_EventScript_LadenRegal_ab0_1:
	msgbox Zufall_Text_LadenRegal_0_1, MSGBOX_DEFAULT
	releaseall
	end
Zufall_EventScript_LadenRegal_ab0_2:
	msgbox Zufall_Text_LadenRegal_0_2, MSGBOX_DEFAULT
	releaseall
	end

Zufall_EventScript_Bauplan::
	lockall
	goto Zufall_EventScript_Bauplan_ab0
Zufall_EventScript_Bauplan_ab0:
	random 2
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Bauplan_ab0_1
	msgbox Zufall_Text_Bauplan_0_0, MSGBOX_DEFAULT
	releaseall
	end
Zufall_EventScript_Bauplan_ab0_1:
	msgbox Zufall_Text_Bauplan_0_1, MSGBOX_DEFAULT
	releaseall
	end

Zufall_EventScript_Fernseher::
	lockall
	goto Zufall_EventScript_Fernseher_ab0
Zufall_EventScript_Fernseher_ab0:
	random 5
	goto_if_eq VAR_RESULT, 1, Zufall_EventScript_Fernseher_ab0_1
	goto_if_eq VAR_RESULT, 2, Zufall_EventScript_Fernseher_ab0_2
	goto_if_eq VAR_RESULT, 3, Zufall_EventScript_Fernseher_ab0_3
	goto_if_eq VAR_RESULT, 4, Zufall_EventScript_Fernseher_ab0_4
	msgbox Zufall_Text_Fernseher_0_0, MSGBOX_DEFAULT
	special TurnOffTVScreen
	releaseall
	end
Zufall_EventScript_Fernseher_ab0_1:
	msgbox Zufall_Text_Fernseher_0_1, MSGBOX_DEFAULT
	special TurnOffTVScreen
	releaseall
	end
Zufall_EventScript_Fernseher_ab0_2:
	msgbox Zufall_Text_Fernseher_0_2, MSGBOX_DEFAULT
	special TurnOffTVScreen
	releaseall
	end
Zufall_EventScript_Fernseher_ab0_3:
	msgbox Zufall_Text_Fernseher_0_3, MSGBOX_DEFAULT
	special TurnOffTVScreen
	releaseall
	end
Zufall_EventScript_Fernseher_ab0_4:
	msgbox Zufall_Text_Fernseher_0_4, MSGBOX_DEFAULT
	special TurnOffTVScreen
	releaseall
	end

Zufall_Text_GrauwasserFrau_0_0:
	.string "Seit das Boot weg ist, fährt\n"
	.string "keiner mehr raus.\p"
	.string "Die Männer sitzen nur noch am\n"
	.string "Steg und starren aufs Wasser.\p"
	.string "Der alte PEERS ist letzte\n"
	.string "Woche hinterhergeschwommen.\l"
	.string "Angespült hat's ihn nicht.$"

Zufall_Text_GrauwasserFrau_0_1:
	.string "Ich habe heute Morgen Brot\n"
	.string "gebacken. Für sechs.\p"
	.string "Dabei sind wir nur noch drei.$"

Zufall_Text_GrauwasserFrau_0_2:
	.string "Die Möwen kommen nicht mehr\n"
	.string "bis ins Dorf. Früher haben sie\l"
	.string "uns die Fische geklaut.\p"
	.string "Ich vermisse sogar das.$"

Zufall_Text_GrauwasserFrau_0_3:
	.string "Deine Mutter ist stark.\n"
	.string "Stärker als wir alle.\p"
	.string "Pass trotzdem auf sie auf.$"

Zufall_Text_GrauwasserFischer_0_0:
	.string "Drei Wochen. Kein Wrack, keine\n"
	.string "Planke, gar nichts.\p"
	.string "Als hätte das Meer sie einfach\n"
	.string "verschluckt.\p"
	.string "Die Frauen kochen noch für\n"
	.string "sie. Jeden Abend. Keiner traut\l"
	.string "sich, was zu sagen.$"

Zufall_Text_GrauwasserFischer_0_1:
	.string "Ich flicke Netze, die keiner\n"
	.string "mehr auswirft.\p"
	.string "Was soll ich sonst mit meinen\n"
	.string "Händen machen?$"

Zufall_Text_GrauwasserFischer_0_2:
	.string "Das Wasser hat die falsche\n"
	.string "Farbe. Zu dunkel für diese\l"
	.string "Jahreszeit.$"

Zufall_Text_GrauwasserFischer_0_3:
	.string "Dein Vater hat nie ein Wetter\n"
	.string "falsch gelesen. Nie.\p"
	.string "Es war kein Sturm, das sage\n"
	.string "ich dir.$"

Zufall_Text_GrauwasserJunge_0_0:
	.string "Meine Schwester sagt, oben an\n"
	.string "den Klippen treffen sich die\l"
	.string "Leute in den grauen Kutten.\p"
	.string "Ich darf da nicht hin.$"

Zufall_Text_GrauwasserJunge_0_1:
	.string "Ich habe am Strand eine\n"
	.string "Muschel gefunden. Wenn man\l"
	.string "reinhört, ist es ganz still.\p"
	.string "Sonst rauscht es doch immer.$"

Zufall_Text_GrauwasserJunge_0_2:
	.string "Wenn ich groß bin, werde ich\n"
	.string "Leuchtturmwärter. Dann geht\l"
	.string "keiner mehr verloren.$"

Zufall_Text_GrauwasserJunge_0_3:
	.string "Spielst du mit mir Fangen?\n"
	.string "Nein? Keiner will mehr\l"
	.string "spielen.$"

Zufall_Text_StrandFischer_0_0:
	.string "Seit drei Wochen beißt kein\n"
	.string "einziger Fisch mehr an.\p"
	.string "Und nachts… da singt das\n"
	.string "Wasser. Ich schwör's dir.\p"
	.string "Wer zu lange zuhört, geht\n"
	.string "irgendwann rein. Einfach so.\l"
	.string "Mit den Stiefeln an.$"

Zufall_Text_StrandFischer_0_1:
	.string "Ich sitze hier jeden Tag.\n"
	.string "Vielleicht spült das Meer noch\l"
	.string "etwas an.\p"
	.string "Irgendwas. Irgendwen.$"

Zufall_Text_StrandFischer_0_2:
	.string "Im hohen Gras laufen wilde\n"
	.string "POKéMON herum. Ein bisschen\l"
	.string "Training schadet deinem\l"
	.string "{STR_VAR_1} nicht.$"

Zufall_Text_StrandFischer_0_3:
	.string "Hörst du das? Nein?\p"
	.string "Genau. Keine einzige Welle.$"

Zufall_Text_MarinVater_0_0:
	.string "Mein Bruder ist mit deinem\n"
	.string "Vater rausgefahren.\p"
	.string "Marins Onkel. Ich hätte\n"
	.string "mitfahren sollen.$"

Zufall_Text_MarinVater_0_1:
	.string "Ich war heute schon dreimal am\n"
	.string "Steg. Als ob das was ändert.$"

Zufall_Text_MarinVater_0_2:
	.string "Marin redet kaum noch mit mir.\n"
	.string "Nur noch über das Meer.$"

Zufall_Text_MarinVater_1_0:
	.string "Diese Kutten versprechen den\n"
	.string "Leuten, was sie hören wollen.\p"
	.string "Und Marin hört ihnen zu.$"

Zufall_Text_MarinVater_1_1:
	.string "Wenn du ihn siehst, sag ihm,\n"
	.string "dass ich nicht böse bin.\p"
	.string "Er soll nur heimkommen.$"

Zufall_Text_MarinVater_6_0:
	.string "Marin ist mit ihnen gegangen?\n"
	.string "Mit den Kutten?\p"
	.string "…Danke, dass du es mir sagst.$"

Zufall_Text_MarinVater_6_1:
	.string "Ich habe seinen Teller\n"
	.string "trotzdem hingestellt.$"

Zufall_Text_MarinMutter_0_0:
	.string "MARINS MUTTER: Marin ist\n"
	.string "wieder unten am Strand.\p"
	.string "Jeden Tag steht er dort, wo\n"
	.string "sie das KRABBY gefunden haben.$"

Zufall_Text_MarinMutter_0_1:
	.string "MARINS MUTTER: Möchtest du\n"
	.string "Tee? Er ist kalt geworden. Ich\l"
	.string "vergesse ihn ständig.$"

Zufall_Text_MarinMutter_0_2:
	.string "MARINS MUTTER: Ihr zwei wart\n"
	.string "früher unzertrennlich. Bleib\l"
	.string "bei ihm, ja?$"

Zufall_Text_MarinMutter_1_0:
	.string "MARINS MUTTER: Marin ist nicht\n"
	.string "nach Hause gekommen.\p"
	.string "Bitte bring ihn zurück, bevor\n"
	.string "er etwas Dummes tut.$"

Zufall_Text_MarinMutter_1_1:
	.string "MARINS MUTTER: Er hat sein\n"
	.string "Holzboot mitgenommen. Das vom\l"
	.string "Onkel.\p"
	.string "Warum nur?$"

Zufall_Text_MarinMutter_6_0:
	.string "MARINS MUTTER: Ich lasse die\n"
	.string "Tür offen. Jede Nacht.$"

Zufall_Text_MarinMutter_6_1:
	.string "MARINS MUTTER: Wenn du ihn\n"
	.string "findest, sag ihm, dass wir\l"
	.string "warten.$"

Zufall_Text_Zigzachs_0_0:
	.string "ZIGZACHS: Guguuh!$"

Zufall_Text_Zigzachs_0_1:
	.string "ZIGZACHS schnüffelt an deinen\n"
	.string "Schuhen. Sie riechen nach\l"
	.string "Meer.$"

Zufall_Text_Zigzachs_0_2:
	.string "ZIGZACHS legt sich vor die\n"
	.string "Tür. Es wartet auf jemanden.$"

Zufall_Text_CenterGrauwasserFrau_0_0:
	.string "Früher war es hier voll mit\n"
	.string "Fischern und ihren POKéMON.\p"
	.string "Jetzt kommen nur noch die, die\n"
	.string "am Strand angespült werden.$"

Zufall_Text_CenterGrauwasserFrau_0_1:
	.string "Die Schwester schläft kaum\n"
	.string "noch. Sie hört nachts das\l"
	.string "Wasser.$"

Zufall_Text_CenterGrauwasserFrau_0_2:
	.string "Ich komme nur her, weil es\n"
	.string "hier warm ist. Und hell.$"

Zufall_Text_CenterGrauwasserMann_0_0:
	.string "Die Schwester sagt, die\n"
	.string "POKéMON aus dem Meer sind\l"
	.string "seltsam still.\p"
	.string "Als hätten sie vor etwas\n"
	.string "Angst.$"

Zufall_Text_CenterGrauwasserMann_0_1:
	.string "Wenn dein {STR_VAR_1} müde ist,\n"
	.string "bring es her. Die Schwester\l"
	.string "nimmt nichts dafür.$"

Zufall_Text_CenterGrauwasserMann_0_2:
	.string "Ich warte auf meinen WINGULL.\n"
	.string "Es ist vorgestern nicht\l"
	.string "heimgekommen.$"

Zufall_Text_AnkerAlter_0_0:
	.string "Vier alte Schiffsanker halten\n"
	.string "unsere Brücke. Daher der Name.\p"
	.string "Hundert Jahre lang hat sie in\n"
	.string "jeder Nacht geknarrt.\p"
	.string "Jetzt höre ich nichts mehr.\n"
	.string "Ich kann nicht schlafen.$"

Zufall_Text_AnkerAlter_0_1:
	.string "Mein Großvater hat erzählt,\n"
	.string "das Meer hätte schon einmal\l"
	.string "geschwiegen.\p"
	.string "Damals kamen die Fischer auch\n"
	.string "nicht zurück.$"

Zufall_Text_AnkerAlter_0_2:
	.string "Junge Leute rennen heute\n"
	.string "immer. Schau dir lieber an,\l"
	.string "wohin du läufst.$"

Zufall_Text_AnkerFischer_0_0:
	.string "Die Kutten haben gestern ein\n"
	.string "Boot gekauft. Bar bezahlt.\p"
	.string "Die Scheine waren nass.\p"
	.string "Keiner hier fährt noch raus.\n"
	.string "Und die kaufen ein Boot.$"

Zufall_Text_AnkerFischer_0_1:
	.string "Meine Angel liegt seit Tagen\n"
	.string "im Wasser. Nicht mal ein\l"
	.string "Zupfen.$"

Zufall_Text_AnkerFischer_0_2:
	.string "Das Wasser am Kai ist so klar,\n"
	.string "dass man bis auf den Grund\l"
	.string "sieht.\p"
	.string "Da unten bewegt sich nichts.$"

Zufall_Text_AnkerMaedchen_0_0:
	.string "Bei den Kutten war ein Junge.\n"
	.string "Er hat aufs Wasser gestarrt.\p"
	.string "Er hat immer dasselbe gesagt:\n"
	.string "“Er kommt zurück.”\p"
	.string "Wen hat er denn gemeint?$"

Zufall_Text_AnkerMaedchen_0_1:
	.string "Ich zähle die Schiffe im\n"
	.string "Hafen. Es sind immer\l"
	.string "dieselben.$"

Zufall_Text_AnkerMaedchen_0_2:
	.string "Prof. KLIPP misst jeden Tag\n"
	.string "das Wasser. Er sagt, es wird\l"
	.string "kälter.\p"
	.string "Ich hab meinen Schal schon an.$"

Zufall_Text_AnkerFrau_0_0:
	.string "EDDA war seit dem Unglück\n"
	.string "nicht mehr unten.\p"
	.string "Ich stelle ihr das Essen vor\n"
	.string "die Tür. Sie sagt nie etwas.\p"
	.string "Nur das Licht brennt. Immer.\n"
	.string "Sogar am Tag.$"

Zufall_Text_AnkerFrau_0_1:
	.string "Der Laden hat kaum noch Ware.\n"
	.string "Es fährt ja kein Schiff mehr.$"

Zufall_Text_AnkerFrau_0_2:
	.string "Wenn du in den Leuchtturm\n"
	.string "gehst, grüß JOST von mir.\p"
	.string "Er putzt die Linsen, als hinge\n"
	.string "sein Leben daran.$"

Zufall_Text_AnkerWingull_0_0:
	.string "WINGULL: Kriii…\p"
	.string "Es schaut aufs Meer hinaus,\n"
	.string "aber es fliegt nicht los.$"

Zufall_Text_AnkerWingull_0_1:
	.string "WINGULL: Kriii!\p"
	.string "Es putzt sich die Federn und\n"
	.string "schaut dich schief an.$"

Zufall_Text_AnkerWingull_0_2:
	.string "WINGULL: …\p"
	.string "Es duckt sich, als würde\n"
	.string "draußen ein Sturm aufziehen.$"

Zufall_Text_Nils_0_0:
	.string "NILS: Wir pflegen hier\n"
	.string "POKéMON, die angespült wurden.\p"
	.string "Sie schlafen viel. Aber alle\n"
	.string "dreiundvierzig Sekunden heben\l"
	.string "sie den Kopf.\p"
	.string "Alle. Zur selben Zeit.$"

Zufall_Text_Nils_0_1:
	.string "NILS: Der Professor schläft im\n"
	.string "Labor. Ich bringe ihm Kaffee.\p"
	.string "Er trinkt ihn nie.$"

Zufall_Text_Nils_0_2:
	.string "NILS: Ich habe die Messkurven\n"
	.string "neu gezeichnet. Sie sehen aus\l"
	.string "wie Atemzüge.$"

Zufall_Text_CenterAnkerMatrose_0_0:
	.string "Mein Schiff liegt seit drei\n"
	.string "Wochen fest. Kein Kapitän will\l"
	.string "hinaus.\p"
	.string "Bei Windstille singt das\n"
	.string "Wasser. Ich schwöre es dir.$"

Zufall_Text_CenterAnkerMatrose_0_1:
	.string "Auf See lernt man, dem Wasser\n"
	.string "zu vertrauen.\p"
	.string "Ich weiß nicht mehr, ob ich\n"
	.string "das noch kann.$"

Zufall_Text_CenterAnkerMatrose_0_2:
	.string "Das Funkgerät oben rauscht nur\n"
	.string "noch. Ich habe es\l"
	.string "abgeschaltet.$"

Zufall_Text_CenterAnkerFrau_0_0:
	.string "EDDAS POKéMON kommen von oben.\n"
	.string "Mein Team hat sie kaum\l"
	.string "berührt.\p"
	.string "Gestein oder Elektro hilft\n"
	.string "gegen alles, was fliegt.$"

Zufall_Text_CenterAnkerFrau_0_1:
	.string "Nimm genug Tränke mit in den\n"
	.string "Turm. EDDA macht keine halben\l"
	.string "Sachen.$"

Zufall_Text_CenterAnkerFrau_0_2:
	.string "Die Spiegel im Leuchtturm?\n"
	.string "JOST weiß, wie sie gehen. Frag\l"
	.string "ihn.$"

Zufall_Text_LadenKaempfer_0_0:
	.string "Die Kutten haben alle Seile\n"
	.string "und Laternen gekauft. Alle.\p"
	.string "Wozu braucht man so viel Seil?$"

Zufall_Text_LadenKaempfer_0_1:
	.string "Ich trainiere jeden Morgen am\n"
	.string "Kai. Das Wasser ist so still,\l"
	.string "dass man sich darin sieht.$"

Zufall_Text_LadenKaempfer_0_2:
	.string "Ein Supertrank zur rechten\n"
	.string "Zeit hat schon manchen Kampf\l"
	.string "gedreht.$"

Zufall_Text_LadenMann_0_0:
	.string "Ein SUPERBALL fängt besser als\n"
	.string "ein POKéBALL.\p"
	.string "Ich decke mich ein. Wer weiß,\n"
	.string "wann die nächste Lieferung\l"
	.string "kommt.$"

Zufall_Text_LadenMann_0_1:
	.string "Schutz hält wilde POKéMON\n"
	.string "fern. Nützlich, wenn man nur\l"
	.string "schnell durch will.$"

Zufall_Text_LadenMann_0_2:
	.string "Die Preise sind gestiegen.\n"
	.string "Kein Schiff, keine Ware.$"

Zufall_Text_WiebkesTochter_0_0:
	.string "Papa hat gesagt, er findet\n"
	.string "immer heim, wenn der Turm\l"
	.string "leuchtet.\p"
	.string "Der Turm leuchtet doch.$"

Zufall_Text_WiebkesTochter_0_1:
	.string "Ich male ein Bild für Papa.\n"
	.string "Ein Boot mit ganz vielen\l"
	.string "Lichtern.$"

Zufall_Text_WiebkesTochter_0_2:
	.string "Mama weint, wenn sie denkt,\n"
	.string "dass ich schlafe.$"

Zufall_Text_Hinnerk_0_0:
	.string "BROER: Dein Vater und ich\n"
	.string "haben zwanzig Jahre gefischt.\p"
	.string "Nie war das Meer so still.$"

Zufall_Text_Hinnerk_0_1:
	.string "BROER: Letzte Woche trieb ein\n"
	.string "Ölzeug vorbei. Leer.\p"
	.string "Ich hab's nicht rausgeholt.\n"
	.string "Ich wollte den Namen im Kragen\l"
	.string "nicht lesen.$"

Zufall_Text_Hinnerk_0_2:
	.string "BROER: Ich angle hier oben,\n"
	.string "weil unten nichts mehr beißt.\l"
	.string "Hier oben auch nicht.$"

Zufall_Text_Hinnerk_0_3:
	.string "BROER: Wenn du deinen Vater\n"
	.string "findest, sag ihm, er schuldet\l"
	.string "mir noch ein Bier.$"

Zufall_Text_Ole_0_0:
	.string "OLE: Mein WUFFELS hat keine\n"
	.string "Angst vor Vögeln. Gestein ist\l"
	.string "gut gegen alles, was fliegt.\p"
	.string "Im Gras hier oben leben wilde.\n"
	.string "Fang dir eins, es hilft dir.$"

Zufall_Text_Ole_0_1:
	.string "OLE: Ich wandere jeden Tag bis\n"
	.string "zur Grotte und zurück. Weiter\l"
	.string "traue ich mich nicht.$"

Zufall_Text_Ole_0_2:
	.string "OLE: Oben am Pfad liegt\n"
	.string "manchmal etwas Nützliches im\l"
	.string "Gras. Halt die Augen offen.$"

Zufall_Text_Novize_0_0:
	.string "Sie haben gesagt, ich sehe\n"
	.string "meinen Bruder wieder.\p"
	.string "Sie haben ihn nie gefunden.\n"
	.string "Keinen Körper, kein Grab.\p"
	.string "Also lebt er noch. Oder? Ich\n"
	.string "muss nur genug geben.$"

Zufall_Text_Novize_0_1:
	.string "Scheiße, warum hab ich\n"
	.string "verloren? Jetzt denken die,\l"
	.string "ich glaub nicht genug.\p"
	.string "Die werfen mich raus. Oder ins\n"
	.string "Wasser.$"

Zufall_Text_Novize_0_2:
	.string "Die Kutte kratzt. Aber man\n"
	.string "gewöhnt sich daran, sagen sie.$"

Zufall_Text_Novize_0_3:
	.string "Der Prophet spricht nie laut.\n"
	.string "Trotzdem hört man ihn überall.$"

Zufall_Text_Harm_0_0:
	.string "HARM: Ich bin der Schäfer\n"
	.string "hier. Vierzig Jahre auf diesem\l"
	.string "Deich.\p"
	.string "Pass auf meine WOLLY auf.$"

Zufall_Text_Harm_0_1:
	.string "HARM: Letzte Woche fehlten\n"
	.string "zwei Schafe. Am Morgen lag nur\l"
	.string "Wolle am Wasser.\p"
	.string "Graue Wolle. Grauer als meine.$"

Zufall_Text_Harm_0_2:
	.string "HARM: Die WOLLY wollen nicht\n"
	.string "mehr ans Watt. Sie stehen nur\l"
	.string "noch am Zaun und gucken nach\l"
	.string "Norden.$"

Zufall_Text_Harm_0_3:
	.string "HARM: Früher hat das Moorlicht\n"
	.string "von FENNHUSEN die ganze Nacht\l"
	.string "gebrannt. Man konnte danach\l"
	.string "die Uhr stellen.$"

Zufall_Text_Klaas_0_0:
	.string "KLAAS: Das Watt da draußen war\n"
	.string "voller Leben. Jetzt ist es\l"
	.string "tot.$"

Zufall_Text_Klaas_0_1:
	.string "KLAAS: Bei Ebbe hört man\n"
	.string "manchmal Glocken. Weit\l"
	.string "draußen. Ich hab mir das nicht\l"
	.string "eingebildet.$"

Zufall_Text_Klaas_0_2:
	.string "KLAAS: Scheiß Kutten. Die\n"
	.string "kaufen jedes Boot, das\l"
	.string "schwimmt.$"

Zufall_Text_Frieda_0_0:
	.string "FRIEDA: Entschuldige. Ich sehe\n"
	.string "überall nur noch graue Kutten.$"

Zufall_Text_Frieda_0_1:
	.string "FRIEDA: Mein VOLTILAMM\n"
	.string "leuchtet nachts. Dann haben\l"
	.string "die Schafe weniger Angst.$"

Zufall_Text_Frieda_0_2:
	.string "FRIEDA: Opa HARM sagt, wenn\n"
	.string "das Moorlicht wieder brennt,\l"
	.string "kommen auch die Möwen zurück.$"

Zufall_Text_Gerd_0_0:
	.string "GERD: Meine Vögel schauen nur\n"
	.string "noch nach Norden. Zum Moor.$"

Zufall_Text_Gerd_0_1:
	.string "GERD: Ein MEIKRO fürchtet sich\n"
	.string "vor nichts. Aber aufs Meer\l"
	.string "fliegt es nicht mehr.$"

Zufall_Text_Jan_0_0:
	.string "JAN: Mein Vater sagt, die\n"
	.string "TIEFE sind Arschlöcher. Stimmt\l"
	.string "das?$"

Zufall_Text_Jan_0_1:
	.string "JAN: Ich geh doch nicht zur\n"
	.string "TIEFE. Die nehmen einem die\l"
	.string "POKéMON weg, sagt meine\l"
	.string "Mutter.$"

Zufall_Text_FennFrau_0_0:
	.string "Du willst zur Kapelle? Vergiss\n"
	.string "es. HANNE lässt seit Wochen\l"
	.string "keinen rein.$"

Zufall_Text_FennFrau_0_1:
	.string "Nachts ruft es draußen im\n"
	.string "Moor. Dann machen wir die\l"
	.string "Läden zu und beten, dass es\l"
	.string "nicht unseren Namen ruft.$"

Zufall_Text_FennFrau_0_2:
	.string "Früher kamen die Leute von\n"
	.string "weit her, um das Moorlicht zu\l"
	.string "sehen. Jetzt kommt keiner\l"
	.string "mehr. Nur du.$"

Zufall_Text_FennFrau_22_0:
	.string "Ein Tonband? Die ganze Zeit\n"
	.string "war das ein Tonband?\p"
	.string "Ich hab drei Wochen lang die\n"
	.string "Läden zugenagelt.$"

Zufall_Text_FennFrau_22_1:
	.string "HANNE hat die Kapelle\n"
	.string "aufgemacht. Zum ersten Mal\l"
	.string "seit Wochen. Drinnen ist es\l"
	.string "aber stockdunkel.$"

Zufall_Text_FennFrau_24_0:
	.string "Die Laterne brennt! Heute\n"
	.string "Nacht mach ich die Läden auf.\l"
	.string "Alle.$"

Zufall_Text_FennFrau_24_1:
	.string "Ich hab vorhin aus dem Fenster\n"
	.string "geschaut, und das Moor war nur\l"
	.string "noch ein Moor. Kein Rufen. Nur\l"
	.string "Frösche.$"

Zufall_Text_FennAlter_0_0:
	.string "Irrlichter gab es im Moor\n"
	.string "schon immer. Aber früher hat\l"
	.string "die Laterne sie verscheucht.$"

Zufall_Text_FennAlter_0_1:
	.string "Ein Licht vorne, eins hinten\n"
	.string "und dazwischen der Graben. So\l"
	.string "ertrinkt man im Moor. Merk dir\l"
	.string "das.$"

Zufall_Text_FennAlter_0_2:
	.string "Kurz bevor das Licht ausging,\n"
	.string "sind die Kutten durchs Dorf\l"
	.string "gezogen. Zufall? Ich bin alt,\l"
	.string "nicht blöd.$"

Zufall_Text_FennAlter_24_0:
	.string "Siehst du die Irrlichter? Sie\n"
	.string "bleiben draußen. Die Laterne\l"
	.string "hält sie fern, wie früher.$"

Zufall_Text_FennAlter_24_1:
	.string "Ein Tonband und ein\n"
	.string "Lautsprecher. So einfach\l"
	.string "kriegt man ein ganzes Dorf\l"
	.string "klein.\p"
	.string "Merk dir das, Kind.$"

Zufall_Text_FennMaedchen_0_0:
	.string "Ich hab ein Irrlicht gesehen!\n"
	.string "Es war grün! Nein, blau. Oder\l"
	.string "beides.$"

Zufall_Text_FennMaedchen_0_1:
	.string "Mama sagt, ich darf nicht bis\n"
	.string "zum Moor. Da wohnt der\l"
	.string "Torfmann und holt Kinder.$"

Zufall_Text_FennMaedchen_0_2:
	.string "HANNE war mal lustig. Sie hat\n"
	.string "Geistergeschichten erzählt.\l"
	.string "Jetzt erzählt sie gar nichts\l"
	.string "mehr.$"

Zufall_Text_FennMaedchen_24_0:
	.string "Die Laterne ist an! Mama sagt,\n"
	.string "jetzt darf ich wieder bis zum\l"
	.string "Zaun.$"

Zufall_Text_FennMaedchen_24_1:
	.string "HANNE hat mir zugewinkt.\n"
	.string "Richtig gewinkt! Mit der\l"
	.string "ganzen Hand!$"

Zufall_Text_Hanne_0_0:
	.string "HANNE: Du bist ja immer noch\n"
	.string "da. Geh nach Hause, solange du\l"
	.string "eins hast.$"

Zufall_Text_Hanne_0_1:
	.string "HANNE: Er ruft nur nachts.\n"
	.string "Tagsüber ist es still. Das ist\l"
	.string "fast schlimmer.$"

Zufall_Text_Hanne_0_2:
	.string "HANNE: FIETE hatte immer Angst\n"
	.string "vor dem Moor. Schon als Kind.\p"
	.string "Warum ruft er ausgerechnet von\n"
	.string "da draußen?$"

Zufall_Text_Hanne_24_0:
	.string "HANNE: Die Laterne bleibt an.\n"
	.string "Jede Nacht. Bis FIETE\l"
	.string "heimkommt. Oder bis ich weiß,\l"
	.string "wo er ist.$"

Zufall_Text_Hanne_24_1:
	.string "HANNE: Das Tonband hab ich im\n"
	.string "Moor versenkt. Mit einem Stein\l"
	.string "dran. Das hat gutgetan.$"

Zufall_Text_Hanne_24_2:
	.string "HANNE: SALZHÖFT liegt hinterm\n"
	.string "Moor. OKKE sagt, die Bohlen\l"
	.string "brauchen noch ein bisschen.$"

Zufall_Text_CenterFennTorf_0_0:
	.string "Torf stechen ist\n"
	.string "Knochenarbeit. Aber seit dem\l"
	.string "Rufen geht keiner mehr raus\l"
	.string "ins Moor.$"

Zufall_Text_CenterFennTorf_0_1:
	.string "Mein FELINO findet im Moor\n"
	.string "jeden Weg. Aber nachts will\l"
	.string "auch FELINO nicht mehr raus.$"

Zufall_Text_CenterFennTorf_0_2:
	.string "Im Moor leben GEIST-POKéMON.\n"
	.string "NORMAL-Attacken gehen durch\l"
	.string "die durch wie durch Nebel.$"

Zufall_Text_CenterFennFrau_0_0:
	.string "HANNE kämpft mit GEIST-\n"
	.string "POKéMON. UNLICHT- und GEIST-\l"
	.string "Attacken treffen die hart.$"

Zufall_Text_CenterFennFrau_0_1:
	.string "Ich wollte eigentlich nach\n"
	.string "SALZHÖFT. Aber nicht durchs\l"
	.string "Moor. Nicht für alles Salz der\l"
	.string "Welt.$"

Zufall_Text_CenterFennFrau_24_0:
	.string "Die Laterne brennt wieder.\n"
	.string "Vielleicht wage ich es doch\l"
	.string "noch nach SALZHÖFT. Sobald\l"
	.string "OKKE fertig ist.$"

Zufall_Text_LadenFennMann_0_0:
	.string "Fluchtseile gehen gerade gut.\n"
	.string "Wer ins Moor will, will\l"
	.string "meistens auch schnell wieder\l"
	.string "raus.$"

Zufall_Text_LadenFennMann_0_1:
	.string "Seit die Fischer weg sind,\n"
	.string "kommt kein Fisch mehr ins\l"
	.string "Dorf. Wir essen Kartoffeln.\l"
	.string "Jeden verdammten Tag.$"

Zufall_Text_LadenFennFrau_0_0:
	.string "Die Kutten haben hier alle\n"
	.string "Kerzen gekauft. Und das ganze\l"
	.string "Lampenöl.\p"
	.string "Wozu, wenn sie das Licht\n"
	.string "ausmachen?$"

Zufall_Text_LadenFennFrau_0_1:
	.string "SCHUTZ hält wilde POKéMON\n"
	.string "fern. Gegen Irrlichter hilft\l"
	.string "er dir aber nicht.$"

Zufall_Text_Telse_0_0:
	.string "TELSE: Helme? Ketten?\n"
	.string "Fußschellen?\p"
	.string "Scheiße. Und wir haben ihnen\n"
	.string "das Salz auch noch in Kisten\l"
	.string "gepackt.$"

Zufall_Text_Telse_0_1:
	.string "TELSE: BERTOLD muss das hören.\n"
	.string "Aber er macht keinem auf. Mir\l"
	.string "auch nicht.$"

Zufall_Text_Telse_0_2:
	.string "TELSE: Neumond ist bald. Dann\n"
	.string "kommen sie wieder und holen\l"
	.string "alles ab.$"

Zufall_Text_Telse_28_0:
	.string "TELSE: Er hat dir aufgemacht?\n"
	.string "Dir? Mir macht er seit drei\l"
	.string "Wochen nicht auf.$"

Zufall_Text_Telse_28_1:
	.string "TELSE: Im Siedehaus ist es\n"
	.string "heiß wie in einem Ofen. Und\l"
	.string "die Schächte sind offen. Pass\l"
	.string "auf, wo du hintrittst.$"

Zufall_Text_Telse_30_0:
	.string "TELSE: Das Siedefeuer brennt!\n"
	.string "Ich hab es dreißig Jahre jede\l"
	.string "Nacht gesehen.\p"
	.string "Erst jetzt merke ich, wie sehr\n"
	.string "es mir gefehlt hat.$"

Zufall_Text_Telse_30_1:
	.string "TELSE: Neumond ist bald. Die\n"
	.string "Leute schärfen schon die\l"
	.string "Mistgabeln.\p"
	.string "Mit Kutten, die bar zahlen,\n"
	.string "ist es vorbei.$"

Zufall_Text_Telse_30_2:
	.string "TELSE: BERTOLD hat das Geld\n"
	.string "von den Kutten in den Brunnen\l"
	.string "geschmissen. Alles.\p"
	.string "Ein Idiot. Aber ein ehrlicher.$"

Zufall_Text_Telse_33_0:
	.string "TELSE: Die Sole-Bonbons?\n"
	.string "Reiner Aberglaube. Hat aber\l"
	.string "geholfen, oder?$"

Zufall_Text_Telse_33_1:
	.string "TELSE: Die Hälfte vom Dorf\n"
	.string "stand mit Mistgabeln im\l"
	.string "Nachthemd da. Ich hab noch nie\l"
	.string "so gelacht. Und so gezittert.$"

Zufall_Text_Telse_33_2:
	.string "TELSE: Diese GRETE. Die hat\n"
	.string "nicht mal geblinzelt. So kalt\l"
	.string "ist nicht mal das Meer.$"

Zufall_Text_SalzSieder_0_0:
	.string "Die Sole kommt aus dem Berg,\n"
	.string "läuft durch die Dornen, und\l"
	.string "der Wind macht den Rest.\p"
	.string "Ohne Wind kein Salz. Und seit\n"
	.string "Wochen weht kaum was.$"

Zufall_Text_SalzSieder_0_1:
	.string "Das Siedefeuer oben hat nie\n"
	.string "gebrannt, um zu heizen. Es war\l"
	.string "ein Zeichen für die Schiffe.$"

Zufall_Text_SalzSieder_0_2:
	.string "Früher kamen die Fischer aus\n"
	.string "GRAUWASSER und haben Salz für\l"
	.string "den Fang geholt. Jetzt kommt\l"
	.string "keiner mehr.$"

Zufall_Text_SalzSieder_27_0:
	.string "Taucherhelme, sagst du? Im\n"
	.string "Lager? Ich hab nichts gehört.\l"
	.string "Ich will auch nichts hören.$"

Zufall_Text_SalzSieder_27_1:
	.string "BERTOLD hat immer gesagt: Salz\n"
	.string "ist Salz. Wer es kauft, ist\l"
	.string "egal.\p"
	.string "Ich glaub, das sagt er jetzt\n"
	.string "nicht mehr.$"

Zufall_Text_SalzSieder_30_0:
	.string "Siehst du das Feuer? Jetzt\n"
	.string "finden die Schiffe wieder her.\l"
	.string "Wenn noch welche fahren.$"

Zufall_Text_SalzSieder_30_1:
	.string "Die Kisten für die Kutten\n"
	.string "bleiben im Lager. Wir laden\l"
	.string "nichts mehr. Sollen sie doch\l"
	.string "kommen.$"

Zufall_Text_SalzSieder_33_0:
	.string "Ich hab sie gesehen, letzte\n"
	.string "Nacht. Vom Fenster aus. Ich\l"
	.string "hab mich nicht rausgetraut.\p"
	.string "Du schon. Respekt.$"

Zufall_Text_SalzSieder_33_1:
	.string "Die haben Sole ins Feuer\n"
	.string "gekippt. Sole! Ins Siedefeuer!\l"
	.string "Das ist, wie wenn man einem\l"
	.string "Fisch Wasser bringt.$"

Zufall_Text_SalzKind_0_0:
	.string "Wenn man an den Dornen leckt,\n"
	.string "schmeckt es nach Meer! Mama\l"
	.string "sagt, das ist eklig.$"

Zufall_Text_SalzKind_0_1:
	.string "Mein Opa hat ein GEOSALI. Das\n"
	.string "frisst Salz direkt vom\l"
	.string "Gradierwerk!$"

Zufall_Text_SalzKind_0_2:
	.string "Die Kutten haben mir einen\n"
	.string "Kandis geschenkt. Mama hat ihn\l"
	.string "weggeworfen und geweint.$"

Zufall_Text_SalzKind_33_0:
	.string "Mama hat mich heute Nacht\n"
	.string "unters Bett gesteckt. Da war\l"
	.string "es staubig. Aber sicher.$"

Zufall_Text_SalzKind_33_1:
	.string "Bist du der, der die Kutten\n"
	.string "verhauen hat? Wenn ich groß\l"
	.string "bin, mach ich das auch!$"

Zufall_Text_SalzAlte_0_0:
	.string "Ich habe das Siedefeuer\n"
	.string "brennen sehen, seit ich ein\l"
	.string "Mädchen war. Jede Nacht.\p"
	.string "Jetzt ist es dunkel da oben.\n"
	.string "Wie ein ausgestochenes Auge.$"

Zufall_Text_SalzAlte_0_1:
	.string "BERTOLD war ein guter Junge.\n"
	.string "Er hat nur nie gefragt, wofür.\l"
	.string "Das ist sein Fehler.$"

Zufall_Text_SalzAlte_0_2:
	.string "Im hohen Gras sind POKéMON aus\n"
	.string "Stein und Salz. WASSER-\l"
	.string "Attacken mögen die gar nicht.$"

Zufall_Text_SalzAlte_30_0:
	.string "Das Auge ist wieder offen.\n"
	.string "Jetzt kann ich ruhig schlafen.\p"
	.string "Oder auch nicht. Bei Neumond\n"
	.string "schlafe ich nie.$"

Zufall_Text_SalzAlte_30_1:
	.string "BERTOLD hat geweint, als das\n"
	.string "Feuer brannte. Ich hab es\l"
	.string "gesehen. Sag es ihm nicht.$"

Zufall_Text_SalzAlte_33_0:
	.string "Neumond. Ich hab es dir\n"
	.string "gesagt. Bei Neumond schlafe\l"
	.string "ich nie.\p"
	.string "Und diesmal hatte ich recht.$"

Zufall_Text_SalzAlte_33_1:
	.string "Die Frau in der dunklen Kutte\n"
	.string "kenne ich nicht. Aber ich\l"
	.string "kenne den Blick. So schauen\l"
	.string "Leute, die nichts mehr\l"
	.string "verlieren können.$"

Zufall_Text_Bertold_0_0:
	.string "BERTOLD: Abholung bei Neumond.\n"
	.string "Wenn die kommen, steh ich mit\l"
	.string "der Schaufel am Tor.$"

Zufall_Text_Bertold_0_1:
	.string "BERTOLD: Vierzig Jahre Salz.\n"
	.string "Und erst jetzt frage ich,\l"
	.string "wofür. Merk dir das, ja? Frag\l"
	.string "früher.$"

Zufall_Text_Bertold_0_2:
	.string "BERTOLD: Die Kisten gehen\n"
	.string "nirgendwohin. Und das Feuer\l"
	.string "geht nicht mehr aus. Nicht,\l"
	.string "solange ich lebe.$"

Zufall_Text_Bertold_33_0:
	.string "BERTOLD: Sole in meinen\n"
	.string "Feuerkorb. Die haben keine\l"
	.string "Ahnung von Salz.$"

Zufall_Text_Bertold_33_1:
	.string "BERTOLD: Dein Freund, der\n"
	.string "MARIN. Der hat ausgesehen, als\l"
	.string "hätte er ein Gespenst gehört.$"

Zufall_Text_Bertold_33_2:
	.string "BERTOLD: Die laufen nach\n"
	.string "Norden. Ich weiß nicht, was da\l"
	.string "oben ist. Aber ich weiß, dass\l"
	.string "es nicht gut ist.$"

Zufall_Text_Bertold_33_3:
	.string "BERTOLD: Oben auf der Klippe\n"
	.string "ist die FUNKHÖHE. Die ILKA\l"
	.string "hört alles, was übers Wasser\l"
	.string "kommt. Bring ihr das\l"
	.string "Funkgerät.$"

Zufall_Text_SiedeEike_0_0:
	.string "EIKE: BERTOLD redet seit Tagen\n"
	.string "nicht. Er sitzt nur und starrt\l"
	.string "auf die Lieferscheine.$"

Zufall_Text_SiedeEike_0_1:
	.string "EIKE: Warmes Salz ist gut für\n"
	.string "den Rücken. Probier es mal\l"
	.string "aus.$"

Zufall_Text_SiedeBroder_0_0:
	.string "BRODER: Die Kutten haben bar\n"
	.string "bezahlt. Mehr als je einer.\p"
	.string "Ich hab davon ein neues Dach\n"
	.string "gekauft. Scheiße, oder?$"

Zufall_Text_SiedeBroder_0_1:
	.string "BRODER: Fällst du in einen\n"
	.string "Schacht, ist das keine\l"
	.string "Schande. Ich falle jeden Tag\l"
	.string "rein.$"

Zufall_Text_SiedeMomme_0_0:
	.string "MOMME: Stell dich aufs Ventil.\n"
	.string "Der Dampf schießt dich hoch,\l"
	.string "genau an dieselbe Stelle oben.$"

Zufall_Text_SiedeMomme_0_1:
	.string "MOMME: Hier unten kocht die\n"
	.string "Sole in den Pfannen. Wasser\l"
	.string "trinken nicht vergessen!$"

Zufall_Text_SiedeTamme_0_0:
	.string "TAMME: Das letzte Ventil da\n"
	.string "hinten oben bläst direkt in\l"
	.string "die Kammer vom Meister.$"

Zufall_Text_SiedeTamme_0_1:
	.string "TAMME: Der Meister hat immer\n"
	.string "gesagt, wir fragen nicht.\l"
	.string "Jetzt fragt er selber.\l"
	.string "Komisch.$"

Zufall_Text_CenterSalzMann_0_0:
	.string "Ich bin Bergmann. Wir holen\n"
	.string "die Sole aus dem Stollen. Seit\l"
	.string "dem grünen Licht schmeckt sie\l"
	.string "bitter.$"

Zufall_Text_CenterSalzMann_0_1:
	.string "BERTOLD kämpft mit GESTEIN-\n"
	.string "POKéMON. WASSER, PFLANZE,\l"
	.string "KAMPF, BODEN und STAHL helfen\l"
	.string "gegen die.$"

Zufall_Text_CenterSalzFrau_0_0:
	.string "Mein Mann fährt die Salzkisten\n"
	.string "nachts zum Strand. Er sagt, er\l"
	.string "sieht nie, wer sie abholt.\p"
	.string "Er schaut einfach nicht hin.$"

Zufall_Text_CenterSalzFrau_0_1:
	.string "Du kommst aus FENNHUSEN?\n"
	.string "Brennt die Moorlaterne\l"
	.string "wirklich wieder? Dann gibt es\l"
	.string "ja noch Hoffnung.$"

Zufall_Text_LadenSalzMann_0_0:
	.string "Hypertränke. Teuer, aber gegen\n"
	.string "BERTOLDS Steinbrocken brauchst\l"
	.string "du die.$"

Zufall_Text_LadenSalzMann_0_1:
	.string "Die Kutten haben letzte Woche\n"
	.string "alle Seile gekauft. Alle. Was\l"
	.string "machen die mit so viel Seil?$"

Zufall_Text_LadenSalzFrau_0_0:
	.string "Salz haben wir genug. Alles\n"
	.string "andere wird knapp, seit keine\l"
	.string "Boote mehr kommen.$"

Zufall_Text_LadenSalzFrau_0_1:
	.string "BELEBER holen ein besiegtes\n"
	.string "POKéMON zurück. Nimm lieber\l"
	.string "zwei mit, wenn du zu BERTOLD\l"
	.string "willst.$"

Zufall_Text_Piet_0_0:
	.string "PIET: Ich wandere jeden Tag\n"
	.string "zur Klippe und zurück. Seit\l"
	.string "dem grünen Licht schlafe ich\l"
	.string "schlecht.$"

Zufall_Text_Piet_0_1:
	.string "PIET: Oben bei der Station\n"
	.string "brummen die Drähte. Früher hat\l"
	.string "das Funkfeuer nachts geblinkt.$"

Zufall_Text_Piet_0_2:
	.string "PIET: PAMPULI frisst hier oben\n"
	.string "alles. Sogar meine\l"
	.string "Schnürsenkel.$"

Zufall_Text_Malte_0_0:
	.string "MALTE: Ich zähle Vögel.\n"
	.string "Letztes Jahr dreihundert am\l"
	.string "Tag. Heute vier.$"

Zufall_Text_Malte_0_1:
	.string "MALTE: Ein PANZAERON hält\n"
	.string "jeden Sturm aus. Aber aufs\l"
	.string "Meer fliegt es nicht.$"

Zufall_Text_Sven_0_0:
	.string "SVEN: Die ILKA da oben sagt,\n"
	.string "das Meer singt nachts. Ich hab\l"
	.string "versucht, es nachzuspielen.\p"
	.string "Klingt scheiße.$"

Zufall_Text_Sven_0_1:
	.string "SVEN: Mein PACHIRISU mag\n"
	.string "keinen Regen. Hier oben regnet\l"
	.string "es immer.$"

Zufall_Text_Duellant_0_0:
	.string "TORBEN: Meine Lebenspunkte\n"
	.string "sind auf null. Ich muss jetzt\l"
	.string "eine Runde aussetzen.\p"
	.string "Oder zwei.$"

Zufall_Text_Duellant_0_1:
	.string "TORBEN: Du hast nicht mal eine\n"
	.string "Karte gezogen! Wie hast du das\l"
	.string "gemacht?$"

Zufall_Text_Duellant_0_2:
	.string "TORBEN: Ich lege drei Karten\n"
	.string "verdeckt und beende meinen\l"
	.string "Zug.\p"
	.string "… Du bist dran. Hallo?$"

Zufall_Text_Duellant_0_3:
	.string "TORBEN: Mein D. MAGIER trägt\n"
	.string "den Hut nicht zum Spaß.\l"
	.string "Darunter ist er vor dem Wind\l"
	.string "sicher.$"

Zufall_Text_Duellant_0_4:
	.string "TORBEN: Hier oben auf der\n"
	.string "Heide ist das Spielfeld groß\l"
	.string "genug. Nur der Wind klaut die\l"
	.string "Karten.$"

Zufall_Text_Duellant_0_5:
	.string "TORBEN: Der weiße Drache kommt\n"
	.string "zurück, wenn das Meer wieder\l"
	.string "ist wie früher. Das sagt mir\l"
	.string "mein Deck.\p"
	.string "Komm dann wieder zu mir!$"

Zufall_Text_Christian_0_0:
	.string "CHRISTIAN: Mein RELAXO steht\n"
	.string "an der Platte wie eine Wand.\p"
	.string "Wenn es schläft, ist es eine\n"
	.string "Wand.$"

Zufall_Text_Christian_0_1:
	.string "CHRISTIAN: Satzball! … Ach\n"
	.string "nein, ich rede wieder mit mir\l"
	.string "selbst.$"

Zufall_Text_Christian_0_2:
	.string "CHRISTIAN: Beim Aufschlag muss\n"
	.string "der Ball erst auf meiner Seite\l"
	.string "aufkommen.\p"
	.string "Bei RELAXO kommt er danach nie\n"
	.string "wieder hoch.$"

Zufall_Text_Christian_0_3:
	.string "CHRISTIAN: Hier oben auf der\n"
	.string "Klippe nimmt der Wind jeden\l"
	.string "Ball mit. Das gibt Drall.\p"
	.string "Und dann liegt er im Meer.$"

Zufall_Text_Christian_0_4:
	.string "CHRISTIAN: RELAXO ist der\n"
	.string "beste Trainingspartner. Er\l"
	.string "bringt jeden Ball zurück, wenn\l"
	.string "er wach ist.\p"
	.string "Er ist selten wach.$"

Zufall_Text_Julian_0_0:
	.string "JULIAN: Ein POKé-ASS trainiert\n"
	.string "jeden Tag. Auch im Nebel.\p"
	.string "Gerade im Nebel.$"

Zufall_Text_Julian_0_1:
	.string "JULIAN: Mein ARBORETOSS hat\n"
	.string "sich gestern im Teich gesehen\l"
	.string "und eine Stunde lang die\l"
	.string "Federn gerichtet.$"

Zufall_Text_Julian_0_2:
	.string "JULIAN: Uhlen heißt Eulen,\n"
	.string "wusstest du das? Deshalb\l"
	.string "trainiere ich hier.$"

Zufall_Text_Julian_0_3:
	.string "JULIAN: Ich hab mal versucht,\n"
	.string "die BAUZ stubenrein zu\l"
	.string "kriegen.\p"
	.string "Hat nicht geklappt.$"

Zufall_Text_Julian_0_4:
	.string "JULIAN: Wenn du das BAUZ\n"
	.string "siehst, sag ihm, dass ich es\l"
	.string "vermisse.\p"
	.string "Meine Wohnung nicht.$"

Zufall_Text_Lasse_0_0:
	.string "LASSE: Mein Opa sagt, im\n"
	.string "Wünschelwald verläuft man\l"
	.string "sich nicht. Der Wald\l"
	.string "verläuft sich um einen herum.$"

Zufall_Text_Lasse_0_1:
	.string "LASSE: Ganz hinten wohnen\n"
	.string "Leute in den Bäumen. Echt\l"
	.string "jetzt. Die reden mit keinem.$"

Zufall_Text_Lasse_0_2:
	.string "LASSE: HORNLIU sticht. Aber\n"
	.string "nur, wenn man es an der Nase\l"
	.string "packt. Frag nicht.$"

Zufall_Text_Jasper_0_0:
	.string "JASPER: Zu Hause redet keiner\n"
	.string "mehr. Seit Papa nicht vom\l"
	.string "Fischen zurück ist.\p"
	.string "Hier zirpt wenigstens was.$"

Zufall_Text_Jasper_0_1:
	.string "JASPER: VOLBEAT leuchten, wenn\n"
	.string "es dunkel wird. Im Nebel sieht\l"
	.string "man sie trotzdem. Als würden\l"
	.string "sie wen suchen.$"

Zufall_Text_Mattis_0_0:
	.string "MATTIS: Beim alten Uhlenbaum\n"
	.string "ist es hell. Nur da. Als ob\l"
	.string "der Wald Luft holt.$"

Zufall_Text_Mattis_0_1:
	.string "MATTIS: Die Leute aus dem Hain\n"
	.string "sagen, das Meer lügt.\p"
	.string "Mehr sagen sie nicht. Nie.$"

Zufall_Text_LindenEspe_0_0:
	.string "ESPE: Das ist CELEBI. Der\n"
	.string "Hüter des Hains. Er wacht über\l"
	.string "die Zeit, sagen die Alten.\p"
	.string "Gesehen hat ihn keiner von\n"
	.string "uns. Aber der Farn am Stein\l"
	.string "ist jeden Morgen frisch.$"

Zufall_Text_LindenEspe_0_1:
	.string "ESPE: Wir bringen ihm Eicheln\n"
	.string "und Beeren. Dem Meer bringt\l"
	.string "man nichts.\p"
	.string "Das Meer nimmt sich, was es\n"
	.string "will.$"

Zufall_Text_LindenEspe_0_2:
	.string "ESPE: Eines Tages zeigt er\n"
	.string "sich wieder, heißt es. Wenn\l"
	.string "einer kommt, der nichts nimmt.$"

Zufall_Text_LindenHasel_0_0:
	.string "HASEL: Salbei, Waldmeister,\n"
	.string "Bärlauch. Alles, was hier\l"
	.string "wächst, heilt. Nichts davon\l"
	.string "kommt vom Meer.$"

Zufall_Text_LindenHasel_0_1:
	.string "HASEL: Du riechst nach Salz.\n"
	.string "Wasch dir die Hände am Bach,\l"
	.string "bevor du in ein Haus gehst.\l"
	.string "Das ist hier Sitte.$"

Zufall_Text_LindenHasel_0_2:
	.string "HASEL: Die KNOFENSA fressen\n"
	.string "mir die Beete leer. Ich lass\l"
	.string "sie. Sie waren zuerst da.$"

Zufall_Text_LindenUlme_0_0:
	.string "ULME: Meine Großmutter sagte,\n"
	.string "wir kamen von der Küste. Vor\l"
	.string "langer Zeit.\p"
	.string "Warum wir gegangen sind,\n"
	.string "wusste sie selbst nicht mehr.$"

Zufall_Text_LindenUlme_0_1:
	.string "ULME: Unten am Wasser gibt es\n"
	.string "Leute in grauen Kutten. Zwei\l"
	.string "waren hier. Sie wollten\l"
	.string "wissen, wie alt unsere Lieder\l"
	.string "sind.\p"
	.string "VATER EIK hat sie\n"
	.string "weggeschickt. Sie kamen nicht\l"
	.string "wieder.$"

Zufall_Text_LindenUlme_0_2:
	.string "ULME: Fremde kommen selten.\n"
	.string "Und wenn, dann suchen sie\l"
	.string "etwas.\p"
	.string "Was suchst du?$"

Zufall_Text_LindenAhorn_0_0:
	.string "AHORN: Von hier oben sieht man\n"
	.string "das Meer nicht. Darum haben\l"
	.string "die Ahnen so hoch gebaut, sagt\l"
	.string "man.\p"
	.string "Ich glaube, sie hatten Angst\n"
	.string "vor etwas, das aus dem Wasser\l"
	.string "kommt.$"

Zufall_Text_LindenAhorn_0_1:
	.string "AHORN: Unsere Brücken halten.\n"
	.string "Sie haben immer gehalten. Nur\l"
	.string "bei Wind von See knarren sie,\l"
	.string "als würden sie reden.$"

Zufall_Text_LindenWeide_0_0:
	.string "WEIDE: Wenn der Nebel vom Meer\n"
	.string "her kommt, geht keiner\l"
	.string "hinunter. Nie. So war es\l"
	.string "immer.$"

Zufall_Text_LindenWeide_0_1:
	.string "WEIDE: Das Lied, das unsere\n"
	.string "Kinder singen, ist älter als\l"
	.string "jeder Baum hier.\p"
	.string "Keiner weiß mehr, was es\n"
	.string "bedeutet. Wir singen es\l"
	.string "trotzdem.$"

Zufall_Text_LindenFarn_0_0:
	.string "FARN: Ich sing dir das Lied\n"
	.string "vor! “Wird das Wasser kalt und\l"
	.string "still, geh in die Bäume, wer\l"
	.string "leben will.”\p"
	.string "Weiter weiß ich nicht. Keiner\n"
	.string "weiß weiter.$"

Zufall_Text_LindenFarn_0_1:
	.string "FARN: Ich war noch nie am\n"
	.string "Meer. Mama sagt, da gehen\l"
	.string "Leute hinein und kommen nicht\l"
	.string "wieder.$"

Zufall_Text_LindenMistel_0_0:
	.string "MISTEL: Warst du schon in der\n"
	.string "Halle? Da drin drehen sich die\l"
	.string "Türen, wenn man dagegen läuft!$"

Zufall_Text_LindenMistel_0_1:
	.string "MISTEL: Die KÄFER-POKéMON hier\n"
	.string "sind lieb. Nur HORNLIU nicht.\l"
	.string "Das sticht.$"

Zufall_Text_LindenEibe_0_0:
	.string "EIBE: Das ist die Halle der\n"
	.string "Harmonie. VATER EIK nimmt dort\l"
	.string "die Prüfung des wahren\l"
	.string "Glaubens ab.\p"
	.string "Keiner muss sie ablegen. Wer\n"
	.string "sie besteht, dem schenkt der\l"
	.string "Hain ein Kind des Waldes.$"

Zufall_Text_LindenEibe_0_1:
	.string "EIBE: Drei Stationen: STILLE,\n"
	.string "EINKLANG, GABE. Danach VATER\l"
	.string "EIK.\p"
	.string "Seine POKéMON sind alt wie der\n"
	.string "Wald. Und sie mögen kein\l"
	.string "Wasser.$"

Zufall_Text_LindenBuche_0_0:
	.string "BUCHE: Nimm dir, was dort\n"
	.string "liegt. Der Hain gibt gern.\p"
	.string "Er will nur nichts zurück, was\n"
	.string "einem anderen gehört.$"

Zufall_Text_LindenBuche_0_1:
	.string "BUCHE: Mein Mann hat früher\n"
	.string "Holz an die Küste gebracht.\l"
	.string "Seit die Kutten da sind, geht\l"
	.string "keiner mehr hinunter.$"

Zufall_Text_LindenLinde_0_0:
	.string "LINDE: In meiner Truhe liegt\n"
	.string "die Chronik des Hains. Die\l"
	.string "ersten Seiten sind leer.\p"
	.string "Nicht verblichen. Leer. Als\n"
	.string "hätte jemand beschlossen, es\l"
	.string "nicht aufzuschreiben.$"

Zufall_Text_LindenLinde_0_1:
	.string "LINDE: Die Ahnen kamen in\n"
	.string "einer kalten Nacht. Das Meer\l"
	.string "war still, ganz still.\p"
	.string "Das steht auf der ersten\n"
	.string "Seite, die beschrieben ist.\l"
	.string "Mehr nicht.$"

Zufall_Text_LindenLinde_0_2:
	.string "LINDE: Kalt und still. So war\n"
	.string "es damals. Und jetzt erzählen\l"
	.string "die Kinder, unten an der Küste\l"
	.string "ist es wieder so.$"

Zufall_Text_LindenEsche_0_0:
	.string "ESCHE: Ich schnitze CELEBI für\n"
	.string "die Kinder. Jedes bekommt\l"
	.string "eins, sobald es laufen kann.$"

Zufall_Text_LindenEsche_0_1:
	.string "ESCHE: Die Wurzel da drüben\n"
	.string "nimm ruhig mit. Sie hält einen\l"
	.string "fest, sagt man. Damit einen\l"
	.string "nichts fortträgt.$"

Zufall_Text_LindenHolunder_0_0:
	.string "HOLUNDER: Das ist VATER EIKs\n"
	.string "Haus. Er ist in der Halle. Er\l"
	.string "ist fast immer in der Halle.$"

Zufall_Text_LindenHolunder_0_1:
	.string "HOLUNDER: VATER EIK ist der\n"
	.string "Älteste. Er erinnert sich an\l"
	.string "Dinge, an die sich sonst\l"
	.string "keiner erinnert.\p"
	.string "Sagt er jedenfalls.$"

Zufall_Text_LindenKnud_0_0:
	.string "KNUD: Ich war Fischer. Unten\n"
	.string "an der Küste, lange vor deiner\l"
	.string "Zeit.\p"
	.string "Eines Morgens hab ich das Netz\n"
	.string "liegen lassen und bin in den\l"
	.string "Wald gegangen. Die hier haben\l"
	.string "mich aufgenommen.$"

Zufall_Text_LindenKnud_0_1:
	.string "KNUD: Unten sagen sie, das\n"
	.string "Meer gibt zurück. Hier oben\l"
	.string "sagen sie, das Meer lügt.\p"
	.string "Ich weiß nicht, wer recht hat.\n"
	.string "Ich geh nicht mehr hinunter.$"

Zufall_Text_LindenKiefer_0_0:
	.string "KIEFER: Das ist das\n"
	.string "Vorratshaus. Honig, Nüsse,\l"
	.string "getrocknete Beeren. Für den\l"
	.string "Winter.$"

Zufall_Text_LindenKiefer_0_1:
	.string "KIEFER: Salz haben wir keins.\n"
	.string "Wir essen nichts, was vom Meer\l"
	.string "kommt.$"

Zufall_Text_HalleErle_0_0:
	.string "ERLE: Du kämpfst laut. Das\n"
	.string "Meer ist auch laut.\p"
	.string "Die STILLE wartet weiter\n"
	.string "hinten.$"

Zufall_Text_HalleErle_0_1:
	.string "ERLE: Hast du gemerkt, wie die\n"
	.string "Türen knarren? Das ist der\l"
	.string "Wald, der lacht.$"

Zufall_Text_HalleHolm_0_0:
	.string "HOLM: Mein MYRAPLA hat noch\n"
	.string "nie einen Krebs gesehen. Jetzt\l"
	.string "weiß es, wie die zwicken.$"

Zufall_Text_HalleHolm_0_1:
	.string "HOLM: Beim EINKLANG fragt der\n"
	.string "Alte, was du tust. Nicht, was\l"
	.string "du denkst.$"

Zufall_Text_HalleTanne_0_0:
	.string "TANNE: Die GABE ist die\n"
	.string "schwerste Station. Die meisten\l"
	.string "geben das Falsche.$"

Zufall_Text_HalleTanne_0_1:
	.string "TANNE: VATER EIK wartet ganz\n"
	.string "oben. Er wartet schon sehr\l"
	.string "lange.$"

Zufall_Text_FunkHinrich_0_0:
	.string "HINRICH: Ich mach hier oben\n"
	.string "das Wetter. Also, ich messe\l"
	.string "es. Machen tut es keiner.$"

Zufall_Text_FunkHinrich_0_1:
	.string "HINRICH: Der Mast fürs\n"
	.string "Funkfeuer steht wie immer.\l"
	.string "Strom ist auch da. Und\l"
	.string "trotzdem bleibt er dunkel.$"

Zufall_Text_FunkHinrich_0_2:
	.string "HINRICH: ILKA redet seit\n"
	.string "Wochen nur mit ihren Bändern.\l"
	.string "Sei nicht beleidigt, wenn sie\l"
	.string "dich anschnauzt.$"

Zufall_Text_FunkHinrich_36_0:
	.string "HINRICH: ILKA hat sich\n"
	.string "eingeschlossen. Das macht sie\l"
	.string "nur, wenn sie was gefunden\l"
	.string "hat.$"

Zufall_Text_FunkHinrich_36_1:
	.string "HINRICH: Eine Stimme auf ihrer\n"
	.string "Frequenz? Dann ist das kein\l"
	.string "Zufall. Auf die hört sonst\l"
	.string "keiner.$"

Zufall_Text_FunkHinrich_36_2:
	.string "HINRICH: Wenn ILKA so weit\n"
	.string "ist, will sie kämpfen.\l"
	.string "ELEKTRO-POKéMON. BODEN-POKéMON\l"
	.string "helfen dagegen.$"

Zufall_Text_FunkHinrich_39_0:
	.string "HINRICH: Das Funkfeuer blinkt\n"
	.string "wieder. Ich hab es eine Stunde\l"
	.string "lang angestarrt. Wie ein Kind.$"

Zufall_Text_FunkHinrich_39_1:
	.string "HINRICH: Ein grünes LANTURN?\n"
	.string "ILKA spinnt nicht. Wenn sie\l"
	.string "sagt, es ist ein LANTURN, dann\l"
	.string "ist es eins.$"

Zufall_Text_FunkHinrich_39_2:
	.string "HINRICH: Aufs Wasser kommst du\n"
	.string "nur mit einem Boot. Oder mit\l"
	.string "einem POKéMON, das dich trägt.$"

Zufall_Text_FunkGesa_0_0:
	.string "GESA: Von hier oben hab ich\n"
	.string "früher die Boote gezählt.\l"
	.string "Jetzt zähle ich die Tage.$"

Zufall_Text_FunkGesa_0_1:
	.string "GESA: Nachts, wenn der Wind\n"
	.string "still ist, hört man das Wasser\l"
	.string "unten summen. Wie ein Lied\l"
	.string "ohne Worte.$"

Zufall_Text_FunkGesa_0_2:
	.string "GESA: Im Norden kommt das\n"
	.string "Watt. Bei Ebbe läuft man bis\l"
	.string "zur alten Kirche. Sagen die\l"
	.string "Alten.$"

Zufall_Text_FunkGesa_39_0:
	.string "GESA: Das rote Licht da oben!\n"
	.string "Mein Mann hat immer gesagt:\l"
	.string "Solange das blinkt, findet er\l"
	.string "heim.$"

Zufall_Text_FunkGesa_39_1:
	.string "GESA: Heute Nacht hab ich das\n"
	.string "grüne Licht auch gesehen. Ich\l"
	.string "hab das Fenster zugemacht.$"

Zufall_Text_StationJonte_0_0:
	.string "JONTE: Die Bänder hören Musik,\n"
	.string "sagt ILKA. Darum spiele ich\l"
	.string "ihnen was vor. Glaub ich\l"
	.string "jedenfalls.$"

Zufall_Text_StationJonte_0_1:
	.string "JONTE: Nachts, wenn das Meer\n"
	.string "singt, spiele ich nicht. Da\l"
	.string "hört man nur noch zu.$"

Zufall_Text_StationMareike_0_0:
	.string "MAREIKE: Wer über ein Kabel\n"
	.string "stolpert, reißt ILKA den Kopf\l"
	.string "ab. Meinen auch.$"

Zufall_Text_StationMareike_0_1:
	.string "MAREIKE: ILKA war früher\n"
	.string "Funkerin auf einem Frachter.\l"
	.string "Die hört Sachen, die keiner\l"
	.string "hört.$"

Zufall_Text_StationFinn_0_0:
	.string "FINN: Wenn ich groß bin, baue\n"
	.string "ich auch einen Mast. Einen\l"
	.string "höheren!$"

Zufall_Text_StationFinn_0_1:
	.string "FINN: ILKA sagt, Strom ist wie\n"
	.string "das Meer. Er geht immer den\l"
	.string "leichtesten Weg.$"

Zufall_Text_StationKalle_0_0:
	.string "KALLE: Die Schalter im Boden\n"
	.string "hat ILKA selbst gelötet. Einer\l"
	.string "davon brummt falsch. Hör mal\l"
	.string "hin.$"

Zufall_Text_StationKalle_0_1:
	.string "KALLE: Seit das Funkfeuer aus\n"
	.string "ist, sind wir alle hier drin.\l"
	.string "Draußen ist es zu still.$"

Zufall_Text_StationArne_0_0:
	.string "ARNE: WATTZAPF klettert in die\n"
	.string "Geräte und frisst den Strom.\l"
	.string "ILKA hasst das.$"

Zufall_Text_StationArne_0_1:
	.string "ARNE: Das AKKUP ist eine\n"
	.string "Batterie mit Beinen. Ich lade\l"
	.string "damit nachts mein Radio.$"

Zufall_Text_CenterFunkMann_0_0:
	.string "Ich war Funker auf einem\n"
	.string "Fischkutter. Jetzt sitze ich\l"
	.string "hier und höre nichts mehr.$"

Zufall_Text_CenterFunkMann_0_1:
	.string "Gegen ELEKTRO-POKéMON helfen\n"
	.string "BODEN-POKéMON. In der\l"
	.string "WINDHEIDE laufen PAMPULI\l"
	.string "herum.$"

Zufall_Text_CenterFunkFrau_0_0:
	.string "Mein Mann fährt nicht mehr\n"
	.string "raus. Er sitzt nur am Radio\l"
	.string "und wartet auf eine Stimme,\l"
	.string "die nicht kommt.$"

Zufall_Text_CenterFunkFrau_0_1:
	.string "Die Leute aus dem Norden\n"
	.string "erzählen, im Watt läuten\l"
	.string "nachts Glocken. Unsinn, oder?$"

Zufall_Text_LadenFunkMann_0_0:
	.string "Hier oben kauft man Para-\n"
	.string "Heiler kistenweise. Die\l"
	.string "Elektro-Viecher kitzeln ganz\l"
	.string "schön.$"

Zufall_Text_LadenFunkMann_0_1:
	.string "Hyperbälle gibt es hier auch.\n"
	.string "Für die PANZAERON am Weg\l"
	.string "brauchst du die.$"

Zufall_Text_Bilderbuecher_0_0:
	.string "Bilderbücher über POKéMON. Auf\n"
	.string "einem Buch steht: “Das Meer\l"
	.string "und seine Kinder”.$"

Zufall_Text_Bilderbuecher_0_1:
	.string "Ein Bilderbuch über einen\n"
	.string "Leuchtturm, der nie ausgeht.\l"
	.string "Die Seiten sind abgegriffen.$"

Zufall_Text_Bilderbuecher_0_2:
	.string "Bilderbücher. In einem ist ein\n"
	.string "KRABBY mit Bleistift\l"
	.string "dazugemalt.$"

Zufall_Text_Buecher_0_0:
	.string "Bücher über Knoten, Gezeiten\n"
	.string "und Wetterzeichen.$"

Zufall_Text_Buecher_0_1:
	.string "Ein altes Logbuch. Die letzten\n"
	.string "Seiten sind leer.$"

Zufall_Text_Buecher_0_2:
	.string "“Sagen der Stillen Küste”. Ein\n"
	.string "Lesezeichen steckt beim\l"
	.string "Kapitel über das singende\l"
	.string "Wasser.$"

Zufall_Text_Buecher_0_3:
	.string "Ein Kochbuch. Fast jedes\n"
	.string "Rezept beginnt mit: “Man nehme\l"
	.string "einen frischen Fisch.”$"

Zufall_Text_CenterRegal_0_0:
	.string "Zeitschriften. “KÜSTENBOTE:\n"
	.string "Kein Fang seit drei Wochen”.$"

Zufall_Text_CenterRegal_0_1:
	.string "Ein Ratgeber: “Erste Hilfe für\n"
	.string "angespülte POKéMON”.$"

Zufall_Text_CenterRegal_0_2:
	.string "Alte Hefte über Kämpfe. Auf\n"
	.string "einem Titelbild jubelt EDDA\l"
	.string "mit ihrem PELIPPER.$"

Zufall_Text_Vase_0_0:
	.string "Eine Vase mit getrockneten\n"
	.string "Strandblumen.$"

Zufall_Text_Vase_0_1:
	.string "In der Vase stecken\n"
	.string "Möwenfedern statt Blumen.$"

Zufall_Text_Muelleimer_0_0:
	.string "Der Mülleimer ist leer.$"

Zufall_Text_Muelleimer_0_1:
	.string "Im Mülleimer liegt nur ein\n"
	.string "zerrissener Zettel: “…KOMM\l"
	.string "HEIM…”$"

Zufall_Text_LadenRegal_0_0:
	.string "Die Regale sind halb leer. Es\n"
	.string "kommt kaum noch Ware.$"

Zufall_Text_LadenRegal_0_1:
	.string "Ganz hinten im Regal liegen\n"
	.string "noch ein paar Tränke.$"

Zufall_Text_LadenRegal_0_2:
	.string "Ein Schild: “Seile und\n"
	.string "Laternen ausverkauft.”$"

Zufall_Text_Bauplan_0_0:
	.string "Ein Bauplan für ein Boot.\n"
	.string "Jemand hat “NIE FERTIG”\l"
	.string "darüber geschrieben.$"

Zufall_Text_Bauplan_0_1:
	.string "Ein Plan der Küste mit vielen\n"
	.string "Kreuzen auf dem Wasser.$"

Zufall_Text_Fernseher_0_0:
	.string "Im Fernsehen: “Weiter keine\n"
	.string "Spur von den vermissten\l"
	.string "Fischern aus GRAUWASSER.”$"

Zufall_Text_Fernseher_0_1:
	.string "Im Fernsehen läuft der\n"
	.string "Wetterbericht: “Windstille an\l"
	.string "der ganzen Küste. Wie seit\l"
	.string "Wochen.”$"

Zufall_Text_Fernseher_0_2:
	.string "Ein Quiz im Fernsehen. Die\n"
	.string "Frage: “Wie viele Arme hat ein\l"
	.string "TENTACOOL?” Keiner weiß es.$"

Zufall_Text_Fernseher_0_3:
	.string "Rauschen. Dann ganz kurz eine\n"
	.string "Stimme: “…das Meer gibt\l"
	.string "zurück…” Dann wieder Rauschen.$"

Zufall_Text_Fernseher_0_4:
	.string "Eine Kochsendung. Heute ohne\n"
	.string "Fisch.$"

