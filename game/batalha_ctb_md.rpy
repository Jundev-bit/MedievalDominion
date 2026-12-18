# -*- coding: utf-8 -*-
# Medieval Dominion - Batalha CTB v0.1 (Alaric e inimigos estaticos).
# Cenario e sprites usam a resolucao virtual 1920x1080.
# Os sprites do Coliseu e da exploração ficam em pastas separadas.

init 2 python:

    MD_CTB_CUSTO_ESPECIAL_MD = 12
    MD_CTB_DANO_JOGADOR_VISIVEL_MD = 2.0
    MD_CTB_DANO_INIMIGO_VISIVEL_MD = 1.2
    MD_CTB_DANO_FADE_ENTRADA_MD = 0.18
    MD_CTB_DANO_FADE_SAIDA_MD = 0.30
    MD_CTB_RESULTADO_VISIVEL_MD = 2.0

    MD_CTB_PASTA_ARENA_MD = "images/battle/arena/"
    MD_CTB_PASTA_MONSTROS_MD = "images/battle/monstros/"

    MD_CTB_SPRITES_MD = {
        "alaric": "images/battle/Alaric_atk.png",
        "laura_lobo": MD_CTB_PASTA_MONSTROS_MD + "lobo_estatico.png",
        "laura_javali": MD_CTB_PASTA_MONSTROS_MD + "javali_estatico.png",
        "laura_urso": MD_CTB_PASTA_MONSTROS_MD + "urso_estatico.png",
        "sasha_coliseu": MD_CTB_PASTA_ARENA_MD + "rankF_Gladiador_Ana.png",
        "thokash_coliseu": MD_CTB_PASTA_ARENA_MD + "rankF_Gladiador_Leonino.png",
    }

    MD_CTB_MAPAS_MINA_MD = {
        "mina": 1,
        "mina_fundo": 2,
        "mina_deeper_2": 2,
        "mina_more_deeper_3": 3,
        "mina_abyss_4": 4,
    }
    MD_CTB_MAPAS_FLORESTA_PROFUNDA_MD = ("floresta_fundo", "floresta_fundo_deep", "floresta_fundo_abyss")

    def md_ctb_local_exploracao_md(missao_id):
        if (missao_id not in MD_ENCONTROS_INIMIGOS_MD
                and missao_id not in MD_CHEFES_POR_MAPA_MD.values()):
            return None
        s = renpy.store
        c = s.md_combate_diario_md or {}
        pendente = s.md_encontro_pendente_md or {}
        destino = pendente.get("destino") if pendente.get("tipo") == "avancar" else None
        avancando_floresta = destino if destino in MD_CTB_MAPAS_FLORESTA_PROFUNDA_MD else None
        return (c.get("local_resgate_md") or pendente.get("local_chefe_md")
                or avancando_floresta or pendente.get("origem") or s.comodo_atual)

    def md_ctb_local_floresta_md(missao_id):
        """Identify forest battles, including encounters and church rescue."""
        local = md_ctb_local_exploracao_md(missao_id)
        if local:
            return local == "floresta" or local.startswith("floresta_")
        quest = MD_MISSOES_DIARIAS_CATALOGO_MD.get(missao_id)
        return bool(quest and not quest.get("arena") and renpy.store.comodo_atual == "floresta")

    def md_ctb_arena_md(missao_id):
        quest = MD_MISSOES_DIARIAS_CATALOGO_MD.get(missao_id, {})
        return bool(quest.get("arena") or missao_id in MD_COLISEU_CATALOGOS_MD)

    def md_ctb_cenario_md(missao_id):
        """Select dedicated battle art, falling back to the exploration map."""
        periodo = periodo_cenario_mansao_md()
        local_exploracao = (MD_ORG_LOCAL_CHEFE_MD if missao_id == MD_ORG_CHEFE_MD
                            else md_ctb_local_exploracao_md(missao_id))
        if md_ctb_local_floresta_md(missao_id):
            if local_exploracao in MD_CTB_MAPAS_FLORESTA_PROFUNDA_MD:
                candidato = "images/battle_map/{}.webp".format(local_exploracao)
            else:
                candidato = "images/battle_map/floresta_inicio_{}.png".format(periodo)
            if renpy.loadable(candidato):
                return candidato
        if local_exploracao:
            nivel_mina = MD_CTB_MAPAS_MINA_MD.get(local_exploracao)
            if nivel_mina:
                candidato = "images/battle_map/mina_{}.webp".format(nivel_mina)
                if renpy.loadable(candidato):
                    return candidato
            return imagem_cenario_mansao(local_exploracao)
        if md_ctb_arena_md(missao_id):
            # Os fundos de exploração do Coliseu têm a Valeria desenhada neles.
            for turno in dict.fromkeys((periodo, "evening", "tarde", "manha", "noite")):
                for extensao in (".webp", ".png"):
                    candidato = "images/battle_map/coliseu_{}{}".format(turno, extensao)
                    if renpy.loadable(candidato):
                        return candidato
            return Solid("#19121C")
        candidato = "images/battle_map/floresta_inicio_{}.png".format(periodo)
        if renpy.loadable(candidato):
            return candidato
        return imagem_open_world_md("floresta")

    def md_ctb_abrir_tela_md():
        """Apply one entry fade, not a transition on every CTB refresh."""
        c = renpy.store.md_combate_diario_md or {}
        renpy.show_screen("md_ctb_combate_md")
        if md_ctb_local_floresta_md(c.get("missao")):
            renpy.transition(Fade(0.25, 0.10, 0.35))
        renpy.restart_interaction()


    def md_ctb_sprite_md(identificador):
        caminho = MD_CTB_SPRITES_MD.get(identificador)
        if caminho and renpy.loadable(caminho):
            return caminho
        return None


    def md_ctb_iniciar_md(missao_id):
        s = renpy.store
        md_missoes_virada_dia_md()
        quest = MD_MISSOES_DIARIAS_CATALOGO_MD.get(missao_id)
        inimigo = MD_COMBATES_INIMIGOS_MD.get(missao_id)
        if quest is None or inimigo is None or md_missoes_estado_md(missao_id) != "andamento":
            renpy.notify("Aceite primeiro uma missao de combate.")
            return False

        local_exigido = "coliseu" if quest.get("arena") else "floresta"
        if s.comodo_atual != local_exigido:
            renpy.notify("Va ao local da missao antes de lutar.")
            return False

        if s.md_combate_diario_md and s.md_combate_diario_md.get("resultado") == "lutando":
            renpy.notify("Ja existe um combate em andamento.")
            return False

        item = quest.get("item")
        if item and s.inventario_quantidades.get(item, 0) >= 99:
            renpy.notify("Sem espaco para recolher a carne.")
            return False

        if s.vida_alaric < 1:
            renpy.notify("Alaric precisa recuperar Vida antes de lutar.")
            return False

        renpy.retain_after_load()
        s.md_combate_diario_md = {
            "missao": missao_id,
            "jogador": max(1, min(int(s.vida_alaric), md_sobrevivencia_max_hp_md())),
            "jogador_max": md_sobrevivencia_max_hp_md(),
            "mana": max(0, min(int(s.mana_alaric), md_sobrevivencia_max_mana_md())),
            "mana_max": md_sobrevivencia_max_mana_md(),
            "inimigo": int(inimigo[0]),
            "inimigo_max": int(inimigo[0]),
            "ctb_jogador": 0.0,
            "ctb_inimigo": 0.0,
            "fase": "carregando",
            "defendendo": False,
            "submenu": "",
            "ataques_inimigo_md": 0,
            "sangramento_md": False,
            "acido_md": False,
            "medo_turnos_md": 0,
            "efeitos_md": {},
            "resultado": "lutando",
            "mensagem": "Aguarde a barra de acao. Quando encher, escolha um comando.",
        }
        md_ctb_abrir_tela_md()
        return True


    def md_ctb_mostrar_dano_md(combate, tempo_visivel):
        combate["feedback_dano_md"] = (combate["mensagem"], tempo_visivel)
        combate["mensagem"] = ""


    def md_ctb_proximo_oponente_md(combate):
        vivos = [op for op in combate.get("oponentes_md", []) if op["vida"] > 0]
        if vivos:
            return vivos[combate.get("vez_inimigo_md", 0) % len(vivos)]
        return None


    def md_ctb_tick_md():
        """Atualiza as barras apenas entre acoes e textos de dano."""
        s = renpy.store
        c = s.md_combate_diario_md
        if not c:
            return

        if (c.get("resultado") != "lutando" or c.get("fase") != "carregando"
                or c.get("feedback_dano_md")):
            return

        velocidade = 2.5 + min(1.2, max(0, int(s.nivel_alaric) - 1) * 0.12)
        if habilidade_aprendida_mc("agilidade"):
            velocidade += 0.7
        velocidade = md_ctb_velocidade_jogador_md(c, velocidade)

        inimigo_vel = {
            "laura_lobo": 2.8,
            "laura_javali": 2.0,
            "laura_urso": 1.5,
            "sasha_coliseu": 2.4,
            "thokash_coliseu": 2.7,
        }.get(c["missao"], 2.0)
        efeitos = md_ctb_efeitos_md(c)
        if efeitos.get("gelo", 0) > 0:
            inimigo_vel *= 0.5
        if c.get("tipo") == "rank":
            proximo = md_ctb_proximo_oponente_md(c)
            if proximo and proximo.get("efeitos_classe_md", {}).get("agilidade", 0) > 0:
                inimigo_vel *= 1.5

        c["ctb_jogador"] = min(100.0, c["ctb_jogador"] + velocidade)
        c["ctb_inimigo"] = min(100.0, c["ctb_inimigo"] + inimigo_vel)

        if c["ctb_jogador"] >= 100.0:
            c["fase"] = "jogador"
            c["mensagem"] = "Sua vez! Escolha uma acao."
        elif c["ctb_inimigo"] >= 100.0:
            md_ctb_ataque_inimigo_md()


    def md_ctb_ataque_inimigo_md():
        s = renpy.store
        c = s.md_combate_diario_md
        if not c or c.get("resultado") != "lutando" or c.get("feedback_dano_md"):
            return False

        inimigo = MD_COMBATES_INIMIGOS_MD[c["missao"]]
        oponente = md_ctb_proximo_oponente_md(c)
        if oponente:
            c["vez_inimigo_md"] = c.get("vez_inimigo_md", 0) + 1
            inimigo = (oponente["vida"], oponente["dano_min"], oponente["dano_max"], oponente["nome"])
            c["inimigo_especial_id_md"] = oponente["id"]

        efeitos = md_ctb_efeitos_md(c)
        if efeitos.get("gelo", 0) > 0:
            efeitos["gelo"] -= 1
        habilidade = md_coliseu_escolher_habilidade_md(c, oponente)
        if habilidade:
            ident, nome = habilidade
            mensagem_habilidade = reputacao_texto_md("{} usou {}.", "{} used {}.").format(
                md_coliseu_oponente_nome_md(oponente), __(nome)
            )
            if ident in MD_CTB_BUFFS_MD or ident == "suporte_magico":
                c["mensagem"] = mensagem_habilidade + md_coliseu_habilidade_suporte_md(c, oponente, ident)
                c["ctb_inimigo"] = 0.0
                md_ctb_mostrar_dano_md(c, MD_CTB_DANO_INIMIGO_VISIVEL_MD)
                return True

        especial = md_ctb_turno_inimigo_extra_md(c)
        dano_bruto = renpy.random.randint(inimigo[1], inimigo[2]) + int(c.get("bonus_dano", 0))
        if habilidade:
            fator = MD_CTB_GOLPES_FISICOS_MD.get(ident) or MD_CTB_GOLPES_MAGICOS_MD[ident]
            dano_bruto = int(dano_bruto * fator)
        mensagem_extra = ""

        if especial == "mordida":
            mensagem_extra = __(" MORDIDA!")
            if renpy.random.randint(1, 100) <= 50:
                c["sangramento_md"] = True
                mensagem_extra += __(" Sangramento: -10% de vida por turno.")
        elif especial == "acido":
            c["acido_md"] = True
            mensagem_extra = __(" CUSPE ACIDO! Defesa reduzida em 25% ate ser curado.")
        elif especial == "fear":
            c["medo_turnos_md"] = 3
            mensagem_extra = __(" FEAR! Sua barra CTB enche mais devagar por 3 turnos.")
        elif especial == "pancada":
            dano_bruto *= 2
            mensagem_extra = __(" PANCADA FORTE! Dano dobrado.")

        # Efeitos da classe do Alaric tambem influenciam o ataque inimigo.
        defesa = max(0, md_ctb_defesa_jogador_md(c) // 4)
        esquivou, reducao = md_ctb_efeitos_inimigo_acao_md(c)
        dano = 0 if esquivou else max(1, int(max(1, dano_bruto - defesa) * reducao))
        if c.get("defendendo") and dano:
            dano = max(1, dano // 2)
        c["defendendo"] = False

        if dano:
            c["jogador"] = max(0, c["jogador"] - dano)
            s.vida_alaric = c["jogador"]
        c["ctb_inimigo"] = 0.0
        c["mensagem"] = (__("O inimigo atacou: {} de dano.").format(dano)
                        if not esquivou else __("Alaric esquivou do ataque!"))
        c["mensagem"] += mensagem_extra
        if habilidade:
            detalhe = reputacao_texto_md(" {} de dano.", " {} damage.").format(dano)
            if esquivou:
                detalhe = reputacao_texto_md(" Alaric esquivou do ataque!", " Alaric dodged the attack!")
            elif ident == "bola_fogo" and dano and c["jogador"] > 0:
                efeitos["queimadura_alaric"] = MD_CTB_DURACAO_QUEIMADURA_MD
                detalhe += reputacao_texto_md(" Queimadura por {} turnos.", " Burn for {} turns.").format(
                    MD_CTB_DURACAO_QUEIMADURA_MD)
            c["mensagem"] = mensagem_habilidade + detalhe
        vitoria_no_contra_ataque = False
        if efeitos.get("contra_ataque", 0) > 0 and c["jogador"] > 0:
            efeitos["contra_ataque"] = 0
            revidou = md_ctb_dano_inimigo_skill_md(c, max(1, md_ctb_dano_arma_md()))
            c["mensagem"] += __(" Contra-ataque: {} de dano!").format(revidou)
            vitoria_no_contra_ataque = md_coliseu_alvo_validar_md(c)

        md_ctb_mostrar_dano_md(c, MD_CTB_DANO_INIMIGO_VISIVEL_MD)
        if vitoria_no_contra_ataque:
            md_ctb_concluir_vitoria_md()
        elif c["jogador"] <= 0:
            c["resultado"] = "derrota"
            c["fase"] = "fim"
            # Garante que o personagem nao fique travado com 0 de vida.
            s.vida_alaric = 1
            c["mensagem"] = ("Defeat! The interrupted action was cancelled."
                            if c.get("tipo") == "encontro"
                            else "Derrota! Recupere-se e tente novamente.")
        return True


    def md_ctb_monstros_masculinos_md(combate):
        grupo = combate.get("oponentes_md", ())
        ids = [oponente["id"] for oponente in grupo] if grupo else [combate["missao"]]
        return all(ident in MD_ENCONTROS_INIMIGOS_MD and ident.endswith("_m") for ident in ids)

    def md_ctb_resultado_temporizado_md(combate):
        return bool(combate and (combate.get("cenas_vitoria_md") or combate.get("retorno_automatico_md")))

    def md_ctb_concluir_vitoria_md():
        s = renpy.store
        c = s.md_combate_diario_md
        if not c or c.get("resultado") != "lutando":
            return
        missao_id = c["missao"]

        if c.get("tipo") == "resgate_igreja":
            md_organizacao_vitoria_resgate_md(c)
            return

        if c.get("tipo") in ("encontro", "chefe_guilda"):
            md_organizacao_registrar_abate_md(missao_id)
            c["resultado"] = "vitoria"
            c["fase"] = "fim"
            if c["tipo"] == "encontro":
                md_monstra_registrar_vitoria_md(c)
                c["retorno_automatico_md"] = md_ctb_monstros_masculinos_md(c)
            ganho, niveis = md_xp_recompensa_combate_md(c)
            if c["tipo"] == "chefe_guilda":
                c["mensagem"] = reputacao_texto_md("Chefe derrotado! Volte à Scarlett. {}", "Boss defeated! Return to Scarlett. {}").format(md_xp_mensagem_vitoria_md(ganho, niveis))
            elif md_ctb_resultado_temporizado_md(c):
                c["mensagem"] = md_xp_mensagem_vitoria_md(ganho, niveis)
            else:
                c["mensagem"] = (
                    "Victory! " + md_xp_mensagem_vitoria_md(ganho, niveis)
                    + " Return to exploration to complete your interrupted action."
                )
            return

        if c.get("tipo") == "rank" or missao_id in MD_COLISEU_CATALOGOS_MD:
            # Desafios F-S nunca sao missoes diarias. Cada vitoria
            # conta uma unica vez, mesmo que a tela seja atualizada.
            c["resultado"] = "vitoria"
            c["fase"] = "fim"
            md_monstra_registrar_vitoria_md(c)
            c["retorno_automatico_md"] = md_ctb_monstros_masculinos_md(c)
            mensagem_rank = md_coliseu_rank_registrar_vitoria_md(c)
            if mensagem_rank:
                reputacao_ganhar_xp_md("coliseu")
            ganho, niveis = md_xp_recompensa_combate_md(c)
            c["mensagem"] = md_xp_mensagem_vitoria_md(ganho, niveis)
            if not c["retorno_automatico_md"]:
                c["mensagem"] = "Vitoria no ranking!" + mensagem_rank + " " + c["mensagem"]
            return

        quest = MD_MISSOES_DIARIAS_CATALOGO_MD.get(missao_id)
        if quest is None:
            c["resultado"] = "vitoria"
            c["fase"] = "fim"
            c["mensagem"] = "Vitoria! Combate concluido."
            return

        item = None if quest.get("carnes_meta") else quest.get("item")
        if item and not adicionar_item(item, 1):
            c["resultado"] = "derrota"
            c["fase"] = "fim"
            c["mensagem"] = "Nao foi possivel recolher o item. Libere espaco e tente novamente."
            return

        carnes = (md_missoes_registrar_carnes_md(missao_id)
                if quest.get("carnes_meta") else None)
        if not quest.get("carnes_meta") and md_missoes_estado_md(missao_id) == "andamento":
            renpy.retain_after_load()
            s.md_missoes_diarias_md[missao_id]["estado"] = "pronta"

        c["resultado"] = "vitoria"
        c["fase"] = "fim"
        if quest.get("arena"):
            reputacao_ganhar_xp_md("coliseu")
        ganho, niveis = md_xp_recompensa_combate_md(c)
        if carnes:
            quantidade, atual, meta = carnes
            mensagem = __("Voce conseguiu {} carnes! Progresso {}/{}.").format(quantidade, atual, meta)
            if atual >= meta:
                mensagem += __(" Volte para Laura e entregue a missao.")
        else:
            mensagem = (
                "Vitoria! Volte ao personagem que ofereceu a missao."
                if not item else "Vitoria! Item recolhido. Volte para entregar."
            )
        c["mensagem"] = mensagem + " " + md_xp_mensagem_vitoria_md(ganho, niveis)


    def md_ctb_acao_md(acao):
        s = renpy.store
        c = s.md_combate_diario_md
        if not c or c.get("resultado") != "lutando" or c.get("fase") != "jogador":
            return False

        if acao == "ataque":
            base = md_ctb_dano_arma_md()
            dano = md_ctb_dano_inimigo_skill_md(c, renpy.random.randint(base + 2, base + 12))
            c["mensagem"] = __("Alaric atacou: {} de dano.").format(dano)
            ofensivo = True
        elif acao == "defesa":
            c["defendendo"] = True
            c["mensagem"] = "Alaric assume postura defensiva: proximo dano reduzido."
            ofensivo = False
        else:
            return False

        md_ctb_turno_encerrar_md(c, ofensivo=ofensivo)
        return True


    def md_ctb_usar_item_md(item_id):
        s = renpy.store
        c = s.md_combate_diario_md
        if not c or c.get("resultado") != "lutando" or c.get("fase") != "jogador":
            return False
        if item_id not in ("pocao_vida", "pocao_mana"):
            return False

        if item_id == "pocao_vida":
            if c["jogador"] >= c["jogador_max"]:
                renpy.notify("A Vida ja esta cheia.")
                return False
        elif c["mana"] >= c["mana_max"]:
            renpy.notify("A Mana ja esta cheia.")
            return False

        if not remover_item(item_id, 1):
            renpy.notify("Voce nao possui esta pocao.")
            return False

        if item_id == "pocao_vida":
            anterior = c["jogador"]
            c["jogador"] = min(c["jogador_max"], anterior + 35)
            s.vida_alaric = c["jogador"]
            c["mensagem"] = __("Pocao de Vida: +{} de Vida.").format(c["jogador"] - anterior)
        else:
            anterior = c["mana"]
            c["mana"] = min(c["mana_max"], anterior + 25)
            s.mana_alaric = c["mana"]
            c["mensagem"] = __("Pocao de Mana: +{} de Mana.").format(c["mana"] - anterior)

        md_ctb_turno_encerrar_md(c, ofensivo=False)
        return True


    def md_ctb_chance_recuar_md(c):
        # Base 50%; extra enemies make escape harder; agility helps.
        vivos = sum(1 for op in c.get("oponentes_md", []) if op["vida"] > 0)
        chance = 50 - 10 * max(0, vivos - 1)
        if habilidade_aprendida_mc("agilidade"):
            chance += 15
        return max(10, min(90, chance))

    def md_ctb_recuar_md():
        c = renpy.store.md_combate_diario_md
        if not c or c.get("resultado") != "lutando" or c.get("fase") != "jogador":
            return False
        chance = md_ctb_chance_recuar_md(c)
        renpy.retain_after_load()
        if renpy.random.randint(1, 100) <= chance:
            c["ctb_jogador"] = 0.0
            c["resultado"] = "fuga"
            c["fase"] = "fim"
            renpy.notify(reputacao_texto_md("Você conseguiu recuar!", "You escaped!"))
            md_ctb_sair_md()
            return True
        aviso = reputacao_texto_md("Falha ao recuar! Você perdeu o turno.", "Escape failed! You lost your turn.")
        c["mensagem"] = aviso
        renpy.notify(aviso)
        md_ctb_turno_encerrar_md(c, ofensivo=False)
        return False

    def md_ctb_abrir_cena_vitoria_md():
        combate = md_combate_diario_md
        if not combate or combate.get("resultado") != "vitoria":
            return
        fila = combate.get("cenas_vitoria_md", ())
        # Uma cena pode ter saído da pasta desde que o combate foi salvo.
        pendentes = [(npc, numero) for npc, numero in fila if md_monstra_cena_numero_md(npc, numero)]
        if len(pendentes) != len(fila):
            renpy.retain_after_load()
            combate["cenas_vitoria_md"] = pendentes
        if pendentes:
            npc, numero = pendentes[0]
            renpy.show_screen("md_monstra_dialogo_vitoria_md", npc=npc, numero=numero)
            renpy.transition(Fade(0.45, 0.10, 0.30))
            renpy.restart_interaction()
        else:
            md_ctb_sair_md()

    def md_ctb_avancar_cena_vitoria_md(npc, numero):
        combate = md_combate_diario_md
        fila = combate.get("cenas_vitoria_md", ()) if combate else ()
        if not fila or fila[0] != (npc, numero):
            return
        renpy.hide_screen("md_monstra_dialogo_vitoria_md")
        renpy.hide_screen("md_monstra_cena_vitoria_md")
        renpy.retain_after_load()
        combate["cenas_vitoria_md"] = fila[1:]
        md_ctb_abrir_cena_vitoria_md()

    def md_ctb_sair_md(reabrir_alianca=True, atualizar=True):
        """Finaliza CTB; conclui a coleta/movimento apenas apos vitoria."""
        s = renpy.store
        combate = s.md_combate_diario_md
        if combate and (combate.get("resultado") == "lutando" or combate.get("cenas_vitoria_md")):
            return
        pendente = s.md_encontro_pendente_md
        venceu_encontro = bool(combate and combate.get("tipo") == "encontro" and combate.get("resultado") == "vitoria" and pendente)
        if combate is not None or pendente is not None:
            renpy.retain_after_load()
        if combate and combate.get("resultado") in ("vitoria", "derrota", "fuga"):
            md_sobrevivencia_encerrar_combate_md(combate)
        s.md_combate_diario_md = None
        s.md_encontro_pendente_md = None
        renpy.hide_screen("md_ctb_combate_md")
        if combate and combate.get("resultado") == "derrota":
            md_ferimentos_derrota_md(combate)
        if venceu_encontro:
            md_encontro_resolver_pendente_md(pendente)
        if reabrir_alianca and combate and combate.get("resultado") == "vitoria":
            md_monstra_oferecer_md()
        if atualizar:
            renpy.restart_interaction()

    def md_ctb_reconciliar_load_md():
        """Rebuild transient screens from the loaded game state, not the old stack."""
        s = renpy.store
        renpy.hide_screen("md_monstra_alianca_md")
        renpy.hide_screen("md_monstra_dialogo_vitoria_md")
        renpy.hide_screen("md_monstra_cena_vitoria_md")
        renpy.hide_screen("md_ctb_combate_md")
        combate = s.md_combate_diario_md
        if combate and (combate.get("resultado") == "lutando" or md_ctb_resultado_temporizado_md(combate)):
            renpy.show_screen("md_ctb_combate_md")
            return
        if combate and combate.get("resultado") in ("vitoria", "derrota", "fuga"):
            # Rewards were processed by the battle result already. Only run
            # the normal exit once, which clears the interrupted action.
            md_ctb_sair_md(reabrir_alianca=False, atualizar=False)
        elif combate is not None or s.md_encontro_pendente_md is not None:
            # An orphaned encounter cannot be resumed without its battle.
            renpy.retain_after_load()
            s.md_combate_diario_md = None
            s.md_encontro_pendente_md = None
        md_monstra_oferecer_md()


transform md_ctb_texto_dano_md(tempo_visivel):
    alpha 0.0
    easein MD_CTB_DANO_FADE_ENTRADA_MD alpha 1.0
    pause tempo_visivel
    easeout MD_CTB_DANO_FADE_SAIDA_MD alpha 0.0


# Interface visual CTB - 1920x1080.
init 3 python:
    def md_ctb_botao_arte_md(arte, sufixo, rotulo_ingles=None):
        caminho = MD_CTB_ARTE_UI_MD + "botao_" + arte + sufixo + ".png"
        tamanho = (198, 114)
        imagem = Transform(caminho, xysize=tamanho)

        if rotulo_ingles is None:
            return imagem

        # A faixa vem do mesmo PNG, inclusive quando o botao esta em hover.
        fundo_rotulo = Transform(caminho, crop=(10, 105, 212, 10), xysize=(180, 34))
        rotulo = Text(rotulo_ingles, size=22, bold=True, color="#FFF0D3")
        rotulo_centralizado = Fixed(Transform(rotulo, xalign=0.5), xysize=(198, 28))
        return Composite(tamanho, (0, 0), imagem, (9, 60), fundo_rotulo, (0, 66), rotulo_centralizado)


screen md_ctb_barra_ui_md(rotulo, atual, maximo, largura=285):
    vbox:
        spacing 3
        hbox:
            xsize largura
            text rotulo:
                size 17
                bold True
                color "#E9D6AC"
            null width 12
            text "{}/{}".format(atual, maximo):
                size 17
                color "#FFF8E9"
                xalign 1.0
        bar:
            value StaticValue(max(0, min(atual, maximo)), max(1, maximo))
            xsize largura
            ysize 16
            left_bar Transform(MD_CTB_ARTE_UI_MD + MD_CTB_BARRAS_UI_MD[rotulo] + ".png", xysize=(largura, 16))
            right_bar Solid("#392B2A")


screen md_ctb_oponente_ui_md(c, nome, vida, vida_max, centro, indice=None):
    $ selecionado = indice is not None and indice == c.get("alvo_md")
    $ pode_alvo = indice is not None and vida > 0 and c["fase"] == "jogador" and c["resultado"] == "lutando" and not c.get("feedback_dano_md")
    frame:
        xpos centro
        xanchor 0.5
        ypos 30
        xsize 390
        padding (2, 2)
        background Solid("#D7B16A" if selecionado else "#6D5940")
        frame:
            xfill True
            padding (16, 10)
            background Solid("#18171BEF")
            vbox:
                spacing 5
                text __(nome).upper():
                    xalign 0.5
                    xmaximum 350
                    textalign 0.5
                    size 22
                    bold True
                    color "#F4D9A0"
                use md_ctb_barra_ui_md("HP", vida, vida_max, 350)
                use md_ctb_barra_ui_md("CTB", int(c["ctb_inimigo"]), 100, 350)
                if indice is not None:
                    textbutton reputacao_texto_md("ALVO" if selecionado else "Selecionar alvo", "TARGET" if selecionado else "Select target"):
                        xalign 0.5
                        text_size 17
                        sensitive pode_alvo
                        action Function(md_coliseu_alvo_mudar_md, indice)


screen md_ctb_medidor_jogador_ui_md(rotulo, atual, maximo, linha):
    text "{}/{}".format(atual, maximo):
        xpos 517
        xanchor 1.0
        ypos (linha - 26)
        size 17
        color "#FFF0D3"

    bar:
        xpos 228
        ypos linha
        xysize (287, 17)
        value StaticValue(max(0, min(atual, maximo)), max(1, maximo))
        left_bar Transform(MD_CTB_ARTE_UI_MD + MD_CTB_BARRAS_UI_MD[rotulo] + ".png", xysize=(287, 17))
        right_bar Null()


screen md_ctb_painel_ui_md(c, feedback_dano):
    $ painel = MD_CTB_ARTE_UI_MD + "hud_combate.png"
    $ em_ingles = _preferences.language == "english"

    fixed:
        xpos 20
        ypos 780
        xysize (1880, 292)

        # A imagem contem a moldura, o retrato, as divisoes e o cenario do HUD.
        add Transform(painel, crop=(0, 188, 2172, 337), xysize=(1880, 292))

        # Mantem o retrato da arte como padrao e aceita um retrato dedicado.
        if renpy.loadable("images/battle/alaric_portrait.png"):
            add Transform("images/battle/alaric_portrait.png", xysize=(141, 204), fit="cover"):
                xpos 56
                ypos 51

        text reputacao_texto_md("Nível {}", "Level {}").format(nivel_alaric):
            xpos 516
            xanchor 1.0
            ypos 44
            size 19
            color "#F4D9A0"

        use md_ctb_medidor_jogador_ui_md("HP", c["jogador"], c["jogador_max"], 117)
        use md_ctb_medidor_jogador_ui_md("MP", c["mana"], c["mana_max"], 174)
        use md_ctb_medidor_jogador_ui_md("CTB", int(c["ctb_jogador"]), 100, 232)

        if em_ingles:
            add Transform(painel, crop=(651, 259, 151, 4), xysize=(131, 22)):
                xpos 563
                ypos 39
            text "ATTRIBUTES":
                xpos 628
                xanchor 0.5
                ypos 41
                size 16
                bold True
                color "#FFF0D3"

        for valor, linha in (
            (md_ctb_dano_arma_md(), 89),
            (md_ctb_defesa_jogador_md(c), 122),
            ("{}%".format(int(c["ctb_jogador"])), 153),
        ):
            text str(valor):
                xpos 691
                xanchor 1.0
                ypos linha
                size 20
                color "#FFF0D3"

        # O texto de exemplo da arte e substituido pela chance calculada.
        add Transform(painel, crop=(897, 413, 315, 25), xysize=(273, 31)):
            xpos 777
            ypos 225

        if not feedback_dano and c["resultado"] == "lutando":
            $ chance = md_ctb_chance_recuar_md(c)
            if c["fase"] == "jogador" and not c.get("submenu"):
                text reputacao_texto_md("Chance de recuar: {}", "Retreat chance: {}").format("{color=#FFE166}" + str(chance) + "%{/color}"):
                    xpos 785
                    ypos 225
                    size 19
                    bold True
                    color "#FFF0D3"
            else:
                textbutton reputacao_texto_md("Recuar ({}%)", "Retreat ({}%)").format(chance):
                    xpos 781
                    ypos 220
                    text_size 18
                    sensitive c["fase"] == "jogador"
                    action Function(md_ctb_recuar_md)

        $ status = md_ctb_status_jogador_md(c)
        if status:
            text status:
                xpos 1100
                ypos 225
                xmaximum 690
                size 17
                color "#FFB5A5"

        fixed:
            xpos 751
            ypos 63
            xysize (1054, 48)
            if feedback_dano:
                text __(feedback_dano[0]):
                    at md_ctb_texto_dano_md(feedback_dano[1])
                    size 21
                    color "#FFFFFF"
                    xmaximum 1054
            elif c["mensagem"]:
                text __(c["mensagem"]):
                    size 21
                    color "#FFF5E1"
                    xmaximum 1054

        fixed:
            xpos 751
            ypos 108
            xysize (1054, 114)

            if not feedback_dano and c["resultado"] != "lutando":
                hbox:
                    yalign 0.5
                    spacing 24
                    text (__("VITORIA") if c["resultado"] == "vitoria" else __("DERROTA")):
                        size 30
                        bold True
                        color ("#92D28C" if c["resultado"] == "vitoria" else "#FF9292")
                    if not md_ctb_resultado_temporizado_md(c):
                        textbutton (__("Voltar à mansão") if c["resultado"] == "derrota" else __("Voltar ao cenario")):
                            text_size 25
                            action Function(md_ctb_sair_md)

            elif not feedback_dano and c["fase"] == "jogador":
                if c.get("submenu") == "skill":
                    hbox:
                        spacing 16
                        viewport:
                            xsize 860
                            ysize 108
                            mousewheel True
                            draggable True
                            scrollbars "vertical"
                            vbox:
                                spacing 4
                                for ident, nome, classe, custo, efeito in md_ctb_skills_disponiveis_md():
                                    textbutton "{} ({}) - {} MP".format(__(nome), __(classe), custo):
                                        text_size 20
                                        sensitive c["mana"] >= custo
                                        tooltip __(efeito)
                                        action Function(md_ctb_skill_usar_md, ident)
                        textbutton __("Voltar"):
                            text_size 23
                            action SetDict(md_combate_diario_md, "submenu", "")
                elif c.get("submenu") == "item":
                    hbox:
                        yalign 0.5
                        spacing 20
                        textbutton __("Vida (+35) - x{}").format(inventario_quantidades.get("pocao_vida", 0)):
                            text_size 23
                            sensitive inventario_quantidades.get("pocao_vida", 0) > 0
                            action Function(md_ctb_usar_item_md, "pocao_vida")
                        textbutton "Mana (+25) - x{}".format(inventario_quantidades.get("pocao_mana", 0)):
                            text_size 23
                            sensitive inventario_quantidades.get("pocao_mana", 0) > 0
                            action Function(md_ctb_usar_item_md, "pocao_mana")
                        textbutton __("Voltar"):
                            text_size 23
                            action SetDict(md_combate_diario_md, "submenu", "")
                else:
                    hbox:
                        spacing 12
                        for arte, nome_pt, nome_en, comando, disponivel in (
                            ("ataque", "ATAQUE", "ATTACK", Function(md_ctb_acao_md, "ataque"), True),
                            ("defesa", "DEFESA", "GUARD", Function(md_ctb_acao_md, "defesa"), True),
                            ("habilidades", "HABILIDADES", "SKILLS", SetDict(md_combate_diario_md, "submenu", "skill"), bool(md_ctb_skills_disponiveis_md())),
                            ("itens", "ITENS", "ITEMS", SetDict(md_combate_diario_md, "submenu", "item"), True),
                            ("recuar", "RECUAR", "RETREAT", Function(md_ctb_recuar_md), True),
                        ):
                            $ rotulo_ingles = nome_en if em_ingles else None
                            $ normal = md_ctb_botao_arte_md(arte, "", rotulo_ingles)
                            imagebutton:
                                idle normal
                                insensitive Transform(normal, matrixcolor=BrightnessMatrix(-0.23))
                                sensitive disponivel
                                action comando
                                tooltip (nome_en if em_ingles else nome_pt)

            elif not feedback_dano:
                text __("Carregando barras CTB..."):
                    yalign 0.5
                    size 25
                    color "#E9C477"


screen md_ctb_combate_md():
    modal bool(md_combate_diario_md)
    zorder 280

    $ c = md_combate_diario_md

    if c:
        $ feedback_dano = c.get("feedback_dano_md")
        $ missao_id = c["missao"]
        $ grupo_ui = c.get("oponentes_md", [])

        # Mapa original e periodo do dia continuam sendo escolhidos pelo CTB.
        add Transform(md_ctb_cenario_md(missao_id), xysize=(1920, 1080))
        add Solid("#06081018")

        frame:
            xpos 24
            ypos 30
            xsize 258
            padding (2, 2)
            background Solid("#806641")
            frame:
                xfill True
                padding (16, 12)
                background Solid("#18171BEF")
                vbox:
                    spacing 8
                    text reputacao_texto_md("COMBATE", "BATTLE"):
                        color "#E9C477"
                        size 22
                        bold True
                    if len(grupo_ui) > 1:
                        text reputacao_texto_md("Inimigos: {}/{}", "Enemies: {}/{}").format(sum(1 for op in grupo_ui if op["vida"] > 0), len(grupo_ui)):
                            color "#FFF5E1"
                            size 18
                    else:
                        text reputacao_texto_md("Inimigos: {}/1", "Enemies: {}/1").format(1 if c["inimigo"] > 0 else 0):
                            color "#FFF5E1"
                            size 18

        # Arena em primeira pessoa. Alaric fica no rodape; os oponentes
        # conservam seus sprites e a selecao de alvo original do Coliseu.
        if len(grupo_ui) > 1:
            for indice, op in enumerate(grupo_ui):
                $ centro = int(1920 * (indice + 1) / (len(grupo_ui) + 1))
                $ imagem_op = md_ctb_sprite_md(op["id"])
                $ nome_op = md_coliseu_oponente_nome_md(op)
                $ hp_op = c["inimigo"] if indice == c.get("alvo_md") else op["vida"]
                if hp_op > 0:
                    if imagem_op:
                        add Transform(imagem_op, xysize=(560, 540), fit="contain"):
                            xpos centro
                            xanchor 0.5
                            ypos 240
                    else:
                        text nome_op:
                            xpos centro
                            xanchor 0.5
                            ypos 485
                            size 36
                            color "#FFF0C4"
                    if c["fase"] == "jogador" and c["resultado"] == "lutando" and not feedback_dano:
                        imagebutton:
                            idle Solid("#00000000", xysize=(440, 500))
                            xpos centro
                            xanchor 0.5
                            ypos 240
                            action Function(md_coliseu_alvo_mudar_md, indice)
                    use md_ctb_oponente_ui_md(c, nome_op, hp_op, op["vida_max"], centro, indice)
        else:
            if grupo_ui:
                $ arte_inimigo = md_ctb_sprite_md(grupo_ui[0]["id"])
                $ nome_inimigo = md_coliseu_oponente_nome_md(grupo_ui[0])
            else:
                $ arte_inimigo = md_ctb_sprite_md(missao_id)
                $ nome_inimigo = md_organizacao_inimigo_nome_md(missao_id) if missao_id in MD_ORG_INIMIGOS_NOMES_MD else __(MD_COMBATES_INIMIGOS_MD[missao_id][3])
            if arte_inimigo:
                add Transform(arte_inimigo, xysize=(760, 570), fit="contain"):
                    xpos 960
                    xanchor 0.5
                    ypos 210
            else:
                text nome_inimigo:
                    xalign 0.5
                    ypos 460
                    size 52
                    bold True
                    color "#FFFFFF"
            use md_ctb_oponente_ui_md(c, nome_inimigo, c["inimigo"], c["inimigo_max"], 960)

        use md_ctb_painel_ui_md(c, feedback_dano)

        # So volta a carregar CTB ou mostra o resultado quando o texto sumir.
        if feedback_dano:
            timer (MD_CTB_DANO_FADE_ENTRADA_MD + feedback_dano[1] + MD_CTB_DANO_FADE_SAIDA_MD):
                action SetDict(c, "feedback_dano_md", None)
        elif c.get("cenas_vitoria_md"):
            if not (renpy.get_screen("md_monstra_dialogo_vitoria_md") or renpy.get_screen("md_monstra_cena_vitoria_md")):
                timer MD_CTB_RESULTADO_VISIVEL_MD action Function(md_ctb_abrir_cena_vitoria_md)
        elif c.get("retorno_automatico_md"):
            timer MD_CTB_RESULTADO_VISIVEL_MD action Function(md_ctb_sair_md, reabrir_alianca=False)
        elif c["resultado"] == "derrota":
            timer 1.2 action Function(md_ctb_sair_md)
        elif c["resultado"] == "lutando" and c["fase"] == "carregando":
            timer 0.1 repeat True action Function(md_ctb_tick_md)

    else:
        timer 0.01 modal False action Hide("md_ctb_combate_md")

    if c and (c.get("feedback_dano_md") or md_ctb_resultado_temporizado_md(c)):
        key "K_ESCAPE" action NullAction()
        key "game_menu" action NullAction()
    else:
        key "K_ESCAPE" action (Function(md_ctb_recuar_md) if c and c.get("resultado") == "lutando" else Function(md_ctb_sair_md))
        key "game_menu" action (Function(md_ctb_recuar_md) if c and c.get("resultado") == "lutando" else Function(md_ctb_sair_md))


screen md_monstra_dialogo_vitoria_md(npc, numero):
    modal True
    zorder 330
    $ cena = md_monstra_cena_numero_md(npc, numero)
    $ sair = Function(md_ctb_avancar_cena_vitoria_md, npc, numero)

    if cena:
        $ _, inicio, final = cena
        $ nome = md_monstra_nome_md(npc)
        $ continuar = [Hide("md_monstra_dialogo_vitoria_md"), Show("md_cenas_narrativas_visualizador", MD_MONSTRA_FADE_CENA_MD,
            _tag="md_monstra_cena_vitoria_md", numero=numero, inicio=inicio, final=final,
            personagem_id=npc, tipo="monstros", nome_personagem=nome, apos_vitoria=True)]

        use md_monstra_abertura_cena_md(nome, md_monstra_fala_cena_md(npc, numero), continuar)
    else:
        timer 0.01 action sair

    key "K_ESCAPE" action sair
    key "game_menu" action sair
