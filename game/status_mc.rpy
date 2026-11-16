# ==========================================
# MEDIEVAL DOMINION - ATRIBUTOS DE ALARIC
# ==========================================

# VIDA
default vida_alaric = 100
default vida_max_alaric = 100

# MANA
default mana_alaric = 50
default mana_max_alaric = 50

# COMBATE
default ataque_base_alaric = 10
default defesa_base_alaric = 5


# ==========================================
# TELA DE STATUS
# ==========================================

screen status_alaric():

    modal True
    zorder 200

    # Fundo escuro
    add ("#000000DD")

    # Interface centralizada
    fixed:
        xsize 1820
        ysize 832
        xalign 0.5
        yalign 0.5

        # IMAGEM PRINCIPAL
        add "images/ui/menu/status_mc.jpg" xysize (1820, 832)

        # ======================================
        # ESQUERDA - SLOTS DE EQUIPAMENTOS
        # ======================================

        # ELMO
        button:
            xpos 421
            ypos 198
            xsize 125
            ysize 125
            background None
            hover_background Solid("#FFFFFF12")
            action Show("janela_equipamentos_mc", tipo="elmo")

        # ESCUDO
        button:
            xpos 220
            ypos 334
            xsize 130
            ysize 130
            background None
            hover_background Solid("#FFFFFF12")
            action Show("janela_equipamentos_mc", tipo="escudo")

        # Verifica qual arma está equipada
        $ arma_equipada_mc = equipamentos_equipados.get("arma")

        if arma_equipada_mc:

            # Busca as informações da arma
            $ dados_arma_mc = CATALOGO_EQUIPAMENTOS.get(arma_equipada_mc)

            # Mostra a imagem da arma dentro do slot
            if dados_arma_mc and dados_arma_mc.get("imagem"):

                add Transform(
                    dados_arma_mc["imagem"],
                    xysize=(104, 104),
                    fit="contain"
                ):
                    xpos 628
                    ypos 347

        # Área clicável do slot
        button:
            xpos 615
            ypos 334
            xsize 130
            ysize 130
            background None
            hover_background Solid("#FFFFFF12")

            action Show("janela_equipamentos_mc", tipo="arma")


        # PEITORAL
        button:
            xpos 420
            ypos 376
            xsize 130
            ysize 130
            background None
            hover_background Solid("#FFFFFF12")
            action Show("janela_equipamentos_mc", tipo="peitoral")

        # LUVAS - LADO ESQUERDO
        button:
            xpos 235
            ypos 485
            xsize 125
            ysize 125
            background None
            hover_background Solid("#FFFFFF12")
            action Show("janela_equipamentos_mc", tipo="luvas")

        # LUVAS - LADO DIREITO
        button:
            xpos 606
            ypos 485
            xsize 125
            ysize 125
            background None
            hover_background Solid("#FFFFFF12")
            action Show("janela_equipamentos_mc", tipo="luvas")

        # BOTAS
        button:
            xpos 425
            ypos 605
            xsize 125
            ysize 125
            background None
            hover_background Solid("#FFFFFF12")
            action Show("janela_equipamentos_mc", tipo="botas")

        # ======================================
        # DIREITA - ATRIBUTOS DINAMICOS
        # ======================================

        # VIDA
        text "{}/{}".format(vida_alaric, vida_max_alaric):
            xpos 1480
            ypos 242
            xsize 240
            text_align 1.0
            size 29
            color "#FFFFFF"

        # MANA
        text "{}/{}".format(mana_alaric, mana_max_alaric):
            xpos 1480
            ypos 340
            xsize 240
            text_align 1.0
            size 29
            color "#FFFFFF"

        # ATAQUE
        text str(ataque_base_alaric):
            xpos 1500
            ypos 448
            xsize 220
            text_align 1.0
            size 29
            color "#FFFFFF"

        # DEFESA
        text str(defesa_base_alaric):
            xpos 1500
            ypos 522
            xsize 220
            text_align 1.0
            size 29
            color "#FFFFFF"

        # ======================================
        # BOTAO ARVORE DE HABILIDADES
        # ======================================

        button:
            xpos 944
            ypos 606
            xsize 786
            ysize 88

            background None
            hover_background Solid("#FFFFFF10")

            action Show("arvore_habilidades_alaric")

        # ======================================
        # BOTAO VOLTAR
        # ======================================

        button:
            xpos 1550
            ypos 720
            xsize 190
            ysize 60

            background None
            hover_background Solid("#FFFFFF10")

            action Hide("status_alaric")

    # ESC fecha a tela
    key "K_ESCAPE" action Hide("status_alaric")

screen arvore_habilidades_alaric():

    modal True
    zorder 220

    add Solid("#000000CC")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 900
        ysize 650
        background Solid("#251018F0")
        padding (30, 30)

        vbox:
            spacing 20

            text "ÁRVORE DE HABILIDADES":
                size 40
                color "#E9C477"
                bold True
                xalign 0.5

            text "Base da árvore de habilidades.":
                size 26
                color "#FFFFFF"
                xalign 0.5

            text "Ainda vamos construir esse sistema.":
                size 22
                color "#D8D8D8"
                xalign 0.5

            textbutton "Voltar":
                xalign 0.5
                text_size 28
                action Hide("arvore_habilidades_alaric")

    key "K_ESCAPE" action Hide("arvore_habilidades_alaric")
