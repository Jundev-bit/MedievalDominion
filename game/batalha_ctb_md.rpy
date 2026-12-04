# -*- coding: utf-8 -*-
# Medieval Dominion - Batalha CTB v0.1 (Alaric e inimigos estaticos).
# Cenario e sprites usam a resolucao virtual 1920x1080.
# Coloque as artes em game/images/battle/; ha fallback se ausentes.

init 2 python:

    MD_CTB_CUSTO_ESPECIAL_MD = 12
    MD_CTB_DANO_JOGADOR_VISIVEL_MD = 2.0
    MD_CTB_DANO_INIMIGO_VISIVEL_MD = 1.2
    MD_CTB_DANO_FADE_ENTRADA_MD = 0.18
    MD_CTB_DANO_FADE_SAIDA_MD = 0.30

    MD_CTB_SPRITES_MD = {
        "alaric": "images/battle/Alaric_atk.png",
        "laura_lobo": "images/battle/lobo_estatico.png",
        "laura_javali": "images/battle/javali_estatico.png",
        "laura_urso": "images/battle/urso_estatico.png",
        "sasha_coliseu": "images/battle/gladiador_estatico.png",
        "thokash_coliseu": "images/battle/gladiador_estatico.png",
    }

    def md_ctb_local_floresta_md(missao_id):
        """Identify forest battles, including encounters and church rescue."""
        s = renpy.store
        c = s.md_combate_diario_md or {}
        if missao_id in MD_ENCONTROS_INIMIGOS_MD:
            pendente = s.md_encontro_pendente_md or {}
            local = c.get("local_resgate_md") or pendente.get("origem") or s.comodo_atual
            return local == "floresta" or local.startswith("floresta_")
        quest = MD_MISSOES_DIARIAS_CATALOGO_MD.get(missao_id)
        return bool(quest and not quest.get("arena") and s.comodo_atual == "floresta")

    def md_ctb_cenario_md(missao_id):
        """Use the dedicated forest battle art at the current in-game hour."""
        periodo = periodo_cenario_mansao_md()
        if md_ctb_local_floresta_md(missao_id):
            candidato = "images/battle_map/floresta_inicio_{}.png".format(periodo)
            if renpy.loadable(candidato):
                return candidato
        if missao_id in MD_ENCONTROS_INIMIGOS_MD:
            pendente = renpy.store.md_encontro_pendente_md or {}
            return imagem_cenario_mansao(pendente.get("origem", renpy.store.comodo_atual))
        # Rank F-S uses its own catalog, not the daily quest catalog.
        arena = (bool(MD_MISSOES_DIARIAS_CATALOGO_MD.get(missao_id, {}).get("arena"))
                 or missao_id in MD_COLISEU_CATALOGOS_MD)
        local = "coliseu" if arena else "floresta"
        nome = "coliseu" if arena else "floresta_inicio"
        candidato = "images/battle_map/{}_{}.png".format(nome, periodo)
        if renpy.loadable(candidato):
            return candidato
        return imagem_open_world_md(local)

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
        grupo = c.get("oponentes_md", [])
        if grupo:
            vivos = [op for op in grupo if op["vida"] > 0]
            if vivos:
                op = vivos[c.get("vez_inimigo_md", 0) % len(vivos)]
                c["vez_inimigo_md"] = c.get("vez_inimigo_md", 0) + 1
                inimigo = (op["vida"], op["dano_min"], op["dano_max"], op["nome"])
                c["inimigo_especial_id_md"] = op["id"]
        especial = md_ctb_turno_inimigo_extra_md(c)
        dano_bruto = renpy.random.randint(inimigo[1], inimigo[2]) + int(c.get("bonus_dano", 0))
        mensagem_extra = ""

        if especial == "mordida":
            mensagem_extra = " MORDIDA!"
            if renpy.random.randint(1, 100) <= 50:
                c["sangramento_md"] = True
                mensagem_extra += " Sangramento: -10% de vida por turno."
        elif especial == "acido":
            c["acido_md"] = True
            mensagem_extra = " CUSPE ACIDO! Defesa reduzida em 25% ate ser curado."
        elif especial == "fear":
            c["medo_turnos_md"] = 3
            mensagem_extra = " FEAR! Sua barra CTB enche mais devagar por 3 turnos."
        elif especial == "pancada":
            dano_bruto *= 2
            mensagem_extra = " PANCADA FORTE! Dano dobrado."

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
        c["mensagem"] = ("O inimigo atacou: {} de dano.".format(dano)
                        if not esquivou else "Alaric esquivou do ataque!")
        c["mensagem"] += mensagem_extra
        efeitos = md_ctb_efeitos_md(c)
        if efeitos.get("gelo", 0) > 0:
            efeitos["gelo"] -= 1
        vitoria_no_contra_ataque = False
        if efeitos.get("contra_ataque", 0) > 0 and c["jogador"] > 0:
            efeitos["contra_ataque"] = 0
            revidou = md_ctb_dano_inimigo_skill_md(c, max(1, md_ctb_dano_arma_md()))
            c["mensagem"] += " Contra-ataque: {} de dano!".format(revidou)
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


    def md_ctb_concluir_vitoria_md():
        s = renpy.store
        c = s.md_combate_diario_md
        if not c or c.get("resultado") != "lutando":
            return
        missao_id = c["missao"]

        if c.get("tipo") == "resgate_igreja":
            md_organizacao_vitoria_resgate_md(c)
            return

        if c.get("tipo") == "encontro":
            md_organizacao_registrar_abate_md(missao_id)
            c["resultado"] = "vitoria"
            c["fase"] = "fim"
            md_monstra_registrar_vitoria_md(c)
            ganho, niveis = md_xp_recompensa_combate_md(c)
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
            mensagem_rank = md_coliseu_rank_registrar_vitoria_md(c)
            if mensagem_rank:
                reputacao_ganhar_xp_md("coliseu")
            ganho, niveis = md_xp_recompensa_combate_md(c)
            c["mensagem"] = (
                "Vitoria no ranking!" + mensagem_rank
                + " " + md_xp_mensagem_vitoria_md(ganho, niveis)
            )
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
            mensagem = "Voce conseguiu {} carnes! Progresso {}/{}.".format(quantidade, atual, meta)
            if atual >= meta:
                mensagem += " Volte para Laura e entregue a missao."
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
            c["mensagem"] = "Alaric atacou: {} de dano.".format(dano)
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
            c["mensagem"] = "Pocao de Vida: +{} de Vida.".format(c["jogador"] - anterior)
        else:
            anterior = c["mana"]
            c["mana"] = min(c["mana_max"], anterior + 25)
            s.mana_alaric = c["mana"]
            c["mensagem"] = "Pocao de Mana: +{} de Mana.".format(c["mana"] - anterior)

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

    def md_ctb_sair_md(reabrir_alianca=True, atualizar=True):
        """Finaliza CTB; conclui a coleta/movimento apenas apos vitoria."""
        s = renpy.store
        combate = s.md_combate_diario_md
        if combate and combate.get("resultado") == "lutando":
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
        renpy.hide_screen("md_ctb_combate_md")
        combate = s.md_combate_diario_md
        if combate and combate.get("resultado") == "lutando":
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


screen md_ctb_combate_md():
    modal bool(md_combate_diario_md)
    zorder 280

    $ c = md_combate_diario_md

    if c:
        $ feedback_dano = c.get("feedback_dano_md")
        $ missao_id = c["missao"]
        $ arte_alaric = md_ctb_sprite_md("alaric")
        $ arte_inimigo = md_ctb_sprite_md(missao_id)
        $ nome_inimigo = md_organizacao_inimigo_nome_md(missao_id) if missao_id in MD_ENCONTROS_INIMIGOS_MD else __(MD_COMBATES_INIMIGOS_MD[missao_id][3])

        add Transform(md_ctb_cenario_md(missao_id), xysize=(1920, 1080))

        # Camada leve para tornar barras e personagens mais legiveis.
        add Solid("#06081025")

        # Um unico PNG fixo para todas as acoes de Alaric.
        # Mantem o tamanho/posicao da antiga alternativa estatica.
        if arte_alaric:
            add Transform(arte_alaric, xysize=(440, 500), fit="contain"):
                xpos 210
                ypos 330
        else:
            text "ALARIC":
                xpos 300
                ypos 465
                size 58
                bold True
                color "#FFF0C4"

        # Tamanho e posicao dos sprites individuais permanecem intactos.
        # Somente as lutas 1v2 precisam distribuir dois sprites na arena.
        if len(c.get("oponentes_md", [])) > 1:
            for indice, op in enumerate(c["oponentes_md"]):
                if op["vida"] > 0:
                    $ imagem_op = md_ctb_sprite_md(op["id"])
                    if imagem_op:
                        add Transform(imagem_op, xysize=(350, 270), fit="contain"):
                            xpos (1090 + indice * 300)
                            ypos 505
                    else:
                        text op["nome"]:
                            xpos (1090 + indice * 300)
                            ypos 550
                            size 30
        elif arte_inimigo:
            add Transform(arte_inimigo, xysize=(850, 500), fit="contain"):
                xpos 1190
                ypos 300
        else:
            text nome_inimigo:
                xpos 1240
                ypos 450
                size 58
                bold True
                color "#FFFFFF"

        frame:
            xpos 55
            ypos 30
            xsize 495
            padding (18, 13)
            background Solid("#21191BEF")

            vbox:
                spacing 6

                text __("ALARIC - NIVEL {}").format(nivel_alaric):
                    size 26
                    bold True
                    color "#F4D9A0"

                text __("VIDA: {}/{}").format(c["jogador"], c["jogador_max"]):
                    size 20
                    color "#FFFFFF"

                bar:
                    value StaticValue(c["jogador"], c["jogador_max"])
                    xsize 435
                    ysize 14
                    left_bar Solid("#6DC87C")
                    right_bar Solid("#453737")

                text __("MANA: {}/{}").format(c["mana"], c["mana_max"]):
                    size 20
                    color "#FFFFFF"

                bar:
                    value StaticValue(c["mana"], c["mana_max"])
                    xsize 435
                    ysize 13
                    left_bar Solid("#5799E0")
                    right_bar Solid("#453737")

                text "CTB: {}%".format(int(c["ctb_jogador"])):
                    size 19
                    color "#E9C477"

                bar:
                    value StaticValue(int(c["ctb_jogador"]), 100)
                    xsize 435
                    ysize 15
                    left_bar Solid("#E6B34C")
                    right_bar Solid("#453737")

                if md_ctb_status_jogador_md(c):
                    text md_ctb_status_jogador_md(c):
                        size 18
                        color "#FFB5A5"
                        xmaximum 440

        frame:
            xpos 1370
            ypos 30
            xsize 495
            padding (18, 13)
            background Solid("#21191BEF")

            vbox:
                spacing 6

                text nome_inimigo.upper():
                    size 26
                    bold True
                    color "#F4D9A0"

                text __("VIDA: {}/{}").format(c["inimigo"], c["inimigo_max"]):
                    size 20
                    color "#FFFFFF"

                bar:
                    value StaticValue(c["inimigo"], c["inimigo_max"])
                    xsize 435
                    ysize 14
                    left_bar Solid("#C9605C")
                    right_bar Solid("#453737")

                if len(c.get("oponentes_md", [])) > 1:
                    # Jogador escolhe qual dos dois inimigos atacar.
                    for indice, op in enumerate(c["oponentes_md"]):
                        textbutton "{}: {}/{} HP{}".format(
                            op["nome"], op["vida"], op["vida_max"],
                            reputacao_texto_md(" <ALVO>", " <TARGET>") if indice == c.get("alvo_md") else ""
                        ):
                            text_size 19
                            sensitive (op["vida"] > 0 and c["fase"] == "jogador"
                                    and c["resultado"] == "lutando")
                            action Function(md_coliseu_alvo_mudar_md, indice)

                text "CTB: {}%".format(int(c["ctb_inimigo"])):
                    size 19
                    color "#E9C477"

                bar:
                    value StaticValue(int(c["ctb_inimigo"]), 100)
                    xsize 435
                    ysize 15
                    left_bar Solid("#E6B34C")
                    right_bar Solid("#453737")

        frame:
            xpos 170
            ypos 830
            xsize 1580
            ysize 225
            padding (25, 18)
            background Solid("#21191BF2")

            vbox:
                spacing 13

                if feedback_dano:
                    text feedback_dano[0]:
                        at md_ctb_texto_dano_md(feedback_dano[1])
                        size 25
                        color "#FFFFFF"
                        xmaximum 1510
                elif c["mensagem"]:
                    text c["mensagem"]:
                        size 25
                        color "#FFFFFF"
                        xmaximum 1510

                if not feedback_dano and c["resultado"] != "lutando":
                    hbox:
                        spacing 22

                        text (__("VITORIA") if c["resultado"] == "vitoria" else __("DERROTA")):
                            size 28
                            bold True
                            color ("#92D28C" if c["resultado"] == "vitoria" else "#FF9292")

                        # Derrota sempre retorna a mansao, vitoria ao local atual.
                        textbutton (__("Voltar à mansão") if c["resultado"] == "derrota" else __("Voltar ao cenario")):
                            text_size 27
                            action Function(md_ctb_sair_md)

                elif not feedback_dano and c["fase"] == "jogador":
                    if c.get("submenu") == "skill":
                        $ skills_disponiveis = md_ctb_skills_disponiveis_md()
                        hbox:
                            spacing 20
                            viewport:
                                xsize 1280
                                ysize 116
                                mousewheel True
                                draggable True
                                scrollbars "vertical"
                                vbox:
                                    spacing 5
                                    for ident, nome, classe, custo, efeito in skills_disponiveis:
                                        textbutton "{} ({}) - {} MP".format(__(nome), __(classe), custo):
                                            text_size 20
                                            sensitive c["mana"] >= custo
                                            tooltip __(efeito)
                                            action Function(md_ctb_skill_usar_md, ident)
                            textbutton __("Voltar"):
                                text_size 24
                                action SetDict(md_combate_diario_md, "submenu", "")
                    elif c.get("submenu") == "item":
                        hbox:
                            spacing 28

                            textbutton __("Vida (+35) - x{}").format(inventario_quantidades.get("pocao_vida", 0)):
                                text_size 25
                                sensitive inventario_quantidades.get("pocao_vida", 0) > 0
                                action Function(md_ctb_usar_item_md, "pocao_vida")

                            textbutton "Mana (+25) - x{}".format(inventario_quantidades.get("pocao_mana", 0)):
                                text_size 25
                                sensitive inventario_quantidades.get("pocao_mana", 0) > 0
                                action Function(md_ctb_usar_item_md, "pocao_mana")

                            textbutton __("Voltar"):
                                text_size 25
                                action SetDict(md_combate_diario_md, "submenu", "")

                    else:
                        hbox:
                            spacing 25

                            textbutton __("ATAQUE"):
                                xsize 310
                                text_xalign 0.5
                                text_size 27
                                background Solid("#423039")
                                hover_background Solid("#7A4D40")
                                padding (12, 12)
                                action Function(md_ctb_acao_md, "ataque")

                            textbutton __("ATAQUE ESPECIAL"):
                                xsize 355
                                text_xalign 0.5
                                text_size 26
                                background Solid("#423039")
                                hover_background Solid("#7A4D40")
                                padding (12, 12)
                                sensitive bool(md_ctb_skills_disponiveis_md())
                                action SetDict(md_combate_diario_md, "submenu", "skill")

                            textbutton __("DEFESA"):
                                xsize 305
                                text_xalign 0.5
                                text_size 27
                                background Solid("#423039")
                                hover_background Solid("#7A4D40")
                                padding (12, 12)
                                action Function(md_ctb_acao_md, "defesa")

                            textbutton __("ITEM"):
                                xsize 290
                                text_xalign 0.5
                                text_size 27
                                background Solid("#423039")
                                hover_background Solid("#7A4D40")
                                padding (12, 12)
                                action SetDict(md_combate_diario_md, "submenu", "item")

                elif not feedback_dano:
                    text __("Carregando barras CTB..."):
                        size 25
                        color "#E9C477"

                if not feedback_dano and c["resultado"] == "lutando":
                    textbutton reputacao_texto_md("Recuar ({}%)", "Retreat ({}%)").format(md_ctb_chance_recuar_md(c)):
                        text_size 21
                        sensitive c["fase"] == "jogador"
                        action Function(md_ctb_recuar_md)

        # So volta a carregar CTB ou mostra o resultado quando o texto sumir.
        if feedback_dano:
            timer (MD_CTB_DANO_FADE_ENTRADA_MD + feedback_dano[1] + MD_CTB_DANO_FADE_SAIDA_MD):
                action SetDict(c, "feedback_dano_md", None)
        elif c["resultado"] == "derrota":
            timer 1.2 action Function(md_ctb_sair_md)
        elif c["resultado"] == "lutando":
            timer 0.1 repeat True action Function(md_ctb_tick_md)

    else:
        timer 0.01 modal False action Hide("md_ctb_combate_md")

    if c and c.get("feedback_dano_md"):
        key "K_ESCAPE" action NullAction()
        key "game_menu" action NullAction()
    else:
        key "K_ESCAPE" action (Function(md_ctb_recuar_md) if c and c.get("resultado") == "lutando" else Function(md_ctb_sair_md))
        key "game_menu" action (Function(md_ctb_recuar_md) if c and c.get("resultado") == "lutando" else Function(md_ctb_sair_md))
