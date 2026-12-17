# -*- coding: utf-8 -*-
# Completed renovation bonuses. No mutation of the base stats on load.
default md_bonus_afinidade_fracao_md = {}
default md_banho_recuperacao_dia_md = -1

init python:
    def md_bonus_reforma_nivel_md(comodo):
        return max(1, min(3, int(nivel_atual_reforma(comodo))))

    def md_bonus_reforma_percentual_md(comodo, nivel2, nivel3):
        return (0, 0, nivel2, nivel3)[md_bonus_reforma_nivel_md(comodo)]

    def md_bonus_conversa_salao_md(npc, pontos):
        # The hall renovation grants a fixed bonus to normal conversations
        # anywhere in the manor, not to flirting, gifts or quest rewards.
        # Retain the existing API for compatibility with older game code.
        if pontos <= 0:
            return pontos
        comodo = normalizar_comodo_reforma(renpy.store.comodo_atual)
        if comodo not in CENARIOS_REFORMA and comodo != "subsolo":
            return pontos
        return int(pontos) + md_bonus_reforma_nivel_md("salao") - 1

    def md_reforma_custo_md(nivel, comodo=None):
        if comodo == "quarto_escravo":
            return CUSTOS_REFORMA_QUARTOS_SUBSOLO_MD[nivel]
        desconto = md_bonus_reforma_percentual_md("escritorio", 5, 10)
        return int(CUSTOS_REFORMA[nivel]) * (100 - desconto) // 100

    def md_armazem_capacidade_md():
        return (0, 250, 500, 1000)[md_bonus_reforma_nivel_md("armazem")]

    def md_armazem_pendentes_md(item_id):
        return sum(q for d, i, q in renpy.store.destilaria_pedidos_ingredientes_md if i == item_id)

    def md_armazem_vagas_md(item_id):
        return max(0, md_armazem_capacidade_md() - quantidade_armazem(item_id) - md_armazem_pendentes_md(item_id))

    def md_alimentacao_por_morador_md():
        return 50 * (100 - md_bonus_reforma_percentual_md("cozinha", 10, 20)) // 100

    def md_hospedes_capacidade_md():
        return 1 + md_bonus_reforma_percentual_md("hospedes", 2, 6) + int(negocio_ativo_md("escravos")) + len(md_monstros_moradoras_md)

    def md_hospedes_vagas_md():
        return max(0, md_hospedes_capacidade_md() - len(md_moradores_ids_md()))

    def md_descanso_percentual_md():
        return (0, 50, 75, 100)[md_bonus_reforma_nivel_md("master_room")]

    def md_recuperar_percentual_md(percentual):
        s = renpy.store
        hp_max = md_sobrevivencia_max_hp_md()
        mp_max = md_sobrevivencia_max_mana_md()
        renpy.retain_after_load()
        s.vida_alaric = min(hp_max, s.vida_alaric + (hp_max * percentual + 99) // 100)
        s.mana_alaric = min(mp_max, s.mana_alaric + (mp_max * percentual + 99) // 100)

    def md_banho_recuperacao_md():
        s = renpy.store
        percentual = md_bonus_reforma_percentual_md("banheiro", 5, 10)
        if s.comodo_atual != "banheiro" or not percentual or s.md_banho_recuperacao_dia_md == s.dia_atual or banheiro_ocupantes_md():
            return False
        if s.vida_alaric >= md_sobrevivencia_max_hp_md() and s.mana_alaric >= md_sobrevivencia_max_mana_md():
            return False
        renpy.retain_after_load()
        s.md_banho_recuperacao_dia_md = s.dia_atual
        md_recuperar_percentual_md(percentual)
        renpy.notify(reputacao_texto_md("Banho: +{}% de vida e mana.", "Bath: +{}% HP and mana.").format(percentual))
        renpy.restart_interaction()
        return True

    def md_destilaria_preco_venda_md(bebida_id):
        return RECEITAS_DESTILARIA_MD[bebida_id]["preco"] * (100 + md_bonus_reforma_percentual_md("destilaria", 0, 10)) // 100

    def md_trabalhadores_moral_efetiva_md():
        return min(100, max(0, renpy.store.trabalhadores_moral_md + md_bonus_reforma_percentual_md("sala_refeicao", 5, 10)))

    MD_BONUS_REFORMAS_TEXTOS_MD = {
        "salao": (("+3 afinidade por conversa na mansão (total)", "+3 affinity per manor conversation (total)"), ("+4 afinidade por conversa na mansão (total)", "+4 affinity per manor conversation (total)")),
        "escritorio": (("-5% custo de reformas", "-5% renovation cost"), ("-10% custo de reformas", "-10% renovation cost")),
        "armazem": (("500 unidades por material", "500 units per material"), ("1.000 unidades por material", "1,000 units per material")),
        "cozinha": (("-10% alimentação dos moradores", "-10% household food cost"), ("-20% alimentação dos moradores", "-20% household food cost")),
        "master_room": (("Sono recupera 75% de HP e mana", "Sleep restores 75% HP and mana"), ("Sono recupera 100% de HP e mana", "Sleep restores 100% HP and mana")),
        "hospedes": (("+2 vagas de moradores (3 no total)", "+2 resident slots (3 total)"), ("+4 vagas de moradores (5 no total)", "+4 resident slots (5 total)")),
        "alquimia": (("+10% tempo para acertar", "+10% time to hit targets"), ("+20% tempo para acertar", "+20% time to hit targets")),
        "ferreiro": (("Marcador 10% mais lento", "10% slower precision marker"), ("Marcador 20% mais lento", "20% slower precision marker")),
        "destilaria": (("Produção atual", "Current production"), ("+10% preço de venda automática", "+10% automatic sale price")),
        "banheiro": (("Banho diário: +5% HP e mana", "Daily bath: +5% HP and mana"), ("Banho diário: +10% HP e mana", "Daily bath: +10% HP and mana")),
        "corredor_superior": (("Melhoria visual", "Visual upgrade"), ("Melhoria visual", "Visual upgrade")),
        "sala_refeicao": (("+5 pontos de moral efetiva", "+5 effective morale points"), ("+10 pontos de moral efetiva", "+10 effective morale points")),
    }

    def md_bonus_reforma_texto_md(comodo, nivel):
        if comodo == "quarto_escravo":
            return reputacao_texto_md("{} vagas nos quartos do subsolo", "{} basement room slots").format(subsolo_capacidade_quartos_md(nivel))
        if nivel < 2 or comodo not in MD_BONUS_REFORMAS_TEXTOS_MD:
            return reputacao_texto_md("Sem bônus de reforma", "No renovation bonus")
        return reputacao_texto_md(*MD_BONUS_REFORMAS_TEXTOS_MD[comodo][min(3, nivel) - 2])
