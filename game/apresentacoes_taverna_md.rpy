# -*- coding: utf-8 -*-
# Retired resident performance system: save compatibility only.
default md_taverna_artistas_md = {}
default md_taverna_apresentacoes_md = {}

screen md_taverna_painel_md(npc):
    timer 0.01 action Hide("md_taverna_painel_md")

screen md_taverna_confirmacao_md(npc, tipo):
    timer 0.01 action Hide("md_taverna_confirmacao_md")
