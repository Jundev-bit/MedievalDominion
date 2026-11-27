
# ==========================================
# MEDIEVAL DOMINION - RELATORIO FINANCEIRO
# ==========================================


# ==========================================
# BOTAO SOBRE A MESA DO ESCRITORIO
# ==========================================

screen botao_relatorio_financeiro_md():

    textbutton __("Relatório Financeiro"):

        xpos 960
        ypos 620

        xanchor 0.5
        yanchor 0.5

        xsize 330
        ysize 65

        background Solid("#572131")
        hover_background Solid("#86503A")

        text_size 27
        text_color "#F4D9A0"

        text_xalign 0.5
        text_yalign 0.5

        action Show("painel_relatorio_financeiro_md")

        tooltip "Consultar as finanças da mansão"


# ==========================================
# MENU DO RELATORIO FINANCEIRO
# ==========================================

screen painel_relatorio_financeiro_md():

    modal True
    zorder 200

    default dia_relatorio = dia_atual

    $ ganhos, gastos, resultado = resumo_financeiro_md(dia_relatorio)

    $ movimentos = historico_financeiro_md.get(dia_relatorio, ())

    add Solid("#000000BB")

    frame:

        xalign 0.5
        yalign 0.5

        xsize 1500
        ysize 900

        padding (40, 30)

        background Solid("#251018F5")

        vbox:

            spacing 20

            # TITULO

            text __("RELATÓRIO FINANCEIRO"):

                xalign 0.5
                size 46
                bold True
                color "#E9C477"

            text __("Mansão Valerius"):

                xalign 0.5
                size 25
                color "#D9C7AD"


            # SELECIONAR DIA

            hbox:

                xalign 0.5
                spacing 35

                textbutton "<":

                    text_size 32
                    text_color "#E9C477"

                    sensitive dia_relatorio > 1

                    action SetScreenVariable(

                        "dia_relatorio",
                        max(1, dia_relatorio - 1)

                    )

                text "Dia {}".format(dia_relatorio):

                    yalign 0.5
                    size 32
                    color "#F4D9A0"

                textbutton ">":

                    text_size 32
                    text_color "#E9C477"

                    sensitive dia_relatorio < dia_atual

                    action SetScreenVariable(

                        "dia_relatorio",
                        min(dia_atual, dia_relatorio + 1)

                    )

                textbutton "Hoje":

                    text_size 25
                    text_color "#E9C477"

                    action SetScreenVariable(
                        "dia_relatorio", dia_atual
                    )


            # SALDO ATUAL

            text __("Saldo atual: {} ouro").format(
                formatar_ouro(ouro)
            ):

                xalign 0.5
                size 36
                bold True
                color "#E9C477"


            # ==========================================
            # RESUMO DO DIA
            # ==========================================

            hbox:

                xalign 0.5
                spacing 20

                frame:

                    xysize (450, 125)
                    background Solid("#391C26")
                    padding (20, 15)

                    vbox:

                        spacing 10
                        xalign 0.5

                        text "GANHOS DO DIA":

                            xalign 0.5
                            size 25
                            color "#F4D9A0"

                        text __("+{} ouro").format(
                            formatar_ouro(ganhos)
                        ):

                            xalign 0.5
                            size 36
                            color "#69D68B"


                frame:

                    xysize (450, 125)
                    background Solid("#391C26")
                    padding (20, 15)

                    vbox:

                        spacing 10
                        xalign 0.5

                        text "GASTOS DO DIA":

                            xalign 0.5
                            size 25
                            color "#F4D9A0"

                        text __("-{} ouro").format(
                            formatar_ouro(gastos)
                        ):

                            xalign 0.5
                            size 36
                            color "#FF6666"


                frame:

                    xysize (450, 125)
                    background Solid("#391C26")
                    padding (20, 15)

                    vbox:

                        spacing 10
                        xalign 0.5

                        text "RESULTADO DO DIA":

                            xalign 0.5
                            size 25
                            color "#F4D9A0"

                        text __("{:+,} ouro").format(
                            resultado
                        ).replace(",", "."):

                            xalign 0.5
                            size 36

                            color (
                                "#69D68B"
                                if resultado >= 0
                                else "#FF6666"
                            )


            # ==========================================
            # MOVIMENTACOES E TRABALHADORES
            # ==========================================

            hbox:

                spacing 30

                # COLUNA FINANCEIRA

                vbox:

                    xsize 880
                    spacing 15

                    text __("MOVIMENTAÇÕES FINANCEIRAS"):

                        size 28
                        color "#E9C477"

                    viewport:

                        xsize 870
                        ysize 340

                        mousewheel True
                        draggable True
                        scrollbars "vertical"

                        vbox:

                            spacing 8

                            if movimentos:

                                for origem, valor in reversed(movimentos):

                                    frame:

                                        xsize 840
                                        ysize 58

                                        padding (15, 8)

                                        background Solid("#391C26")

                                        fixed:

                                            text origem:

                                                xpos 0
                                                yalign 0.5

                                                xmaximum 570

                                                size 23
                                                color "#F4D9A0"

                                            text "{:+,}".format(
                                                valor
                                            ).replace(",", "."):

                                                xalign 1.0
                                                yalign 0.5

                                                size 25

                                                color (
                                                    "#69D68B"
                                                    if valor > 0
                                                    else "#FF6666"
                                                )

                            else:

                                text __("Nenhuma movimentação registrada neste dia."):

                                    size 24
                                    color "#D9C7AD"


                # COLUNA DOS TRABALHADORES

                vbox:

                    xsize 480
                    spacing 20

                    text "Household Upkeep: {} gold/day".format(formatar_ouro(mansao_custo_alimentacao_md())):
                        size 23
                        color "#F4D9A0"

                    if negocio_ativo_md("bebidas"):
                        text "WORKERS":

                            size 28
                            color "#E9C477"

                        frame:

                            xsize 480
                            ysize 250

                            padding (25, 25)

                            background Solid("#391C26")

                            vbox:

                                spacing 20

                                text "Moral dos trabalhadores":

                                    size 27
                                    color "#F4D9A0"

                                text "{}% - {}".format(

                                    trabalhadores_moral_md,

                                    trabalhadores_estado_moral_md()

                                ):

                                    size 32

                                    color (
                                        "#69D68B"
                                        if trabalhadores_moral_md >= 70
                                        else "#E9C477"
                                        if trabalhadores_moral_md >= 40
                                        else "#FF6666"
                                    )

                                bar:

                                    value StaticValue(
                                        trabalhadores_moral_md, 100
                                    )

                                    xsize 400
                                    ysize 20

                                    left_bar Solid("#36965A")

                                    right_bar Solid("#50303A")

                                text "Workers: {}/25 | Weekly: {}".format(

                                    trabalhadores_total_md,

                                    formatar_ouro(
                                        trabalhadores_salario_semanal_md()
                                    )

                                ):

                                    size 23
                                    color "#D9C7AD"

    textbutton __("Dívida: {} ouro").format(
            formatar_ouro(divida_saldo_md)
        ):

        xpos 260
        ypos 910

        text_size 28
        text_color "#E9C477"

        action Show("painel_divida_md")

    textbutton __("Voltar"):

        xpos 1590
        ypos 910

        text_size 30
        text_color "#E9C477"

        action Hide("painel_relatorio_financeiro_md")


    key "K_ESCAPE" action Hide("painel_relatorio_financeiro_md")
