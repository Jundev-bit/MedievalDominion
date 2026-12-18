
# ==========================================
# MEDIEVAL DOMINION - TRABALHADORES
# ==========================================

default trabalhadores_total_md = 1

default trabalhadores_destilaria_md = 1

default trabalhadores_moral_md = 100

default trabalhadores_salarios_pendentes_md = 0

default trabalhadores_ultimo_dia_md = 0
default trabalhadores_proximo_pagamento_md = None


init python:

    TRABALHADORES_SALARIO_MD = 100

    TRABALHADORES_GRATIFICACAO_MD = 100

    TRABALHADORES_PRODUCAO_MD = 1
    TRABALHADORES_MAX_MD = 25


    # Weekly salary is charged only after the distillery is unlocked.
    def trabalhadores_salario_semanal_md():
        if not negocio_ativo_md("bebidas"):
            return 0
        return min(TRABALHADORES_MAX_MD, trabalhadores_total_md) * TRABALHADORES_SALARIO_MD

    def trabalhadores_salario_diario_md():
        # Compatibility with older references.
        return trabalhadores_salario_semanal_md() // 7

    def trabalhadores_normalizar_md():
        global trabalhadores_total_md, trabalhadores_destilaria_md
        trabalhadores_total_md = max(0, min(TRABALHADORES_MAX_MD, int(trabalhadores_total_md)))
        trabalhadores_destilaria_md = max(0, min(trabalhadores_total_md, int(trabalhadores_destilaria_md)))

    def trabalhadores_iniciar_semana_md(dia):
        global trabalhadores_proximo_pagamento_md
        trabalhadores_proximo_pagamento_md = int(dia) + 7

    # CALCULAR TRABALHADORES DISPONIVEIS

    def trabalhadores_disponiveis_md():

        return max(

            0,

            trabalhadores_total_md
            - trabalhadores_destilaria_md

        )


    # CLASSIFICAR A MORAL

    def trabalhadores_estado_moral_md():

        moral = md_trabalhadores_moral_efetiva_md()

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
        return TRABALHADORES_MAX_MD if negocio_ativo_md("bebidas") else 0

    # DISTRIBUIR TRABALHADORES

    def trabalhadores_ajustar_destilaria_md(ajuste):

        global trabalhadores_destilaria_md

        if not negocio_ativo_md("bebidas"):
            return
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

        if not negocio_ativo_md("bebidas"):
            return 0
        capacidade = min(

            destilaria_capacidade_md(),

            trabalhadores_destilaria_md
            * TRABALHADORES_PRODUCAO_MD

        )

        return (

            capacidade * md_trabalhadores_moral_efetiva_md()

        ) // 100


    # ADICIONAR NOVOS TRABALHADORES
    # FUTURA INTEGRACAO COM RECRUTAMENTO

    def trabalhadores_adicionar_md(quantidade=1):
        global trabalhadores_total_md, trabalhadores_destilaria_md
        if not negocio_ativo_md("bebidas") or quantidade <= 0:
            return
        trabalhadores_normalizar_md()
        novos = min(int(quantidade), TRABALHADORES_MAX_MD - trabalhadores_total_md)
        if novos <= 0:
            return
        renpy.retain_after_load()
        trabalhadores_total_md += novos
        trabalhadores_destilaria_md += novos
        renpy.restart_interaction()

    def trabalhadores_remover_md():
        global trabalhadores_total_md, trabalhadores_destilaria_md
        if not negocio_ativo_md("bebidas") or trabalhadores_total_md <= 0:
            return
        renpy.retain_after_load()
        trabalhadores_total_md -= 1
        trabalhadores_destilaria_md = min(trabalhadores_total_md, trabalhadores_destilaria_md)
        renpy.restart_interaction()

    # PAGAR SALARIOS PENDENTES

    def trabalhadores_pagar_salarios_md(dia=None):

        global trabalhadores_salarios_pendentes_md

        if not negocio_ativo_md("bebidas"):
            return False
        valor = min(

            ouro,

            trabalhadores_salarios_pendentes_md

        )

        if valor <= 0:
            return False

        if not gastar_ouro(

            valor,

            "Workers Upkeep",

            dia=dia

        ):

            return False

        trabalhadores_salarios_pendentes_md -= valor

        renpy.restart_interaction()

        return True


    # CONCEDER GRATIFICACAO

    def trabalhadores_gratificacao_md():

        if not negocio_ativo_md("bebidas") or trabalhadores_total_md <= 0:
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


    # Daily calendar hook; wages become due every seven elapsed days.
    def trabalhadores_processar_dia_md(dia):
        global trabalhadores_ultimo_dia_md, trabalhadores_salarios_pendentes_md
        global trabalhadores_proximo_pagamento_md
        if dia <= trabalhadores_ultimo_dia_md:
            return
        renpy.retain_after_load()
        trabalhadores_ultimo_dia_md = dia
        if not negocio_ativo_md("bebidas"):
            return
        trabalhadores_normalizar_md()
        if trabalhadores_proximo_pagamento_md is None:
            trabalhadores_iniciar_semana_md(dia - 1)
        vencimento = dia >= trabalhadores_proximo_pagamento_md
        if vencimento:
            trabalhadores_salarios_pendentes_md += trabalhadores_salario_semanal_md()
            trabalhadores_proximo_pagamento_md += 7
        if trabalhadores_salarios_pendentes_md > 0:
            trabalhadores_pagar_salarios_md(dia)
        if vencimento and trabalhadores_total_md > 0:
            if trabalhadores_salarios_pendentes_md == 0:
                trabalhadores_alterar_moral_md(5)
            else:
                trabalhadores_alterar_moral_md(-20)
                renpy.notify("Overdue wages! Worker morale decreased.")


# ==========================================
# MENU DE GERENCIAMENTO DOS TRABALHADORES
# ==========================================

screen painel_trabalhadores_md():

    modal True
    zorder 230

    $ salario = trabalhadores_salario_semanal_md()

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

                    hbox:
                        spacing 15
                        text "Workers: {}/25".format(trabalhadores_total_md) size 30
                        textbutton "-":
                            sensitive trabalhadores_total_md > 0 and negocio_ativo_md("bebidas")
                            action Function(trabalhadores_remover_md)
                        textbutton "+":
                            sensitive trabalhadores_total_md < TRABALHADORES_MAX_MD and negocio_ativo_md("bebidas")
                            action Function(trabalhadores_adicionar_md)

                    text __("Disponíveis: {}").format(
                        trabalhadores_disponiveis_md()
                    ):

                        size 27

                    text "Weekly wages: {} gold".format(
                        formatar_ouro(salario)
                    ):

                        size 27


                vbox:

                    spacing 12

                    text reputacao_texto_md("Próximo pagamento: {}", "Next payday: {}").format(calendario_data_texto_md(trabalhadores_proximo_pagamento_md if trabalhadores_proximo_pagamento_md is not None else dia_atual + 7)):
                        size 22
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
                md_trabalhadores_moral_efetiva_md(),
                trabalhadores_estado_moral_md()
            ):

                size 30

            text reputacao_texto_md("Moral base: {} | Bônus da sala de refeições: +{}", "Base morale: {} | Dining room bonus: +{}").format(trabalhadores_moral_md, md_bonus_reforma_percentual_md("sala_refeicao", 5, 10)):
                size 20

            bar:

                value StaticValue(
                    md_trabalhadores_moral_efetiva_md(), 100
                )

                xsize 1200
                ysize 30

                left_bar Solid(
                    "#36965A"
                    if md_trabalhadores_moral_efetiva_md() >= 70
                    else "#C49B50"
                    if md_trabalhadores_moral_efetiva_md() >= 40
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

                    text __("Capacidade efetiva: {}/{} bebidas por dia").format(

                        capacidade,

                        min(trabalhadores_total_md, destilaria_capacidade_md())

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
