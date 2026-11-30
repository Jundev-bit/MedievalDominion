# -*- coding: utf-8 -*-
# Voluntary one-day engagements after unconditional, permanent emancipation.
# Released characters are never auctioned again or selected for dungeon training.
default md_artistas_contratos_md = {}
default md_artistas_ultimo_dia_md = 0

init python:
    MD_ARTISTAS_PARTE_MANSAO_MD = 50
    MD_ARTISTAS_GANHO_MD = 5

    def md_artista_livre_md(pessoa):
        return bool(pessoa and pessoa.get("md_libertada", False))

    def md_artistas_disponiveis_md():
        return [p for p in personagens_subsolo_md if md_artista_livre_md(p) and not p.get("md_artista_saiu", False)]

    def md_artista_contexto_md():
        return comodo_atual in ("subsolo", "quarto_escravo")

    def md_artista_libertar_md(ident):
        pessoa = subsolo_buscar_personagem_md(ident)
        if not md_artista_contexto_md() or not subsolo_personagem_adquirido_md(pessoa):
            return False
        renpy.retain_after_load()
        md_formacao_migrar_md(pessoa)
        pessoa["md_libertada"] = True
        pessoa["adquirido_md"] = False
        pessoa["leilao_inicializado_md"] = True
        pessoa["md_artista_saiu"] = False
        pessoa["md_aula_profissional"] = None
        pessoa["md_atividade_profissional"] = None
        md_leilao_ofertas_md[:] = [i for i in md_leilao_ofertas_md if i != ident]
        if renpy.store.personagem_treinamento_id_md == ident:
            renpy.store.personagem_treinamento_id_md = None
        renpy.store.quarto_escravo_selecionado_md = None
        for tela in ("md_artista_libertacao_md", "md_formacao_profissional_painel", "conversa_personagem_quarto_md", "painel_quartos_subsolo_md", "painel_intimidade_quarto_md", "visualizador_cena_quarto_md"):
            renpy.hide_screen(tela)
        if comodo_atual == "quarto_escravo":
            trocar_comodo_10min("subsolo")
        renpy.notify(reputacao_texto_md("{} está livre, sem dívida ou obrigação de trabalhar.", "{} is free, with no debt or obligation to work.").format(pessoa["nome"]))
        renpy.show_screen("md_artistas_painel_md")
        renpy.restart_interaction()
        return True

    def md_artista_total_md(pessoa, tipo):
        if tipo not in ("dance", "singer"):
            return 0
        return 20 + 2 * md_formacao_valor_md(pessoa, tipo) + md_formacao_popularidade_md(pessoa) // 2

    def md_artista_pode_contrato_md(pessoa, tipo):
        return (md_artista_contexto_md() and md_artista_livre_md(pessoa)
                and not pessoa.get("md_artista_saiu", False)
                and tipo in ("dance", "singer")
                and pessoa["id"] not in md_artistas_contratos_md)

    def md_artista_contratar_md(ident, tipo):
        pessoa = subsolo_buscar_personagem_md(ident)
        if not md_artista_pode_contrato_md(pessoa, tipo):
            return False
        total = md_artista_total_md(pessoa, tipo)
        renpy.retain_after_load()
        md_artistas_contratos_md[ident] = {"tipo": tipo, "fim": dia_atual + 1,
            "total": total, "parte": total * MD_ARTISTAS_PARTE_MANSAO_MD // 100}
        renpy.hide_screen("md_artista_acordo_md")
        renpy.notify(reputacao_texto_md("{} aceitou a apresentação voluntária na taverna. Pagamento amanhã.", "{} accepted the voluntary tavern performance. Payment tomorrow.").format(pessoa["nome"]))
        renpy.restart_interaction()
        return True

    def md_artista_encerrar_md(ident, sair=False):
        pessoa = subsolo_buscar_personagem_md(ident)
        if not md_artista_contexto_md() or not md_artista_livre_md(pessoa):
            return False
        renpy.retain_after_load()
        md_artistas_contratos_md.pop(ident, None)
        if sair:
            pessoa["md_artista_saiu"] = True
        renpy.restart_interaction()
        return True

    def md_artistas_processar_dias_md(dia_anterior, novo_dia):
        s = renpy.store
        for dia in range(max(dia_anterior + 1, s.md_artistas_ultimo_dia_md + 1), novo_dia + 1):
            renpy.retain_after_load()
            for ident, contrato in list(md_artistas_contratos_md.items()):
                if contrato["fim"] > dia:
                    continue
                pessoa = subsolo_buscar_personagem_md(ident)
                md_artistas_contratos_md.pop(ident, None)
                if not md_artista_livre_md(pessoa) or pessoa.get("md_artista_saiu", False):
                    continue
                tipo = contrato["tipo"]
                if tipo not in ("dance", "singer"):
                    continue
                anterior = md_formacao_valor_md(pessoa, tipo)
                pessoa["habilidades"][tipo] = min(100, anterior + MD_ARTISTAS_GANHO_MD)
                pessoa["md_popularidade_taverna"] = min(100, md_formacao_popularidade_md(pessoa) + 1 + anterior // 25)
                pessoa["md_receita_artista"] = int(pessoa.get("md_receita_artista", 0)) + contrato["total"] - contrato["parte"]
                pessoa["md_ultimo_repasse_artista"] = contrato["parte"]
                if contrato["parte"] > 0:
                    ganhar_ouro(contrato["parte"], "Artist contract: {} | {}".format(MD_FORMACAO_CATALOGO_MD[tipo]["en"], pessoa["nome"]), dia=dia)
            s.md_artistas_ultimo_dia_md = dia

screen md_artista_libertacao_md(ident):
    modal True
    zorder 300
    $ pessoa = subsolo_buscar_personagem_md(ident)
    add Solid("#000000BB")
    frame:
        align (0.5, 0.5)
        xsize 980
        padding (35, 28)
        background Solid("#251018F5")
        vbox:
            spacing 18
            text reputacao_texto_md("LIBERTAÇÃO PERMANENTE", "PERMANENT EMANCIPATION") size 35 color "#E9C477"
            if subsolo_personagem_adquirido_md(pessoa):
                text reputacao_texto_md("{} deixa o subsolo e o leilão definitivamente. Não terá dívida nem obrigação de trabalhar. Pode aceitar ou encerrar contratos livremente.", "{} leaves the dungeon and auction permanently. No debt or duty to work. They may freely accept or end contracts.").format(pessoa["nome"]) size 25
                textbutton reputacao_texto_md("Confirmar libertação", "Confirm emancipation"):
                    action Function(md_artista_libertar_md, ident)
            textbutton reputacao_texto_md("Cancelar", "Cancel"):
                action Hide("md_artista_libertacao_md")
    key "K_ESCAPE" action Hide("md_artista_libertacao_md")

screen md_artistas_painel_md():
    modal True
    zorder 285
    if md_artista_contexto_md():
        add Solid("#000000BB")
        frame:
            align (0.5, 0.5)
            xsize 1420
            padding (35, 25)
            background Solid("#251018F5")
            vbox:
                spacing 14
                text reputacao_texto_md("TRAINING — ARTISTAS LIVRES", "TRAINING — FREE ARTISTS") size 34 color "#E9C477" xalign 0.5
                text reputacao_texto_md("Apresentações voluntárias na taverna. Sem taxa. Artista e mansão dividem a renda igualmente.", "Voluntary tavern performances. No fee. Artist and manor share earnings equally.") size 23
                viewport:
                    xfill True
                    ysize 700
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vbox:
                        spacing 12
                        if not md_artistas_disponiveis_md():
                            text reputacao_texto_md("Nenhum artista livre disponível.", "No free artists available.") size 25
                        for pessoa in md_artistas_disponiveis_md():
                            $ ident = pessoa["id"]
                            $ contrato = md_artistas_contratos_md.get(ident)
                            frame:
                                xfill True
                                padding (18, 12)
                                background Solid("#432630")
                                vbox:
                                    spacing 10
                                    text "{} | {}: {}/100".format(pessoa["nome"], reputacao_texto_md("Popularidade", "Popularity"), md_formacao_popularidade_md(pessoa)) size 27 color "#E9C477"
                                    for tipo in ("dance", "singer"):
                                        $ total = md_artista_total_md(pessoa, tipo)
                                        hbox:
                                            spacing 18
                                            text md_formacao_nome_md(tipo) size 24 xsize 170
                                            text "{}/100".format(md_formacao_valor_md(pessoa, tipo)) size 24 xsize 120
                                            text reputacao_texto_md("Mansão: {}g | Artista: {}g", "Manor: {}g | Artist: {}g").format(total // 2, total - total // 2) size 23 xsize 480
                                            textbutton reputacao_texto_md("Propor contrato", "Offer contract"):
                                                sensitive md_artista_pode_contrato_md(pessoa, tipo)
                                                action Show("md_artista_acordo_md", ident=ident, tipo=tipo)
                                    if contrato:
                                        text reputacao_texto_md("Na taverna. Pagamento: {}", "At the tavern. Payment: {}").format(calendario_data_texto_md(contrato["fim"])) size 23 color "#92D28C"
                                    hbox:
                                        spacing 25
                                        textbutton reputacao_texto_md("Encerrar contrato", "End contract"):
                                            sensitive contrato is not None
                                            action Function(md_artista_encerrar_md, ident)
                                        textbutton reputacao_texto_md("Encerrar parceria", "End partnership"):
                                            action Function(md_artista_encerrar_md, ident, True)
                                    if "md_ultimo_repasse_artista" in pessoa:
                                        text reputacao_texto_md("Última receita da mansão: {}g", "Last manor income: {}g").format(pessoa["md_ultimo_repasse_artista"]) size 22 color "#92D28C"
                textbutton reputacao_texto_md("Voltar", "Back"):
                    xalign 0.5
                    action Hide("md_artistas_painel_md")
    else:
        timer 0.01 action Hide("md_artistas_painel_md")
    key "K_ESCAPE" action Hide("md_artistas_painel_md")

screen md_artista_acordo_md(ident, tipo):
    modal True
    zorder 300
    $ pessoa = subsolo_buscar_personagem_md(ident)
    add Solid("#000000BB")
    frame:
        align (0.5, 0.5)
        xsize 950
        padding (35, 28)
        background Solid("#251018F5")
        vbox:
            spacing 18
            if md_artista_pode_contrato_md(pessoa, tipo):
                text pessoa["nome"] size 34 color "#E9C477"
                text reputacao_texto_md("Aceito me apresentar na taverna amanhã e dividir a renda em partes iguais. Posso encerrar a parceria sem penalidade.", "I agree to perform at the tavern and share earnings equally. I can end the partnership without penalty.") size 25
                textbutton reputacao_texto_md("Confirmar acordo", "Confirm agreement"):
                    action Function(md_artista_contratar_md, ident, tipo)
            textbutton reputacao_texto_md("Cancelar", "Cancel"):
                action Hide("md_artista_acordo_md")
    key "K_ESCAPE" action Hide("md_artista_acordo_md")
