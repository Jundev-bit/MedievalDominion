
# ==========================================
# MEDIEVAL DOMINION - ACOES DA SILAS
# ==========================================

init python:

    CATEGORIAS_ACOES_SILAS = {

        "intimo": {
            "nome": "Íntimo",
            "coracoes": 2,
            "acoes": (
                "Beijo",
                "Apertar peito",
                "Apertar bunda"
            )
        },

        "servicos": {
            "nome": "Serviços",
            "coracoes": 3,
            "acoes": (
                "Blowjob",
                "Boobjob",
                "Feetjob"
            )
        },

        "sexo": {
            "nome": "Sexo",
            "coracoes": 4,
            "acoes": (
                "Missionary",
                "Doggy Style",
                "Cowgirl",
                "Standing",
                "Mating Press"
            )
        }
    }


    def testar_acao_silas(categoria_id, nome_acao):

        dados = CATEGORIAS_ACOES_SILAS.get(
            categoria_id
        )

        # Valida a categoria e a acao.
        if dados is None:
            return

        if nome_acao not in dados["acoes"]:
            return

        # Acoes exclusivas do Master Room.
        if (
            renpy.store.comodo_atual != "master_room"
            or not renpy.get_screen("conversa_silas")
        ):
            renpy.notify(
                "Chame Silas ao Master Room primeiro."
            )
            return

        # Confere os coracoes novamente.
        if renpy.store.silas_coracoes < dados["coracoes"]:

            renpy.notify(
                "Esta ação requer {} corações.".format(
                    dados["coracoes"]
                )
            )
            return

        # Apenas para testar o funcionamento.
        renpy.notify(
            "Ação selecionada: {}.".format(
                nome_acao
            )
        )


# ==========================================
# MENU DE ACOES DA SILAS
# ==========================================

screen painel_acoes_silas():

    modal True
    zorder 220

    default categoria_atual = None

    add Solid("#000000BB")

    frame:
        xalign 0.5
        yalign 0.5

        xsize 930

        background Solid("#251018F5")
        padding (40, 35)

        vbox:
            spacing 20

            text "AÇÕES - SILAS KAEDE":
                size 40
                bold True
                color "#E9C477"
                xalign 0.5

            if categoria_atual is None:

                text "Escolha uma categoria:":
                    size 27
                    color "#FFFFFF"
                    xalign 0.5

                for categoria_id in (
                    "intimo",
                    "servicos",
                    "sexo"
                ):

                    $ dados = CATEGORIAS_ACOES_SILAS[categoria_id]

                    textbutton "{} ({} corações)".format(
                        dados["nome"],
                        dados["coracoes"]
                    ):
                        xalign 0.5
                        text_size 30
                        text_color "#E9C477"

                        action If(
                            silas_coracoes >= dados["coracoes"],
                            SetScreenVariable(
                                "categoria_atual",
                                categoria_id
                            ),
                            Notify(
                                "Requer {} corações com Silas.".format(
                                    dados["coracoes"]
                                )
                            )
                        )

            else:

                $ dados = CATEGORIAS_ACOES_SILAS[categoria_atual]

                text dados["nome"]:
                    size 32
                    color "#E9C477"
                    xalign 0.5

                for nome_acao in dados["acoes"]:

                    textbutton nome_acao:
                        xalign 0.5
                        text_size 28
                        text_color "#FFFFFF"

                        action Function(
                            testar_acao_silas,
                            categoria_atual,
                            nome_acao
                        )

                textbutton "Voltar às categorias":
                    xalign 0.5
                    text_size 26

                    action SetScreenVariable(
                        "categoria_atual",
                        None
                    )

                textbutton "Fechar":
                    xalign 0.5
                    text_size 27
                    action Hide("painel_acoes_silas")

    
    # ==========================================
    # BOTAO VOLTAR - SEMPRE VISIVEL
    # ==========================================

    textbutton "Voltar":
        xpos 1550
        ypos 100

        text_size 32
        text_color "#F4D9A0"

        action If(
            categoria_atual is None,
            Hide("painel_acoes_silas"),
            SetScreenVariable("categoria_atual", None)
        )

    # A tecla ESC tambem funciona como Voltar.
    key "K_ESCAPE" action If(
        categoria_atual is None,
        Hide("painel_acoes_silas"),
        SetScreenVariable("categoria_atual", None)
    )

