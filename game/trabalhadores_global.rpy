
# ==========================================
# MEDIEVAL DOMINION - TRABALHADORES
# ==========================================

default trabalhadores_total_md = 1

default trabalhadores_destilaria_md = 1

default trabalhadores_moral_md = 100

default trabalhadores_salarios_pendentes_md = 0

default trabalhadores_ultimo_dia_md = 0


init python:

    TRABALHADORES_SALARIO_MD = 100

    TRABALHADORES_GRATIFICACAO_MD = 100

    TRABALHADORES_PRODUCAO_MD = 25


    # CALCULAR SALARIOS DIARIOS

    def trabalhadores_salario_diario_md():

        return (

            trabalhadores_total_md
            * TRABALHADORES_SALARIO_MD

        )


    # CALCULAR TRABALHADORES DISPONIVEIS

    def trabalhadores_disponiveis_md():

        return max(

            0,

            trabalhadores_total_md
            - trabalhadores_destilaria_md

        )


    # CLASSIFICAR A MORAL

    def trabalhadores_estado_moral_md():

        moral = trabalhadores_moral_md

        if moral >= 90:
            return "Excelente"

        elif moral >= 70:
            return "Boa"

        elif moral >= 40:
            return "Regular"

        elif moral >= 20:
            return "Baixa"

        return "Crítica"


    # ALTERAR MORAL

    def trabalhadores_alterar_moral_md(valor):

        global trabalhadores_moral_md

        renpy.retain_after_load()

        trabalhadores_moral_md = max(

            0,

            min(100, trabalhadores_moral_md + valor)

        )


    # LIMITE DE TRABALHADORES NA DESTILARIA

    def trabalhadores_limite_destilaria_md():

        if nivel_atual_reforma("destilaria") >= 3:

            return 2

        return 1


    # DISTRIBUIR TRABALHADORES

    def trabalhadores_ajustar_destilaria_md(ajuste):

        global trabalhadores_destilaria_md

        limite = min(

            trabalhadores_total_md,

            trabalhadores_limite_destilaria_md()

        )

        renpy.retain_after_load()

        trabalhadores_destilaria_md = max(

            0,

            min(
                limite,
                trabalhadores_destilaria_md + ajuste
            )

        )

        renpy.restart_interaction()


    # CALCULAR CAPACIDADE EFETIVA DA DESTILARIA

    def trabalhadores_capacidade_destilaria_md():

        capacidade = min(

            destilaria_capacidade_md(),

            trabalhadores_destilaria_md
            * TRABALHADORES_PRODUCAO_MD

        )

        return (

            capacidade * trabalhadores_moral_md

        ) // 100


    # ADICIONAR NOVOS TRABALHADORES
    # FUTURA INTEGRACAO COM RECRUTAMENTO

    def trabalhadores_adicionar_md(quantidade=1):

        global trabalhadores_total_md

        if quantidade <= 0:
            return

        renpy.retain_after_load()

        trabalhadores_total_md += quantidade

        renpy.restart_interaction()


    # PAGAR SALARIOS PENDENTES

    def trabalhadores_pagar_salarios_md(dia=None):

        global trabalhadores_salarios_pendentes_md

        valor = min(

            ouro,

            trabalhadores_salarios_pendentes_md

        )

        if valor <= 0:
            return False

        if not gastar_ouro(

            valor,

            "Salários dos trabalhadores",

            dia=dia

        ):

            return False

        trabalhadores_salarios_pendentes_md -= valor

        renpy.restart_interaction()

        return True


    # CONCEDER GRATIFICACAO

    def trabalhadores_gratificacao_md():

        if trabalhadores_total_md <= 0:
            return

        if trabalhadores_moral_md >= 100:
            return

        if trabalhadores_salarios_pendentes_md > 0:

            renpy.notify(
                "Pague os salários pendentes primeiro."
            )

            return

        custo = (

            trabalhadores_total_md
            * TRABALHADORES_GRATIFICACAO_MD

        )

        if not gastar_ouro(
            custo,
            "Gratificação dos trabalhadores"
        ):

            return

        trabalhadores_alterar_moral_md(10)

        renpy.notify("Moral dos trabalhadores +10 pontos.")

        renpy.restart_interaction()


    # PROCESSAMENTO DIARIO

    def trabalhadores_processar_dia_md(dia):

        global trabalhadores_ultimo_dia_md

        global trabalhadores_salarios_pendentes_md

        if dia <= trabalhadores_ultimo_dia_md:
            return

        renpy.retain_after_load()

        trabalhadores_ultimo_dia_md = dia

        if trabalhadores_total_md <= 0:
            return

        # REGISTRAR SALARIOS DO DIA

        trabalhadores_salarios_pendentes_md += (

            trabalhadores_salario_diario_md()

        )

        # TENTAR PAGAR SALARIOS

        trabalhadores_pagar_salarios_md(dia)

        # ATUALIZAR MORAL

        if trabalhadores_salarios_pendentes_md == 0:

            trabalhadores_alterar_moral_md(5)

        else:

            trabalhadores_alterar_moral_md(-20)

            renpy.notify(
                "Salários atrasados! Moral dos trabalhadores reduzida."
            )


# ==========================================
# MENU DE GERENCIAMENTO DOS TRABALHADORES
# ==========================================

screen painel_trabalhadores_md():

    modal True
    zorder 230

    $ salario = trabalhadores_salario_diario_md()

    $ capacidade = trabalhadores_capacidade_destilaria_md()

    $ gratificacao = trabalhadores_total_md * TRABALHADORES_GRATIFICACAO_MD

    add Solid("#000000BB")

    frame:

        xalign 0.5
        yalign 0.5

        xsize 1300

        padding (45, 35)

        background Solid("#251018F5")

        vbox:

            spacing 18

            text "GERENCIAMENTO DE TRABALHADORES":

                xalign 0.5
                size 40
                color "#E9C477"


            # INFORMACOES GERAIS

            hbox:

                spacing 50

                vbox:

                    xsize 570
                    spacing 12

                    text "Trabalhadores: {}".format(
                        trabalhadores_total_md
                    ):

                        size 30

                    text __("Disponíveis: {}").format(
                        trabalhadores_disponiveis_md()
                    ):

                        size 27

                    text __("Salários diários: {} ouro").format(
                        formatar_ouro(salario)
                    ):

                        size 27


                vbox:

                    spacing 12

                    text __("Salários pendentes"):

                        size 27
                        color "#E9C477"

                    text __("{} ouro").format(
                        formatar_ouro(
                            trabalhadores_salarios_pendentes_md
                        )
                    ):

                        size 32

                        color (
                            "#FF6666"
                            if trabalhadores_salarios_pendentes_md > 0
                            else "#69D68B"
                        )

                    textbutton __("Pagar salários"):

                        text_size 25

                        sensitive (
                            trabalhadores_salarios_pendentes_md > 0
                            and ouro > 0
                        )

                        action Function(
                            trabalhadores_pagar_salarios_md
                        )


            # MORAL DOS TRABALHADORES

            null height 10

            text "MORAL E PRODUTIVIDADE":

                size 30
                color "#E9C477"

            text "{}% - {}".format(
                trabalhadores_moral_md,
                trabalhadores_estado_moral_md()
            ):

                size 30

            bar:

                value StaticValue(
                    trabalhadores_moral_md, 100
                )

                xsize 1200
                ysize 30

                left_bar Solid(
                    "#36965A"
                    if trabalhadores_moral_md >= 70
                    else "#C49B50"
                    if trabalhadores_moral_md >= 40
                    else "#C64A49"
                )

                right_bar Solid("#50303A")


            # DISTRIBUICAO DE TRABALHADORES

            null height 10

            text __("DISTRIBUIÇÃO DE TRABALHADORES"):

                size 30
                color "#E9C477"

            frame:

                xsize 1200

                padding (25, 20)

                background Solid("#391C26")

                vbox:

                    spacing 15

                    hbox:

                        spacing 30

                        text "Destilaria":

                            xsize 650
                            yalign 0.5

                            size 32
                            color "#F4D9A0"

                        textbutton "-":

                            text_size 35

                            sensitive trabalhadores_destilaria_md > 0

                            action Function(
                                trabalhadores_ajustar_destilaria_md,
                                -1
                            )

                        text "{}/{}".format(

                            trabalhadores_destilaria_md,

                            trabalhadores_limite_destilaria_md()

                        ):

                            yalign 0.5
                            size 32

                        textbutton "+":

                            text_size 35

                            sensitive (
                                trabalhadores_disponiveis_md() > 0
                                and trabalhadores_destilaria_md
                                < trabalhadores_limite_destilaria_md()
                            )

                            action Function(
                                trabalhadores_ajustar_destilaria_md,
                                1
                            )

                    text "Capacidade efetiva: {}/{} bebidas por dia".format(

                        capacidade,

                        destilaria_capacidade_md()

                    ):

                        size 26
                        color "#D9C7AD"


            # GRATIFICACAO

            textbutton __("Conceder gratificação (+10 moral) - {} ouro").format(
                formatar_ouro(gratificacao)
            ):

                xalign 0.5
                text_size 28
                text_color "#E9C477"

                sensitive (
                    trabalhadores_moral_md < 100
                    and trabalhadores_total_md > 0
                    and trabalhadores_salarios_pendentes_md == 0
                    and ouro >= gratificacao
                )

                action Function(
                    trabalhadores_gratificacao_md
                )


            textbutton __("Voltar"):

                xalign 0.5
                text_size 30

                action Hide("painel_trabalhadores_md")

    key "K_ESCAPE" action Hide("painel_trabalhadores_md")
