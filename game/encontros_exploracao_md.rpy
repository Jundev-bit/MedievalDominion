# -*- coding: utf-8 -*-
# Medieval Dominion - Encontros aleatorios na exploracao (floresta e mina).
# A batalha usa a tela CTB existente. Uma acao interrompida so e concluida
# depois de vencer; fugir ou perder nao concede recursos nem muda de mapa.

default md_encontros_ativos_md = True
default md_encontro_pendente_md = None
default md_respawn_coleta_profunda_md = {}

init 3 python:

    # Percentuais por local, separados para coleta e para avancar no mapa.
    # Edite estes valores para ajustar o equilibrio sem modificar a UI.
    MD_CHANCES_ENCONTRO_MD = {
        "floresta": (12, 15),
        "floresta_fundo": (18, 22),
        "floresta_fundo_deep": (26, 30),
        "floresta_fundo_abyss": (34, 38),
        "mina": (14, 17),
        "mina_fundo": (21, 24),
        "mina_deeper_2": (21, 24),
        "mina_more_deeper_3": (29, 32),
        "mina_abyss_4": (38, 42),
    }

    MD_PROFUNDIDADE_ENCONTRO_MD = {
        "floresta": 0, "floresta_fundo": 1,
        "floresta_fundo_deep": 2, "floresta_fundo_abyss": 3,
        "mina": 0, "mina_fundo": 1, "mina_deeper_2": 1,
        "mina_more_deeper_3": 2, "mina_abyss_4": 3,
    }

    MD_CHANCE_CHEFE_EXPLORACAO_MD = 10
    MD_CHEFES_POR_MAPA_MD = {
        "floresta_fundo_deep": "chefe_lobo",
        "floresta_fundo_abyss": "chefe_lobo",
        "mina_more_deeper_3": "chefe_golem",
        "mina_abyss_4": "chefe_golem",
    }

    # HP, dano minimo, dano maximo e nome de exibicao para o CTB.
    MD_ENCONTROS_INIMIGOS_MD = {
        "encontro_orc_m": (75, 10, 20, "Orc Warrior"),
        "encontro_orc_f": (72, 10, 20, "Orc Huntress"),
        "encontro_lagarto_m": (56, 11, 17, "Lizard Warrior"),
        "encontro_lagarto_f": (60, 11, 17, "Lizard Huntress"),
        "encontro_zumbi_m": (68, 9, 18, "Undead Warrior"),
        "encontro_zumbi_f": (65, 9, 18, "Undead Huntress"),
        "encontro_fantasma_f": (58, 12, 23, "Spectral Maiden"),
        "encontro_fantasma_m": (62, 12, 23, "Spectral Warrior"),
    }

    MD_ENCONTROS_SPRITES_MD = {
        "encontro_orc_m": MD_CTB_PASTA_MONSTROS_MD + "orc_man.png",
        "encontro_orc_f": MD_CTB_PASTA_MONSTROS_MD + "orc_female_atk.png",
        "encontro_lagarto_m": MD_CTB_PASTA_MONSTROS_MD + "Lagarto_Masculino_Ataque.png",
        "encontro_lagarto_f": MD_CTB_PASTA_MONSTROS_MD + "Lagarto_Feminino_Ataque.png",
        "encontro_zumbi_m": MD_CTB_PASTA_MONSTROS_MD + "Zumbi_Masculino_Ataque.png",
        "encontro_zumbi_f": MD_CTB_PASTA_MONSTROS_MD + "Zumbi_Feminino_Atk.png",
        "encontro_fantasma_f": MD_CTB_PASTA_MONSTROS_MD + "Fantasma_Feminino_Ataque.png",
        "encontro_fantasma_m": MD_CTB_PASTA_MONSTROS_MD + "Fantasma_Masculino_Ataque.png",
    }

    # Registra os inimigos na mesma estrutura usada pelas missoes diarias.
    MD_COMBATES_INIMIGOS_MD.update(MD_ENCONTROS_INIMIGOS_MD)
    MD_CTB_SPRITES_MD.update(MD_ENCONTROS_SPRITES_MD)
    MD_COMBATES_INIMIGOS_MD.update({
        "chefe_lobo": (120, 14, 20, "Alpha Wolf"),
        "chefe_golem": (140, 15, 22, "Stone Golem"),
    })
    MD_CTB_SPRITES_MD.update({
        "chefe_lobo": MD_CTB_PASTA_MONSTROS_MD + "lobo_boss.png",
        "chefe_golem": MD_CTB_PASTA_MONSTROS_MD + "golem_boss.png",
    })

    MD_RECURSOS_PROFUNDOS_MD = {
        "floresta_fundo": (
            ("erva_vermelha", "Red Herb"),
            ("erva_azul", "Blue Herb"),
            ("erva_verde", "Green Herb"),
        ),
        "floresta_fundo_deep": (
            ("erva_azul", "Blue Herb"),
            ("erva_verde", "Green Herb"),
            ("erva_vermelha", "Red Herb"),
        ),
        "floresta_fundo_abyss": (
            ("erva_verde", "Green Herb"),
            ("erva_vermelha", "Red Herb"),
            ("erva_azul", "Blue Herb"),
        ),
        "mina_fundo": (
            ("ferro", "Iron"),
            ("cobre", "Copper"),
            ("bronze", "Bronze"),
        ),
        "mina_deeper_2": (
            ("ferro", "Iron"),
            ("cobre", "Copper"),
            ("bronze", "Bronze"),
        ),
        "mina_more_deeper_3": (
            ("cobre", "Copper"),
            ("bronze", "Bronze"),
            ("ferro", "Iron"),
        ),
        "mina_abyss_4": (
            ("bronze", "Bronze"),
            ("ferro", "Iron"),
            ("cobre", "Copper"),
            ("aco", "Aço"),
        ),
    }

    def md_encontro_pool_md(local):
        profundidade = MD_PROFUNDIDADE_ENCONTRO_MD.get(local, 0)
        if local.startswith("floresta"):
            if profundidade == 0:
                return ("encontro_orc_m", "encontro_lagarto_m", "encontro_lagarto_f")
            if profundidade == 1:
                return ("encontro_orc_m", "encontro_orc_f",
                        "encontro_lagarto_m", "encontro_lagarto_f")
            return ("encontro_orc_m", "encontro_orc_f", "encontro_orc_f",
                    "encontro_lagarto_m", "encontro_lagarto_f")
        if profundidade == 0:
            return ("encontro_zumbi_m", "encontro_zumbi_f")
        if profundidade == 1:
            return ("encontro_zumbi_m", "encontro_zumbi_f", "encontro_fantasma_f", "encontro_fantasma_m")
        return ("encontro_zumbi_m", "encontro_zumbi_f",
                "encontro_fantasma_f", "encontro_fantasma_m")

    def md_encontro_tentar_md(local, tipo, chave):
        """Retorna True somente quando a acao foi interrompida por combate."""
        s = renpy.store
        if not s.md_encontros_ativos_md:
            return False
        combate = s.md_combate_diario_md
        if combate and combate.get("resultado") == "lutando":
            renpy.notify("Finish the current battle first.")
            return True
        if s.md_encontro_pendente_md is not None:
            return True
        chances = MD_CHANCES_ENCONTRO_MD.get(local)
        if not chances:
            return False
        mudanca_mapa = tipo in ("avancar", "voltar")
        chefe = MD_CHEFES_POR_MAPA_MD.get(local)
        chance_chefe = MD_CHANCE_CHEFE_EXPLORACAO_MD if chefe else 0
        chance_normal = chances[1] if mudanca_mapa else chances[0]
        if tipo == "voltar":
            chance_normal = 0
        # Os primeiros 10 resultados são do chefe, seguidos pela chance normal do mapa.
        sorte = renpy.random.randint(1, 100)
        if sorte > chance_chefe + chance_normal:
            return False
        if int(s.vida_alaric) <= 0:
            renpy.notify("Alaric needs to recover health before fighting.")
            return True

        if sorte <= chance_chefe:
            inimigo_id = chefe
            mensagem = reputacao_texto_md(
                "{} apareceu! Derrote o chefe para continuar.",
                "{} appeared! Defeat the boss to continue.",
            ).format(md_organizacao_inimigo_nome_md(chefe))
        else:
            inimigo_id = renpy.random.choice(md_encontro_pool_md(local))
            mensagem = "An enemy appeared! Defeat it to continue."
        profundidade = MD_PROFUNDIDADE_ENCONTRO_MD.get(local, 0)
        renpy.retain_after_load()
        s.md_encontro_pendente_md = {
            "tipo": tipo,
            "chave": chave,
            "origem": s.comodo_atual,
            "destino": chave if mudanca_mapa else None,
        }
        if inimigo_id == chefe:
            s.md_encontro_pendente_md["local_chefe_md"] = local
        md_encontro_iniciar_combate_md(inimigo_id, profundidade, "encontro", mensagem)
        return True

    def md_encontro_iniciar_combate_md(inimigo_id, profundidade, tipo, mensagem):
        s = renpy.store
        vida_inimigo = MD_COMBATES_INIMIGOS_MD[inimigo_id][0] + profundidade * 12
        s.md_combate_diario_md = {
            "missao": inimigo_id,
            "tipo": tipo,
            "jogador": max(1, min(int(s.vida_alaric), md_sobrevivencia_max_hp_md())),
            "jogador_max": md_sobrevivencia_max_hp_md(),
            "mana": max(0, min(int(s.mana_alaric), md_sobrevivencia_max_mana_md())),
            "mana_max": md_sobrevivencia_max_mana_md(),
            "inimigo": vida_inimigo,
            "inimigo_max": vida_inimigo,
            "bonus_dano": profundidade * 2,
            "ctb_jogador": 0.0,
            "ctb_inimigo": 0.0,
            "fase": "carregando",
            "defendendo": False,
            "submenu": "",
            "resultado": "lutando",
            "mensagem": mensagem,
        }
        md_ctb_abrir_tela_md()

    def md_encontro_acao_erva_md(chave):
        md_atualizar_respawn_ervas()
        if not renpy.store.md_pontos_ervas[chave].get("ativa", True):
            return
        if not md_encontro_tentar_md("floresta", "erva", chave):
            md_coletar_erva(chave)

    def md_encontro_acao_minerio_md(chave):
        md_mina_atualizar_respawn()
        if not renpy.store.md_pontos_minerios[chave].get("ativa", True):
            return
        if not md_encontro_tentar_md("mina", "minerio", chave):
            md_mina_coletar(chave)

    def md_ponto_profundo_ativo_md(local, indice):
        key = "{}:{}".format(local, indice)
        prazo = int(renpy.store.md_respawn_coleta_profunda_md.get(key, 0))
        return md_tempo_total_minutos() >= prazo

    def md_coletar_profundo_real_md(local, indice):
        recursos = MD_RECURSOS_PROFUNDOS_MD.get(local)
        if recursos is None or not (0 <= indice < len(recursos)):
            return False
        if not md_ponto_profundo_ativo_md(local, indice):
            renpy.notify("This resource has not respawned yet.")
            return False
        item_id, nome = recursos[indice]
        if local == "mina_more_deeper_3":
            raro = md_organizacao_minerio_raro_md()
            if raro:
                item_id, nome = raro, md_organizacao_minerio_nome_md(raro)
        if not adicionar_item(item_id, 1):
            renpy.notify("Unable to add resource to inventory.")
            return False
        renpy.retain_after_load()
        key = "{}:{}".format(local, indice)
        # 120 minutos, como os pontos das entradas da floresta/mina.
        renpy.store.md_respawn_coleta_profunda_md[key] = (
            md_tempo_total_minutos() + 120
        )
        avancar_tempo(10)
        renpy.notify(reputacao_texto_md("Coletou 1 {}.", "Collected 1 {}.").format(__(nome)))
        renpy.restart_interaction()
        return True

    def md_encontro_acao_profunda_md(local, indice):
        if not md_ponto_profundo_ativo_md(local, indice):
            return
        if not md_encontro_tentar_md(local, "profunda", indice):
            md_coletar_profundo_real_md(local, indice)

    def md_mover_exploracao_md(destino):
        origem = renpy.store.comodo_atual
        proximo, anterior = MD_ROTAS_PROFUNDIDADE_FLORESTA.get(
            origem, MD_ROTAS_PROFUNDIDADE_MINA.get(origem, (None, None))
        )
        if destino is None or destino not in (proximo, anterior):
            return False
        if destino == proximo:
            interrompido = md_encontro_tentar_md(destino, "avancar", destino)
        else:
            interrompido = origem in MD_CHEFES_POR_MAPA_MD and md_encontro_tentar_md(
                origem, "voltar", destino
            )
        if not interrompido:
            trocar_comodo_10min(destino)
        return True

    def md_encontro_resolver_pendente_md(pendente):
        """Executado uma unica vez ao fechar a tela de VITORIA."""
        if not pendente:
            return
        tipo = pendente.get("tipo")
        chave = pendente.get("chave")
        if tipo in ("avancar", "voltar"):
            if renpy.store.comodo_atual == pendente.get("origem"):
                trocar_comodo_10min(pendente.get("destino"))
        elif tipo == "erva":
            if renpy.store.comodo_atual == "floresta":
                md_coletar_erva(chave)
        elif tipo == "minerio":
            if renpy.store.comodo_atual == "mina":
                md_mina_coletar(chave)
        elif tipo == "profunda":
            if renpy.store.comodo_atual == pendente.get("origem"):
                md_coletar_profundo_real_md(pendente["origem"], chave)
