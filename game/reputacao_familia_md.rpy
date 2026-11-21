# -*- coding: utf-8 -*-
# ==============================================================
# MEDIEVAL DOMINION - REPUTACAO DAS FAMILIAS
# ==============================================================
# A reputacao pertence ao sobrenome da familia, nao ao comodo.
# Alaric pertence a familia Valerius.
#
# Este primeiro modulo so restringe o INICIO de reformas.
# O nivel nao e consumido ao pagar por uma obra.
# Sistemas futuros (eventos/missoes) poderao chamar
# reputacao_definir_nivel_md(nivel) ou
# reputacao_adicionar_nivel_md(quantidade).
# ==============================================================

default reputacao_familias_md = {"Valerius": 1}

init python:

    FAMILIAS_PERSONAGENS_MD = {
        "alaric": "Valerius",
    }

    def reputacao_nome_familia_md(personagem_id="alaric"):
        """Familia a qual a reputacao do personagem pertence."""
        return FAMILIAS_PERSONAGENS_MD.get(personagem_id, "Valerius")


    def reputacao_nivel_familia_md(personagem_id="alaric"):
        """Consulta o nivel persistido da familia sem modificar o save."""
        familia = reputacao_nome_familia_md(personagem_id)
        return max(1, int(renpy.store.reputacao_familias_md.get(familia, 1)))


    def reputacao_atende_reforma_md(nivel_reforma, personagem_id="alaric"):
        """Reforma nivel 2 exige reputacao 2; nivel 3 exige 3."""
        nivel_reforma = int(nivel_reforma)
        if nivel_reforma <= 1:
            return True
        return reputacao_nivel_familia_md(personagem_id) >= nivel_reforma


    def reputacao_definir_nivel_md(nivel, personagem_id="alaric"):
        """API para eventos futuros. Nao desconta ouro nem reputacao."""
        familia = reputacao_nome_familia_md(personagem_id)
        novo = max(1, int(nivel))
        anterior = reputacao_nivel_familia_md(personagem_id)
        if novo == anterior:
            return False

        renpy.retain_after_load()
        renpy.store.reputacao_familias_md[familia] = novo
        renpy.notify("Reputacao da familia {}: nivel {}.".format(familia, novo))
        renpy.restart_interaction()
        return True


    def reputacao_adicionar_nivel_md(quantidade=1, personagem_id="alaric"):
        """Usada temporariamente nos botoes de teste do desenvolvedor."""
        nivel = reputacao_nivel_familia_md(personagem_id)
        return reputacao_definir_nivel_md(nivel + int(quantidade), personagem_id)
