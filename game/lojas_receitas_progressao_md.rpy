# -*- coding: utf-8 -*-
# Receitas da Lyra bloqueadas por coracoes; Freya vende ferro a partir de 3.
# Aco (4 coracoes) e obsidiana (5 coracoes) ficam como preview para versoes futuras.

default md_receitas_lyra_adquiridas_md = {}
default md_receitas_freya_adquiridas_md = {}

init 4 python:
    # ID: (coracoes, nome, custo_ouro, dois ingredientes, poder, tipo)
    MD_LYRA_RECEITAS_AVANCADAS_MD = {
        "pocao_vida_media": (3, "Poção de Vida Média", 900, ("erva_vermelha", "erva_vermelha"), 65, "vida"),
        "pocao_mana_media": (3, "Poção de Mana Média", 900, ("erva_azul", "erva_azul"), 45, "mana"),
        "pocao_vida_grande": (4, "Poção de Vida Grande", 1600, ("erva_vermelha", "erva_azul"), 100, "vida"),
        "pocao_mana_grande": (4, "Poção de Mana Grande", 1600, ("erva_azul", "erva_vermelha"), 75, "mana"),
        "pocao_vida_temporaria": (5, "Poção de Vida Temporária", 2600, ("erva_verde", "erva_vermelha"), 15, "vida_temporaria"),
        "pocao_mana_temporaria": (5, "Poção de Mana Temporária", 2600, ("erva_verde", "erva_azul"), 15, "mana_temporaria"),
    }
    for ident, dados in MD_LYRA_RECEITAS_AVANCADAS_MD.items():
        requisito, nome, custo, ingredientes, poder, tipo = dados
        ITENS_INVENTARIO[ident] = {
            "nome": nome, "curto": nome, "categoria": "Poção",
            "descricao": "Poção aprimorada, receita de Lyra.",
            "utilidade": "Restaura {} pontos ou concede efeito temporario.".format(poder),
        }
        IMAGENS_ITENS[ident] = IMAGENS_ITENS["pocao_vida" if "vida" in tipo else "pocao_mana"]
        RECEITAS_ALQUIMIA_MD[ident] = ingredientes

    def md_lyra_receita_disponivel_md(ident):
        if ident not in MD_LYRA_RECEITAS_AVANCADAS_MD:
            return True
        return bool(renpy.store.md_receitas_lyra_adquiridas_md.get(ident, False))

    def md_lyra_comprar_receita_md(ident):
        dados = MD_LYRA_RECEITAS_AVANCADAS_MD.get(ident)
        s = renpy.store
        if dados is None or s.comodo_atual != "loja_pocoes":
            return
        requisito, nome, preco, ingredientes, poder, tipo = dados
        if s.lyra_coracoes < requisito:
            renpy.notify(__("Precisa de {} coracoes com Lyra.").format(requisito))
            return
        if md_lyra_receita_disponivel_md(ident):
            renpy.notify(__("Receita ja comprada."))
            return
        if not gastar_ouro(preco, "Receita de Lyra: " + nome):
            renpy.notify(__("Ouro insuficiente."))
            return
        renpy.retain_after_load()
        s.md_receitas_lyra_adquiridas_md[ident] = True
        renpy.notify(__("Receita desbloqueada na Alquimia: {}").format(__(nome)))
        renpy.restart_interaction()

    def md_loja_especializada_comprar_md(loja, item_id):
        md_loja_especializada_transacao(loja, "comprar", item_id)

    # Receitas de ferro sao compras permanentes. A espada longa
    # de ferro/aco nao e liberada: requer materiais de versao futura.
    MD_FREYA_RECEITAS_FERRO_MD = {
        "espada_ferro": (3, 1200),
        "elmo_ferro": (3, 950),
        "peitoral_ferro": (3, 1450),
    }

    def md_forja_receita_disponivel_md(projeto_id):
        """Cobre liberado desde o inicio; ferro exige receita comprada."""
        if projeto_id not in RECEITAS_FORJA_MD:
            return False
        if projeto_id in MD_FREYA_RECEITAS_FERRO_MD:
            return bool(renpy.store.md_receitas_freya_adquiridas_md.get(projeto_id, False))
        # Todos os projetos iniciais de cobre consomem somente cobre.
        if projeto_id in (
            "espada_cobre", "espada_longa_cobre_ferro", "machado_cobre_ferro",
            "capacete_cobre_ferro", "peitoral_cobre_ferro", "botas_cobre_ferro"
        ):
            return True
        return False

    def md_forja_projetos_disponiveis_md():
        return [
            projeto_id for projeto_id in RECEITAS_FORJA_MD
            if projeto_id in CATALOGO_EQUIPAMENTOS
            and md_forja_receita_disponivel_md(projeto_id)
        ]

    def md_freya_comprar_receita_md(projeto_id):
        dados = MD_FREYA_RECEITAS_FERRO_MD.get(projeto_id)
        s = renpy.store
        if not dados or s.comodo_atual != "ferreiro_cidade":
            return
        requisito, preco = dados
        if s.freya_coracoes < requisito:
            renpy.notify(__("Voce precisa de {} coracoes com Freya.").format(requisito))
            return
        if md_forja_receita_disponivel_md(projeto_id):
            renpy.notify(__("Receita ja adquirida."))
            return
        if not gastar_ouro(preco, "Receita de Freya: " + CATALOGO_EQUIPAMENTOS[projeto_id]["nome"]):
            renpy.notify(__("Ouro insuficiente."))
            return
        renpy.retain_after_load()
        s.md_receitas_freya_adquiridas_md[projeto_id] = True
        renpy.notify(__("Receita de forja liberada: {}").format(__(CATALOGO_EQUIPAMENTOS[projeto_id]["nome"])))
        renpy.restart_interaction()

    def md_loja_coracoes_requisito_md(loja, ident):
        if loja == "freya":
            if ident == "espada_ferro" or ident.startswith("espada_ferro_"):
                return 3
            if ident == "espada_aco":
                return 4
            if "obsidiana" in ident:
                return 5
        return 0


    def md_freya_bloqueio_compra_md(item_id):
        if item_id == "espada_aco" or "obsidiana" in item_id:
            return reputacao_texto_md("Equipamento de versão futura", "Equipment planned for a future version")
        if item_id in MD_FREYA_RECEITAS_FERRO_MD and not md_forja_receita_disponivel_md(item_id):
            return reputacao_texto_md("Compre a receita primeiro", "Buy the recipe first")
        if renpy.store.freya_coracoes < md_loja_coracoes_requisito_md("freya", item_id):
            return reputacao_texto_md("Corações insuficientes", "More hearts required")
        return None


screen md_vitrine_loja_md(titulo, voltar, altura_grade, coracoes=None):
    $ arte_voltar = "images/ui/menu/reformas/botao.svg"
    $ moeda = Transform("images/menu_conversa/botao_comprar.png", crop=(73, 38, 139, 100), xysize=(52, 38))
    $ indicadores = [(1.0, moeda, reputacao_texto_md("OURO", "GOLD"), formatar_ouro(ouro))]
    if coracoes is not None:
        $ indicadores.append((0.0, None, reputacao_texto_md("CORAÇÕES", "HEARTS"), "{}/5".format(coracoes)))

    frame:
        align (0.5, 0.5)
        xsize 1320
        padding (42, 94, 42, 82)
        background Frame("images/menu_conversa/fundo_menu.png", 64, 52)

        vbox:
            spacing 18

            fixed:
                xysize (1236, 76)
                text titulo:
                    align (0.5, 0.45)
                    size (42 if len(titulo) > 25 else 46)
                    bold True
                    color "#FFE4A5"
                    outlines [(2, "#331407", 0, 0), (3, "#160808BB", 1, 2)]

                for lateral, icone, rotulo, valor in indicadores:
                    frame:
                        align (lateral, 0.45)
                        padding (1, 1)
                        background Solid("#9B6539")
                        frame:
                            xminimum 184
                            padding (11, 5, 14, 5)
                            background Solid("#28170E")
                            hbox:
                                spacing 11
                                if icone is not None:
                                    add icone:
                                        yalign 0.5
                                vbox:
                                    text rotulo:
                                        size 16
                                        bold True
                                        kerning 1.2
                                        color "#E8B866"
                                    text valor:
                                        size 26
                                        bold True
                                        color "#FFF0C6"

                add Solid("#A77846"):
                    align (0.5, 1.0)
                    xysize (1236, 2)

            vpgrid:
                cols 2
                xysize (1236, altura_grade)
                spacing 18
                mousewheel True
                draggable True
                transclude

            button:
                xysize (208, 58)
                padding (0, 0)
                background Transform(arte_voltar, xysize=(208, 58))
                alt __("Voltar")
                action voltar
                hbox:
                    align (0.5, 0.5)
                    spacing 11
                    text "‹":
                        yalign 0.5
                        size 34
                        color "#E7AF57"
                    text __("Voltar"):
                        yalign 0.5
                        size 25
                        bold True
                        style "md_painel_arte_text"


screen md_cartao_compra_loja_md(nome, imagem, preco, detalhe, estado, comprar, receita=False, comprada=False):
    $ preco_texto = __("{} ouro").format(formatar_ouro(preco))
    $ descricao = " · ".join(parte for parte in (nome, preco_texto, detalhe, estado) if parte)

    button:
        xysize (609, 146)
        padding (2, 2)
        background Solid("#7B553C")
        insensitive_background Solid("#513940")
        alt descricao
        sensitive (estado is None)
        action comprar

        fixed:
            add Solid("#301D22")
            if imagem:
                add Transform(imagem, xysize=(126, 126), fit="contain"):
                    xpos 10
                    yalign 0.5
            if receita:
                add Transform("images/ui/hud/livro_relatorio.png", xysize=((43, 43) if imagem else (96, 96)), fit="contain"):
                    pos ((94, 85) if imagem else (24, 23))
            add Solid("#6D4B3C"):
                pos (144, 18)
                xysize (1, 106)

            vbox:
                pos (164, 14 if len(nome) > 31 else 20)
                spacing (5 if len(nome) > 31 else 7)
                text nome:
                    size (23 if len(nome) > 31 else 27)
                    xmaximum 425
                    bold True
                    color "#FFF0D1"
                hbox:
                    spacing 20
                    text preco_texto:
                        size 25
                        color "#EDC076"
                    text detalhe:
                        yalign 0.5
                        size 21
                        color "#E6CDB4"
                if estado:
                    text estado:
                        size 19
                        color ("#B5D6A1" if comprada else "#C9AD9F")

            if not comprada:
                add Transform(md_botao_conversa_arte_md("comprar", 151, 0.0 if estado is None else -0.30), xysize=(151, 41)):
                    align (1.0, 0.77)
                    xoffset -16


screen md_loja_lyra_pocoes_md(voltar):
    use md_vitrine_loja_md(reputacao_texto_md("Comprar poções", "Buy potions"), voltar, 310):
        for item_id in md_loja_especializada_itens("lyra", "comprar"):
            $ preco = MD_LOJAS_ESPECIALIZADAS["lyra"]["venda"][item_id]
            $ qtd = md_loja_especializada_quantidade("lyra", "comprar", item_id)
            $ nome = __(md_loja_especializada_nome("lyra", "comprar", item_id))
            $ detalhe = reputacao_texto_md("Possui: {}", "Owned: {}").format(qtd)
            $ estado = None
            if qtd >= LIMITE_PESSOAL:
                $ estado = reputacao_texto_md("Limite no inventário", "Inventory limit reached")
            elif ouro < preco:
                $ estado = reputacao_texto_md("Ouro insuficiente", "More gold required")
            use md_cartao_compra_loja_md(nome, IMAGENS_ITENS.get(item_id), preco, detalhe, estado, Function(md_loja_especializada_comprar_md, "lyra", item_id))


screen md_loja_lyra_receitas_md():
    modal True
    zorder 260
    add Solid("#000000C8")
    $ voltar = [Hide("md_loja_lyra_receitas_md"), Show("md_loja_especializada_menu", loja="lyra")]

    use md_vitrine_loja_md(reputacao_texto_md("Receitas da Lyra", "Lyra's recipes"), voltar, 474, coracoes=lyra_coracoes):
        for ident, dados in MD_LYRA_RECEITAS_AVANCADAS_MD.items():
            $ requisito, nome, preco = dados[:3]
            $ comprada = md_lyra_receita_disponivel_md(ident)
            $ detalhe = reputacao_texto_md("{} corações", "{} hearts").format(requisito)
            $ estado = None
            if comprada:
                $ estado = reputacao_texto_md("Comprada", "Purchased")
            elif lyra_coracoes < requisito:
                $ estado = reputacao_texto_md("Corações insuficientes", "More hearts required")
            elif ouro < preco:
                $ estado = reputacao_texto_md("Ouro insuficiente", "More gold required")
            use md_cartao_compra_loja_md(__(nome), IMAGENS_ITENS.get(ident), preco, detalhe, estado, Function(md_lyra_comprar_receita_md, ident), receita=True, comprada=comprada)

    key "K_ESCAPE" action voltar

screen md_loja_freya_equipamentos_md(voltar):
    $ ingles = _preferences.language == "english"
    $ itens = md_loja_especializada_itens("freya", "comprar")
    $ linhas_visiveis = min(4, max(1, (len(itens) + 1) // 2))
    $ altura_grade = linhas_visiveis * 146 + (linhas_visiveis - 1) * 18

    use md_vitrine_loja_md(reputacao_texto_md("Equipamentos da Freya", "Freya's equipment"), voltar, altura_grade):
        for item_id in itens:
            $ preco = MD_LOJAS_ESPECIALIZADAS["freya"]["venda"][item_id]
            $ qtd = md_loja_especializada_quantidade("freya", "comprar", item_id)
            $ nome = md_nome_projeto_forja_md(item_id, ingles)
            $ detalhe = reputacao_texto_md("Possui: {}", "Owned: {}").format(qtd)
            $ estado = md_freya_bloqueio_compra_md(item_id)
            if estado is None and qtd >= LIMITE_PESSOAL:
                $ estado = reputacao_texto_md("Limite no inventário", "Inventory limit reached")
            elif estado is None and ouro < preco:
                $ estado = reputacao_texto_md("Ouro insuficiente", "More gold required")
            use md_cartao_compra_loja_md(nome, CATALOGO_EQUIPAMENTOS[item_id].get("imagem"), preco, detalhe, estado, Function(md_loja_especializada_comprar_md, "freya", item_id))


screen md_loja_freya_receitas_md():
    modal True
    zorder 260
    add Solid("#000000C8")
    $ voltar = [Hide("md_loja_freya_receitas_md"), Show("md_loja_especializada_menu", loja="freya")]
    $ ingles = _preferences.language == "english"

    use md_vitrine_loja_md(reputacao_texto_md("Equipamentos de Ferro e Aço", "Iron and Steel Equipment"), voltar, 310, coracoes=freya_coracoes):
        for projeto_id, (requisito, preco) in MD_FREYA_RECEITAS_FERRO_MD.items():
            $ nome = md_nome_projeto_forja_md(projeto_id, ingles)
            $ comprada = md_forja_receita_disponivel_md(projeto_id)
            $ detalhe = reputacao_texto_md("{} corações", "{} hearts").format(requisito)
            $ estado = None
            if comprada:
                $ estado = reputacao_texto_md("Comprada", "Purchased")
            elif freya_coracoes < requisito:
                $ estado = reputacao_texto_md("Corações insuficientes", "More hearts required")
            elif ouro < preco:
                $ estado = reputacao_texto_md("Ouro insuficiente", "More gold required")
            use md_cartao_compra_loja_md(nome, None, preco, detalhe, estado, Function(md_freya_comprar_receita_md, projeto_id), receita=True, comprada=comprada)

    key "K_ESCAPE" action voltar
