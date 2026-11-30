# -*- coding: utf-8 -*-
# Voluntary residence for Highbridge NPCs. Existing jobs and relationships stay intact.
default md_moradores_recrutados_md = []

init python:
    MD_MORADORES_CORACOES_MD = 3
    MD_MORADORES_CONFIANCA_MD = 60

    def md_moradores_ids_md():
        return tuple(dict.fromkeys(tuple(MORADORAS_QUARTOS_MD) + tuple(npc for npc in md_moradores_recrutados_md if npc in MD_HIGHBRIDGE_NPCS)))

    def md_morador_nome_md(npc):
        if npc == "silas":
            return "Silas Kaede"
        return __(MD_HIGHBRIDGE_NPCS.get(npc, {}).get("nome", npc))

    def md_morador_em_casa_md(npc):
        return npc in md_moradores_recrutados_md and (hora_atual * 60 + minuto_atual >= 1150 or hora_atual * 60 + minuto_atual < 480)

    def md_morador_no_quarto_md(npc):
        return comodo_atual == "hospedes" and quarto_hospede_atual_md == npc and md_morador_em_casa_md(npc)

    def md_morador_convite_motivo_md(npc):
        if npc not in MD_HIGHBRIDGE_NPCS:
            return reputacao_texto_md("Personagem indisponível.", "Character unavailable.")
        if npc in md_moradores_ids_md():
            return reputacao_texto_md("Já mora na mansão.", "Already lives at the manor.")
        if not md_highbridge_conhecidas.get(npc, False):
            return reputacao_texto_md("Conheça o personagem primeiro.", "Meet the character first.")
        if md_hospedes_vagas_md() <= 0:
            return reputacao_texto_md("Sem vagas. Reforme o quarto de hóspedes.", "No free slots. Renovate the guest rooms.")
        if md_highbridge_coracoes.get(npc, 0) < MD_MORADORES_CORACOES_MD or md_highbridge_confianca.get(npc, 0) < MD_MORADORES_CONFIANCA_MD:
            return reputacao_texto_md("Exige 3 corações e 60 de confiança.", "Requires 3 hearts and 60 trust.")
        return ""

    def md_morador_convidar_md(npc):
        motivo = md_morador_convite_motivo_md(npc)
        if motivo:
            renpy.notify(motivo)
            return False
        if comodo_atual != MD_HIGHBRIDGE_NPCS[npc]["local"] or not renpy.get_screen("md_highbridge_conversa"):
            return False
        renpy.retain_after_load()
        md_moradores_recrutados_md.append(npc)
        renpy.hide_screen("md_convite_morador_md")
        renpy.notify(reputacao_texto_md("{} aceitou morar na mansão!", "{} accepted your invitation to live at the manor!").format(md_morador_nome_md(npc)))
        renpy.restart_interaction()
        return True

    def md_morador_perder_afinidade_md(npc):
        if npc in MD_HIGHBRIDGE_NPCS:
            total = max(0, min(500, 100 * md_highbridge_coracoes.get(npc, 0) + md_highbridge_afinidade.get(npc, 0)) - 10)
            md_highbridge_coracoes[npc], md_highbridge_afinidade[npc] = divmod(total, 100)
            return
        if npc == "silas":
            s = renpy.store
            total = max(0, min(500, 100 * s.silas_coracoes + s.silas_afinidade) - 10)
            s.silas_coracoes, s.silas_afinidade = divmod(total, 100)

    def md_morador_sair_md(npc):
        if npc not in md_moradores_recrutados_md or comodo_atual != "corredor_superior":
            return False
        renpy.retain_after_load()
        md_moradores_recrutados_md.remove(npc)
        if renpy.store.quarto_hospede_atual_md == npc:
            renpy.store.quarto_hospede_atual_md = "silas"
        renpy.hide_screen("md_confirmar_saida_morador_md")
        renpy.notify(reputacao_texto_md("{} voltou a morar na cidade.", "{} moved back to town.").format(md_morador_nome_md(npc)))
        renpy.restart_interaction()
        return True

screen md_convite_morador_md(npc):
    modal True
    zorder 290
    add Solid("#000000BB")
    frame:
        align (0.5, 0.5)
        xsize 920
        padding (40, 35)
        background Solid("#251018F5")
        vbox:
            spacing 20
            text reputacao_texto_md("CONVIDAR PARA MORAR", "INVITE TO LIVE AT THE MANOR") size 36 color "#E9C477"
            text md_morador_nome_md(npc) size 30 color "#FFF0D0"
            text reputacao_texto_md("Corações: {}/5 | Confiança: {}/100", "Hearts: {}/5 | Trust: {}/100").format(md_highbridge_coracoes.get(npc, 0), md_highbridge_confianca.get(npc, 0)) size 25
            text reputacao_texto_md("Vagas livres: {} | Alimentação adicional: {} ouro/dia", "Free slots: {} | Additional food: {} gold/day").format(md_hospedes_vagas_md(), md_alimentacao_por_morador_md()) size 23
            text reputacao_texto_md("O convite é voluntário. O personagem mantém suas atividades na cidade e retorna aos aposentos às 19:10.", "The invitation is voluntary. The character keeps their activities in town and returns to their room at 19:10.") size 23 xmaximum 820
            $ motivo = md_morador_convite_motivo_md(npc)
            if motivo:
                text motivo size 23 color "#FF9D8B"
            else:
                text reputacao_texto_md("Aceito seu convite. Gostaria de ter um quarto na mansão.", "I accept your invitation. I would like a room at the manor.") size 24 color "#92D28C"
            textbutton reputacao_texto_md("Confirmar convite", "Confirm invitation"):
                sensitive not motivo
                action Function(md_morador_convidar_md, npc)
            textbutton reputacao_texto_md("Voltar", "Back"):
                action Hide("md_convite_morador_md")
    key "K_ESCAPE" action Hide("md_convite_morador_md")

screen md_confirmar_saida_morador_md(npc):
    modal True
    zorder 290
    add Solid("#000000BB")
    frame:
        align (0.5, 0.5)
        xsize 840
        padding (35, 30)
        background Solid("#251018F5")
        vbox:
            spacing 20
            text reputacao_texto_md("ENCERRAR HOSPEDAGEM", "END RESIDENCY") size 34 color "#E9C477"
            text reputacao_texto_md("{} pode voltar a morar na cidade. A relação será preservada. Deseja confirmar?", "{} can move back to town. Your relationship will be preserved. Confirm?").format(md_morador_nome_md(npc)) size 25
            textbutton reputacao_texto_md("Confirmar", "Confirm"):
                action Function(md_morador_sair_md, npc)
            textbutton reputacao_texto_md("Cancelar", "Cancel"):
                action Hide("md_confirmar_saida_morador_md")
    key "K_ESCAPE" action Hide("md_confirmar_saida_morador_md")

screen md_conversa_morador_md(npc):
    modal True
    zorder 240
    if md_morador_no_quarto_md(npc):
        add Solid("#00000088")
        frame:
            align (0.5, 0.5)
            xsize 1040
            padding (40, 32)
            background Solid("#251018F5")
            vbox:
                spacing 18
                text md_morador_nome_md(npc) size 38 color "#E9C477"
                text reputacao_texto_md("É bom voltar para casa.", "It is good to be home.") size 26
                text reputacao_texto_md("Corações: {}/5 | Afinidade: {}/100 | Confiança: {}/100", "Hearts: {}/5 | Affinity: {}/100 | Trust: {}/100").format(md_highbridge_coracoes.get(npc, 0), md_highbridge_afinidade.get(npc, 0), md_highbridge_confianca.get(npc, 0)) size 23
                textbutton reputacao_texto_md("Conversar", "Talk"):
                    sensitive md_highbridge_interacoes.get((npc, "conversar")) != dia_atual
                    action Function(md_highbridge_social, npc, "conversar")
                textbutton reputacao_texto_md("Sair", "Leave"):
                    action Hide("md_conversa_morador_md")
    else:
        timer 0.01 action Hide("md_conversa_morador_md")
    key "K_ESCAPE" action Hide("md_conversa_morador_md")

screen md_morador_quarto_hotspot_md():
    if comodo_atual == "hospedes" and quarto_hospede_atual_md in md_moradores_recrutados_md:
        $ npc = quarto_hospede_atual_md
        if md_morador_no_quarto_md(npc):
            textbutton reputacao_texto_md("Conversar com {}", "Talk to {}").format(md_morador_nome_md(npc)):
                xpos 760
                ypos 710
                xsize 400
                text_size 28
                action Show("md_conversa_morador_md", npc=npc)
        else:
            text reputacao_texto_md("{} está na cidade. Retorna às 19:10.", "{} is in town. Returns at 19:10.").format(md_morador_nome_md(npc)):
                xalign 0.5
                ypos 710
                size 26
                color "#F4D9A0"
                outlines [(2, "#220A12", 0, 0)]
