# -*- coding: utf-8 -*-

default md_lojas_missoes_md = {}

init 6 python:
    MD_LOJAS_MISSOES_MD = {
        "lyra_erva_verde": ("lyra", "erva_verde", 3),
        "lyra_erva_azul": ("lyra", "erva_azul", 3),
        "lyra_erva_vermelha": ("lyra", "erva_vermelha", 3),
        "freya_cobre": ("freya", "cobre", 3),
        "freya_aco": ("freya", "aco", 3),
        "freya_ferro": ("freya", "ferro", 3),
        "freya_ruby_md": ("freya", "ruby_md", 1),
        "freya_esmeralda_md": ("freya", "esmeralda_md", 1),
        "freya_bronze": ("freya", "bronze", 3),
        "mira_entrega": ("mira", None, 1),
    }
    MD_MIRA_RECOMPENSA_MD = 90
    MD_FREYA_PRECO_ACO_MD = 55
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

    def md_lojas_migrar_missoes_md():
        missoes = renpy.store.md_lojas_missoes_md
        for npc in ("freya", "lyra"):
            antigo = missoes.get(npc)
            if antigo is None:
                continue
            renpy.retain_after_load()
            ident = "{}_{}".format(npc, antigo.get("item"))
            if ident in MD_LOJAS_MISSOES_MD:
                missoes.setdefault(ident, antigo)
            missoes.pop(npc)

    def md_loja_missoes_do_npc_md(npc):
        return tuple(ident for ident, (responsavel, _, _) in MD_LOJAS_MISSOES_MD.items()
            if responsavel == npc and (ident != "freya_bronze" or md_loja_missao_estado_md(ident) in ("em_andamento", "pronta_entrega")))

    def md_loja_missao_atual_md(ident):
        s = renpy.store
        chave = "mira" if ident == "mira_entrega" else ident
        dado = s.md_lojas_missoes_md.get(chave, {})
        if dado.get("dia") == s.dia_atual or (ident != "mira_entrega" and dado.get("estado") == "em_andamento"):
            return dado
        return {}

    def md_mira_destino_ativo_md(npc):
        dado = md_loja_missao_atual_md("mira_entrega")
        return dado.get("estado") == "em_andamento" and dado.get("destino") == npc

    def md_loja_missao_dados_md(ident):
        npc, item, quantidade = MD_LOJAS_MISSOES_MD[ident]
        if ident == "mira_entrega":
            titulo = reputacao_texto_md("Entrega diária da Mira", "Mira's Daily Delivery")
            dado = md_loja_missao_atual_md(ident)
            destino = dado.get("destino")
            descricao = reputacao_texto_md("Entregue o pacote antes da meia-noite.", "Deliver the package before midnight.")
            if destino:
                local = MD_HIGHBRIDGE_NPCS[destino]["local"]
                nome_local = next(__(nome) for chave, nome, *_ in PONTOS_MAPA_HIGHBRIDGE_MD if chave == local)
                pacote = reputacao_texto_md(*MD_MIRA_PACOTES_MD[destino])
                objetivo = reputacao_texto_md("Leve o pacote com {} a {}. Local: {}.", "Take the package with {} to {}. Location: {}.").format(pacote, md_morador_nome_md(destino), nome_local)
            else:
                objetivo = reputacao_texto_md("Fale com Mira na Loja de Mercadorias.", "Talk to Mira at the Goods Shop.")
            return {"nome": titulo, "objetivo": objetivo, "descricao": descricao, "recompensa_ouro": MD_MIRA_RECOMPENSA_MD}

        if item in MD_ORG_MINERIOS_MD:
            nome_item = md_organizacao_minerio_nome_md(item)
            preco = MD_ORG_MINERIOS_MD[item][3]
        else:
            nome_item = __(ITENS_INVENTARIO[item]["nome"])
            preco = MD_FREYA_PRECO_ACO_MD if item == "aco" else MD_LOJAS_ESPECIALIZADAS[npc]["compra"][item]

        titulo = reputacao_texto_md("Venda de {}", "Sell {}").format(nome_item)
        objetivo = reputacao_texto_md("Venda {} × {} a {}.", "Sell {} × {} to {}.").format(quantidade, nome_item, md_morador_nome_md(npc))
        descricao = reputacao_texto_md("O pedido aceito fica aberto até a venda.", "An accepted order stays open until the sale.")
        if item == "aco":
            descricao = reputacao_texto_md("Recolha aço no último mapa da mina. O pedido fica aberto até a venda.", "Collect steel on the final mine map. The order stays open until the sale.")
        elif item in MD_ORG_MINERIOS_MD:
            descricao = reputacao_texto_md("Procure a gema nos pontos de coleta do penúltimo mapa da mina. O pedido fica aberto até a venda.", "Look for the gem at gathering spots on the penultimate mine map. The order stays open until the sale.")
        return {"nome": titulo, "objetivo": objetivo, "descricao": descricao, "recompensa_ouro": quantidade * preco}

    def md_loja_missao_progresso_md(ident):
        dado = md_loja_missao_atual_md(ident)
        _, item, quantidade = MD_LOJAS_MISSOES_MD[ident]
        if dado.get("estado") == "concluida":
            return quantidade
        if dado.get("estado") != "em_andamento" or item is None:
            return 0
        return min(quantidade, renpy.store.inventario_quantidades.get(item, 0))

    def md_loja_missao_estado_md(ident):
        estado = md_loja_missao_atual_md(ident).get("estado", "nao_iniciada")
        if estado == "em_andamento" and md_loja_missao_progresso_md(ident) >= MD_LOJAS_MISSOES_MD[ident][2]:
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

    def md_loja_aceitar_missao_md(ident):
        npc, _, _ = MD_LOJAS_MISSOES_MD[ident]
        if ident == "freya_bronze" or not md_loja_missao_contexto_md(npc) or md_loja_missao_estado_md(ident) != "nao_iniciada" or not md_quest_tem_vaga_md():
            return False
        s = renpy.store
        renpy.retain_after_load()
        if ident == "mira_entrega":
            md_mira_renovar_entrega_md()
            s.md_lojas_missoes_md["mira"]["estado"] = "em_andamento"
            aviso = reputacao_texto_md("Mira entregou o pacote. Consulte o diário.", "Mira gave you the package. Check your journal.")
        else:
            s.md_lojas_missoes_md[ident] = {
                "dia": s.dia_atual,
                "estado": "em_andamento",
            }
            aviso = reputacao_texto_md("Missão aceita. Consulte o diário.", "Quest accepted. Check your journal.")
        renpy.notify(aviso)
        renpy.restart_interaction()
        return True

    def md_loja_entregar_missao_md(ident):
        dado = md_loja_missao_atual_md(ident)
        npc, item, quantidade = MD_LOJAS_MISSOES_MD[ident]
        if ident == "mira_entrega":
            if dado.get("estado") != "em_andamento" or not md_loja_missao_contexto_md(dado["destino"]):
                return False
        else:
            if md_loja_missao_estado_md(ident) != "pronta_entrega" or not md_loja_missao_contexto_md(npc):
                return False
            if not remover_item(item, quantidade):
                return False

        renpy.retain_after_load()
        dado["estado"] = "concluida"
        dado["dia"] = renpy.store.dia_atual
        dados = md_loja_missao_dados_md(ident)
        ganhar_ouro(dados["recompensa_ouro"], dados["nome"])
        return True
