
# =========================================
# MEDIEVAL DOMINION
# SISTEMA DE TEMPO E ECONOMIA
# =========================================

# CALENDARIO
default dia_atual = 1
default hora_atual = 8
default minuto_atual = 0


init python:

    # HORARIO EM FORMATO AMERICANO (AM/PM)

    def horario_formatado():

        hora = hora_atual % 12

        if hora == 0:
            hora = 12

        periodo = "AM" if hora_atual < 12 else "PM"

        return "{:02d}:{:02d} {}".format(
            hora,
            minuto_atual,
            periodo
        )


    # AVANCAR TEMPO EM MINUTOS

    def avancar_tempo(minutos):

        global dia_atual, hora_atual, minuto_atual

        dia_anterior = dia_atual

        total = hora_atual * 60 + minuto_atual + minutos

        dias_passados, minutos_restantes = divmod(
            total, 1440
        )

        if dias_passados > 0:

            renpy.retain_after_load()

        dia_atual += dias_passados

        hora_atual, minuto_atual = divmod(
            minutos_restantes, 60
        )

        # PRODUCAO DA DESTILARIA AO INICIAR UM NOVO DIA

        if dia_atual > dia_anterior:

            concluir_reformas()

            destilaria_processar_dias_md(
                dia_anterior,
                dia_atual
            )

            # VERIFICAR VENCIMENTO DA DIVIDA
            divida_processar_dias_md(
                dia_anterior,
                dia_atual
            )


    # =========================================
    # PERIODOS DO DIA
    # =========================================

    PERIODOS_TEMPO_MD = (
        (10, 10),
        (14, 10),
        (18, 10),
        (19, 10),
    )


    # IDENTIFICAR PROXIMO PERIODO

    def proximo_periodo_md():

        agora = hora_atual * 60 + minuto_atual

        for hora, minuto in PERIODOS_TEMPO_MD:

            destino = hora * 60 + minuto

            if destino > agora:

                return destino - agora

        return None


    # AVANCAR PARA O PROXIMO PERIODO

        # IDENTIFICAR PERIODO NOTURNO

    def periodo_noturno_md():

        return hora_atual >= 19 or hora_atual < 6


    # AVANCAR PERIODO OU IR DORMIR

    def avancar_periodo_md():

        # DURANTE A NOITE

        if periodo_noturno_md():

            if comodo_atual != "master_room":

                trocar_comodo_10min("master_room")

            else:

                renpy.show_screen("painel_dormir_master")
                renpy.restart_interaction()

            return


        # DURANTE O DIA

        minutos = proximo_periodo_md()

        if minutos is None:
            return

        renpy.retain_after_load()

        avancar_tempo(minutos)

        concluir_reformas()

        renpy.restart_interaction()


# =========================================
# ICONE DE AVANCAR PERIODO / DORMIR
# =========================================

screen botao_avancar_periodo_md():

    imagebutton:

        idle Transform(
            "images/ui/hud/tempo_next.png",
            xysize=(100, 100)
        )

        hover Transform(
            "images/ui/hud/tempo_next.png",
            xysize=(110, 110)
        )

        xpos 620
        ypos 35

        action Function(avancar_periodo_md)

        tooltip (
            "Dormir"
            if periodo_noturno_md()
            else "Avançar período"
        )


    # EXIBIR TEXTO DURANTE A NOITE

    if periodo_noturno_md():

        textbutton "Dormir":

            xpos 735
            ypos 62

            background None

            text_size 30
            text_color "#E9C477"
            text_hover_color "#FFFFFF"

            action Function(avancar_periodo_md)