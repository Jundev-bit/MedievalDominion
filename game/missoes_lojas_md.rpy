# -*- coding: utf-8 -*-

default md_lojas_missoes_md = {}

init 6 python:
    MD_LOJAS_MISSOES_MD = {
        "freya": ("freya_minerios", "Venda de minérios", "Ore Sale", 3),
        "lyra": ("lyra_ervas", "Venda de ervas", "Herb Sale", 3),
        "mira": ("mira_entrega", "Entrega diária da Mira", "Mira's Daily Delivery", 1),
    }
    MD_MIRA_RECOMPENSA_MD = 90
    MD_MIRA_PACOTES_MD = {
        "laura": ("temperos", "spices"),
        "sasha": ("um conjunto de dados", "a set of dice"),
        "thokash": ("óleo para armas", "weapon oil"),
        "rona": ("tecidos finos", "fine fabrics"),
        "nocturna": ("uma carta lacrada", "a sealed letter"),
        "scarlett": ("um kit de manutenção", "a maintenance kit"),
        "sword_maiden": ("velas", "candles"),
        "valeria": ("ataduras", "bandages"),
    }

    def md_mira_renovar_entrega_md():
        s = renpy.store
        anterior = s.md_lojas_missoes_md.get("mira", {})
        if anterior.get("dia") == s.dia_atual:
            return
        destinos = tuple(npc for npc in MD_MIRA_PACOTES_MD if npc != anterior.get("destino"))
        renpy.retain_after_load()
        s.md_lojas_missoes_md["mira"] = {"dia": s.dia_atual, "destino": renpy.random.choice(destinos)}

    def md_loja_missao_atual_md(npc):
        s = renpy.store
        dado = s.md_lojas_missoes_md.get(npc, {})
        if dado.get("dia") == s.dia_atual or (npc != "mira" and dado.get("estado") == "em_andamento"):
            return dado
        return {}

    def md_mira_destino_ativo_md(npc):
        dado = md_loja_missao_atual_md("mira")
        return dado.get("estado") == "em_andamento" and dado.get("destino") == npc

    def md_loja_missao_item_md(npc, dado):
        itens = tuple(MD_LOJAS_ESPECIALIZADAS[npc]["compra"])
        return dado.get("item") or itens[(renpy.store.dia_atual - 1) % len(itens)]

    def md_loja_missao_dados_md(npc):
        dado = md_loja_missao_atual_md(npc)
        if npc == "mira":
            destino = dado.get("destino")
            descricao = reputacao_texto_md("Entregue o pacote antes da meia-noite.", "Deliver the package before midnight.")
            if destino:
                local = MD_HIGHBRIDGE_NPCS[destino]["local"]
                nome_local = next(__(nome) for chave, nome, *_ in PONTOS_MAPA_HIGHBRIDGE_MD if chave == local)
                pacote = reputacao_texto_md(*MD_MIRA_PACOTES_MD[destino])
                objetivo = reputacao_texto_md("Leve o pacote com {} a {}. Local: {}.", "Take the package with {} to {}. Location: {}.").format(pacote, md_morador_nome_md(destino), nome_local)
            else:
                objetivo = reputacao_texto_md("Fale com Mira na Loja de Mercadorias.", "Talk to Mira at the Goods Shop.")
            return {"objetivo": objetivo, "descricao": descricao, "recompensa_ouro": MD_MIRA_RECOMPENSA_MD}

        item = md_loja_missao_item_md(npc, dado)
        quantidade = MD_LOJAS_MISSOES_MD[npc][3]
        preco = MD_LOJAS_ESPECIALIZADAS[npc]["compra"][item]
        objetivo = reputacao_texto_md("Venda {} × {} a {}.", "Sell {} × {} to {}.").format(quantidade, __(ITENS_INVENTARIO[item]["nome"]), md_morador_nome_md(npc))
        descricao = reputacao_texto_md("O pedido aceito fica aberto até a venda.", "An accepted order stays open until the sale.")
        return {"objetivo": objetivo, "descricao": descricao, "recompensa_ouro": quantidade * preco}

    def md_loja_missao_progresso_md(npc):
        dado = md_loja_missao_atual_md(npc)
        quantidade = MD_LOJAS_MISSOES_MD[npc][3]
        if dado.get("estado") == "concluida":
            return quantidade
        if dado.get("estado") != "em_andamento" or npc == "mira":
            return 0
        return min(quantidade, renpy.store.inventario_quantidades.get(dado["item"], 0))

    def md_loja_missao_estado_md(npc):
        estado = md_loja_missao_atual_md(npc).get("estado", "nao_iniciada")
        if estado == "em_andamento" and md_loja_missao_progresso_md(npc) >= MD_LOJAS_MISSOES_MD[npc][3]:
            return "pronta_entrega"
        return estado

    def md_loja_missao_contexto_md(npc):
        comodo = renpy.store.comodo_atual
        if npc in MD_MORADORES_MERCADO_MD:
            locais = MD_MORADORES_MERCADO_MD[npc]
            if comodo not in locais or md_loja_fechada_md(locais[0]):
                return False
        elif comodo != MD_HIGHBRIDGE_NPCS[npc]["local"] or md_morador_em_casa_md(npc):
            return False

        if npc == "valeria":
            return bool(renpy.get_screen("md_coliseu_atendente_missoes_md"))
        tela = "md_missoes_npc_md"
        return bool(renpy.get_screen(tela) and renpy.get_screen_variable("npc", screen=tela) == npc)

    def md_loja_aceitar_missao_md(npc):
        if not md_loja_missao_contexto_md(npc) or md_loja_missao_estado_md(npc) != "nao_iniciada" or not md_quest_tem_vaga_md():
            return False
        s = renpy.store
        renpy.retain_after_load()
        if npc == "mira":
            md_mira_renovar_entrega_md()
            s.md_lojas_missoes_md[npc]["estado"] = "em_andamento"
            aviso = reputacao_texto_md("Mira entregou o pacote. Consulte o diário.", "Mira gave you the package. Check your journal.")
        else:
            s.md_lojas_missoes_md[npc] = {
                "dia": s.dia_atual,
                "estado": "em_andamento",
                "item": md_loja_missao_item_md(npc, {}),
            }
            aviso = reputacao_texto_md("Missão aceita. Consulte o diário.", "Quest accepted. Check your journal.")
        renpy.notify(aviso)
        renpy.restart_interaction()
        return True

    def md_loja_entregar_missao_md(npc):
        dado = md_loja_missao_atual_md(npc)
        if npc == "mira":
            if dado.get("estado") != "em_andamento" or not md_loja_missao_contexto_md(dado["destino"]):
                return False
        else:
            if md_loja_missao_estado_md(npc) != "pronta_entrega" or not md_loja_missao_contexto_md(npc):
                return False
            if not remover_item(dado["item"], MD_LOJAS_MISSOES_MD[npc][3]):
                return False

        renpy.retain_after_load()
        dado["estado"] = "concluida"
        dado["dia"] = renpy.store.dia_atual
        _, titulo, titulo_en, _ = MD_LOJAS_MISSOES_MD[npc]
        premio = md_loja_missao_dados_md(npc)["recompensa_ouro"]
        ganhar_ouro(premio, reputacao_texto_md(titulo, titulo_en))
        return True


screen md_loja_missao_npc_md(npc):
    if npc in MD_LOJAS_MISSOES_MD:
        $ ident = MD_LOJAS_MISSOES_MD[npc][0]
        $ dados = md_quest_dados_diario_md(ident)
        $ estado = md_loja_missao_estado_md(npc)
        frame:
            xsize 930
            padding (20, 16)
            background Solid("#3B2933")
            vbox:
                spacing 9
                text dados["nome"] size 27 color "#E9C477" bold True
                text dados["objetivo"] size 23 xmaximum 880
                text dados["recompensa_texto_md"] size 22
                if estado == "concluida":
                    text reputacao_texto_md("Concluída hoje.", "Completed today.") size 22 color "#92D28C"
                else:
                    text dados["descricao"] size 22 xmaximum 880
                    if estado == "nao_iniciada":
                        textbutton reputacao_texto_md("Aceitar missão", "Accept quest"):
                            text_size 23
                            action Function(md_loja_aceitar_missao_md, npc)
                    elif npc == "mira":
                        text reputacao_texto_md("Pacote recebido.", "Package received.") size 22 color "#E9C477"
                    else:
                        text __("Progresso: {}/{}").format(md_loja_missao_progresso_md(npc), dados["quantidade"]) size 22
                        textbutton reputacao_texto_md("Vender lote", "Sell batch"):
                            text_size 23
                            sensitive estado == "pronta_entrega"
                            action Function(md_loja_entregar_missao_md, npc)
    elif md_mira_destino_ativo_md(npc):
        frame:
            xsize 930
            padding (20, 16)
            background Solid("#3B2933")
            vbox:
                spacing 9
                text reputacao_texto_md("Encomenda da Mira", "Package from Mira") size 27 color "#E9C477" bold True
                textbutton reputacao_texto_md("Entregar pacote", "Deliver package"):
                    text_size 23
                    action Function(md_loja_entregar_missao_md, "mira")
