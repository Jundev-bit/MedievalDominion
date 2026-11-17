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

        # ==========================================
        # SLOTS DE EQUIPAMENTOS
        # ==========================================

        # ELMO
        use slot_equipamento_mc("elmo", 421, 198, 125)

        # ESCUDO
        use slot_equipamento_mc("escudo", 220, 334, 130)

        # ARMA
        use slot_equipamento_mc("arma", 615, 334, 130)

        # PEITORAL
        use slot_equipamento_mc("peitoral", 420, 376, 130)

        # LUVAS - ESQUERDA
        use slot_equipamento_mc("luvas", 235, 485, 125)

        # LUVAS - DIREITA
        use slot_equipamento_mc("luvas", 606, 485, 125)

        # BOTAS
        use slot_equipamento_mc("botas", 425, 605, 125)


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

        # ==========================================
        # BARRA DINAMICA DE VIDA
        # ==========================================

        bar:
            value AnimatedValue(
                value=max(0, min(vida_alaric, vida_max_alaric)),
                range=max(1, vida_max_alaric),
                delay=0.5
            )

            xpos 952
            ypos 302
            xsize 772
            ysize 16

            left_bar Solid("#C82E39")
            right_bar Solid("#00000000")

            left_gutter 0
            right_gutter 0

            thumb None
            thumb_shadow None

        # ==========================================
        # BARRA DINAMICA DE MANA
        # ==========================================

        bar:
            value AnimatedValue(
                value=max(0, min(mana_alaric, mana_max_alaric)),
                range=max(1, mana_max_alaric),
                delay=0.5
            )

            xpos 952
            ypos 399
            xsize 772
            ysize 16

            left_bar Solid("#347ED8")
            right_bar Solid("#00000000")

            left_gutter 0
            right_gutter 0

            thumb None
            thumb_shadow None

        # ATAQUE
        text str(calcular_ataque_total_alaric()):
            xpos 1500
            ypos 448
            xsize 220
            text_align 1.0
            size 29
            color "#FFFFFF"

        # DEFESA
        text str(calcular_defesa_total_alaric()):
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

# ==========================================
# SLOT DINAMICO DE EQUIPAMENTOS
# ==========================================

screen slot_equipamento_mc(tipo, x, y, tamanho):

    $ equipado = equipamentos_equipados.get(tipo)

    $ dados = CATALOGO_EQUIPAMENTOS.get(equipado, {})

    $ icone_padrao = "images/ui/hud/slot_{}.png".format(tipo)

    button:

        xpos x
        ypos y

        xsize tamanho
        ysize tamanho

        padding (0, 0)

        background None
        hover_background Solid("#FFFFFF12")

        action Show("janela_equipamentos_mc", tipo=tipo)

        fixed:

            xsize tamanho
            ysize tamanho

            # SLOT OCUPADO
            if equipado:

                if dados.get("imagem"):

                    add Transform(
                        dados["imagem"],
                        xysize=(100, 100),
                        fit="contain"
                    ):
                        xalign 0.5
                        yalign 0.5

                else:

                    text dados.get("nome", "Equipado"):
                        size 16
                        xalign 0.5
                        yalign 0.5
                        text_align 0.5
                        color "#F4D28A"

            # SLOT VAZIO
            else:

                if renpy.loadable(icone_padrao):

                    add Transform(
                        icone_padrao,
                        xysize=(78, 78),
                        fit="contain"
                    ):
                        xalign 0.5
                        yalign 0.5

                else:

                    text NOMES_SLOTS.get(tipo, tipo):
                        size 18
                        color "#F4D28A"
                        xalign 0.5
                        yalign 0.5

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
