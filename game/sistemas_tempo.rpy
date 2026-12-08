
# =========================================
# MEDIEVAL DOMINION
# SISTEMA DE TEMPO E ECONOMIA
# =========================================

# CALENDARIO
default dia_atual = 1
default hora_atual = 8
default minuto_atual = 0


init python:

    # Internal days never reset: gameplay cycles and old saves stay compatible.
    DIAS_MES_CALENDARIO_MD = 31
    HORA_INICIO_NOITE_MD = 19

    def calendario_dia_md(dia=None):
        absoluto = max(1, int(dia_atual if dia is None else dia))
        return (absoluto - 1) % DIAS_MES_CALENDARIO_MD + 1

    def calendario_mes_md(dia=None):
        absoluto = max(1, int(dia_atual if dia is None else dia))
        return (absoluto - 1) // DIAS_MES_CALENDARIO_MD + 1

    def calendario_data_texto_md(dia=None):
        return reputacao_texto_md("Dia {} / Mês {}", "Day {} / Month {}").format(calendario_dia_md(dia), calendario_mes_md(dia))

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

        horario_anterior = hora_atual * 60 + minuto_atual
        total = horario_anterior + minutos
        passou_pela_noite = periodo_noturno_md() or horario_anterior < HORA_INICIO_NOITE_MD * 60 <= total

        dias_passados, minutos_restantes = divmod(
            total, 1440
        )

        # Keep same-day time changes too, especially during an NPC visit.
        renpy.retain_after_load()

        dia_atual += dias_passados

        hora_atual, minuto_atual = divmod(
            minutos_restantes, 60
        )

        # PRODUCAO DA DESTILARIA AO INICIAR UM NOVO DIA

        if dia_atual > dia_anterior:
            md_missoes_virada_dia_md()

            concluir_reformas()

            destilaria_processar_dias_md(
                dia_anterior,
                dia_atual
            )

            md_formacao_processar_dias_md(dia_anterior, dia_atual)
            md_artistas_processar_dias_md(dia_anterior, dia_atual)

            # VERIFICAR VENCIMENTO DA DIVIDA
            divida_processar_dias_md(
                dia_anterior,
                dia_atual
            )

        # Expira a estadia de Kaela quando o relogio avancar.
        md_kaela_verificar_visita_md()
        md_lojas_verificar_fechamento_md(passou_pela_noite)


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

        return hora_atual >= HORA_INICIO_NOITE_MD or hora_atual < 6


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
            __("Dormir")
            if periodo_noturno_md()
            else __("Avançar período")
        )
