# -*- coding: utf-8 -*-
# ============================================================
# MEDIEVAL DOMINION - LEILAO SEMANAL DE PERSONAGENS
# ============================================================
# Quatro retratos aparecem no palco do Mercado de Escravos.
# Dia 1-7: primeiro lote; dia 8-14: segundo; etc.
# Personagens comprados saem imediatamente do palco e ficam
# disponiveis no seu quarto individual do Subsolo da mansao.

default md_leilao_semana_md = -1
default md_leilao_ofertas_md = []

init python:

    MD_LEILAO_MAX_OFERTAS_MD = 4

    # Retratos ampliados (~1,8x em altura), alinhados pela base
    # do palco. Valores no sistema 1920x1080 do Ren'Py.
    MD_LEILAO_POSICOES_MD = (
        (585, 235),
        (778, 235),
        (971, 235),
        (1164, 235),
    )

    MD_LEILAO_LARGURA_RETRATO_MD = 180
    MD_LEILAO_ALTURA_RETRATO_MD = 270
    MD_LEILAO_ALTURA_LEGENDA_MD = 10

    def md_leilao_semana_atual_md():
        return max(0, (int(renpy.store.dia_atual) - 1) // 7)

    def md_leilao_proxima_renovacao_md():
        return (md_leilao_semana_atual_md() + 1) * 7 + 1

    def md_leilao_atualizar_md():
        """Renova as ofertas somente quando muda a semana do jogo."""
        s = renpy.store
        semana = md_leilao_semana_atual_md()

        if s.md_leilao_semana_md == semana:
            return

        subsolo_sincronizar_personagens_md()

        candidatos = [
            pessoa["id"]
            for pessoa in s.personagens_subsolo_md
            if subsolo_personagem_comercializavel_md(pessoa)
            and subsolo_imagem_quarto_md(pessoa)
        ]

        # Embaralhamento registrado pelo sistema de RNG do Ren'Py.
        renpy.random.shuffle(candidatos)

        renpy.retain_after_load()
        s.md_leilao_semana_md = semana
        s.md_leilao_ofertas_md = candidatos[:MD_LEILAO_MAX_OFERTAS_MD]
        renpy.restart_interaction()

    def md_leilao_ofertas_visiveis_md():
        """Mostra apenas as ofertas ainda disponiveis para compra."""
        resultado = []
        for ident in renpy.store.md_leilao_ofertas_md:
            pessoa = subsolo_buscar_personagem_md(ident)
            if subsolo_personagem_comercializavel_md(pessoa):
                resultado.append(pessoa)
        return resultado

    def md_leilao_total_cenas_md(personagem_id):
        """Conta grupos de cenas disponiveis, nao imagens de cada etapa."""
        catalogo = subsolo_catalogo_cenas_md(personagem_id)
        return sum(1 for arquivos in catalogo.values() if arquivos)

    def md_leilao_comprar_md(personagem_id):
        """Compra e envia automaticamente ao quarto no Subsolo."""
        s = renpy.store

        if s.comodo_atual != "mercado_escravos":
            return False

        if personagem_id == SUBSOLO_BONUS_ID_MD or personagem_id not in s.md_leilao_ofertas_md:
            renpy.notify("Esta oferta ja nao esta disponivel.")
            return False

        pessoa = subsolo_buscar_personagem_md(personagem_id)
        if not subsolo_personagem_comercializavel_md(pessoa):
            renpy.notify("Esta personagem ja foi adquirida.")
            return False

        if not subsolo_adquirir_personagem_md(personagem_id):
            return False

        renpy.retain_after_load()
        s.md_leilao_ofertas_md = [
            ident for ident in s.md_leilao_ofertas_md
            if ident != personagem_id
        ]
        renpy.hide_screen("md_leilao_detalhe_md")
        renpy.restart_interaction()
        return True


screen md_leilao_palco_md():
    zorder 26

    # So recalcula quando entrar no mercado em uma nova semana.
    if md_leilao_semana_atual_md() != md_leilao_semana_md:
        timer 0.05 action Function(md_leilao_atualizar_md)

    $ ofertas_palco = md_leilao_ofertas_visiveis_md()

    if ofertas_palco:
        for indice, pessoa in enumerate(ofertas_palco[:4]):
            $ retrato = subsolo_imagem_quarto_md(pessoa)
            $ pos_x, pos_y = MD_LEILAO_POSICOES_MD[indice]

            button:
                xpos pos_x
                ypos pos_y
                xsize MD_LEILAO_LARGURA_RETRATO_MD
                ysize (MD_LEILAO_ALTURA_RETRATO_MD + MD_LEILAO_ALTURA_LEGENDA_MD)
                padding (0, 0)
                background None
                action Show("md_leilao_detalhe_md", personagem_id=pessoa["id"])
                tooltip __("Inspecionar {}").format(pessoa["nome"])

                fixed:
                    xysize (
                        MD_LEILAO_LARGURA_RETRATO_MD,
                        MD_LEILAO_ALTURA_RETRATO_MD + MD_LEILAO_ALTURA_LEGENDA_MD
                    )

                    if retrato:
                        add Transform(
                            retrato,
                            xysize=(
                                MD_LEILAO_LARGURA_RETRATO_MD,
                                MD_LEILAO_ALTURA_RETRATO_MD
                            ),
                            fit="contain"
                        ):
                            xalign 0.5
                            ypos 0

                    add Solid("#251018DD"):
                        xpos 0
                        ypos MD_LEILAO_ALTURA_RETRATO_MD
                        xysize (
                            MD_LEILAO_LARGURA_RETRATO_MD,
                            MD_LEILAO_ALTURA_LEGENDA_MD
                        )

                    text pessoa["nome"]:
                        xpos (MD_LEILAO_LARGURA_RETRATO_MD // 2)
                        ypos (
                            MD_LEILAO_ALTURA_RETRATO_MD
                            + MD_LEILAO_ALTURA_LEGENDA_MD // 2
                        )
                        xanchor 0.5
                        yanchor 0.5
                        size 18
                        color "#F4D9A0"
                        outlines [(1, "#180A07", 0, 0)]

    elif md_leilao_semana_atual_md() == md_leilao_semana_md:
        text "Sem ofertas nesta semana":
            xpos 855
            ypos 365
            xanchor 0.5
            size 26
            color "#F4D9A0"
            outlines [(2, "#190C09", 0, 0)]

    text reputacao_texto_md("Novas ofertas: {}", "New offers: {}").format(calendario_data_texto_md(md_leilao_proxima_renovacao_md())):
        xpos 950
        ypos 50
        xanchor 0.5
        size 22
        color "#F4D9A0"
        outlines [(2, "#190C09", 0, 0)]


screen md_leilao_detalhe_md(personagem_id):
    modal True
    zorder 250

    $ pessoa = subsolo_buscar_personagem_md(personagem_id) if personagem_id != SUBSOLO_BONUS_ID_MD else None
    $ ainda_ofertada = personagem_id in md_leilao_ofertas_md
    $ retrato = subsolo_imagem_quarto_md(pessoa) if pessoa else None
    $ preco = int(pessoa.get("preco_aquisicao_md", PRECO_NOVO_PERSONAGEM_SUBSOLO_MD)) if pessoa else 0
    $ quantidade_cenas = md_leilao_total_cenas_md(personagem_id) if pessoa else 0 if pessoa else 0
    $ ocupados = len(subsolo_personagens_disponiveis_md())
    $ capacidade = subsolo_capacidade_quartos_md()
    $ tem_vaga = ocupados < capacidade
    $ pode_comprar = bool(ainda_ofertada and subsolo_personagem_comercializavel_md(pessoa) and negocio_ativo_md("escravos") and tem_vaga and ouro >= preco)

    add Solid("#000000B9")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 960
        background Solid("#251018F5")
        padding (35, 28)

        vbox:
            spacing 20

            text "LEILAO DE HIGHBRIDGE":
                xalign 0.5
                size 40
                bold True
                color "#E9C477"

            if pessoa:
                hbox:
                    spacing 25

                    if retrato:
                        add Transform(
                            retrato,
                            xysize=(310, 410),
                            fit="contain"
                        )
                    else:
                        frame:
                            xsize 310
                            ysize 410
                            text "Retrato indisponivel.":
                                xalign 0.5
                                yalign 0.5

                    vbox:
                        spacing 20

                        text pessoa["nome"]:
                            size 36
                            bold True
                            color "#FFFFFF"

                        text "Rank: {}".format(pessoa.get("rank_md", "F")):
                            size 28
                            color "#E9C477"

                        text __("Custo: {} ouro").format(formatar_ouro(preco)):
                            size 28
                            color "#F4D9A0"

                        text __("Cenas disponiveis: {}").format(quantidade_cenas):
                            size 27
                            color "#F1E8D8"

                        text __("Seu ouro: {}").format(formatar_ouro(ouro)):
                            size 25
                            color "#E9C477"

                        text reputacao_texto_md("Próxima troca: {}", "Next refresh: {}").format(calendario_data_texto_md(md_leilao_proxima_renovacao_md())):
                            size 23
                            color "#D6C7BB"

                        if negocio_ativo_md("escravos"):
                            text reputacao_texto_md("Quartos ocupados: {}/{}", "Occupied rooms: {}/{}").format(ocupados, capacidade):
                                size 23
                                color ("#E9C477" if tem_vaga else "#FFAAAA")

                        if not negocio_ativo_md("escravos"):
                            text __("Desbloqueie o negocio do Subsolo para comprar."):
                                size 23
                                color "#FFAAAA"
                                xmaximum 500
                        elif not ainda_ofertada:
                            text "Oferta encerrada.":
                                size 25
                                color "#FFAAAA"
                        elif not tem_vaga:
                            $ quartos_no_maximo = nivel_atual_reforma("quarto_escravo") >= 3
                            text (reputacao_texto_md("Os quartos do Subsolo estão lotados.", "The Basement rooms are full.") if quartos_no_maximo else reputacao_texto_md("Amplie os quartos nas Reformas da Mansão.", "Expand the rooms in Manor Renovations.")):
                                size 23
                                color "#FFAAAA"
                                xmaximum 500
                        elif ouro < preco:
                            text __("Ouro insuficiente."):
                                size 25
                                color "#FFAAAA"

                        textbutton __("COMPRAR E ENVIAR AO SUBSOLO"):
                            text_size 24
                            sensitive pode_comprar
                            action Function(md_leilao_comprar_md, personagem_id)

            textbutton __("VOLTAR AO LEILAO"):
                xalign 0.5
                text_size 27
                action Hide("md_leilao_detalhe_md")

    key "K_ESCAPE" action Hide("md_leilao_detalhe_md")
    key "game_menu" action Hide("md_leilao_detalhe_md")
