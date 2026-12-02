# -*- coding: utf-8 -*-
# ==============================================================
# MEDIEVAL DOMINION - CENARIO E PERSONAGENS VISIVEIS COM H
# ==============================================================
# O Ren'Py esconde a camada de interface quando o jogador usa H.
# Este screen e mostrado na camada "master" pelo menu_mansao.
# Assim o cenario e os sprites continuam visiveis, enquanto os
# botoes, menus e as caixas de dialogo desaparecem normalmente.
#
# Os cliques continuam na tela exploracao_salao (camada screens).
# ==============================================================

# Posicao e zoom do retrato quando o jogador conversa com Silas.
# Edite APENAS estes valores para ajustar a apresentacao.
init python:
    SILAS_VISUAL_CONVERSA_MD = {
        "imagem": "images/npcs/Silas_normal_half.png",
        "tamanho": (620, 900),
        "xpos": 100,
        "ypos": 300,
        "zoom": 2.0
    }

screen cenario_personagens_h_md(comodo=None):

    # The saved store is authoritative. Old saves may restore an outdated
    # screen parameter, so never use it to select the background.
    zorder 20
    $ local_cenario = comodo_atual

    # Cenario atual da mansao, inclusive reformas concluidas.
    add imagem_cenario_mansao(local_cenario) xysize (1920, 1080)

    # Personagem escolhido no quarto do subsolo.
    if local_cenario == "quarto_escravo":
        $ pessoa_quarto = subsolo_buscar_personagem_md(quarto_escravo_selecionado_md)

        if pessoa_quarto is not None:
            $ retrato_quarto = subsolo_imagem_quarto_md(pessoa_quarto)

            if retrato_quarto and subsolo_personagem_adquirido_md(pessoa_quarto) and not md_formacao_em_aula_md(pessoa_quarto):
                $ sx, sy, sw, sh = subsolo_visual_personagem_md(pessoa_quarto)
                add Transform(
                    retrato_quarto,
                    xysize=(sw, sh),
                    fit="contain"
                ):
                    xpos sx
                    ypos sy

    # Vespera is already painted into the basement background.
    # The invisible hotspot lives in md_vespera_hotspot_md.
    # During dialogue, dim the baked background BEFORE drawing the full portrait.
    # Both stay on the master layer so H hides the dialogue, not the character.
    if local_cenario == "subsolo" and negocio_ativo_md("escravos") and (renpy.get_screen("md_vespera_intro_md") or renpy.get_screen("md_conversa_morador_md")):
        $ vx, vy, vw, vh = MD_VESPERA_VISUAL_CONVERSA_MD
        if renpy.loadable("images/npcs/vespera.png"):
            add Solid("#00000088")
            add Transform("images/npcs/vespera.png", xysize=(vw, vh), fit="contain"):
                xpos vx
                ypos vy

    # Recruited residents: dedicated transparent sprite, or framed portrait fallback.
    if local_cenario == "hospedes" and md_morador_no_quarto_md(quarto_hospede_atual_md):
        $ imagem_morador = md_morador_sprite_md(quarto_hospede_atual_md)
        if imagem_morador:
            $ mx, my, mw, mh = MD_MORADOR_POSICAO_MD
            if imagem_morador.lower().endswith(".png"):
                add Transform(imagem_morador, xysize=(mw, mh), fit="contain") xpos mx ypos my
            else:
                frame:
                    xpos mx
                    ypos my
                    xysize (mw, mh)
                    padding (6, 6)
                    background Solid("#C6A05C")
                    add Transform(imagem_morador, xysize=(mw - 12, mh - 12), fit="contain") align (0.5, 0.5)

    # Temporary guest in the master room; render separately from the UI.
    if local_cenario == "master_room":
        $ visitante = md_morador_visitante_master_md()
        if visitante:
            $ imagem_visitante = md_morador_sprite_md(visitante)
            if imagem_visitante:
                add Transform(imagem_visitante, xysize=(550, 800), fit="contain"):
                    xpos -100
                    ypos 270
                    zoom 2.0

    # A rotina da mansao ja decide onde cada personagem aparece.
    for npc_id, dados_npc in NPCS_ROTINA_MD.items():

        if (
            npc_presente_md(npc_id, local_cenario)
            # Silas usa retrato maior enquanto conversa; outros NPCs
            # continuam na camada master mesmo com dialogo aberto.
            and not (npc_id == "silas" and (renpy.get_screen("conversa_silas") or renpy.get_screen("md_tutorial_sala_md")))
        ):
            $ posicao_npc = dados_npc["posicoes"].get(local_cenario, (925, 360))

            add Transform(
                dados_npc["imagem"],
                xysize=dados_npc["tamanho"],
                fit="contain"
            ):
                xpos posicao_npc[0]
                ypos posicao_npc[1]

    # Silas explains each workshop on its first visit. Portrait stays on master.
    if renpy.get_screen("md_tutorial_sala_md") and renpy.loadable("images/npcs/Silas_normal.png"):
        add Transform("images/npcs/Silas_normal.png", xysize=(620, 900), fit="contain"):
            xpos 100
            ypos 180

    # Durante a conversa com Silas, o retrato maior tambem continua
    # visivel quando H esconde a caixa de dialogo.
    if renpy.get_screen("conversa_silas"):
        add Transform(
            "images/npcs/Silas_normal.png",
            xysize=(620, 900),
            fit="contain",
        ):
            xpos 100
            ypos 300

    # Kaela aparece fisicamente no salao apenas durante a visita mensal.
    if local_cenario == "salao" and md_kaela_visivel_md() and not (renpy.get_screen("md_kaela_cobranca_md") or renpy.get_screen("md_kaela_conversa_md") or renpy.get_screen("md_kaela_presentes_md")):
        add Transform("images/npcs/kaela_fullbody.png", xysize=(440, 750), fit="contain"):
            xpos 1305
            ypos 300

    # Rona, Mira, Lyra e Freya ja estao desenhadas nas imagens
    # dos seus respectivos cenarios, assim como as NPCs da taverna.
    # Nao desenhar sprites extras aqui para evitar duplicacoes.
    # Os retratos grandes sao exibidos somente nas telas de conversa.
