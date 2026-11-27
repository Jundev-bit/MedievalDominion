
# ==========================================
# MEDIEVAL DOMINION - SISTEMA DE DIVIDA
# ==========================================

default divida_saldo_md = 1000000

default divida_pago_mes_md = 0

default divida_atrasos_md = 0

default divida_proximo_vencimento_md = None

default divida_historico_md = []

default divida_ultimo_resultado_md = ""


init python:

    DIVIDA_MINIMO_BASE_MD = 10000

    DIVIDA_JUROS_MD = 5

    DIVIDA_AUMENTO_ATRASO_MD = 5000

    DIVIDA_PERIODO_MD = 30


    # INICIAR CALENDARIO DE COBRANCA

    def divida_inicializar_md(dia=None):

        global divida_proximo_vencimento_md

        if divida_proximo_vencimento_md is not None:
            return

        if dia is None:
            dia = dia_atual

        renpy.retain_after_load()

        divida_proximo_vencimento_md = (
            dia + DIVIDA_PERIODO_MD
        )


    # CALCULAR PAGAMENTO MINIMO

    def divida_minimo_md():

        minimo = (

            DIVIDA_MINIMO_BASE_MD

            + divida_atrasos_md
            * DIVIDA_AUMENTO_ATRASO_MD

        )

        return min(
            minimo,
            divida_saldo_md + divida_pago_mes_md
        )


    # QUANTO FALTA PAGAR NESTE MES

    def divida_falta_pagar_md():

        return max(

            0,

            min(
                divida_saldo_md,
                divida_minimo_md() - divida_pago_mes_md
            )

        )


    # REALIZAR PAGAMENTO

    def divida_pagar_md(valor):

        global divida_saldo_md
        global divida_pago_mes_md

        if divida_saldo_md <= 0:
            return False

        valor = min(int(valor), divida_saldo_md)

        if valor <= 0:
            return False

        if ouro < valor:

            renpy.notify("Ouro insuficiente.")

            return False

        renpy.retain_after_load()

        if not gastar_ouro(
            valor,
            "Pagamento da dívida"
        ):
            return False

        divida_saldo_md -= valor

        divida_pago_mes_md += valor

        # Bonus de Kaela somente para a mensalidade paga antes da visita.
        md_kaela_pagamento_antecipado_md()

        divida_historico_md.append(

            (dia_atual, "Pagamento", -valor)

        )

        if divida_saldo_md == 0:

            renpy.notify(
                "Parabéns! A dívida Valerius foi quitada."
            )

        else:

            renpy.notify(
                "Pagamento realizado: {} ouro.".format(
                    formatar_ouro(valor)
                )
            )

        renpy.restart_interaction()

        return True


    # PROCESSAR VENCIMENTOS MENSAIS

    def divida_processar_dias_md(dia_anterior, novo_dia):

        global divida_saldo_md
        global divida_pago_mes_md
        global divida_atrasos_md
        global divida_proximo_vencimento_md
        global divida_ultimo_resultado_md

        divida_inicializar_md(dia_anterior)

        if divida_saldo_md <= 0:
            return

        houve_fechamento = False

        while (
            divida_saldo_md > 0

            and novo_dia >= divida_proximo_vencimento_md
        ):

            renpy.retain_after_load()

            vencimento = divida_proximo_vencimento_md

            minimo = divida_minimo_md()

            # PAGAMENTO MENSAL CUMPRIDO

            if divida_pago_mes_md >= minimo:

                divida_atrasos_md = 0

                divida_ultimo_resultado_md = (
                    "Pagamento mensal cumprido. Nenhum juro aplicado."
                )

                divida_historico_md.append(

                    (vencimento, "Mensalidade cumprida", 0)

                )

            # PAGAMENTO INSUFICIENTE

            else:

                juros = (

                    divida_saldo_md
                    * DIVIDA_JUROS_MD + 99

                ) // 100

                divida_saldo_md += juros

                divida_atrasos_md += 1

                divida_historico_md.append(

                    (vencimento, "Juros por atraso", juros)

                )

                divida_ultimo_resultado_md = (

                    "Pagamento insuficiente. "
                    "{} ouro de juros foram adicionados."

                ).format(formatar_ouro(juros))

            # INICIAR NOVO MES

            divida_pago_mes_md = 0

            divida_proximo_vencimento_md += DIVIDA_PERIODO_MD

            houve_fechamento = True

        if houve_fechamento:

            renpy.notify(divida_ultimo_resultado_md)

            renpy.restart_interaction()

# ==========================================
# MENU DA DIVIDA
# ==========================================

screen painel_divida_md():

    modal True
    zorder 230

    $ minimo = divida_minimo_md()
    $ falta = divida_falta_pagar_md()

    $ progresso = min(
        100,
        divida_pago_mes_md * 100.0 / max(1, minimo)
    )

    add Solid("#000000BB")

    frame:

        xalign 0.5
        yalign 0.5

        xsize 1200

        padding (40, 30)

        background Solid("#251018F5")

        vbox:

            spacing 14

            text __("DÍVIDA VALERIUS"):

                xalign 0.5
                size 44
                color "#E9C477"

            text "Sindicato da Moeda Sangrenta":

                xalign 0.5
                size 25
                color "#D9C7AD"

            text __("Dívida restante: {} ouro").format(
                formatar_ouro(divida_saldo_md)
            ):

                xalign 0.5
                size 38
                color "#E9C477"

            text __("Ouro disponível: {}").format(formatar_ouro(ouro)):

                size 27

            if divida_saldo_md > 0:

                text __("Pagamento mínimo: {}").format(formatar_ouro(minimo)):

                    size 27

                text __("Pago neste mês: {}").format(
                    formatar_ouro(divida_pago_mes_md)
                ):

                    size 27
                    color "#69D68B"

                text "Falta pagar: {}".format(formatar_ouro(falta)):

                    size 27

                    color (
                        "#FF6666"
                        if falta > 0
                        else "#69D68B"
                    )

                bar:

                    value StaticValue(progresso, 100)

                    xsize 1100
                    ysize 25

                    left_bar Solid("#36965A")
                    right_bar Solid("#4A2930")

                text __("Próximo vencimento: Dia {}").format(
                    divida_proximo_vencimento_md
                    if divida_proximo_vencimento_md is not None
                    else dia_atual + DIVIDA_PERIODO_MD
                ):

                    size 27

                text "Atrasos consecutivos: {} | Juros: {}%".format(
                    divida_atrasos_md,
                    DIVIDA_JUROS_MD
                ):

                    size 25

                hbox:

                    xalign 0.5
                    spacing 35

                    for valor in (1000, 5000, 10000):

                        $ pagamento = min(valor, divida_saldo_md)

                        textbutton formatar_ouro(pagamento):

                            text_size 30

                            sensitive ouro >= pagamento

                            action Function(
                                divida_pagar_md,
                                pagamento
                            )

                hbox:

                    xalign 0.5
                    spacing 25

                    textbutton __("Completar pagamento mínimo"):

                        text_size 25

                        sensitive falta > 0 and ouro >= falta

                        action Function(
                            divida_pagar_md, falta
                        )

                    textbutton __("Quitar dívida"):

                        text_size 25

                        sensitive ouro >= divida_saldo_md

                        action Function(
                            divida_pagar_md,
                            divida_saldo_md
                        )

            else:

                text __("DÍVIDA QUITADA"):

                    xalign 0.5

                    size 36
                    color "#69D68B"

            if divida_ultimo_resultado_md:

                text divida_ultimo_resultado_md:

                    size 23
                    color "#D9C7AD"

            text __("HISTÓRICO DA DÍVIDA"):

                size 26
                color "#E9C477"

            viewport:

                xsize 1100
                ysize 130

                mousewheel True
                draggable True

                vbox:

                    spacing 8

                    for dia, origem, valor in reversed(
                        divida_historico_md
                    ):

                        text "Dia {} - {}: {}".format(

                            dia,

                            origem,

                            formatar_ouro(abs(valor))

                        ):

                            size 23
                            color "#F4D9A0"

            textbutton __("Voltar"):

                xalign 0.5

                text_size 28

                action Hide("painel_divida_md")

    key "K_ESCAPE" action Hide("painel_divida_md")

