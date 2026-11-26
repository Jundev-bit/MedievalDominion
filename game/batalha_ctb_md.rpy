# -*- coding: utf-8 -*-
# Medieval Dominion - Batalha CTB v0.1 (Alaric animado e inimigos estaticos).
# Cenario e sprites usam a resolucao virtual 1920x1080.
# Coloque as artes em game/images/battle/; ha fallback se ausentes.

init 2 python:

    MD_CTB_CUSTO_ESPECIAL_MD = 12
    # Os videos de ataque e espera possuem 94 quadros a 24 fps (3,917 s).
    MD_CTB_TEMPO_ATAQUE_ALARIC_MD = 94.0 / 24.0

    MD_CTB_VIDEO_ALARIC_IDLE_MD = "images/battle/Alaric_Idle_Transparent.webm"
    MD_CTB_VIDEO_ALARIC_ATTACK_MD = "images/battle/Alaric_Attack_Transparent.webm"
    MD_CTB_MASK_ALARIC_IDLE_MD = "images/battle/Alaric_Idle_Mask.webm"
    MD_CTB_MASK_ALARIC_ATTACK_MD = "images/battle/Alaric_Attack_Mask.webm"
    MD_CTB_SIDE_ALARIC_IDLE_MD = "images/battle/Alaric_Idle_SideMask.webm"
    MD_CTB_SIDE_ALARIC_ATTACK_MD = "images/battle/Alaric_Attack_SideMask.webm"

    MD_CTB_SPRITES_MD = {
        "alaric": "images/battle/alaric_estatico.png",
        "laura_lobo": "images/battle/lobo_estatico.png",
        "laura_javali": "images/battle/javali_estatico.png",
        "laura_urso": "images/battle/urso_estatico.png",
        "sasha_coliseu": "images/battle/gladiador_estatico.png",
        "thokash_coliseu": "images/battle/gladiador_estatico.png",
    }

    def md_ctb_cenario_md(missao_id):
        """Seleciona o mapa de batalha pela hora; fallback para o mundo aberto."""
        periodo = periodo_cenario_mansao_md()
        if missao_id in MD_ENCONTROS_INIMIGOS_MD:
            pendente = renpy.store.md_encontro_pendente_md or {}
            return imagem_cenario_mansao(pendente.get("origem", renpy.store.comodo_atual))
        local = "coliseu" if MD_MISSOES_DIARIAS_CATALOGO_MD.get(missao_id, {}).get("arena") or missao_id.startswith("coliseu_rank_") else "floresta"
        nome = ("coliseu" if local == "coliseu" else "floresta_inicio")
        candidato = "images/battle_map/{}_{}.png".format(nome, periodo)
        if renpy.loadable(candidato):
            return candidato
        return imagem_open_world_md(local)


    def md_ctb_sprite_md(identificador):
        caminho = MD_CTB_SPRITES_MD.get(identificador)
        if caminho and renpy.loadable(caminho):
            return caminho
        return None


    def md_ctb_arte_alaric_md(combate):
        """Um video side-mask por animacao; fallback nas mascaras anteriores."""
        # Escolher uma estrategia para AMBOS os estados impede misturar
        # decodificadores diferentes durante a troca de Idle/Attack.
        side_pronto = (
            renpy.loadable(MD_CTB_SIDE_ALARIC_IDLE_MD)
            and renpy.loadable(MD_CTB_SIDE_ALARIC_ATTACK_MD)
        )
        ataque = combate.get("anim_alaric") == "attack"
        if side_pronto:
            return ("md_ctb_alaric_attack_side_md" if ataque
                    else "md_ctb_alaric_idle_side_md")

        # Salvamentos/instalacoes anteriores continuam funcionando caso a
        # workflow do GitHub ainda nao tenha gerado os novos arquivos.
        if (ataque and renpy.loadable(MD_CTB_VIDEO_ALARIC_ATTACK_MD)
                and renpy.loadable(MD_CTB_MASK_ALARIC_ATTACK_MD)):
            return "md_ctb_alaric_attack_md"
        if (renpy.loadable(MD_CTB_VIDEO_ALARIC_IDLE_MD)
                and renpy.loadable(MD_CTB_MASK_ALARIC_IDLE_MD)):
            return "md_ctb_alaric_idle_md"
        return md_ctb_sprite_md("alaric")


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
            "anim_alaric": "idle",
            "anim_alaric_tempo": 0.0,
            "ataques_inimigo_md": 0,
            "sangramento_md": False,
            "acido_md": False,
            "medo_turnos_md": 0,
            "efeitos_md": {},
            "resultado": "lutando",
            "mensagem": "Aguarde a barra de acao. Quando encher, escolha um comando.",
        }
        renpy.show_screen("md_ctb_combate_md")
        renpy.restart_interaction()
        return True


    def md_ctb_tick_md():
        """Atualiza as duas barras sem atacar durante a escolha do jogador."""
        s = renpy.store
        c = s.md_combate_diario_md
        if not c:
            return

        # Atualiza a animacao mesmo se a batalha terminou com o golpe vencedor.
        if c.get("anim_alaric") == "attack":
            c["anim_alaric_tempo"] = max(0.0, c.get("anim_alaric_tempo", 0.0) - 0.1)
            if c["anim_alaric_tempo"] <= 0.0:
                c["anim_alaric"] = "idle"

        if c.get("resultado") != "lutando" or c.get("fase") != "carregando":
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
        if not c or c.get("resultado") != "lutando":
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
        if efeitos.get("contra_ataque", 0) > 0 and c["jogador"] > 0:
            efeitos["contra_ataque"] = 0
            revidou = md_ctb_dano_inimigo_skill_md(c, max(1, md_ctb_dano_arma_md()))
            c["mensagem"] += " Contra-ataque: {} de dano!".format(revidou)
            if md_coliseu_alvo_validar_md(c):
                md_ctb_concluir_vitoria_md()
                return True

        if c["jogador"] <= 0:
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
        missao_id = c["missao"]
        if c.get("tipo") == "rank":
            c["resultado"] = "vitoria"
            c["fase"] = "fim"
            md_captura_registrar_vitoria_md(c)
            rank_msg = md_coliseu_rank_registrar_vitoria_md(c)
            ganho, niveis = md_xp_recompensa_combate_md(c)
            c["mensagem"] = "Vitoria no ranking!" + rank_msg + " " + md_xp_mensagem_vitoria_md(ganho, niveis)
            return
        if c.get("tipo") == "encontro":
            c["resultado"] = "vitoria"
            c["fase"] = "fim"
            md_captura_registrar_vitoria_md(c)
            ganho, niveis = md_xp_recompensa_combate_md(c)
            c["mensagem"] = ("Victory! " + md_xp_mensagem_vitoria_md(ganho, niveis)
                            + " Return to exploration to complete your interrupted action.")
            return
        quest = MD_MISSOES_DIARIAS_CATALOGO_MD[missao_id]
        item = quest.get("item")

        if item and not adicionar_item(item, 1):
            c["resultado"] = "derrota"
            c["fase"] = "fim"
            c["mensagem"] = "Nao foi possivel recolher a carne. Libere espaco e tente novamente."
            return

        carnes_recebidas = md_missoes_registrar_carnes_md(missao_id) if quest.get("carnes_meta") else None
        if md_missoes_estado_md(missao_id) == "andamento" and not quest.get("carnes_meta"):
            renpy.retain_after_load()
            s.md_missoes_diarias_md[missao_id]["estado"] = "pronta"

        c["resultado"] = "vitoria"
        c["fase"] = "fim"
        ganho, niveis = md_xp_recompensa_combate_md(c)
        if carnes_recebidas:
            qtd, atual, meta = carnes_recebidas
            mensagem = "Voce conseguiu {} carnes! Progresso {}/{}.".format(qtd, atual, meta)
            if atual >= meta:
                mensagem += " Volte para Laura e entregue a missao."
        else:
            mensagem = ("Vitoria! Volte para Laura." if item
                        else "Vitoria no Coliseu! Volte a taverna e fale com a orc.")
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
        avancadas = MD_LYRA_RECEITAS_AVANCADAS_MD
        if item_id not in ("pocao_vida", "pocao_mana") and item_id not in avancadas:
            return False
        if item_id in avancadas:
            _, nome, _, ingredientes, valor, tipo = avancadas[item_id]
        else:
            tipo = "vida" if item_id == "pocao_vida" else "mana"
            valor = 35 if tipo == "vida" else 25
            nome = "Pocao de Vida" if tipo == "vida" else "Pocao de Mana"

        if tipo == "vida" and c["jogador"] >= c["jogador_max"]:
            renpy.notify("Vida ja esta cheia.")
            return False
        if tipo == "mana" and c["mana"] >= c["mana_max"]:
            renpy.notify("Mana ja esta cheia.")
            return False
        if not remover_item(item_id, 1):
            renpy.notify("Voce nao possui esta pocao.")
            return False

        if tipo == "vida":
            anterior = c["jogador"]
            c["jogador"] = min(c["jogador_max"], anterior + valor)
            s.vida_alaric = c["jogador"]
            c["mensagem"] = "{}: +{} vida.".format(nome, c["jogador"] - anterior)
        elif tipo == "mana":
            anterior = c["mana"]
            c["mana"] = min(c["mana_max"], anterior + valor)
            s.mana_alaric = c["mana"]
            c["mensagem"] = "{}: +{} mana.".format(nome, c["mana"] - anterior)
        else:
            natureza = "vida" if tipo == "vida_temporaria" else "mana"
            md_pocao_temporaria_ativar_md(natureza, c)
            c["mensagem"] = "{}: +15% {} por 2 combates.".format(nome, natureza)

        md_ctb_turno_encerrar_md(c, ofensivo=False)
        return True


    def md_ctb_sair_md():
        """Finaliza CTB; conclui a coleta/movimento apenas apos vitoria."""
        s = renpy.store
        combate = s.md_combate_diario_md
        pendente = s.md_encontro_pendente_md
        venceu_encontro = bool(combate and combate.get("tipo") == "encontro" and combate.get("resultado") == "vitoria" and pendente)
        if combate is not None or pendente is not None:
            renpy.retain_after_load()
        captura_pendente = (combate or {}).get("captura_pendente_md")
        if combate and combate.get("resultado") in ("vitoria", "derrota"):
            md_sobrevivencia_encerrar_combate_md(combate)
        s.md_combate_diario_md = None
        s.md_encontro_pendente_md = None
        renpy.hide_screen("md_ctb_combate_md")
        if combate and combate.get("resultado") == "derrota":
            md_ferimentos_derrota_md(combate)
        if captura_pendente:
            renpy.show_screen("md_prisao_oferta_captura_md", inimigo_id=captura_pendente)
        if venceu_encontro:
            md_encontro_resolver_pendente_md(pendente)
        renpy.restart_interaction()


# Novo metodo: quadro colorido + mascara no mesmo WebM, sem descompasso.
# Arquivos gerados automaticamente pela workflow do repositorio.
# size=(1920,1080) preserva EXATAMENTE o tamanho logico anterior.
image md_ctb_alaric_idle_side_md = Movie(
    play="images/battle/Alaric_Idle_SideMask.webm",
    side_mask=True,
    size=(1920, 1080),
    loop=True,
    start_image="images/battle/Alaric_Idle_FirstFrame.png",
    group="md_ctb_alaric"
)

image md_ctb_alaric_attack_side_md = Movie(
    play="images/battle/Alaric_Attack_SideMask.webm",
    side_mask=True,
    size=(1920, 1080),
    loop=False,
    start_image="images/battle/Alaric_Attack_FirstFrame.png",
    group="md_ctb_alaric"
)

# Compatibilidade com videos e mascaras separados de versoes anteriores.
image md_ctb_alaric_idle_md = Movie(
    play="images/battle/Alaric_Idle_Transparent.webm",
    mask="images/battle/Alaric_Idle_Mask.webm",
    size=(1920, 1080),
    loop=True,
    group="md_ctb_alaric_legacy"
)

image md_ctb_alaric_attack_md = Movie(
    play="images/battle/Alaric_Attack_Transparent.webm",
    mask="images/battle/Alaric_Attack_Mask.webm",
    size=(1920, 1080),
    loop=False,
    group="md_ctb_alaric_legacy"
)


screen md_ctb_combate_md():
    modal True
    zorder 280

    $ c = md_combate_diario_md

    if c:
        $ missao_id = c["missao"]
        $ arte_alaric = md_ctb_arte_alaric_md(c)
        $ arte_inimigo = md_ctb_sprite_md(missao_id)
        $ nome_inimigo = MD_COMBATES_INIMIGOS_MD[missao_id][3]

        add Transform(md_ctb_cenario_md(missao_id), xysize=(1920, 1080))

        # Camada leve para tornar barras e personagens mais legiveis.
        add Solid("#06081025")

        # Alaric animado ocupa o quadro 16:9; tamanho maior compensa margens
        # transparentes do video. O sprite estatico mantem o ajuste antigo.
        if arte_alaric in (
                "md_ctb_alaric_idle_md", "md_ctb_alaric_attack_md",
                "md_ctb_alaric_idle_side_md", "md_ctb_alaric_attack_side_md"
        ):
            add Transform(arte_alaric, xysize=(850, 500), fit="contain"):
                xpos -40
                ypos 330
        elif arte_alaric:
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

                text "ALARIC - NIVEL {}".format(nivel_alaric):
                    size 26
                    bold True
                    color "#F4D9A0"

                text "VIDA: {}/{}".format(c["jogador"], c["jogador_max"]):
                    size 20
                    color "#FFFFFF"

                bar:
                    value StaticValue(c["jogador"], c["jogador_max"])
                    xsize 435
                    ysize 14
                    left_bar Solid("#6DC87C")
                    right_bar Solid("#453737")

                text "MANA: {}/{}".format(c["mana"], c["mana_max"]):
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

                if md_sobrevivencia_buff_texto_md():
                    text md_sobrevivencia_buff_texto_md():
                        size 17
                        color "#F4D28A"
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

                text "VIDA: {}/{}".format(c["inimigo"], c["inimigo_max"]):
                    size 20
                    color "#FFFFFF"

                bar:
                    value StaticValue(c["inimigo"], c["inimigo_max"])
                    xsize 435
                    ysize 14
                    left_bar Solid("#C9605C")
                    right_bar Solid("#453737")

                if c.get("oponentes_md"):
                    for indice, op in enumerate(c["oponentes_md"]):
                        text "{}: {}/{} HP{}".format(
                            op["nome"], op["vida"], op["vida_max"],
                            " <ALVO>" if indice == c.get("alvo_md") else ""
                        ):
                            size 18
                            color ("#92D28C" if indice == c.get("alvo_md") else "#FFFFFF")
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

                text c["mensagem"]:
                    size 25
                    color "#FFFFFF"
                    xmaximum 1510

                if c["resultado"] != "lutando":
                    hbox:
                        spacing 22

                        text ("VITORIA" if c["resultado"] == "vitoria" else "DERROTA"):
                            size 28
                            bold True
                            color ("#92D28C" if c["resultado"] == "vitoria" else "#FF9292")

                        textbutton "Voltar ao cenario":
                            text_size 27
                            action Function(md_ctb_sair_md)

                elif c["fase"] == "jogador":
                    if len(c.get("oponentes_md", [])) > 1:
                        hbox:
                            spacing 16
                            text "ALVO:" size 21 color "#E9C477"
                            for indice, op in enumerate(c["oponentes_md"]):
                                textbutton "{} ({} HP)".format(op["nome"], op["vida"]):
                                    text_size 20
                                    sensitive op["vida"] > 0
                                    action Function(md_coliseu_alvo_mudar_md, indice)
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
                            spacing 22
                            viewport:
                                xsize 1280
                                ysize 115
                                mousewheel True
                                draggable True
                                scrollbars "vertical"
                                vbox:
                                    spacing 6
                                    for item_id in ("pocao_vida", "pocao_vida_media", "pocao_vida_grande",
                                                    "pocao_vida_temporaria", "pocao_mana", "pocao_mana_media",
                                                    "pocao_mana_grande", "pocao_mana_temporaria"):
                                        if item_id in ITENS_INVENTARIO:
                                            textbutton "{} - x{}".format(__(ITENS_INVENTARIO[item_id]["nome"]), inventario_quantidades.get(item_id, 0)):
                                                text_size 21
                                                sensitive inventario_quantidades.get(item_id, 0) > 0
                                                action Function(md_ctb_usar_item_md, item_id)
                            textbutton __("Voltar"):
                                text_size 25
                                action SetDict(md_combate_diario_md, "submenu", "")

                    else:
                        hbox:
                            spacing 25

                            textbutton "ATAQUE":
                                xsize 310
                                text_xalign 0.5
                                text_size 27
                                background Solid("#423039")
                                hover_background Solid("#7A4D40")
                                padding (12, 12)
                                action Function(md_ctb_acao_md, "ataque")

                            textbutton "ATAQUE ESPECIAL":
                                xsize 355
                                text_xalign 0.5
                                text_size 26
                                background Solid("#423039")
                                hover_background Solid("#7A4D40")
                                padding (12, 12)
                                sensitive bool(md_ctb_skills_disponiveis_md())
                                action SetDict(md_combate_diario_md, "submenu", "skill")

                            textbutton "DEFESA":
                                xsize 305
                                text_xalign 0.5
                                text_size 27
                                background Solid("#423039")
                                hover_background Solid("#7A4D40")
                                padding (12, 12)
                                action Function(md_ctb_acao_md, "defesa")

                            textbutton "ITEM":
                                xsize 290
                                text_xalign 0.5
                                text_size 27
                                background Solid("#423039")
                                hover_background Solid("#7A4D40")
                                padding (12, 12)
                                action SetDict(md_combate_diario_md, "submenu", "item")

                else:
                    text "Carregando barras CTB...":
                        size 25
                        color "#E9C477"

                if c["resultado"] == "lutando":
                    textbutton "Recuar":
                        text_size 21
                        action Function(md_ctb_sair_md)

        if c["resultado"] == "lutando" or c.get("anim_alaric") == "attack":
            timer 0.1 repeat True action Function(md_ctb_tick_md)

    key "K_ESCAPE" action Function(md_ctb_sair_md)
