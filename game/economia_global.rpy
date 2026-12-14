
# ==========================================
# MEDIEVAL DOMINION - ECONOMIA GLOBAL
# ==========================================

default verba_reformas_concedida = False

# HISTORICO FINANCEIRO POR DIA

default historico_financeiro_md = {}


init python:

    def formatar_ouro(valor):

        numero = "{:,}".format(valor)
        return numero if _preferences.language == "english" else numero.replace(",", ".")


    # REGISTRAR MOVIMENTACAO FINANCEIRA

    def registrar_movimento_financeiro_md(
        quantidade, origem, dia=None
    ):

        if quantidade == 0:
            return

        if dia is None:

            dia = dia_atual

        movimentos = historico_financeiro_md.get(dia, ())

        historico_financeiro_md[dia] = movimentos + (
            (origem, quantidade),
        )


    # CONSULTAR GANHOS E GASTOS DO DIA

    def resumo_financeiro_md(dia):

        movimentos = historico_financeiro_md.get(dia, ())

        ganhos = sum(

            valor for origem, valor in movimentos

            if valor > 0

        )

        gastos = sum(

            abs(valor) for origem, valor in movimentos

            if valor < 0

        )

        return ganhos, gastos, ganhos - gastos


    # GANHAR MOEDAS

    def ganhar_ouro(quantidade, origem="Outras receitas", dia=None):

        if quantidade <= 0:
            return False

        renpy.retain_after_load()

        renpy.store.ouro += quantidade

        registrar_movimento_financeiro_md(
            quantidade, origem, dia
        )

        renpy.notify(

            __("Você recebeu {} moedas de ouro!").format(

                formatar_ouro(quantidade)

            )

        )

        renpy.restart_interaction()

        return True


    # GASTAR MOEDAS

    def gastar_ouro(quantidade, origem="Outras despesas", dia=None):

        if quantidade <= 0:
            return False

        if renpy.store.ouro < quantidade:

            renpy.notify(

                __("Ouro insuficiente! Você precisa de {} moedas.").format(

                    formatar_ouro(quantidade)

                )

            )

            return False

        renpy.retain_after_load()

        renpy.store.ouro -= quantidade

        registrar_movimento_financeiro_md(
            -quantidade, origem, dia
        
        )

        renpy.restart_interaction()

        return True


    # VERBA INICIAL PARA REFORMAS

    def conceder_verba_reformas():

        if renpy.store.verba_reformas_concedida:
            return False

        renpy.store.ouro += 10000

        renpy.store.verba_reformas_concedida = True

        registrar_movimento_financeiro_md(
            10000, "Verba inicial da mansão"
        )

        return True
