# ==========================================
# MEDIEVAL DOMINION - ACESSO AO BANHEIRO
# ==========================================

init python:

    MD_BANHEIRO_CORACOES_MIN_MD = 2

    # IDENTIFICAR QUEM ESTA UTILIZANDO O BANHEIRO
    def banheiro_ocupantes_md():

        return tuple(
            npc_id for npc_id in NPCS_ROTINA_MD
            if npc_local_atual_md(npc_id) == "banheiro"
        )


    # CONSULTAR CORACOES DA PERSONAGEM
    def banheiro_coracoes_md(npc_id):

        dados = NPCS_ROTINA_MD[npc_id]

        variavel = dados.get(
            "variavel_coracoes", npc_id + "_coracoes"
        )

        return getattr(renpy.store, variavel, 0)


    # TODAS AS OCUPANTES DEVEM TER 2 CORACOES OU MAIS
    def banheiro_pode_entrar_md():

        return all(
            banheiro_coracoes_md(npc_id) >= MD_BANHEIRO_CORACOES_MIN_MD
            for npc_id in banheiro_ocupantes_md()
        )


    # SOLICITAR ACESSO ANTES DE DESCONTAR TEMPO
    def solicitar_entrada_banheiro_md():

        if not banheiro_ocupantes_md():

            trocar_comodo_10min("banheiro", banheiro_confirmado=True)
            return

        renpy.show_screen("painel_confirmar_banheiro_md")
        renpy.restart_interaction()


    # VALIDAR NOVAMENTE AO CONFIRMAR
    def confirmar_entrada_banheiro_md():

        if not banheiro_pode_entrar_md():
            return

        renpy.hide_screen("painel_confirmar_banheiro_md")

        trocar_comodo_10min("banheiro", banheiro_confirmado=True)


# ==========================================
# CONFIRMACAO DE ENTRADA NO BANHEIRO
# ==========================================

screen painel_confirmar_banheiro_md():

    modal True
    zorder 200

    $ pode_entrar = banheiro_pode_entrar_md()

    add Solid("#000000BB")

    frame:

        xalign 0.5
        yalign 0.5

        xsize 800
        padding (45, 35)

        background Solid("#251018F5")

        vbox:

            xfill True
            spacing 25

            text "BANHEIRO":

                xalign 0.5
                size 42
                bold True
                color "#E9C477"

            text __("Tem alguém utilizando o banheiro. Gostaria de entrar?"):

                xalign 0.5
                text_align 0.5
                xmaximum 700
                size 28
                color "#F4D9A0"

            hbox:

                xalign 0.5
                spacing 35

                textbutton "Sim":

                    xsize 180
                    ysize 65
                    background Solid("#672A39")
                    hover_background Solid("#86503A")
                    insensitive_background Solid("#393033")
                    text_xalign 0.5
                    text_yalign 0.5
                    text_size 30
                    text_color "#F4D9A0"
                    text_insensitive_color "#918580"

                    sensitive pode_entrar
                    action Function(confirmar_entrada_banheiro_md)

                textbutton __("Não"):

                    xsize 180
                    ysize 65
                    background Solid("#672A39")
                    hover_background Solid("#86503A")
                    text_xalign 0.5
                    text_yalign 0.5
                    text_size 30
                    text_color "#F4D9A0"

                    action Hide("painel_confirmar_banheiro_md")

            if not pode_entrar:

                text __("Necessário: 2 corações."):

                    xalign 0.5
                    size 23
                    color "#D9C7AD"

    key "K_ESCAPE" action Hide("painel_confirmar_banheiro_md")
