# -*- coding: utf-8 -*-
# Titulos curtos apenas para a lista de receitas nos paineis.
# O nome completo permanece no tooltip e no inventario.
init python:
    MD_FORJA_NOMES_CURTOS_EN = {
        "espada_cobre": "Copper Shortsword",
        "espada_ferro": "Iron Sword",
        "elmo_ferro": "Iron Helmet",
        "peitoral_ferro": "Iron Armor",
        "espada_longa_cobre_ferro": "Copper Greatsword",
        "espada_longa_ferro_aco": "Iron Longsword",
        "machado_cobre_ferro": "Copper Axe",
        "peitoral_cobre_ferro": "Copper Chestplate",
        "botas_cobre_ferro": "Copper Boots",
        "capacete_cobre_ferro": "Copper Helmet",
    }

    MD_ALQUIMIA_NOMES_CURTOS_EN = {
        "pocao_vida": "Health Potion",
        "pocao_mana": "Mana Potion",
        "pocao_ataque": "Attack Potion",
        "pocao_defesa": "Defense Potion",
        "pocao_teste_rara": "Rare Test Potion",
        "pocao_teste_epica": "Epic Test Potion",
    }

    def md_nome_projeto_forja_md(projeto_id, ingles=False):
        if ingles and projeto_id in MD_FORJA_NOMES_CURTOS_EN:
            return MD_FORJA_NOMES_CURTOS_EN[projeto_id]
        dados = CATALOGO_EQUIPAMENTOS.get(projeto_id, {})
        return dados.get("nome", projeto_id)

    def md_nome_receita_alquimia_md(pocao_id, ingles=False):
        if ingles and pocao_id in MD_ALQUIMIA_NOMES_CURTOS_EN:
            return MD_ALQUIMIA_NOMES_CURTOS_EN[pocao_id]
        return ITENS_INVENTARIO.get(pocao_id, {}).get("nome", pocao_id)
