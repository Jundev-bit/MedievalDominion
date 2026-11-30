# -*- coding: utf-8 -*-
# MD-077: optional automatic orders for mastered production recipes.
# Shared warehouse, prices and next-day delivery with manual orders.
default md_destilaria_reposicao_ativa_md = False
default md_destilaria_reposicao_dias_md = 1
default md_destilaria_reposicao_ultimo_md = {}

init python:
    def md_destilaria_reposicao_consumo_md():
        # Plan against configured staffing, not temporary ingredient shortages.
        # Use nominal capacity so a recovery in morale does not starve production.
        restante = max(0, int(destilaria_limite_metas_md()))
        consumo = {i: 0 for i in DESTILARIA_PRECOS_INGREDIENTES_MD}
        for bebida_id in RECEITAS_DESTILARIA_MD:
            if not destilaria_dominadas_md.get(bebida_id, False):
                continue
            qtd = min(restante, max(0, int(destilaria_metas_md.get(bebida_id, 0))))
            for item_id, unidades in destilaria_materiais_md(bebida_id, qtd).items():
                consumo[item_id] += unidades
            restante -= qtd
        return consumo

    def md_destilaria_reposicao_plano_md():
        dias = md_destilaria_reposicao_dias_md if md_destilaria_reposicao_dias_md in (1, 3, 7) else 1
        consumo = md_destilaria_reposicao_consumo_md()
        plano = {}
        for item_id in DESTILARIA_PRECOS_INGREDIENTES_MD:
            alvo = min(md_armazem_capacidade_md(), consumo[item_id] * dias)
            disponivel = quantidade_armazem(item_id) + md_armazem_pendentes_md(item_id)
            pedido = min(md_armazem_vagas_md(item_id), max(0, alvo - disponivel))
            plano[item_id] = {"consumo": consumo[item_id], "alvo": alvo, "pedido": pedido}
        custo = sum(dados["pedido"] * DESTILARIA_PRECOS_INGREDIENTES_MD[item_id] for item_id, dados in plano.items())
        return plano, custo

    def md_destilaria_reposicao_executar_md(dia=None, manual=False):
        s = renpy.store
        if not negocio_ativo_md("bebidas") or not s.md_destilaria_reposicao_ativa_md:
            return False
        if manual and s.comodo_atual != "destilaria":
            return False
        dia = int(s.dia_atual if dia is None else dia)
        plano, custo = md_destilaria_reposicao_plano_md()
        itens = [(i, d["pedido"]) for i, d in plano.items() if d["pedido"] > 0]
        if not itens:
            if manual:
                renpy.notify(reputacao_texto_md("Estoque suficiente ou nenhuma meta de produção.", "Stock sufficient or no production targets."))
            return False
        renpy.retain_after_load()
        if s.ouro < custo:
            s.md_destilaria_reposicao_ultimo_md = {"dia": dia, "estado": "sem_ouro", "custo": custo, "unidades": 0}
            renpy.notify(reputacao_texto_md("Reposição automática: ouro insuficiente. Nenhum pedido realizado.", "Automatic restock: insufficient gold. No order placed."))
            return False
        if not gastar_ouro(custo, "Distillery Ingredients: Automatic Restock", dia=dia):
            return False
        for item_id, quantidade in itens:
            s.destilaria_pedidos_ingredientes_md.append((dia + 1, item_id, quantidade))
        s.md_destilaria_reposicao_ultimo_md = {"dia": dia, "estado": "pedido", "custo": custo, "unidades": sum(q for i, q in itens)}
        renpy.notify(reputacao_texto_md("Reposição automática: {} ouro. Entrega no dia seguinte.", "Automatic restock: {} gold. Delivery next day.").format(formatar_ouro(custo)))
        if manual:
            renpy.restart_interaction()
        return True

    def md_destilaria_reposicao_configurar_md(ativo=None, dias=None):
        s = renpy.store
        if not negocio_ativo_md("bebidas") or s.comodo_atual != "destilaria":
            return
        renpy.retain_after_load()
        if dias in (1, 3, 7):
            s.md_destilaria_reposicao_dias_md = dias
        if ativo is not None:
            s.md_destilaria_reposicao_ativa_md = bool(ativo)
            if ativo:
                md_destilaria_reposicao_executar_md(manual=True)
        renpy.restart_interaction()

screen md_destilaria_reposicao_painel_md():
    modal True
    zorder 250
    $ plano, custo = md_destilaria_reposicao_plano_md()
    add Solid("#000000C0")
    frame:
        align (0.5, 0.5)
        xsize 1430
        padding (35, 28)
        background Solid("#251018F5")
        vbox:
            spacing 15
            text reputacao_texto_md("COMPRA AUTOMÁTICA DE INGREDIENTES", "AUTOMATIC INGREDIENT PURCHASES") size 36 color "#E9C477" xalign 0.5
            text reputacao_texto_md("Reposição após as vendas diárias. Os pedidos chegam ao armazém no dia seguinte.", "Restock after daily sales. Orders arrive at the warehouse the next day.") size 23 xalign 0.5
            hbox:
                spacing 25
                text reputacao_texto_md("Sistema: {}", "System: {}").format(reputacao_texto_md("ATIVO", "ON") if md_destilaria_reposicao_ativa_md else reputacao_texto_md("DESATIVADO", "OFF")) size 26 color ("#92D28C" if md_destilaria_reposicao_ativa_md else "#D9C7AD") yalign 0.5
                textbutton (reputacao_texto_md("Desativar", "Disable") if md_destilaria_reposicao_ativa_md else reputacao_texto_md("Ativar e encomendar", "Enable and order")):
                    action Function(md_destilaria_reposicao_configurar_md, ativo=not md_destilaria_reposicao_ativa_md)
            hbox:
                spacing 18
                text reputacao_texto_md("Estoque-alvo:", "Target stock:") size 25 yalign 0.5
                for dias in (1, 3, 7):
                    textbutton reputacao_texto_md("{} dia(s)", "{} day(s)").format(dias):
                        text_color ("#92D28C" if md_destilaria_reposicao_dias_md == dias else "#E9C477")
                        action Function(md_destilaria_reposicao_configurar_md, dias=dias)
            text reputacao_texto_md("Base: metas dominadas e trabalhadores alocados. Estoque e entregas pendentes são descontados.", "Based on mastered targets and assigned workers. Existing stock and pending orders are deducted.") size 21 color "#D9C7AD"
            for item_id, dados in plano.items():
                frame:
                    xfill True
                    padding (12, 7)
                    background Solid("#432630DE")
                    hbox:
                        spacing 15
                        text __(INGREDIENTES_DESTILARIA_MD[item_id]) size 24 color "#E9C477" xsize 180
                        text reputacao_texto_md("Estoque: {}", "Stock: {}").format(quantidade_armazem(item_id)) size 22 xsize 190
                        text reputacao_texto_md("Pendente: {}", "Pending: {}").format(md_armazem_pendentes_md(item_id)) size 22 xsize 200
                        text reputacao_texto_md("Alvo: {}", "Target: {}").format(dados["alvo"]) size 22 xsize 170
                        text reputacao_texto_md("Comprar: {}", "Order: {}").format(dados["pedido"]) size 22 xsize 190 color "#92D28C"
                        text "{}g".format(dados["pedido"] * DESTILARIA_PRECOS_INGREDIENTES_MD[item_id]) size 22 color "#E9C477"
            text reputacao_texto_md("Próximo pedido: {} ouro | Saldo: {} ouro", "Next order: {} gold | Balance: {} gold").format(formatar_ouro(custo), formatar_ouro(ouro)) size 27 color ("#E9C477" if ouro >= custo else "#FF9D8B")
            if md_destilaria_reposicao_ultimo_md:
                $ ultimo = md_destilaria_reposicao_ultimo_md
                text reputacao_texto_md("Última tentativa: {} | {}", "Last attempt: {} | {}").format(calendario_data_texto_md(ultimo["dia"]), reputacao_texto_md("Pedido realizado: {} ouro", "Order placed: {} gold").format(formatar_ouro(ultimo["custo"])) if ultimo["estado"] == "pedido" else reputacao_texto_md("Ouro insuficiente", "Insufficient gold")) size 21 color "#D9C7AD"
            hbox:
                spacing 35
                textbutton reputacao_texto_md("Encomendar agora", "Order now"):
                    sensitive md_destilaria_reposicao_ativa_md and custo > 0 and ouro >= custo
                    action Function(md_destilaria_reposicao_executar_md, manual=True)
                textbutton reputacao_texto_md("Voltar", "Back"):
                    action Hide("md_destilaria_reposicao_painel_md")
    key "K_ESCAPE" action Hide("md_destilaria_reposicao_painel_md")
