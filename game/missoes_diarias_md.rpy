# -*- coding: utf-8 -*-
# ================================================================
# MEDIEVAL DOMINION - MISSOES DIARIAS (v0.1)
# Silas/Mira, Laura/cacadas e Sasha/Thokash/Coliseu.
# Contratos aceitos persistem; somente recompensas concluidas renovam no dia seguinte.
# ================================================================

default md_missoes_diarias_md = {}
default md_missoes_ultimo_dia_md = 1
default md_combate_diario_md = None
define MD_MISSOES_NPC_TAMANHO_MD = (1120, 880)

init 1 python:

    MD_MISSOES_DIARIAS_CATALOGO_MD = {
        "silas_pacote": {
            "nome": "Encomenda de Silas",
            "npc": "silas",
            "objetivo": "Fale com Mira na Loja de Mercadorias, pegue o pacote e entregue a Silas.",
            "ouro": 0, "afinidade": 5, "confianca": 1,
        },
        "laura_lobo": {
            "nome": "Recolher 5 carnes de lobo",
            "npc": "laura",
            "objetivo": "Cace lobos ate conseguir 5 carnes virtuais (1 a 3 por vitoria).",
            "ouro": 30, "afinidade": 3, "animal": "lobo", "carnes_meta": 5,
        },
        "laura_javali": {
            "nome": "Recolher 5 carnes de javali",
            "npc": "laura",
            "objetivo": "Cace javalis ate conseguir 5 carnes virtuais (1 a 3 por vitoria).",
            "ouro": 50, "afinidade": 5, "animal": "javali", "carnes_meta": 5,
        },
        "laura_urso": {
            "nome": "Recolher 5 carnes de urso",
            "npc": "laura",
            "objetivo": "Cace ursos ate conseguir 5 carnes virtuais (1 a 3 por vitoria).",
            "ouro": 100, "afinidade": 10, "animal": "urso", "carnes_meta": 5,
        },
        "sasha_coliseu": {
            "nome": "Vitoria para Sasha",
            "npc": "sasha",
            "objetivo": "Va ao Coliseu, venca a luta de Sasha e depois conte a ela.",
            "ouro": 0, "afinidade": 10, "arena": True,
        },
        "thokash_coliseu": {
            "nome": "Vitoria para Thokash",
            "npc": "thokash",
            "objetivo": "Va ao Coliseu, venca a luta de Thokash e depois conte a ela.",
            "ouro": 0, "afinidade": 10, "arena": True,
        },
    }
    # O painel principal de Quests usa este mesmo catalogo.
    # O progresso e as recompensas continuam controlados pelo NPC.
    for missao_id, dados in MD_MISSOES_DIARIAS_CATALOGO_MD.items():
        CATALOGO_QUESTS_MC[missao_id] = {
            "nome": dados["nome"],
            "categoria": "Diaria",
            "descricao": dados["objetivo"],
            "objetivo": dados["objetivo"],
            "quantidade": dados.get("carnes_meta", 1),
            "recompensa_ouro": dados.get("ouro", 0),
            "missao_diaria_md": True,
            "npc_missao_md": dados["npc"],
            "teste": False,
        }

    MD_MISSOES_POR_NPC_MD = {
        "silas": ("silas_pacote",),
        "laura": ("laura_lobo", "laura_javali", "laura_urso"),
        "sasha": ("sasha_coliseu",),
        "thokash": ("thokash_coliseu",),
    }
    MD_COMBATES_INIMIGOS_MD = {
        "laura_lobo": (35, 8, 14, "Lobo"),
        "laura_javali": (52, 12, 16, "Javali"),
        "laura_urso": (78, 15, 26, "Urso"),
        "sasha_coliseu": (55, 15, 20, "Combatente do Coliseu"),
        "thokash_coliseu": (75, 20, 29, "Campeao do Coliseu"),
    }

    # Itens de missao nao exigem novas artes.
    for chave, nome in (
        ("pacote_silas_md", "Pacote de Silas"),
    ):
        ITENS_INVENTARIO[chave] = {
            "nome": nome,
            "curto": nome,
            "descricao": "Item temporario da missao diaria.",
            "utilidade": "Entregar ao personagem que pediu a encomenda.",
            "categoria": "Missao",
        }

    def md_missoes_estado_md(missao_id):
        dado = renpy.store.md_missoes_diarias_md.get(missao_id, {})
        estado = dado.get("estado", "disponivel")
        # Acceptance date is not a deadline. Completed contracts renew tomorrow.
        if estado == "concluida" and dado.get("dia_conclusao", dado.get("dia")) != renpy.store.dia_atual:
            return "disponivel"
        return estado

    def md_missoes_migrar_carne_md():
        """Converte carnes de saves antigos em progresso virtual da missao."""
        s = renpy.store
        correspondencias = {
            "carne_lobo": "laura_lobo",
            "carne_javali": "laura_javali",
            "carne_urso": "laura_urso",
        }
        if not any(s.inventario_quantidades.get(item, 0) > 0 for item in correspondencias):
            return False
        renpy.retain_after_load()
        for item_id, missao_id in correspondencias.items():
            quantidade = max(0, int(s.inventario_quantidades.pop(item_id, 0)))
            estado = s.md_missoes_diarias_md.get(missao_id, {})
            if quantidade and estado.get("estado") == "andamento":
                estado["carnes"] = min(5, int(estado.get("carnes", 0)) + quantidade)
                if estado["carnes"] >= 5:
                    estado["estado"] = "pronta"
        return True


    def md_missoes_carnes_md(missao_id):
        """Contagem virtual (nao ocupa inventario)."""
        dado = renpy.store.md_missoes_diarias_md.get(missao_id, {})
        if md_missoes_estado_md(missao_id) not in ("andamento", "pronta", "concluida"):
            return 0
        return min(5, max(0, int(dado.get("carnes", 0))))


    def md_missoes_registrar_carnes_md(missao_id):
        """Uma vitoria de caca concede de 1 a 3 carnes apenas ao tracker."""
        s = renpy.store
        quest = MD_MISSOES_DIARIAS_CATALOGO_MD.get(missao_id, {})
        if not quest.get("carnes_meta") or md_missoes_estado_md(missao_id) != "andamento":
            return None
        renpy.retain_after_load()
        estado = s.md_missoes_diarias_md[missao_id]
        quantidade = renpy.random.randint(1, 3)
        meta = int(quest["carnes_meta"])
        estado["carnes"] = min(meta, int(estado.get("carnes", 0)) + quantidade)
        if estado["carnes"] >= meta:
            estado["estado"] = "pronta"
        return quantidade, estado["carnes"], meta


    def md_missoes_estado_texto_md(missao_id):
        pt, en = {
            "disponivel": ("Disponível", "Available"),
            "andamento": ("Em andamento", "In progress"),
            "pronta": ("Pronta para entregar", "Ready to turn in"),
            "concluida": ("Concluída hoje", "Completed today"),
        }.get(md_missoes_estado_md(missao_id), ("Disponível", "Available"))
        return reputacao_texto_md(pt, en)

    def md_missoes_virada_dia_md():
        """Preserva contratos pendentes e renova as missões com prazo diário."""
        s = renpy.store
        # Called on calendar changes and after loading old saves.
        md_org_expirar_resgate_md()
        if "mira" in s.md_lojas_missoes_md:
            md_mira_renovar_entrega_md()
        if s.md_missoes_ultimo_dia_md == s.dia_atual:
            return
        renpy.retain_after_load()
        md_missoes_migrar_carne_md()
        s.md_missoes_ultimo_dia_md = s.dia_atual
        # Renew completed repeatable contracts, never accepted/ready ones.
        for ident, dado in list(s.md_missoes_diarias_md.items()):
            if dado.get("estado") == "concluida" and dado.get("dia_conclusao", dado.get("dia")) != s.dia_atual:
                s.md_missoes_diarias_md.pop(ident, None)
        # Keep the package if Silas is still waiting for it.
        if md_missoes_estado_md("silas_pacote") not in ("andamento", "pronta"):
            s.inventario_quantidades.pop("pacote_silas_md", None)
        # Combat is managed by CTB, not reset by the calendar.

    def md_missoes_aceitar_md(missao_id):
        if missao_id not in MD_MISSOES_DIARIAS_CATALOGO_MD:
            return False
        md_missoes_virada_dia_md()
        quest = MD_MISSOES_DIARIAS_CATALOGO_MD[missao_id]
        npc = quest["npc"]
        if npc == "silas":
            pode = bool(renpy.get_screen("conversa_silas") or renpy.get_screen("md_missoes_npc_md"))
        else:
            pode = renpy.store.comodo_atual == "taverna"
        if not pode or md_missoes_estado_md(missao_id) != "disponivel":
            renpy.notify("Converse com o personagem para receber esta missao.")
            return False

        # Capacidade compartilhada com todas as demais quests do jogo.
        if not md_quest_tem_vaga_md():
            return False

        renpy.retain_after_load()
        renpy.store.md_missoes_diarias_md[missao_id] = {
            "dia": renpy.store.dia_atual, "estado": "andamento",
            "carnes": 0,
        }
        renpy.notify("Missao aceita: {}".format(quest["nome"]))
        renpy.restart_interaction()
        return True

    def md_missoes_pegar_pacote_md():
        s = renpy.store
        md_missoes_virada_dia_md()
        if s.comodo_atual != "loja_mercadorias":
            return False
        if md_missoes_estado_md("silas_pacote") != "andamento":
            renpy.notify("Silas ainda nao pediu esta encomenda.")
            return False
        if not adicionar_item("pacote_silas_md", 1):
            renpy.notify("Sem espaco para carregar a encomenda.")
            return False
        renpy.retain_after_load()
        s.md_missoes_diarias_md["silas_pacote"]["estado"] = "pronta"
        renpy.notify("Mira lhe entregou o pacote. Volte para Silas!")
        renpy.restart_interaction()
        return True

    def md_missoes_entregar_md(missao_id):
        s = renpy.store
        md_missoes_virada_dia_md()
        quest = MD_MISSOES_DIARIAS_CATALOGO_MD.get(missao_id)
        if quest is None or md_missoes_estado_md(missao_id) != "pronta":
            renpy.notify("O objetivo desta missao ainda nao foi concluido.")
            return False
        if quest["npc"] == "silas":
            if not renpy.get_screen("md_missoes_npc_md"):
                return False
            item = "pacote_silas_md"
        else:
            if s.comodo_atual != "taverna" or not renpy.get_screen("md_missoes_npc_md"):
                return False
            item = None if quest.get("carnes_meta") else quest.get("item")

        if item and not remover_item(item, 1):
            renpy.notify("Voce precisa trazer o item da missao.")
            return False

        renpy.retain_after_load()
        s.md_missoes_diarias_md[missao_id]["estado"] = "concluida"
        s.md_missoes_diarias_md[missao_id]["dia_conclusao"] = s.dia_atual

        afinidade = quest["afinidade"]
        if quest["npc"] == "silas":
            ganho, _ = ganhar_afinidade_silas(afinidade)
            anterior = s.silas_confianca
            s.silas_confianca = min(100, anterior + quest["confianca"])
            renpy.notify(
                "Encomenda entregue! Silas: +{} afinidade, +{} confianca.".format(
                    ganho, s.silas_confianca - anterior
                )
            )
        else:
            ganho = md_highbridge_afinidade_adicionar(quest["npc"], afinidade)
            s.md_highbridge_conhecidas[quest["npc"]] = True
            ouro_premio = quest.get("ouro", 0)
            if ouro_premio:
                ganhar_ouro(ouro_premio, "Missao diaria - " + quest["nome"])
            renpy.notify(
                "Missao concluida: +{} afinidade e +{} ouro.".format(ganho, ouro_premio)
            )
        renpy.restart_interaction()
        return True

    def md_missoes_iniciar_combate_md(missao_id):
        """Encaminha os contratos diarios para o combate CTB."""
        return md_ctb_iniciar_md(missao_id)

    def md_missoes_turno_combate_md(acao):
        s = renpy.store
        jogo = s.md_combate_diario_md
        if (not jogo or jogo["resultado"] != "lutando"
                or md_missoes_estado_md(jogo["missao"]) != "andamento"):
            return False
        if s.comodo_atual not in ("floresta", "coliseu"):
            return False

        renpy.retain_after_load()
        inimigo = MD_COMBATES_INIMIGOS_MD[jogo["missao"]]
        if acao == "atacar":
            dano = renpy.random.randint(11, 23)
            jogo["inimigo"] = max(0, jogo["inimigo"] - dano)
            mensagem = "Voce causou {} de dano.".format(dano)
        elif acao == "defender":
            mensagem = "Voce se protege para reduzir o proximo ataque."
        else:
            return False

        if jogo["inimigo"] <= 0:
            quest = MD_MISSOES_DIARIAS_CATALOGO_MD[jogo["missao"]]
            item = quest.get("item")
            if item and not adicionar_item(item, 1):
                jogo["resultado"] = "derrota"
                jogo["mensagem"] = "Sem espaco no inventario. A carne foi perdida."
            else:
                s.md_missoes_diarias_md[jogo["missao"]]["estado"] = "pronta"
                jogo["resultado"] = "vitoria"
                ganho, niveis = md_xp_recompensa_combate_md(jogo)
                jogo["mensagem"] = (
                    "Vitoria! {} Agora volte para entregar a missao.".format(
                        "Voce recebeu a carne." if item else "O publico aplaude."
                    ) + " " + md_xp_mensagem_vitoria_md(ganho, niveis)
                )
        else:
            dano_inimigo = renpy.random.randint(inimigo[1], inimigo[2])
            if acao == "defender":
                dano_inimigo = max(1, dano_inimigo // 2)
            jogo["jogador"] = max(0, jogo["jogador"] - dano_inimigo)
            jogo["mensagem"] = mensagem + " O inimigo causou {} de dano.".format(dano_inimigo)
            if jogo["jogador"] <= 0:
                jogo["resultado"] = "derrota"
                jogo["mensagem"] = "Voce perdeu a luta. Pode tentar novamente."

        renpy.restart_interaction()
        return True


screen md_missoes_npc_voltar_md(tela):
    # Align the hitbox to the artwork, independently of the content padding.
    fixed:
        align (0.5, 0.5)
        xysize MD_MISSOES_NPC_TAMANHO_MD

        button:
            xalign 0.5
            ypos 781
            xysize (272, 60)
            background None
            hover_background Solid("#FFDD772A")
            tooltip reputacao_texto_md("Voltar", "Back")
            action Hide(tela)


screen md_missoes_npc_md(npc):
    modal True
    zorder 250

    add Solid("#000000BB")

    frame:
        xalign 0.5
        yalign 0.5
        xysize MD_MISSOES_NPC_TAMANHO_MD
        padding (40, 94, 40, 27)
        background Transform(md_arte_menu_idioma_md("images/ui/menu/quest_npc"), xysize=MD_MISSOES_NPC_TAMANHO_MD)

        frame:
            xfill True
            ysize 678
            background Solid("#251318")
            padding (20, 14)

            vbox:
                spacing 10

                text npc.replace("_", " ").title():
                    xalign 0.5
                    size 36
                    color "#E9C477"

                if npc != "mira" and not md_mira_destino_ativo_md(npc):
                    text (reputacao_texto_md("Resgates expiram à meia-noite.", "Rescues expire at midnight.") if npc == "sword_maiden" else reputacao_texto_md("Missões aceitas permanecem após dormir.", "Accepted quests remain after sleeping.")):
                        xalign 0.5
                        size 23
                        color "#F1E8D8"

                text reputacao_texto_md("Missões ativas: {}/{}", "Active quests: {}/{}").format(
                    quest_total_ativas_mc(), LIMITE_QUESTS_MC
                ):
                    xalign 0.5
                    size 24
                    color "#E9C477"

                if quest_total_ativas_mc() >= LIMITE_QUESTS_MC:
                    text __("Limite atingido. Complete uma missao antes de aceitar outra."):
                        xalign 0.5
                        size 22
                        color "#FFAAAA"

                viewport:
                    xsize 1000
                    ysize 492
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    style_prefix "md_quest"

                    vbox:
                        spacing 18

                        use md_loja_missao_npc_md(npc)
                        use md_reputacao_contratos_npc_md(npc)

                        for missao_id in MD_MISSOES_POR_NPC_MD.get(npc, ()):
                            $ quest = MD_MISSOES_DIARIAS_CATALOGO_MD[missao_id]
                            $ estado = md_missoes_estado_md(missao_id)

                            frame:
                                xsize 930
                                padding (20, 16)
                                background Solid("#3B2933")

                                vbox:
                                    spacing 9

                                    text __(quest["nome"]):
                                        size 28
                                        bold True
                                        color "#E9C477"

                                    text __(quest["objetivo"]):
                                        size 23
                                        color "#FFFFFF"
                                        xmaximum 885

                                    if quest.get("carnes_meta"):
                                        text __("Carnes coletadas: {}/{}").format(md_missoes_carnes_md(missao_id), quest["carnes_meta"]):
                                            size 22
                                            color "#92D28C"

                                    text reputacao_texto_md("{}  |  {} ouro  |  +{} afinidade{}", "{}  |  {} gold  |  +{} affinity{}").format(
                                        md_missoes_estado_texto_md(missao_id),
                                        quest["ouro"],
                                        quest["afinidade"],
                                        reputacao_texto_md("  |  +1 confiança", "  |  +1 trust") if missao_id == "silas_pacote" else ""
                                    ):
                                        size 21
                                        color "#D8BE8A"

                                    if estado == "disponivel":
                                        textbutton __("Aceitar missao"):
                                            text_size 23
                                            action Function(md_missoes_aceitar_md, missao_id)

                                    elif estado == "pronta":
                                        textbutton __("Entregar e receber recompensa"):
                                            text_size 23
                                            action Function(md_missoes_entregar_md, missao_id)

                        # Todas as missoes permanentes desse NPC ficam
                        # no mesmo painel que os contratos diarios.
                        if npc in MD_HIGHBRIDGE_MISSOES:
                            text __("OUTRAS MISSOES"):
                                size 27
                                bold True
                                color "#F4D9A0"

                            for indice, missao in enumerate(MD_HIGHBRIDGE_MISSOES[npc]):
                                $ concluida = missao["id"] in md_highbridge_missoes_concluidas.get(npc, [])
                                $ qtd_atual = inventario_quantidades.get(missao["item"], 0)

                                frame:
                                    xsize 930
                                    padding (20, 16)
                                    background Solid("#3B2933")

                                    vbox:
                                        spacing 9

                                        text __(missao["nome"]):
                                            size 27
                                            bold True
                                            color "#E9C477"

                                        text reputacao_texto_md("{} / {} {} | +{} ouro | +{} afinidade{}", "{} / {} {} | +{} gold | +{} affinity{}").format(
                                            qtd_atual, missao["quantidade"],
                                            __(ITENS_INVENTARIO[missao["item"]]["nome"]),
                                            missao["ouro"], missao["afinidade"],
                                            reputacao_texto_md(" | Concluída", " | Completed") if concluida else ""
                                        ):
                                            size 21
                                            color "#FFFFFF"

                                        if not concluida:
                                            $ chave = "highbridge_" + npc + "_" + missao["id"]
                                            if md_quest_entregas_ativas_md.get(chave):
                                                textbutton reputacao_texto_md("Entregar materiais", "Deliver materials"):
                                                    text_size 23
                                                    sensitive qtd_atual >= missao["quantidade"]
                                                    action Function(md_highbridge_entregar_missao, npc, indice)
                                            else:
                                                textbutton reputacao_texto_md("Aceitar missão", "Accept quest"):
                                                    text_size 23
                                                    action Function(md_quest_aceitar_entrega_md, chave)

                        if npc == "silas":
                            $ quest_coracao_id = quest_coracao_silas_id_mc()
                            if quest_coracao_id is not None:
                                $ estado_coracao = quest_estado_mc(quest_coracao_id)
                                if estado_coracao in ("disponivel", "em_andamento", "pronta_entrega") or quest_requisito_coracao_silas_mc(quest_coracao_id):
                                    text __("MISSAO DE RELACIONAMENTO"):
                                        size 27
                                        bold True
                                        color "#F4D9A0"

                                    frame:
                                        xsize 930
                                        padding (20, 16)
                                        background Solid("#3B2933")

                                        vbox:
                                            spacing 9
                                            text __(CATALOGO_QUESTS_MC[quest_coracao_id]["nome"]):
                                                size 27
                                                color "#E9C477"
                                            text __(CATALOGO_QUESTS_MC[quest_coracao_id]["objetivo"]):
                                                size 21
                                                color "#FFFFFF"

                                            if estado_coracao in ("nao_iniciada", "disponivel"):
                                                textbutton __("Aceitar missao de coracao"):
                                                    text_size 22
                                                    action Function(quest_iniciar_mc, quest_coracao_id)
                                            elif estado_coracao == "pronta_entrega":
                                                textbutton __("Concluir missao de coracao"):
                                                    text_size 22
                                                    action Function(quest_entregar_mc, quest_coracao_id)
                                            else:
                                                text __("Missao em andamento"):
                                                    size 22
                                                    color "#E9C477"

                        if not MD_MISSOES_POR_NPC_MD.get(npc, ()) and npc not in MD_HIGHBRIDGE_MISSOES and npc not in MD_ORGANIZACAO_NPCS_MD and npc not in MD_LOJAS_MISSOES_MD and not md_mira_destino_ativo_md(npc):
                            text __("Nenhuma missao disponivel para este personagem no momento."):
                                size 24
                                color "#E9C477"

    use md_missoes_npc_voltar_md("md_missoes_npc_md")
    key "K_ESCAPE" action Hide("md_missoes_npc_md")


screen md_missoes_caca_floresta_md():
    # A caca so aparece depois de aceitar cada contrato com Laura.
    frame:
        xpos 1430
        ypos 245
        padding (20, 16)
        background Solid("#251018D9")
        vbox:
            spacing 12
            text "CACADAS DA TAVERNA":
                size 24
                bold True
                color "#F4D9A0"

            for missao_id in ("laura_lobo", "laura_javali", "laura_urso"):
                if md_missoes_estado_md(missao_id) == "andamento":
                    textbutton __("Cacar {}").format(
                        __(MD_MISSOES_DIARIAS_CATALOGO_MD[missao_id]["animal"]).capitalize()
                    ):
                        text_size 23
                        action Function(md_missoes_iniciar_combate_md, missao_id)


screen md_missoes_coliseu_md():
    # Cada orc tem seu proprio adversario e sua propria missao.
    frame:
        xpos 1405
        ypos 245
        padding (20, 16)
        background Solid("#251018D9")
        vbox:
            spacing 12
            text "DESAFIOS DO COLISEU":
                size 25
                bold True
                color "#F4D9A0"
            for missao_id in ("sasha_coliseu", "thokash_coliseu"):
                if md_missoes_estado_md(missao_id) == "andamento":
                    textbutton __("Lutar por {}").format(
                        MD_MISSOES_DIARIAS_CATALOGO_MD[missao_id]["npc"].capitalize()
                    ):
                        text_size 23
                        action Function(md_missoes_iniciar_combate_md, missao_id)


screen md_missoes_combate_md():
    modal True
    zorder 280
    $ jogo = md_combate_diario_md

    add Solid("#000000A8")

    if jogo:
        frame:
            xalign 0.5
            yalign 0.5
            xsize 870
            padding (45, 38)
            background Solid("#251018F8")

            vbox:
                spacing 23

                text MD_COMBATES_INIMIGOS_MD[jogo["missao"]][3].upper():
                    size 41
                    bold True
                    color "#E9C477"
                    xalign 0.5

                text "Sua vida: {}/100".format(jogo["jogador"]):
                    size 30
                    color "#FFFFFF"

                text "Vida do adversario: {}/{}".format(jogo["inimigo"], jogo["inimigo_max"]):
                    size 30
                    color "#FFFFFF"

                text jogo["mensagem"]:
                    size 26
                    color "#F1E8D8"
                    xmaximum 770

                if jogo["resultado"] == "lutando":
                    hbox:
                        spacing 28
                        textbutton "Atacar":
                            text_size 29
                            action Function(md_missoes_turno_combate_md, "atacar")
                        textbutton "Defender":
                            text_size 29
                            action Function(md_missoes_turno_combate_md, "defender")

                else:
                    textbutton __("Voltar ao cenario"):
                        text_size 28
                        action Hide("md_missoes_combate_md")

                textbutton __("Recuar"):
                    text_size 25
                    action Hide("md_missoes_combate_md")

    key "K_ESCAPE" action Hide("md_missoes_combate_md")


screen md_missoes_diario_md():
    modal True
    zorder 255
    add Solid("#000000CE")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1120
        padding (35, 30)
        background Solid("#251018F8")
        vbox:
            spacing 18
            text reputacao_texto_md("REGISTRO DE MISSÕES", "QUEST LOG"):
                size 38
                bold True
                color "#E9C477"
                xalign 0.5

            text reputacao_texto_md("{} - o progresso das missões é preservado.", "{} - quest progress is preserved.").format(calendario_data_texto_md()):
                size 24
                color "#F1E8D8"
                xalign 0.5

            text __("Aceitas: {}/{} - tambem exibidas no diario principal.").format(
                quest_total_ativas_mc(), LIMITE_QUESTS_MC
            ):
                size 23
                color "#E9C477"
                xalign 0.5

            viewport:
                xsize 1030
                ysize 685
                mousewheel True
                draggable True
                scrollbars "vertical"

                vbox:
                    spacing 14

                    for missao_id, quest in MD_MISSOES_DIARIAS_CATALOGO_MD.items():
                        frame:
                            xsize 975
                            padding (18, 12)
                            background Solid("#3B2933")
                            vbox:
                                spacing 6
                                text "{} - {}".format(quest["npc"].capitalize(), quest["nome"]):
                                    size 26
                                    bold True
                                    color "#E9C477"
                                text __(quest["objetivo"]):
                                    size 21
                                    xmaximum 945
                                    color "#FFFFFF"
                                text __(md_missoes_estado_texto_md(missao_id)):
                                    size 21
                                    color "#D8BE8A"

            textbutton __("Voltar ao diario"):
                xalign 0.5
                text_size 27
                action Hide("md_missoes_diario_md")

    key "K_ESCAPE" action Hide("md_missoes_diario_md")
