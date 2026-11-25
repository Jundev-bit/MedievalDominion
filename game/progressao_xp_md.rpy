# -*- coding: utf-8 -*-
# ================================================================
# MEDIEVAL DOMINION - EXPERIENCIA E EVOLUCAO DE ALARIC
# ================================================================
# Niveis: 1->2 = 100 XP, 2->3 = 200 XP, ..., 9->10 = 900 XP.
# O nivel 10 e o limite atual da arvore de habilidades.
# A formula permanece 100 * nivel (10->11 seria 1000 XP se
# o limite NIVEL_MAXIMO_ALARIC for aumentado no futuro).
# xp_alaric guarda o progresso do nivel atual; xp_total_alaric
# guarda toda a experiencia conquistada, inclusive no nivel maximo.
# Defaults garantem compatibilidade com saves anteriores.

default xp_alaric = 0
default xp_total_alaric = 0

init 1 python:

    # Ranks de Coliseu: recompensas escalonadas entre 100 e 200 XP.
    # Novos desafios podem usar qualquer rank desta tabela.
    MD_XP_COLISEU_RANKS_MD = {
        "novato": (100, 125),
        "bronze": (126, 150),
        "prata": (151, 175),
        "campeao": (176, 200),
    }
    MD_XP_COLISEU_MISSOES_MD = {
        "sasha_coliseu": "novato",
        "thokash_coliseu": "campeao",
    }

    def md_xp_necessario_md(nivel=None):
        """Custo da proxima passagem de nivel; N -> N+1 = 100*N."""
        if nivel is None:
            nivel = renpy.store.nivel_alaric
        return max(100, int(nivel) * 100)

    def md_xp_no_maximo_md():
        return int(renpy.store.nivel_alaric) >= NIVEL_MAXIMO_ALARIC

    def md_xp_progresso_texto_md():
        s = renpy.store
        if md_xp_no_maximo_md():
            return "MAX"
        return "{}/{}".format(int(s.xp_alaric), md_xp_necessario_md())

    def md_receber_xp_md(quantidade):
        """
        Recebe XP e aplica multiplos level-ups se necessario.
        Retorna os niveis alcancados. Nunca reduz XP nem passa
        do limite atual de habilidades. Nao reinicia a interacao:
        o chamador de combate cuida da atualizacao visual.
        """
        s = renpy.store
        quantidade = max(0, int(quantidade))
        if quantidade <= 0:
            return []

        renpy.retain_after_load()
        s.xp_total_alaric = max(0, int(s.xp_total_alaric)) + quantidade
        if md_xp_no_maximo_md():
            s.xp_alaric = 0
            return []

        s.xp_alaric = max(0, int(s.xp_alaric)) + quantidade
        novos_niveis = []
        while (int(s.nivel_alaric) < NIVEL_MAXIMO_ALARIC
               and s.xp_alaric >= md_xp_necessario_md(s.nivel_alaric)):
            s.xp_alaric -= md_xp_necessario_md(s.nivel_alaric)
            s.nivel_alaric = int(s.nivel_alaric) + 1
            novos_niveis.append(int(s.nivel_alaric))

        if md_xp_no_maximo_md():
            s.xp_alaric = 0

        # Um ponto por nivel desbloqueado, menos os ja investidos.
        s.pontos_habilidade_mc = pontos_disponiveis_habilidades_mc()
        return novos_niveis

    def md_xp_recompensa_combate_md(combate):
        """
        Sorteia a recompensa UMA vez por vitoria.
        Encontros, cacadas e monstros: 5-15 XP.
        Coliseu: faixa do rank (100-200 XP).
        """
        if not combate or combate.get("xp_recebido") is not None:
            return 0, []
        missao = combate.get("missao", "")
        rank = MD_XP_COLISEU_MISSOES_MD.get(missao)
        if rank:
            minimo, maximo = MD_XP_COLISEU_RANKS_MD[rank]
        else:
            minimo, maximo = (5, 15)
        quantidade = renpy.random.randint(minimo, maximo)
        # Impede duplicar recompensa em chamadas repetidas/saves restaurados.
        combate["xp_recebido"] = quantidade
        return quantidade, md_receber_xp_md(quantidade)

    def md_xp_mensagem_vitoria_md(ganho, novos_niveis):
        mensagem = "+{} XP!".format(ganho)
        if novos_niveis:
            mensagem += " LEVEL UP! Level {}. Skill points available: {}.".format(
                novos_niveis[-1], pontos_disponiveis_habilidades_mc()
            )
        return mensagem
