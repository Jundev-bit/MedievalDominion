# -*- coding: utf-8 -*-
# ===============================================================
# MEDIEVAL DOMINION - CENAS DAS PERSONAGENS NO BANHEIRO
# ===============================================================
# Mantem a entrada no banheiro exigindo 2 coracoes, conforme
# banheiro_acesso.rpy. A galeria utiliza game/images/cenas/.
#
# Exemplo de imagens para Silas:
#   images/cenas/cowgirl_silas.png
#   images/cenas/cowgirl_silas_climax.png
#   images/cenas/lotus_silas.png
#   images/cenas/lotus_silas_climax.png
#
# Posicoes personalizadas sao descobertas automaticamente pelo nome.
# Dialogos editaveis em DIALOGOS_CENAS_BANHEIRO_MD; na ausencia
# deles usa falas neutras. Climax limitado a 4 falas.
# ===============================================================

default desfecho_cena_banheiro_md = None

init python:

    DIALOGOS_CENAS_BANHEIRO_MD = {
        # Exemplo para criar um roteiro personalizado:
        # "silas": {
        #     "cowgirl": {
        #         "inicio": [("Silas", "Sua fala aqui.")],
        #         "climax": [("Silas", "Fala final aqui.")],
        #     },
        # },
    }

    def banheiro_npc_disponivel_cena_md(npc_id):
        """Somente personagens presentes no banheiro podem ser selecionadas."""
        return (
            renpy.store.comodo_atual == "banheiro"
            and npc_id in NPCS_ROTINA_MD
            and npc_presente_md(npc_id, "banheiro")
        )

    def banheiro_catalogo_cenas_md(npc_id):
        if not banheiro_npc_disponivel_cena_md(npc_id):
            return {}
        nome = NPCS_ROTINA_MD[npc_id].get("nome", npc_id)
        return catalogo_cenas_por_personagem_md(npc_id, nome)

    def banheiro_categorias_cenas_md(npc_id):
        catalogo = banheiro_catalogo_cenas_md(npc_id)
        nomes_fixos = dict(CATEGORIAS_CENAS_QUARTO_MD)
        return [
            (categoria, nomes_fixos.get(categoria, categoria.replace("_", " ").title()),
             catalogo[categoria])
            for categoria in sorted(catalogo)
        ]

    def banheiro_dialogos_cena_md(npc_id, categoria, arquivo):
        """Retorna as falas por etapa; no climax mostra ate quatro."""
        nome = NPCS_ROTINA_MD.get(npc_id, {}).get("nome", npc_id)
        etapa = subsolo_etapa_cena_md(arquivo) if arquivo else "inicio"
        roteiro = (
            DIALOGOS_CENAS_BANHEIRO_MD.get(npc_id, {})
            .get(categoria, {})
            .get(etapa)
        )
        if roteiro is None:
            if etapa == "climax":
                roteiro = [
                    (nome, "Escreva aqui a primeira fala final."),
                    ("Alaric", "Escreva aqui a segunda fala final."),
                    (nome, "Escreva aqui a terceira fala final."),
                    ("Alaric", "Escreva aqui a quarta fala final."),
                ]
            else:
                roteiro = [
                    (nome, "Escreva aqui a primeira fala da cena."),
                    ("Alaric", "Escreva aqui a resposta de Alaric."),
                ]
        falas = [(p, t) for p, t in roteiro
                 if isinstance(p, str) and isinstance(t, str)]
        return [(p, __(t)) for p, t in (falas[:4] if etapa == "climax" else falas[:7])]


screen painel_interacao_banheiro_md(npc_id):
    modal True
    zorder 260

    $ disponivel = banheiro_npc_disponivel_cena_md(npc_id)
    $ nome_npc = NPCS_ROTINA_MD.get(npc_id, {}).get("nome", "Personagem")

    add Solid("#00000088")

    frame:
        xalign 0.5
        yalign 0.82
        xsize 720
        padding (35, 25)
        background Solid("#251018E8")

        vbox:
            xalign 0.5
            spacing 22

            text nome_npc:
                xalign 0.5
                size 32
                bold True
                color "#E9C477"

            hbox:
                xalign 0.5
                spacing 38

                textbutton "Sex":
                    text_size 29
                    sensitive disponivel
                    action [
                        Hide("painel_interacao_banheiro_md"),
                        Show("painel_cenas_banheiro_md", npc_id=npc_id)
                    ]

                textbutton "Sair":
                    text_size 29
                    action Hide("painel_interacao_banheiro_md")

    key "K_ESCAPE" action Hide("painel_interacao_banheiro_md")


screen painel_cenas_banheiro_md(npc_id):
    modal True
    zorder 280

    $ nome_npc = NPCS_ROTINA_MD.get(npc_id, {}).get("nome", "Personagem")
    $ categorias = banheiro_categorias_cenas_md(npc_id)

    add Solid("#000000C7")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 920
        padding (42, 36)
        background Solid("#281C29FA")

        vbox:
            spacing 22

            text __("CENAS - {}").format(nome_npc):
                xalign 0.5
                size 37
                bold True
                color "#E9C477"

            if not categorias:
                text __("Nenhuma cena cadastrada para esta personagem."):
                    xalign 0.5
                    size 24
                    color "#F1E8D8"
            else:
                viewport:
                    xsize 820
                    ysize 535
                    mousewheel True
                    draggable True
                    scrollbars "vertical"

                    vbox:
                        spacing 17
                        for categoria_id, titulo, arquivos in categorias:
                            textbutton __("{} ({} imagem{})").format(
                                titulo, len(arquivos),
                                "" if len(arquivos) == 1 else "s"
                            ):
                                xalign 0.5
                                text_size 28
                                action [
                                    SetVariable("desfecho_cena_banheiro_md", None),
                                    Hide("painel_cenas_banheiro_md"),
                                    Show("visualizador_cena_banheiro_md",
                                         npc_id=npc_id,
                                         categoria=categoria_id,
                                         indice=0,
                                         dialogo_indice=0,
                                         aguardando_escolha=False),
                                    With(Fade(0.3, 0.12, 0.35))
                                ]

            textbutton "Voltar":
                xalign 0.5
                text_size 27
                action [
                    Hide("painel_cenas_banheiro_md"),
                    Show("painel_interacao_banheiro_md", npc_id=npc_id)
                ]

    key "K_ESCAPE" action [
        Hide("painel_cenas_banheiro_md"),
        Show("painel_interacao_banheiro_md", npc_id=npc_id)
    ]


screen visualizador_cena_banheiro_md(npc_id, categoria, indice=0,
                                    dialogo_indice=0, aguardando_escolha=False):
    modal True
    zorder 300

    $ arquivos = banheiro_catalogo_cenas_md(npc_id).get(categoria, [])
    $ posicao = max(0, min(indice, len(arquivos) - 1)) if arquivos else 0
    $ arquivo_atual = arquivos[posicao] if arquivos else None
    $ falas = banheiro_dialogos_cena_md(npc_id, categoria, arquivo_atual)
    $ passo = max(0, min(dialogo_indice, len(falas) - 1)) if falas else 0
    $ etapa_atual = subsolo_etapa_cena_md(arquivo_atual) if arquivo_atual else "inicio"
    $ tem_mais_fala = bool(falas) and passo + 1 < len(falas)
    $ proximas_iniciais = [
        i for i, caminho in enumerate(arquivos)
        if i > posicao and subsolo_etapa_cena_md(caminho) == "inicio"
    ]
    $ proxima_inicial = proximas_iniciais[0] if proximas_iniciais else None
    $ indices_climax = [
        i for i, caminho in enumerate(arquivos)
        if subsolo_etapa_cena_md(caminho) == "climax"
    ]
    $ indice_climax = indices_climax[0] if indices_climax else None
    $ menu_desfecho = bool(aguardando_escolha or (
        etapa_atual == "climax" and desfecho_cena_banheiro_md is None
    ))

    # Preserva o quarto ao redor da imagem, como na galeria do Subsolo.
    if arquivo_atual and not (
        etapa_atual == "climax" and desfecho_cena_banheiro_md is None
    ):
        add Transform(
            arquivo_atual,
            xysize=(1920, 1080),
            fit="contain",
            xalign=0.5,
            yalign=0.5
        )

    if menu_desfecho and indice_climax is not None:
        frame:
            xalign 0.5
            yalign 0.67
            xsize 600
            padding (32, 28)
            background Solid("#251018CC")

            vbox:
                xalign 0.5
                spacing 22

                text __("Escolha o desfecho"):
                    xalign 0.5
                    size 29
                    bold True
                    color "#E9C477"

                textbutton "Cum inside":
                    xalign 0.5
                    text_size 26
                    action [
                        SetVariable("desfecho_cena_banheiro_md", "inside"),
                        Show("visualizador_cena_banheiro_md",
                             npc_id=npc_id,
                             categoria=categoria,
                             indice=indice_climax,
                             dialogo_indice=0,
                             aguardando_escolha=False),
                        With(Fade(0.3, 0.12, 0.35))
                    ]

                textbutton "Cum outside":
                    xalign 0.5
                    text_size 26
                    action [
                        SetVariable("desfecho_cena_banheiro_md", "outside"),
                        Show("visualizador_cena_banheiro_md",
                             npc_id=npc_id,
                             categoria=categoria,
                             indice=indice_climax,
                             dialogo_indice=0,
                             aguardando_escolha=False),
                        With(Fade(0.3, 0.12, 0.35))
                    ]

    elif arquivo_atual:
        frame:
            xalign 0.5
            ypos 870
            xsize 1320
            ysize 165
            padding (22, 12)
            background Solid("#25101899")

            vbox:
                spacing 7
                if falas:
                    text falas[passo][0]:
                        size 25
                        bold True
                        color "#E9C477"

                    text falas[passo][1]:
                        size 23
                        color "#FFFFFF"
                        xmaximum 1250
                else:
                    text "Nenhum dialogo cadastrado.":
                        size 23
                        color "#F1E8D8"

    if not menu_desfecho:
        if tem_mais_fala:
            key "dismiss" action Show(
                "visualizador_cena_banheiro_md",
                npc_id=npc_id, categoria=categoria,
                indice=posicao, dialogo_indice=passo + 1
            )
        elif etapa_atual == "inicio" and proxima_inicial is not None:
            key "dismiss" action [
                Show("visualizador_cena_banheiro_md",
                     npc_id=npc_id, categoria=categoria,
                     indice=proxima_inicial, dialogo_indice=0),
                With(Fade(0.2, 0.08, 0.25))
            ]
        elif etapa_atual == "inicio" and indice_climax is not None:
            key "dismiss" action Show(
                "visualizador_cena_banheiro_md",
                npc_id=npc_id, categoria=categoria,
                indice=posicao, dialogo_indice=passo,
                aguardando_escolha=True
            )
        else:
            key "dismiss" action [
                SetVariable("desfecho_cena_banheiro_md", None),
                Hide("visualizador_cena_banheiro_md"),
                Show("painel_cenas_banheiro_md", npc_id=npc_id)
            ]

    key "K_ESCAPE" action [
        SetVariable("desfecho_cena_banheiro_md", None),
        Hide("visualizador_cena_banheiro_md"),
        Show("painel_cenas_banheiro_md", npc_id=npc_id)
    ]
    key "game_menu" action [
        SetVariable("desfecho_cena_banheiro_md", None),
        Hide("visualizador_cena_banheiro_md"),
        Show("painel_cenas_banheiro_md", npc_id=npc_id)
    ]
