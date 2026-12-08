# -*- coding: utf-8 -*-
# Organization missions; weekly, persist across days and saves.
default md_org_missoes_md = {}
default md_org_minerios_vendidos_md = {}

init 6 python:
    MD_ORGANIZACAO_NPCS_MD = ("nocturna", "scarlett", "sword_maiden", "rona")
    MD_ORG_RESPONSAVEIS_MD = {
        "guilda": ("scarlett", "guilda_assassinos"),
        "igreja": ("sword_maiden", "igreja"),
    }
    MD_ORG_CHEFE_MD = "chefe_abissal"
    MD_ORG_LOCAL_CHEFE_MD = "mina_abyss_4"
    MD_COMBATES_INIMIGOS_MD[MD_ORG_CHEFE_MD] = (175, 16, 28, "Chefe Abissal")
    MD_CTB_SPRITES_MD[MD_ORG_CHEFE_MD] = "images/battle/boss_abissal.png"
    MD_ORG_INIMIGOS_NOMES_MD = {
        "encontro_orc_m": ("Orc masculino", "Male Orc"),
        "encontro_orc_f": ("Orc feminina", "Female Orc"),
        "encontro_lagarto_m": ("Lagarto masculino", "Male Lizard"),
        "encontro_lagarto_f": ("Lagarto feminina", "Female Lizard"),
        "encontro_zumbi_m": ("Zumbi masculino", "Male Zombie"),
        "encontro_zumbi_f": ("Zumbi feminina", "Female Zombie"),
        "encontro_fantasma_m": ("Fantasma masculino", "Male Ghost"),
        "encontro_fantasma_f": ("Fantasma feminina", "Female Ghost"),
        MD_ORG_CHEFE_MD: ("Chefe Abissal", "Abyssal Boss"),
    }
    # Percentage per successful sparkle: 12% ruby, 8% emerald, 5% gold.
    # Remaining 75% gives the original resource.
    MD_ORG_MINERIOS_MD = {
        "ruby_md": ("Rubi", "Ruby", 12, 350),
        "esmeralda_md": ("Esmeralda", "Emerald", 8, 500),
        "minerio_ouro_md": ("Minério de ouro", "Gold Ore", 5, 700),
    }
    for ident, (pt, en, chance, preco) in MD_ORG_MINERIOS_MD.items():
        ITENS_INVENTARIO[ident] = {
            "nome": pt, "curto": pt,
            "descricao": "Rare mineral / Minério precioso",
            "utilidade": "Noble orders / Encomendas de nobres",
            "categoria": "Material",
        }
        IMAGENS_ITENS[ident] = Text(en, size=18, color="#E9C477")

    def md_organizacao_inimigo_nome_md(ident):
        pt, en = MD_ORG_INIMIGOS_NOMES_MD.get(ident, (ident, ident))
        return reputacao_texto_md(pt, en)

    def md_organizacao_minerio_nome_md(ident):
        pt, en, chance, preco = MD_ORG_MINERIOS_MD[ident]
        return reputacao_texto_md(pt, en)

    def md_organizacao_minerio_raro_md():
        sorte = renpy.random.randint(1, 100)
        for ident, dados in MD_ORG_MINERIOS_MD.items():
            sorte -= dados[2]
            if sorte <= 0:
                return ident
        return None

    def md_org_missao_atual_md(tipo):
        s = renpy.store
        dado = s.md_org_missoes_md.get(tipo, {})
        if tipo == "igreja":
            # The rescue must be carried out and turned in on the day accepted.
            if dado and dado.get("dia", s.md_missoes_ultimo_dia_md) == s.dia_atual:
                return dado
            return {}
        if dado.get("estado") in ("ativa", "pronta") or dado.get("semana") == reputacao_semana_md():
            return dado
        return {}

    def md_org_expirar_resgate_md():
        s = renpy.store
        dado = s.md_org_missoes_md.get("igreja")
        if not dado:
            return
        # Legacy saves stored only the week. Use the last known calendar day.
        dia = dado.get("dia", s.md_missoes_ultimo_dia_md)
        if dia == s.dia_atual:
            if "dia" not in dado:
                renpy.retain_after_load()
                dado["dia"] = dia
            return
        renpy.retain_after_load()
        s.md_org_missoes_md.pop("igreja", None)
        c = s.md_combate_diario_md
        if c and c.get("tipo") == "resgate_igreja":
            s.md_combate_diario_md = None
            renpy.hide_screen("md_ctb_combate_md")
        if dado.get("estado") in ("ativa", "pronta"):
            renpy.notify(reputacao_texto_md("A missão de resgate da igreja expirou.", "The church rescue mission has expired."))

    def md_org_no_responsavel_md(tipo):
        npc, local = MD_ORG_RESPONSAVEIS_MD[tipo]
        tela = "md_missoes_npc_md"
        return (renpy.store.comodo_atual == local and renpy.get_screen(tela)
                and renpy.get_screen_variable("npc", screen=tela) == npc)

    def md_org_meta_abates_md(dado):
        return 1 if dado.get("alvo") == MD_ORG_CHEFE_MD else 3

    def md_org_objetivo_caca_md(dado):
        if dado.get("alvo") == MD_ORG_CHEFE_MD:
            return reputacao_texto_md("Derrote o Chefe Abissal no último mapa da mina e volte à Scarlett.", "Defeat the Abyssal Boss on the final mine map and return to Scarlett.")
        alvo = md_organizacao_inimigo_nome_md(dado.get("alvo", ""))
        return reputacao_texto_md("Derrote 3 monstros da variante indicada ({}). Depois, volte à Scarlett.", "Defeat 3 monsters of the specified variant ({}). Then return to Scarlett.").format(alvo)

    def md_org_aceitar_md(tipo, chefe=False):
        s = renpy.store
        if not md_org_no_responsavel_md(tipo) or md_org_missao_atual_md(tipo) or not md_quest_tem_vaga_md():
            return
        renpy.retain_after_load()
        dado = {"estado": "ativa", "semana": reputacao_semana_md(), "dia": s.dia_atual, "progresso": 0}
        if tipo == "guilda":
            dado["alvo"] = MD_ORG_CHEFE_MD if chefe else renpy.random.choice(tuple(MD_ENCONTROS_INIMIGOS_MD))
        else:
            dado["local"] = renpy.random.choice(("floresta_fundo_abyss", "mina_abyss_4"))
        s.md_org_missoes_md[tipo] = dado
        renpy.notify(reputacao_texto_md("Missão aceita. Consulte o diário.", "Quest accepted. Check your journal."))
        renpy.restart_interaction()

    def md_organizacao_registrar_abate_md(ident):
        dado = md_org_missao_atual_md("guilda")
        if dado.get("estado") != "ativa" or dado.get("alvo") != ident:
            return
        renpy.retain_after_load()
        meta = md_org_meta_abates_md(dado)
        dado["progresso"] = min(meta, dado["progresso"] + 1)
        if dado["progresso"] >= meta:
            dado["estado"] = "pronta"
        renpy.notify(reputacao_texto_md("Caça da Scarlett: {}/{}", "Scarlett's hunt: {}/{}").format(dado["progresso"], meta))

    def md_org_entregar_md(tipo):
        dado = md_org_missao_atual_md(tipo)
        if dado.get("estado") != "pronta" or not md_org_no_responsavel_md(tipo):
            return
        renpy.retain_after_load()
        dado["estado"] = "concluida"
        dado["semana"] = reputacao_semana_md()
        ganhar_ouro(350 if tipo == "guilda" else 250, reputacao_texto_md("Missão de organização", "Organization mission"))
        reputacao_ganhar_xp_md("organizacao")
        renpy.restart_interaction()

    def md_org_vender_minerio_md(ident):
        s = renpy.store
        if ident not in MD_ORG_MINERIOS_MD or s.comodo_atual != "casa_aristocrata" or not renpy.get_screen("md_missoes_npc_md"):
            return
        chave = "nobre_minerio_" + ident
        if not s.md_quest_entregas_ativas_md.get(chave):
            return
        if not remover_item(ident, 1):
            return
        renpy.retain_after_load()
        s.md_org_minerios_vendidos_md[ident] = reputacao_semana_md()
        s.md_quest_entregas_ativas_md.pop(chave, None)
        ganhar_ouro(MD_ORG_MINERIOS_MD[ident][3], reputacao_texto_md("Venda de minério precioso", "Precious mineral sale"))
        reputacao_ganhar_xp_md("lote_nobre")
        renpy.restart_interaction()

    def md_org_local_nome_md(local):
        return reputacao_texto_md("Último mapa da floresta", "Final forest map") if local == "floresta_fundo_abyss" else reputacao_texto_md("Último mapa da mina", "Final mine map")

    def md_org_chefe_disponivel_md():
        dado = md_org_missao_atual_md("guilda")
        return dado.get("estado") == "ativa" and dado.get("alvo") == MD_ORG_CHEFE_MD

    def md_org_iniciar_chefe_md():
        s = renpy.store
        if s.comodo_atual != MD_ORG_LOCAL_CHEFE_MD or not md_org_chefe_disponivel_md() or s.vida_alaric <= 0:
            return
        if s.md_combate_diario_md or s.md_encontro_pendente_md is not None:
            return
        renpy.retain_after_load()
        mensagem = reputacao_texto_md("O Chefe Abissal apareceu!", "The Abyssal Boss appeared!")
        md_encontro_iniciar_combate_md(MD_ORG_CHEFE_MD, 0, "chefe_guilda", mensagem)

    def md_org_resgate_disponivel_md(local):
        dado = md_org_missao_atual_md("igreja")
        return dado.get("estado") == "ativa" and dado.get("local") == local

    def md_org_iniciar_resgate_md(local):
        s = renpy.store
        if s.comodo_atual != local or not md_org_resgate_disponivel_md(local) or s.vida_alaric <= 0:
            return
        if s.md_combate_diario_md and s.md_combate_diario_md.get("resultado") == "lutando":
            return
        if s.inventario_quantidades.get("pocao_vida", 0) < 1:
            renpy.notify(reputacao_texto_md("Leve uma poção de vida para resgatar o NPC.", "Bring a health potion to rescue the NPC."))
            return
        renpy.retain_after_load()
        s.md_encontro_pendente_md = None
        c = {
            "tipo": "resgate_igreja", "onda_md": 1, "local_resgate_md": local,
            "jogador": max(1, min(s.vida_alaric, md_sobrevivencia_max_hp_md())),
            "jogador_max": md_sobrevivencia_max_hp_md(),
            "mana": max(0, min(s.mana_alaric, md_sobrevivencia_max_mana_md())),
            "mana_max": md_sobrevivencia_max_mana_md(),
        }
        s.md_combate_diario_md = c
        md_org_preparar_onda_md(c)
        md_ctb_abrir_tela_md()

    def md_org_preparar_onda_md(c):
        onda = c["onda_md"]
        local = c["local_resgate_md"]
        pool = md_encontro_pool_md(local)
        grupo = []
        for i in range(2 if onda == 2 else 1):
            ident = renpy.random.choice(pool)
            hp, dmin, dmax, nome = MD_ENCONTROS_INIMIGOS_MD[ident]
            grupo.append({"id": ident, "nome": md_organizacao_inimigo_nome_md(ident), "vida": hp, "vida_max": hp, "dano_min": dmin, "dano_max": dmax})
        c.update({
            "missao": grupo[0]["id"], "oponentes_md": grupo, "alvo_md": 0, "vez_inimigo_md": 0,
            "inimigo": grupo[0]["vida"], "inimigo_max": grupo[0]["vida_max"],
            "ctb_jogador": 0.0, "ctb_inimigo": 0.0, "fase": "carregando",
            "defendendo": False, "submenu": "", "resultado": "lutando",
            "ataques_inimigo_md": 0, "sangramento_md": False, "acido_md": False,
            "medo_turnos_md": 0, "efeitos_md": {},
            "mensagem": reputacao_texto_md("Resgate: onda {}/3 (1v{})", "Rescue: wave {}/3 (1v{})").format(onda, len(grupo)),
        })

    def md_organizacao_vitoria_resgate_md(c):
        renpy.retain_after_load()
        for op in c.get("oponentes_md", []):
            md_organizacao_registrar_abate_md(op["id"])
        if c["onda_md"] < 3:
            c["onda_md"] += 1
            md_org_preparar_onda_md(c)
            renpy.restart_interaction()
            return
        c["resultado"] = "vitoria"
        c["fase"] = "fim"
        dado = md_org_missao_atual_md("igreja")
        if dado.get("estado") == "ativa" and dado.get("local") == c["local_resgate_md"] and remover_item("pocao_vida", 1):
            dado["estado"] = "pronta"
            c["mensagem"] = reputacao_texto_md("NPC resgatado! Volte à igreja.", "NPC rescued! Return to the church.")
        else:
            c["mensagem"] = reputacao_texto_md("Ondas vencidas, mas falta a poção de vida. Retorne com uma poção.", "Waves defeated, but a health potion is missing. Return with one.")


screen md_organizacao_resgate_mapa_md(local):
    if md_org_resgate_disponivel_md(local):
        textbutton reputacao_texto_md("Resgatar NPC", "Rescue NPC"):
            xpos 720
            ypos 680
            xsize 480
            text_size 28
            text_xalign 0.5
            background Solid("#391C26")
            hover_background Solid("#624337")
            padding (15, 12)
            action Function(md_org_iniciar_resgate_md, local)


screen md_organizacao_chefe_mapa_md():
    if md_org_chefe_disponivel_md():
        textbutton reputacao_texto_md("Enfrentar o Chefe Abissal", "Fight the Abyssal Boss"):
            xpos 720
            ypos 760
            xsize 480
            text_size 28
            text_xalign 0.5
            background Solid("#391C26")
            hover_background Solid("#624337")
            padding (15, 12)
            action Function(md_org_iniciar_chefe_md)


screen md_missoes_organizacoes_npc_md(npc):
    if npc == "nocturna":
        frame:
            xsize 930
            padding (20, 16)
            background Solid("#3B2933")
            text reputacao_texto_md("Contratos contra inimigos humanos estarão disponíveis em uma versão futura.", "Contracts against human enemies will be available in a future version."):
                size 23
                xmaximum 880

    elif npc in ("scarlett", "sword_maiden"):
        $ tipo = "igreja" if npc == "sword_maiden" else "guilda"
        $ dado = md_org_missao_atual_md(tipo)
        frame:
            xsize 930
            padding (20, 16)
            background Solid("#3B2933")
            vbox:
                spacing 10
                text (reputacao_texto_md("RESGATE DA IGREJA", "CHURCH RESCUE") if tipo == "igreja" else reputacao_texto_md("CAÇADAS DA SCARLETT", "SCARLETT'S HUNTS")):
                    size 27
                    bold True
                    color "#E9C477"
                text reputacao_texto_md("+60 XP | {} ouro", "+60 XP | {} gold").format(250 if tipo == "igreja" else 350):
                    size 23
                if not dado:
                    if tipo == "guilda":
                        text reputacao_texto_md("Escolha uma caçada por semana.", "Choose one hunt per week."):
                            size 22
                        textbutton reputacao_texto_md("Caçar monstros comuns", "Hunt common monsters"):
                            action Function(md_org_aceitar_md, tipo)
                        textbutton reputacao_texto_md("Caçar o Chefe Abissal", "Hunt the Abyssal Boss"):
                            action Function(md_org_aceitar_md, tipo, chefe=True)
                    else:
                        textbutton reputacao_texto_md("Aceitar missão", "Accept mission"):
                            action Function(md_org_aceitar_md, tipo)
                elif dado.get("estado") == "concluida":
                    text (reputacao_texto_md("Concluída hoje.", "Completed today.") if tipo == "igreja" else reputacao_texto_md("Concluída nesta semana.", "Completed this week.")):
                        size 23
                else:
                    if tipo == "guilda":
                        text "{}: {}/{}".format(md_organizacao_inimigo_nome_md(dado["alvo"]), dado["progresso"], md_org_meta_abates_md(dado)):
                            size 25
                        text md_org_objetivo_caca_md(dado):
                            size 22
                            xmaximum 880
                    else:
                        text md_org_local_nome_md(dado["local"]):
                            size 25
                        text reputacao_texto_md("Leve 1 poção de vida. Ondas: 1v1, 1v2, 1v1.", "Bring 1 health potion. Waves: 1v1, 1v2, 1v1."):
                            size 23
                        text reputacao_texto_md("Prazo: hoje, antes da meia-noite. Entregue a missão no mesmo dia.", "Deadline: today, before midnight. Turn in the quest today."):
                            size 22
                            color "#FFB28E"
                            xmaximum 880
                    if dado.get("estado") == "pronta":
                        textbutton reputacao_texto_md("Receber recompensa", "Claim reward"):
                            action Function(md_org_entregar_md, tipo)

    if npc == "rona":
        frame:
            xsize 930
            padding (20, 16)
            background Solid("#3B2933")
            vbox:
                spacing 10
                text reputacao_texto_md("MINÉRIOS PRECIOSOS", "PRECIOUS MINERALS"):
                    size 27
                    bold True
                    color "#E9C477"
                text reputacao_texto_md("Encontrados nos brilhos do penúltimo mapa da mina. Uma venda de cada minério por semana.", "Found at sparkles on the penultimate mine map. One sale of each mineral per week."):
                    size 22
                    xmaximum 880
                for ident, dados in MD_ORG_MINERIOS_MD.items():
                    $ chave = "nobre_minerio_" + ident
                    $ ativa = md_quest_entregas_ativas_md.get(chave, False)
                    text "{} | {}/1 | {} gold | +15 XP".format(md_organizacao_minerio_nome_md(ident), inventario_quantidades.get(ident, 0), dados[3]):
                        size 23
                    if ativa:
                        textbutton reputacao_texto_md("Entregar minério", "Deliver mineral"):
                            sensitive inventario_quantidades.get(ident, 0) > 0
                            action Function(md_org_vender_minerio_md, ident)
                    elif md_org_minerios_vendidos_md.get(ident) != reputacao_semana_md():
                        textbutton reputacao_texto_md("Aceitar missão", "Accept quest"):
                            action Function(md_quest_aceitar_entrega_md, chave)
                    else:
                        text reputacao_texto_md("Concluída nesta semana.", "Completed this week."):
                            size 21
