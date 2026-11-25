# -*- coding: utf-8 -*-
# MEDIEVAL DOMINION - QUALIDADE DAS ESPADAS DE FERRO FORJADAS
# Copie para game/forja_qualidades_md.rpy
# Os IDs separados permitem guardar e equipar espadas com qualidades distintas.

init 1 python:
    FORJA_QUALIDADES_ESPADA_COBRE_MD = {
        "comum": 1,
        "incomum": 2,
        "raro": 3,
        "epico": 5,
    }
    FORJA_QUALIDADES_ESPADA_FERRO_MD = {
        "comum": 2,
        "incomum": 3,
        "raro": 5,
        "epico": 7,
    }

    FORJA_NOMES_QUALIDADE_MD = {
        "comum": "Comum",
        "incomum": "Incomum",
        "raro": "Rara",
        "epico": "Epica",
    }

    def md_forja_qualidade_por_erros_md(erros):
        if erros <= 0:
            return "epico"
        if erros == 1:
            return "raro"
        if erros == 2:
            return "incomum"
        return "comum"

    # Cada qualidade entra no catalogo de equipamentos existente, sem
    # alterar a receita nem o ID original "espada_ferro".
    for qualidade_id, bonus in FORJA_QUALIDADES_ESPADA_FERRO_MD.items():
        item_id = "espada_ferro_" + qualidade_id
        dados = dict(CATALOGO_EQUIPAMENTOS["espada_ferro"])
        dados["nome"] = "Espada de Ferro - " + FORJA_NOMES_QUALIDADE_MD[qualidade_id]
        dados["dano"] = CATALOGO_EQUIPAMENTOS["espada_ferro"]["dano"] + bonus
        dados["bonus_forja"] = bonus
        dados["qualidade_forja"] = qualidade_id
        dados["imagem"] = "images/minigame_forja/Espada_Curta_Ferro_Aco/Espada_Curta_Ferro_Aco_Etapa_05.png"
        CATALOGO_EQUIPAMENTOS[item_id] = dados
