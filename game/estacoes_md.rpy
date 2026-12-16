# -*- coding: utf-8 -*-
# O calendário absoluto do save determina a estação.

init python:
    MD_DIAS_ESTACAO = 60
    MD_ESTACOES = ("primavera", "verao", "outono", "inverno")

    def md_estacao_atual_md(dia=None):
        dia = max(1, int(dia_atual if dia is None else dia))
        return MD_ESTACOES[((dia - 1) // MD_DIAS_ESTACAO) % len(MD_ESTACOES)]
