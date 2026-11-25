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
    }

image silas_respirando = Movie(
    play="videos/Silas_respirando.webm",
    side_mask=True,
    size=(704, 1056),
    start_image="images/npcs/Silas_normal.png",
    image="images/npcs/Silas_normal.png",
    loop=True
)


screen cenario_personagens_h_md(comodo=None):

    # Cada troca de comodo recebe um parametro novo. Isso evita que
    # uma imagem antiga permaneça em cache na camada master.
    zorder 20
    $ local_cenario = comodo if comodo is not None else comodo_atual

    # Cenario atual da mansao, inclusive reformas concluidas.
    add imagem_cenario_mansao(local_cenario) xysize (1920, 1080)

    # Personagem escolhido no quarto do subsolo.
    if local_cenario == "quarto_escravo":
        $ pessoa_quarto = subsolo_buscar_personagem_md(quarto_escravo_selecionado_md)

        if pessoa_quarto is not None:
            $ retrato_quarto = subsolo_imagem_quarto_md(pessoa_quarto)

            if retrato_quarto and subsolo_personagem_adquirido_md(pessoa_quarto):
                $ sx, sy, sw, sh = subsolo_visual_personagem_md(pessoa_quarto)
                add Transform(
                    retrato_quarto,
                    xysize=(sw, sh),
                    fit="contain"
                ):
                    xpos sx
                    ypos sy

    # A rotina da mansao ja decide onde cada personagem aparece.
    for npc_id, dados_npc in NPCS_ROTINA_MD.items():

        if (
            npc_presente_md(npc_id, local_cenario)
            # Silas usa retrato maior enquanto conversa; outros NPCs
            # continuam na camada master mesmo com dialogo aberto.
            and not (npc_id == "silas" and renpy.get_screen("conversa_silas"))
        ):
            $ posicao_npc = dados_npc["posicoes"].get(local_cenario, (925, 360))

            add Transform(
                dados_npc["imagem"],
                xysize=dados_npc["tamanho"],
                fit="contain"
            ):
                xpos posicao_npc[0]
                ypos posicao_npc[1]

    # Durante a conversa com Silas, o retrato maior tambem continua
    # visivel quando H esconde a caixa de dialogo.
    if renpy.get_screen("conversa_silas"):
        add Transform(
            "images/npcs/Silas_normal_half.png",
            xysize=(620, 900),
            fit="contain"
        ):
            xpos 100
            ypos 300

    # Kaela aparece fisicamente no salao apenas durante a visita mensal.
    if local_cenario == "salao" and md_kaela_visivel_md() and not (renpy.get_screen("md_kaela_cobranca_md") or renpy.get_screen("md_kaela_conversa_md") or renpy.get_screen("md_kaela_presentes_md")):
        add Transform("images/npcs/kaela_fullbody.png", xysize=(440, 750), fit="contain"):
            xpos 1305
            ypos 275

    # Rona, Mira, Lyra e Freya ja estao desenhadas nas imagens
    # dos seus respectivos cenarios, assim como as NPCs da taverna.
    # Nao desenhar sprites extras aqui para evitar duplicacoes.
    # Os retratos grandes sao exibidos somente nas telas de conversa.
