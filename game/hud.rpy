# =========================================
# MEDIEVAL DOMINION - HUD PRINCIPAL
# =========================================

# A HUD começa bloqueada durante a introdução.
default hud_desbloqueada = False

init python:
    if "hud_fixo" not in config.overlay_screens:
        config.overlay_screens.append("hud_fixo")


# MENU FIXO DOS CENARIOS
screen hud_fixo():

    zorder 20

    # Esconde os icones durante dialogos,
    # escolhas e outras telas abertas.
    if hud_desbloqueada and not (
        renpy.get_screen("say")
        or renpy.get_screen("choice")
        or renpy.get_screen("main_menu")
        or renpy.get_screen("status_personagens")
        or renpy.get_screen("inventario_hud")
        or renpy.get_screen("hud_em_desenvolvimento")
        or renpy.get_screen("conversa_silas")
        or renpy.get_screen("md_conversa_morador_md")
        or renpy.get_screen("md_vespera_intro_md")
        or renpy.get_screen("md_tutorial_sala_md")
    ):

        # PAINEL DE HORA< DIA E DINHEIRO
        fixed:
            xpos 35
            ypos -15
            xsize 600
            ysize 200

            add "images/ui/hud/painel_atributos.png":
                xysize (600, 200)

            # Horário americano
            text "[horario_formatado()]":
                xpos 115
                ypos 87
                size 25
                color "#F4D9A0"

            # Dia do mês, de 1 a 31.
            text str(calendario_dia_md()):
                xpos 315
                ypos 87
                size 25
                color "#F4D9A0"

            # Quantidade de moedas
            text formatar_ouro(ouro):
                xpos 445
                ypos 87
                size 25
                color "#F4D9A0"

        # BOTAO DE AVANCAR PERIODO
        if renpy.get_screen("exploracao_salao"):
            use botao_avancar_periodo_md

        hbox:
            xalign 0.95
            ypos 45
            spacing 15

            if renpy.get_screen("exploracao_salao") and not md_combate_diario_md:
                $ icone_mapa = "images/ui/hud/map_icon.png"
                $ nome_mapa = reputacao_texto_md("Mapa do mundo", "World Map")
                imagebutton:
                    idle Transform(icone_mapa, xysize=(85, 85), fit="contain")
                    hover Transform(icone_mapa, xysize=(85, 85), fit="contain", matrixcolor=BrightnessMatrix(0.12))
                    insensitive Transform(icone_mapa, xysize=(85, 85), fit="contain", alpha=0.55)
                    xysize (85, 85)
                    sensitive comodo_atual != "mapa_mundo"
                    action Function(trocar_comodo_10min, "mapa_mundo")
                    tooltip nome_mapa
                    alt nome_mapa

            # QUESTS
            imagebutton:
                idle Transform("images/ui/hud/quest.jpg", xysize=(85, 85))
                xysize (85, 85)
                action Show("quest_log_mc") or renpy.get_screen("quest_log_mc")
                tooltip _("Missões")

            # INVENTÁRIO
            fixed:
                xsize 85
                ysize 85

                imagebutton:
                    idle Transform(
                        "images/ui/hud/inventario.jpg",
                        xysize=(100, 100)
                    )
                    xpos -7
                    ypos -7
                    action Show("inventario_hud")
                    tooltip _("Inventário")

            # STATUS DO JOGADOR
            imagebutton:
                idle Transform("images/ui/hud/status.jpg", xysize=(85, 85))
                xysize (85, 85)
                action Show("status_alaric")
                tooltip "Status"

            # RELACIONAMENTOS
            imagebutton:
                idle Transform("images/ui/hud/relacionamento.jpg", xysize=(85, 85))
                xysize (85, 85)
                action Show("status_personagens", via_hud=True)
                tooltip "Relacionamentos"

# =========================================
# TELA DO INVENTARIO
# =========================================

screen inventario_hud():

    modal True
    zorder 200

    default item_selecionado = None
    default pagina_inventario = 0

    # Fundo escurecido
    add Solid("#000000BB")

    # Interface central do inventario
    fixed:
        xalign 0.5
        yalign 0.5
        xsize 700
        ysize 955

        add ("images/ui/inventory/inventario_base_eng.png" if _preferences.language == "english" else "images/ui/inventory/inventario_base.png"):
            xysize (700, 955)

        # POSICOES INDIVIDUAIS DOS 12 SLOTS
        $ posicoes_slots = [
            (128, 150),  # 1 - Erva Vermelha
            (240, 150),  # 2 - Erva Azul
            (350, 150),  # 3 - Erva Verde
            (450, 150),  # 4 - Ferro

            (125, 260),  # 5 - Cobre
            (240, 260),  # 6 - Bronze
            (350, 260),  # 7 - Rosa
            (460, 260),  # 8 - Chocolate

            (130, 370),  # 9  - Buque
            (240, 385),  # 10 - Vazio
            (365, 385),  # 11 - Vazio
            (490, 385),  # 12 - Vazio
        ]

        # PAGINACAO: NO MAXIMO 12 TIPOS DE ITENS POR PAGINA
        $ itens_visiveis = [item_id for item_id in ITENS_INVENTARIO if inventario_quantidades.get(item_id, 0) > 0]
        $ ultima_pagina = max(0, (len(itens_visiveis) - 1) // 12)
        $ pagina_atual = min(max(0, pagina_inventario), ultima_pagina)
        $ inicio = pagina_atual * 12
        $ itens_pagina = itens_visiveis[inicio:inicio + 12]

        if ultima_pagina > 0:

            hbox:
                xpos 130
                ypos 510
                spacing 30

                textbutton "<":
                    sensitive pagina_atual > 0
                    action [
                        SetScreenVariable("pagina_inventario", pagina_atual - 1),
                        SetScreenVariable("item_selecionado", None)
                    ]

                text "{}/{}".format(pagina_atual + 1, ultima_pagina + 1):
                    yalign 0.5
                    size 24
                    color "#40261D"

                textbutton ">":
                    sensitive pagina_atual < ultima_pagina
                    action [
                        SetScreenVariable("pagina_inventario", pagina_atual + 1),
                        SetScreenVariable("item_selecionado", None)
                    ]

        for indice, item_id in enumerate(itens_pagina):

            $ quantidade = inventario_quantidades.get(item_id, 0)

            button:
                xpos posicoes_slots[indice][0]
                ypos posicoes_slots[indice][1]

                xsize 110
                ysize 110

                background None

                action SetScreenVariable("item_selecionado", item_id)

                if quantidade > 0:

                    # ICONE CENTRALIZADO
                    add Transform(
                        IMAGENS_ITENS[item_id],
                        xysize=(82, 82),
                        fit="contain"
                    ):
                        xalign 0.5
                        yalign 0.5

                    # QUANTIDADE NO CANTO INFERIOR DIREITO
                    text str(quantidade):
                        xpos 75
                        ypos 79
                        xsize 30
                        text_align 1.0
                        size 20
                        bold True
                        color "#FFFFFF"
                        outlines [(2, "#000000", 0, 0)]

        # =====================================
        # MEIO - DESCRICAO DO ITEM
        # =====================================

        if item_selecionado in itens_pagina:

            $ item = ITENS_INVENTARIO[item_selecionado]

            text __(item["descricao"]):
                xpos 130
                ypos 635
                xsize 475
                size 21
                color "#40261D"

            # =================================
            # INFERIOR - UTILIDADE DO ITEM
            # =================================

            text __(item["utilidade"]):
                xpos 130
                ypos 770
                xsize 475
                size 21
                color "#40261D"

        else:

            text __("Selecione um item para consultar sua descricao."):
                xpos 130
                ypos 635
                xsize 475
                size 21
                color "#40261D"

            text __("A utilidade do item aparecera aqui."):
                xpos 130
                ypos 770
                xsize 475
                size 21
                color "#40261D"

    # Fechar inventario
    textbutton __("Voltar"):
        xpos 1570
        ypos 950
        text_size 32
        action Hide("inventario_hud")

    key "K_ESCAPE" action Hide("inventario_hud")

# =========================================
# TELAS AINDA NAO IMPLEMENTADAS
# =========================================

screen hud_em_desenvolvimento(titulo):

    modal True
    zorder 200

    add Solid("#000000BB")

    frame:
        xalign 0.5
        yalign 0.5
        padding (45, 35)

        vbox:
            spacing 20

            text titulo:
                size 44
                color "#F4D9A0"

            text "Sistema em desenvolvimento.":
                size 30

            textbutton __("Voltar"):
                action Hide("hud_em_desenvolvimento")

    key "K_ESCAPE" action Hide("hud_em_desenvolvimento")
