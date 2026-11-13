# =========================================
# MEDIEVAL DOMINION
# SISTEMA DE TEMPO E ECONOMIA
# =========================================

# Calendário
default dia_atual = 1
default hora_atual = 8
default minuto_atual = 0

# Dinheiro inicial
default dinheiro = 0

# Horário em formato americano (AM/PM)
init python:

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

    def avancar_tempo(minutos):
        global dia_atual, hora_atual, minuto_atual

        total = hora_atual * 60 + minuto_atual + minutos

        dias_passados, minutos_restantes = divmod(total, 1440)

        dia_atual += dias_passados
        hora_atual, minuto_atual = divmod(minutos_restantes, 60)