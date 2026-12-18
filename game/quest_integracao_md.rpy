# -*- coding: utf-8 -*-
# Unified journal adapters. Existing quest state remains the source of truth.
default md_quest_entregas_ativas_md = {}

init 7 python:
    def md_quest_tem_vaga_md():
        if quest_total_ativas_mc() < LIMITE_QUESTS_MC:
            return True
        renpy.notify(reputacao_texto_md("Você já possui 5 missões ativas. Conclua uma antes de aceitar outra.", "You already have 5 active quests. Complete one before accepting another."))
        return False

    def md_quest_registrar_externa_md(ident, tipo, nome, nome_en, quantidade, ouro, **dados):
        CATALOGO_QUESTS_MC[ident] = dict(dados, externa_md=tipo, nome=nome, nome_en=nome_en, categoria="Organização", quantidade=quantidade, recompensa_ouro=ouro, descricao="", objetivo="", teste=False)

    md_quest_registrar_externa_md("org_guilda", "org", "Caçada da Scarlett", "Scarlett's Hunt", 3, 350, org="guilda", xp=60)
    md_quest_registrar_externa_md("org_igreja", "org", "Resgate da Igreja", "Church Rescue", 1, 250, org="igreja", xp=60)
    md_quest_registrar_externa_md(MD_VIVIAN_MISSAO_MD, "recuperacao", "Recuperação de fugitivo", "Runaway Recovery", 1, MD_VIVIAN_RECOMPENSA_MD, npc="vivian")
    for ident, (npc, item, quantidade) in MD_LOJAS_MISSOES_MD.items():
        nome = "Venda de " + ITENS_INVENTARIO[item]["nome"] if item else "Entrega diária da Mira"
        md_quest_registrar_externa_md(ident, "loja", nome, nome, quantidade, 0, npc=npc)
    for npc, missoes in MD_HIGHBRIDGE_MISSOES.items():
        for missao in missoes:
            ident = "highbridge_" + npc + "_" + missao["id"]
            nome_en = {"ervas_taverna": "Kitchen Ingredients", "ervas_bebidas": "Herbs for Drinks"}.get(missao["id"], missao["nome"])
            md_quest_registrar_externa_md(ident, "material", missao["nome"], nome_en, missao["quantidade"], missao["ouro"], npc=npc, item=missao["item"], missao_id=missao["id"], afinidade=missao["afinidade"])
    for item, dados in MD_ORG_MINERIOS_MD.items():
        md_quest_registrar_externa_md("nobre_minerio_" + item, "minerio", "Encomenda: " + dados[0], "Order: " + dados[1], 1, dados[3], item=item, xp=15, npc="rona")
    for bebida, dados in RECEITAS_DESTILARIA_MD.items():
        nome_en = {"hidromel": "Mead", "cerveja": "Beer", "vinho": "Wine", "whisky": "Whisky"}.get(bebida, dados["nome"])
        md_quest_registrar_externa_md("nobre_bebida_" + bebida, "bebida", "Lote: " + dados["nome"], "Order: " + nome_en, REPUTACAO_LOTE_NOBRE_MD, dados["preco"] * REPUTACAO_LOTE_NOBRE_MD, item=bebida, xp=15, npc="rona")

    def md_quest_bebida_ativa_md():
        return any(chave.startswith("nobre_bebida_") and ativa for chave, ativa in renpy.store.md_quest_entregas_ativas_md.items())

    def md_quest_externa_progresso_md(ident):
        s = renpy.store
        dados = CATALOGO_QUESTS_MC[ident]
        tipo = dados["externa_md"]
        if tipo == "loja":
            return md_loja_missao_progresso_md(ident)
        if tipo == "recuperacao":
            return int(md_vivian_estado_md() in ("pronta_entrega", "concluida"))
        if tipo == "org":
            d = md_org_missao_atual_md(dados["org"])
            if dados["org"] == "guilda":
                return min(md_org_meta_abates_md(d), int(d.get("progresso", 0)))
            return int(d.get("estado") in ("pronta", "concluida"))
        if not s.md_quest_entregas_ativas_md.get(ident):
            return 0
        estoque = s.destilaria_estoque_md if tipo == "bebida" else s.inventario_quantidades
        return min(dados["quantidade"], max(0, int(estoque.get(dados["item"], 0))))

    def md_quest_externa_estado_md(ident):
        s = renpy.store
        dados = CATALOGO_QUESTS_MC[ident]
        tipo = dados["externa_md"]
        if tipo == "loja":
            return md_loja_missao_estado_md(ident)
        if tipo == "recuperacao":
            return md_vivian_estado_md()
        if tipo == "org":
            return {"ativa": "em_andamento", "pronta": "pronta_entrega", "concluida": "concluida"}.get(md_org_missao_atual_md(dados["org"]).get("estado"), "nao_iniciada")
        if s.md_quest_entregas_ativas_md.get(ident):
            return "pronta_entrega" if md_quest_externa_progresso_md(ident) >= dados["quantidade"] else "em_andamento"
        if tipo == "material" and dados["missao_id"] in s.md_highbridge_missoes_concluidas.get(dados["npc"], []):
            return "concluida"
        if tipo == "minerio" and s.md_org_minerios_vendidos_md.get(dados["item"]) == reputacao_semana_md():
            return "concluida"
        return "nao_iniciada"

    def md_quest_aceitar_entrega_md(ident):
        s = renpy.store
        dados = CATALOGO_QUESTS_MC.get(ident, {})
        tipo = dados.get("externa_md")
        if tipo not in ("material", "minerio", "bebida") or md_quest_externa_estado_md(ident) != "nao_iniciada":
            return False
        npc = dados["npc"]
        if s.comodo_atual != MD_HIGHBRIDGE_NPCS[npc]["local"] or not (renpy.get_screen("md_missoes_npc_md") or renpy.get_screen("md_highbridge_missoes")):
            return False
        if tipo == "bebida" and (not reputacao_nobre_disponivel_md() or md_quest_bebida_ativa_md()):
            return False
        if not md_quest_tem_vaga_md():
            return False
        renpy.retain_after_load()
        s.md_quest_entregas_ativas_md[ident] = True
        renpy.notify(reputacao_texto_md("Missão aceita. Consulte o diário.", "Quest accepted. Check your journal."))
        renpy.restart_interaction()
        return True

    def md_quest_dados_diario_md(ident):
        dados = dict(CATALOGO_QUESTS_MC[ident])
        tipo = dados.get("externa_md")
        if not tipo:
            if dados.get("missao_diaria_md"):
                dados["descricao"] = reputacao_texto_md("A missão aceita fica ativa após dormir.", "An accepted quest stays active after sleeping.")
            return dados
        dados["nome"] = reputacao_texto_md(dados["nome"], __(dados["nome_en"]))
        dados["categoria"] = reputacao_texto_md("Organização", "Organization")
        dados["descricao"] = reputacao_texto_md("Prazo: mesmo dia.", "Deadline: same day.") if ident == "org_igreja" else reputacao_texto_md("Sem prazo diário.", "No daily deadline.")
        if tipo == "loja":
            dados["categoria"] = reputacao_texto_md("Comércio", "Commerce")
            dados.update(md_loja_missao_dados_md(ident))
        elif tipo == "recuperacao":
            dados["categoria"] = reputacao_texto_md("Mercado de Escravos", "Slave Market")
            dados["objetivo"] = md_vivian_objetivo_md()
            dados["descricao"] = reputacao_texto_md("Um contrato por dia. Se aceito, permanece ativo até a entrega.", "One contract per day. Once accepted, it stays open until turned in.")
        elif tipo == "org":
            d = md_org_missao_atual_md(dados["org"])
            if dados["org"] == "guilda":
                dados["quantidade"] = md_org_meta_abates_md(d)
                dados["objetivo"] = md_org_objetivo_caca_md(d)
                dados["descricao"] = reputacao_texto_md("Uma caçada por semana. A missão aceita fica ativa até a entrega.", "One hunt per week. An accepted quest stays active until turned in.")
            else:
                dados["objetivo"] = reputacao_texto_md("Resgate o NPC em {}. Leve uma poção de vida e vença as 3 ondas. Entregue antes da meia-noite.", "Rescue the NPC at {}. Bring a health potion and win all 3 waves. Turn in before midnight.").format(md_org_local_nome_md(d.get("local")))
        elif tipo == "material":
            dados["objetivo"] = reputacao_texto_md("Entregue {} x {} a {}.", "Deliver {} x {} to {}.").format(dados["quantidade"], __(ITENS_INVENTARIO[dados["item"]]["nome"]), dados["npc"].capitalize())
        elif tipo == "minerio":
            dados["objetivo"] = reputacao_texto_md("Colete {} no penúltimo mapa da mina e entregue a Rona.", "Collect {} on the penultimate mine map and deliver to Rona.").format(md_organizacao_minerio_nome_md(dados["item"]))
            dados["descricao"] = reputacao_texto_md("Uma venda de cada minério por semana.", "One sale of each mineral per week.")
        else:
            dados["objetivo"] = reputacao_texto_md("Entregue {} bebidas do tipo {} a Rona usando o estoque comercial.", "Deliver {} drinks of type {} to Rona from commercial stock.").format(dados["quantidade"], __(RECEITAS_DESTILARIA_MD[dados["item"]]["nome"]))
            dados["descricao"] = reputacao_texto_md("Uma encomenda concluída por dia. O pedido aceito fica ativo até a entrega.", "One order can be completed each day. An accepted order stays open until delivery.")
        dados["recompensa_texto_md"] = reputacao_texto_md("Recompensa: {} ouro", "Reward: {} gold").format(formatar_ouro(dados["recompensa_ouro"]))
        if dados.get("xp"):
            dados["recompensa_texto_md"] += reputacao_texto_md(" +{} XP de reputação", " +{} Reputation XP").format(dados["xp"])
        if dados.get("afinidade"):
            dados["recompensa_texto_md"] += reputacao_texto_md(" +{} afinidade", " +{} affinity").format(dados["afinidade"])
        return dados
