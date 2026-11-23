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

    # Quatro NPCs do mundo aberto; o retrato aparece na camada master.
    if local_cenario in ("taverna", "casa_aristocrata"):
        for npc_id, dados in MD_HIGHBRIDGE_NPCS.items():
            if dados["local"] == local_cenario:
                $ retrato_highbridge = md_highbridge_retrato(npc_id)
                if retrato_highbridge:
                    add Transform(
                        retrato_highbridge,
                        xysize=(dados["w"], dados["h"]),
                        fit="contain"
                    ):
                        xpos dados["x"]
                        ypos dados["y"]

    # Mira na loja: a imagem fica na camada master e nao some com H.
    # O botao de clique fica separado em md_mira_loja_personagem_global.
    if local_cenario in ("loja_mercadorias", "loja_mercadoria"):
        if renpy.loadable("images/npcs/mira_normal.jpg"):
            add Transform(
                "images/npcs/mira_normal.jpg",
                xysize=(550, 730),
                fit="contain"
            ):
                xpos 1040
                ypos 300

    # Comerciantes: a arte real JPG fica na camada master para que
    # permaneça visivel quando H oculta menus e controles.
    if local_cenario in ("loja_pocoes", "ferreiro_cidade"):
        $ comerciante_id = "lyra" if local_cenario == "loja_pocoes" else "freya"
        $ retrato_comerciante = md_retrato_loja_especializada(comerciante_id)
        if retrato_comerciante:
            add Transform(
                retrato_comerciante,
                xysize=(550, 730),
                fit="contain"
            ):
                xpos 1040
                ypos 300
