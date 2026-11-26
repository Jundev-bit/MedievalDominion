# -*- coding: utf-8 -*-
# Receitas da Lyra bloqueadas por coracoes; Freya vende ferro a partir de 3.
# Aco (4 coracoes) e obsidiana (5 coracoes) ficam como preview para versoes futuras.

default md_receitas_lyra_adquiridas_md = {}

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
            return False
        requisito, nome, preco, ingredientes, poder, tipo = dados
        if s.lyra_coracoes < requisito:
            renpy.notify("Precisa de {} coracoes com Lyra.".format(requisito))
            return False
        if md_lyra_receita_disponivel_md(ident):
            renpy.notify("Receita ja comprada.")
            return False
        if not gastar_ouro(preco, "Receita de Lyra: " + nome):
            renpy.notify("Ouro insuficiente.")
            return False
        renpy.retain_after_load()
        s.md_receitas_lyra_adquiridas_md[ident] = True
        renpy.notify("Receita desbloqueada na Alquimia: {}".format(nome))
        renpy.restart_interaction()
        return True

    def md_loja_coracoes_requisito_md(loja, ident):
        if loja == "freya":
            if ident == "espada_ferro" or ident.startswith("espada_ferro_"):
                return 3
            if ident == "espada_aco":
                return 4
            if "obsidiana" in ident:
                return 5
        return 0


screen md_loja_lyra_receitas_md():
    modal True
    zorder 260
    add Solid("#000000C8")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1140
        ysize 860
        background Solid("#251018F4")
        padding (35, 30)
        vbox:
            spacing 18
            text __("RECEITAS DE LYRA") size 38 xalign 0.5 color "#E9C477"
            text __("Coracoes: {}/5 | Ouro: {}").format(lyra_coracoes, formatar_ouro(ouro)) size 24
            viewport:
                xsize 1050
                ysize 655
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 16
                    for ident, dados in MD_LYRA_RECEITAS_AVANCADAS_MD.items():
                        $ coracoes, nome, preco, ingredientes, poder, tipo = dados
                        $ comprada = md_lyra_receita_disponivel_md(ident)
                        textbutton "{} | {} coracoes | {} ouro {}".format(
                            __(nome), coracoes, preco,
                            "(Comprada)" if comprada else ""
                        ):
                            text_size 23
                            sensitive (not comprada and lyra_coracoes >= coracoes and ouro >= preco)
                            action Function(md_lyra_comprar_receita_md, ident)
            textbutton __("Voltar"):
                xalign 0.5
                action [Hide("md_loja_lyra_receitas_md"), Show("md_loja_especializada_menu", loja="lyra")]
    key "K_ESCAPE" action [Hide("md_loja_lyra_receitas_md"), Show("md_loja_especializada_menu", loja="lyra")]
