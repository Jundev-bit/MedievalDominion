# ==========================================
# MEDIEVAL DOMINION - SISTEMA DE ALQUIMIA
# ==========================================

# BOTAO SOBRE O CALDEIRAO

screen botao_alquimia_md():

    button:

        xpos 1000
        ypos 610

        xanchor 0.5
        yanchor 0.5

        xsize 260
        ysize 70

        background None

        action Show("painel_alquimia_md")

        fixed:

            xsize 260
            ysize 70

            add Transform(
                "images/ui/hud/painel_viagem.png",
                xysize=(260, 70)
            )

            text "Criar Poções":

                xalign 0.5
                yalign 0.5

                size 26
                bold True
                color "#F4D9A0"

        tooltip "Abrir Alquimia"


# ==========================================
# MENU PRINCIPAL DE ALQUIMIA
# ==========================================

screen painel_alquimia_md():

    modal True
    zorder 200

    add Solid("#000000BB")

    add Transform(
        "images/ui/menu/menu_alquimia.png",
        xysize=(1600, 900),
        fit="contain"
    ):

        xalign 0.5
        yalign 0.5

        # BOTAO DE CRIAR POCAO
    button:

        xpos 930
        ypos 598

        xsize 480
        ysize 84

        background None
        hover_background Solid("#FFD70022")

        action Notify("Botão de criação funcionando!")

        tooltip "Criar poção"    

    textbutton "Voltar":

        xpos 1700
        ypos 950

        text_size 30
        text_color "#E9C477"

        action Hide("painel_alquimia_md")

    
    key "K_ESCAPE" action Hide("painel_alquimia_md")


# ==========================================
# MEDIEVAL DOMINION - SISTEMA DE FORJA
# ==========================================

# BOTAO DE ACESSO A FORJA

screen botao_blacksmith_md():

    button:

        xpos 1000
        ypos 610

        xanchor 0.5
        yanchor 0.5

        xsize 260
        ysize 70

        background None

        action Show("painel_blacksmith_md")

        fixed:

            xsize 260
            ysize 70

            add Transform(
                "images/ui/hud/painel_viagem.png",
                xysize=(260, 70)
            )

            text "Forjar Itens":

                xalign 0.5
                yalign 0.5

                size 26
                bold True
                color "#F4D9A0"

        tooltip "Abrir Forja"
        
# ==========================================
# MENU PRINCIPAL DA FORJA
# ==========================================

screen painel_blacksmith_md():

    modal True
    zorder 200

    default mensagem_forja = ""

    add Solid("#000000BB")

    add Transform(
        "images/ui/menu/menu_smith.png",
        xysize=(1600, 900),
        fit="contain"
    ):

        xalign 0.5
        yalign 0.5


    # BOTAO DE FORJAR ITEM

    button:

        xpos 685
        ypos 600

        xsize 540
        ysize 105

        background None
        hover_background Solid("#FFD70033")

        action SetScreenVariable(
            "mensagem_forja",
            "Botão de forja funcionando!"
        )

        tooltip "Forjar item"


    # MENSAGEM DE CONFIRMACAO

    if mensagem_forja:

        frame:

            xalign 0.5
            ypos 30

            padding (30, 15)

            background Solid("#251018EE")

            text mensagem_forja:

                size 28
                bold True
                color "#F4D9A0"


    # FECHAR MENU

    textbutton "Voltar":

        xpos 1700
        ypos 950

        text_size 30
        text_color "#E9C477"

        action Hide("painel_blacksmith_md")

    key "K_ESCAPE" action Hide("painel_blacksmith_md")