# -*- coding: utf-8 -*-
# ================================================================
# MEDIEVAL DOMINION - EXPERIENCIA E EVOLUCAO DE ALARIC
# ================================================================
# Nivel 10 e o maximo e exige 2.500 XP acumulados a partir do nivel 1.
# Os nove intervalos estao definidos em MD_XP_POR_NIVEL_MD.
# xp_alaric guarda o progresso do nivel atual; xp_total_alaric
# guarda toda a experiencia conquistada, inclusive no nivel maximo.
# Defaults garantem compatibilidade com saves anteriores.

default xp_alaric = 0
default xp_total_alaric = 0

init 1 python:

    # Quantidade de XP necessaria para subir do nivel N para N+1.
    # Soma dos nove intervalos (nivel 1 ate 10) = 2.500 XP.
    MD_XP_POR_NIVEL_MD = {
        1: 100,  # Nivel 2:   100 XP acumulados
        2: 150,  # Nivel 3:   250 XP acumulados
        3: 200,  # Nivel 4:   450 XP acumulados
        4: 250,  # Nivel 5:   700 XP acumulados
        5: 300,  # Nivel 6: 1.000 XP acumulados
        6: 325,  # Nivel 7: 1.325 XP acumulados
        7: 350,  # Nivel 8: 1.675 XP acumulados
        8: 400,  # Nivel 9: 2.075 XP acumulados
        9: 425,  # Nivel 10: 2.500 XP acumulados
    }
    MD_XP_NIVEL_MAXIMO_TOTAL_MD = sum(MD_XP_POR_NIVEL_MD.values())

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

    # Recompensa fixa por vitoria ranqueada (5 lutas em cada rank).
    # Total possivel no ranking: 2.625 XP; Rank S nao concede XP.
    MD_XP_RANKS_FIXOS_MD = {
        "F": 25,
        "E": 50,
        "D": 75,
        "C": 100,
        "B": 125,
        "A": 150,
        "S": 0,
    }

    def md_xp_necessario_md(nivel=None):
        """XP necessario para o proximo nivel (1 a 9); nivel 10 e MAX."""
        if nivel is None:
            nivel = renpy.store.nivel_alaric
        nivel = int(nivel)
        if nivel >= NIVEL_MAXIMO_ALARIC:
            return 0
        return MD_XP_POR_NIVEL_MD.get(nivel, 0)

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
        Concede XP UMA vez por vitoria.
        Ranks F-A: 25/50/75/100/125/150 XP fixos por luta.
        Rank S: 0 XP. Outros combates mantem a recompensa anterior.
        """
        if not combate or combate.get("xp_recebido") is not None:
            return 0, []

        missao = combate.get("missao", "")
        if combate.get("tipo") == "rank" or missao.startswith("coliseu_rank_"):
            # Cadastrados separadamente das missoes diarias.
            rank_info = MD_COLISEU_CATALOGOS_MD.get(missao, {})
            rank = rank_info.get("rank", combate.get("rank", ""))
            quantidade = MD_XP_RANKS_FIXOS_MD.get(rank, 0)
        else:
            faixa = MD_XP_COLISEU_MISSOES_MD.get(missao)
            if faixa:
                minimo, maximo = MD_XP_COLISEU_RANKS_MD[faixa]
            else:
                minimo, maximo = (5, 15)
            quantidade = renpy.random.randint(minimo, maximo)

        # Marca inclusive o Rank S (zero) como ja recompensado.
        combate["xp_recebido"] = quantidade
        return quantidade, md_receber_xp_md(quantidade)

    def md_xp_mensagem_vitoria_md(ganho, novos_niveis):
        mensagem = ("+{} XP!".format(ganho) if ganho > 0
                    else "Esta luta nao concede XP.")
        if novos_niveis:
            mensagem += " LEVEL UP! Level {}. Skill points available: {}.".format(
                novos_niveis[-1], pontos_disponiveis_habilidades_mc()
            )
        return mensagem
