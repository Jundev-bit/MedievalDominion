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

init python:
    MD_FLORESTA_PASTA_FUNDOS_MD = "images/backgrounds/exterior/"
    MD_FLORESTA_FUNDOS_ANIMADOS_MD = {
        MD_FLORESTA_PASTA_FUNDOS_MD + quadro + "_resultado.webp": Movie(
            play="<volume 0.30>" + MD_FLORESTA_PASTA_FUNDOS_MD + video + "_loop.webm",
            channel="md_floresta_fundo",
            image=MD_FLORESTA_PASTA_FUNDOS_MD + quadro + "_resultado.webp",
            start_image=MD_FLORESTA_PASTA_FUNDOS_MD + quadro + "_resultado.webp",
            loop=True,
        )
        for quadro, video in (
            ("floresta_manha", "floresta_manha"),
            ("floresta_tarde", "floresta_tarde"),
            ("floresta_evening", "floresta_evening"),
            ("floresta_noite", "floresta_noite"),
            ("floresta_fundo", "floresta_fundo"),
            ("floresta_fundo_deep", "floresta_mas_fundo"),
        )
        if renpy.loadable(MD_FLORESTA_PASTA_FUNDOS_MD + video + "_loop.webm")
    }


screen md_retrato_conversa_silas_md():
    add Solid("#00000088")

    add Transform(
        SILAS_VISUAL_CONVERSA_MD["imagem"],
        xysize=SILAS_VISUAL_CONVERSA_MD["tamanho"],
        fit="contain"
    ):
        xpos SILAS_VISUAL_CONVERSA_MD["xpos"]
        ypos SILAS_VISUAL_CONVERSA_MD["ypos"]

screen cenario_personagens_h_md(comodo=None):

    # The saved store is authoritative. Old saves may restore an outdated
    # screen parameter, so never use it to select the background.
    zorder 20
    $ local_cenario = comodo_atual

    # Cenario atual da mansao, inclusive reformas concluidas.
    $ fundo = imagem_cenario_mansao(local_cenario)
    $ conversando_com_silas = renpy.get_screen("conversa_silas") is not None
    $ fundo_silas = None if conversando_com_silas else md_silas_arte_cenario_md(local_cenario, fundo)
    $ fundo_exibido = fundo_silas or fundo
    if local_cenario in ("floresta", "floresta_fundo", "floresta_fundo_deep") and not renpy.get_screen("md_ctb_combate_md"):
        $ fundo_exibido = MD_FLORESTA_FUNDOS_ANIMADOS_MD.get(fundo_exibido, fundo_exibido)
    add fundo_exibido xysize (1920, 1080)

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

    # A Vespera pintada no corredor fica sob o fundo do retrato de conversa.
    # O retrato permanece na camada master quando H esconde a interface.
    if local_cenario == "subsolo" and md_vespera_dialogo_aberto_md():
        add Solid("#00000035")
        add Transform("images/ui/menu/foco_vespera.png", xysize=(1100, 1080))
        add Transform("images/npcs/vespera.png", xysize=(640, 960), fit="contain"):
            xpos 125
            ypos 120

    # Recruited residents: dedicated transparent sprite, or framed portrait fallback.
    if local_cenario == "hospedes" and quarto_hospede_atual_md != "vespera" and md_morador_no_quarto_md(quarto_hospede_atual_md):
        $ imagem_morador = md_morador_sprite_md(quarto_hospede_atual_md)
        if imagem_morador:
            $ mx, my, mw, mh = MD_MORADOR_POSICAO_MD
            if quarto_hospede_atual_md in MD_MONSTRAS_MD or imagem_morador.lower().endswith(".png"):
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
            and not (npc_id == "silas" and (fundo_silas or conversando_com_silas or renpy.get_screen("md_tutorial_sala_md")))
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
        add Transform(
            "images/npcs/Silas_normal.png", 
            xysize=(620, 900), 
            fit="contain"
            ):
            zoom 2.0
            xpos -280
            ypos 180

    # Kaela aparece fisicamente no salao apenas durante a visita mensal.
    if local_cenario == "salao" and md_kaela_visivel_md() and not (renpy.get_screen("md_kaela_cobranca_md") or renpy.get_screen("md_kaela_conversa_md") or renpy.get_screen("md_kaela_presentes_md")):
        add Transform("images/npcs/kaela_fullbody.png", xysize=(440, 750), fit="contain"):
            xpos 1305
            ypos 300

    # O escurecimento vem antes do único retrato, mesmo ao usar H.
    if conversando_com_silas:
        use md_retrato_conversa_silas_md

    # Rona, Mira, Lyra e Freya ja estao desenhadas nas imagens
    # dos seus respectivos cenarios, assim como as NPCs da taverna.
    # Nao desenhar sprites extras aqui para evitar duplicacoes.
    # Os retratos grandes sao exibidos somente nas telas de conversa.
