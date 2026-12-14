# -*- coding: utf-8 -*-

default md_vivian_contrato_md = {}

init 5 python:
    MD_VIVIAN_MISSAO_MD = "vivian_recuperacao"
    MD_VIVIAN_RECOMPENSA_MD = 180
    MD_VIVIAN_LOCAIS_MD = {
        "mercado": ("Praça de Highbridge", "Highbridge Plaza"),
        "floresta": ("entrada da floresta", "Forest Entrance"),
        "mina": ("entrada da mina", "Mine Entrance"),
    }

    def md_vivian_estado_md():
        contrato = md_vivian_contrato_md
        if contrato.get("estado") == "concluida" and contrato.get("dia_entrega") != dia_atual:
            return "nao_iniciada"
        return contrato.get("estado", "nao_iniciada")

    def md_vivian_local_md():
        if md_vivian_estado_md() != "nao_iniciada":
            return md_vivian_contrato_md["local"]
        locais = tuple(MD_VIVIAN_LOCAIS_MD)
        return locais[(dia_atual - 1) % len(locais)]

    def md_vivian_objetivo_md():
        estado = md_vivian_estado_md()
        if estado == "concluida":
            return reputacao_texto_md("Contrato entregue. Volte amanhã.", "Contract complete. Check back tomorrow.")
        if estado == "pronta_entrega":
            return reputacao_texto_md("Volte à recepção e fale com Vivian.", "Return to reception and speak to Vivian.")
        local = reputacao_texto_md(*MD_VIVIAN_LOCAIS_MD[md_vivian_local_md()])
        return reputacao_texto_md("Localize a pessoa que fugiu. Local: {}.", "Locate the runaway. Location: {}.").format(local)

    def md_vivian_no_menu_md():
        tela = "md_missoes_npc_md"
        return (comodo_atual == "mercado_escravos" and not md_loja_fechada_md(comodo_atual)
                and renpy.get_screen(tela) and renpy.get_screen_variable("npc", screen=tela) == "vivian")

    def md_vivian_aceitar_md():
        if not md_vivian_no_menu_md() or md_vivian_estado_md() != "nao_iniciada" or not md_quest_tem_vaga_md():
            return
        renpy.retain_after_load()
        md_vivian_contrato_md.update(estado="em_andamento", local=md_vivian_local_md(), dia_entrega=None)
        renpy.notify(reputacao_texto_md("Contrato aceito. Consulte o diário.", "Contract accepted. Check your journal."))

    def md_vivian_busca_disponivel_md(local):
        return md_vivian_estado_md() == "em_andamento" and md_vivian_local_md() == local

    def md_vivian_localizar_md(local):
        if local != comodo_atual or not md_vivian_busca_disponivel_md(local):
            return
        renpy.retain_after_load()
        md_vivian_contrato_md["estado"] = "pronta_entrega"
        renpy.notify(reputacao_texto_md("A pessoa foi encontrada e aceitou retornar. Fale com Vivian.",
                                        "You found the runaway, who agreed to return. Speak to Vivian."))

    def md_vivian_entregar_md():
        if not md_vivian_no_menu_md() or md_vivian_estado_md() != "pronta_entrega":
            return
        renpy.retain_after_load()
        md_vivian_contrato_md.update(estado="concluida", dia_entrega=dia_atual)
        ganhar_ouro(MD_VIVIAN_RECOMPENSA_MD, reputacao_texto_md("Contrato de Vivian", "Vivian's contract"))
        renpy.notify(reputacao_texto_md("Contrato concluído! +{} ouro.", "Contract complete! +{} gold.").format(MD_VIVIAN_RECOMPENSA_MD))


screen md_vivian_busca_md(local):
    if md_vivian_busca_disponivel_md(local):
        textbutton reputacao_texto_md("Procurar a pessoa", "Search the area"):
            xpos 720
            ypos 790
            xsize 480
            text_size 28
            text_xalign 0.5
            background Solid("#391C26")
            hover_background Solid("#624337")
            padding (15, 12)
            action Function(md_vivian_localizar_md, local)
