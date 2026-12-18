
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

    DIVIDA_MINIMO_BASE_MD = 30000

    DIVIDA_JUROS_MD = 15

    DIVIDA_AUMENTO_ATRASO_MD = 4500 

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
                __("Pagamento realizado: {} ouro.").format(
                    formatar_ouro(valor)
                )
            )

        renpy.restart_interaction()

        return True


    def divida_resultado_texto_md():
        resultado = divida_ultimo_resultado_md
        prefixo = "Pagamento insuficiente. "
        sufixo = " ouro de juros foram adicionados."
        if resultado.startswith(prefixo) and resultado.endswith(sufixo):
            juros = resultado[len(prefixo):-len(sufixo)]
            return __("Pagamento insuficiente. {} ouro de juros foram adicionados.").format(juros)
        return __(resultado)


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

            renpy.notify(divida_resultado_texto_md())

            renpy.restart_interaction()

# ==========================================
# MENU DA DIVIDA
# ==========================================

screen painel_divida_md():
    modal True
    zorder 230
    on "show" action [Hide("painel_divida_md"), Show("painel_relatorio_financeiro_md", aba_inicial="divida")]


screen md_financas_conteudo_divida_md():
    $ minimo = divida_minimo_md()
    $ falta = divida_falta_pagar_md()
    $ progresso = min(100, divida_pago_mes_md * 100.0 / max(1, minimo))

    vbox:

        spacing 10

        text reputacao_texto_md("DÍVIDA VALERIUS", "VALERIUS DEBT"):

            xalign 0.5
            size 44
            color "#E9C477"

        text reputacao_texto_md("Sindicato da Moeda Sangrenta", "Blood Coin Syndicate"):

            xalign 0.5
            size 25
            color "#D9C7AD"

        text reputacao_texto_md("Dívida restante: {} ouro", "Remaining debt: {} gold").format(
            formatar_ouro(divida_saldo_md)
        ):

            xalign 0.5
            size 38
            color "#E9C477"

        text reputacao_texto_md("Ouro disponível: {}", "Available gold: {}").format(formatar_ouro(ouro)):

            size 27

        if divida_saldo_md > 0:

            text reputacao_texto_md("Pagamento mínimo: {}", "Minimum payment: {}").format(formatar_ouro(minimo)):

                size 27

            text reputacao_texto_md("Pago neste mês: {}", "Paid this month: {}").format(
                formatar_ouro(divida_pago_mes_md)
            ):

                size 27
                color "#69D68B"

            text reputacao_texto_md("Falta pagar: {}", "Still due: {}").format(formatar_ouro(falta)):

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

            text reputacao_texto_md("Próximo vencimento: {}", "Next due date: {}").format(
                calendario_data_texto_md(divida_proximo_vencimento_md
                if divida_proximo_vencimento_md is not None
                else dia_atual + DIVIDA_PERIODO_MD)
            ):

                size 27

            text reputacao_texto_md("Atrasos consecutivos: {} | Juros: {}%", "Consecutive missed payments: {} | Interest: {}%").format(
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

                textbutton reputacao_texto_md("Completar pagamento mínimo", "Complete minimum payment"):

                    text_size 25

                    sensitive falta > 0 and ouro >= falta

                    action Function(
                        divida_pagar_md, falta
                    )

                textbutton reputacao_texto_md("Quitar dívida", "Pay off debt"):

                    text_size 25

                    sensitive ouro >= divida_saldo_md

                    action Function(
                        divida_pagar_md,
                        divida_saldo_md
                    )

        else:

            text reputacao_texto_md("DÍVIDA QUITADA", "DEBT PAID"):

                xalign 0.5

                size 36
                color "#69D68B"

        if divida_ultimo_resultado_md:

            text divida_resultado_texto_md():

                size 23
                color "#D9C7AD"

        text reputacao_texto_md("HISTÓRICO DA DÍVIDA", "DEBT HISTORY"):

            size 26
            color "#E9C477"

        viewport:

            xsize 1100
            ysize 110

            mousewheel True
            draggable True

            vbox:

                spacing 8

                for dia, origem, valor in reversed(
                    divida_historico_md
                ):

                    text "{} - {}: {}".format(

                        calendario_data_texto_md(dia),

                        origem,

                        formatar_ouro(abs(valor))

                    ):

                        size 23
                        color "#F4D9A0"

