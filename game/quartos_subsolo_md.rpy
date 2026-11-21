# -*- coding: utf-8 -*-
# ==============================================================
# MEDIEVAL DOMINION - SELECAO DOS QUARTOS DO SUBSOLO
# ==============================================================
# As personagens listadas vem de personagens_subsolo_md.
# Fotos opcionais em game/images/slave/, nomeadas pelo ID do
# personagem (ex.: teste_01.png), ou pela chave "imagem" do cadastro.
# ==============================================================

# Qual personagem o jogador escolheu ao entrar no quarto.
default quarto_escravo_selecionado_md = None

init python:

    def subsolo_imagem_quarto_md(personagem):
        """Procura retratos em images/slaves, com fallback entre nomes."""
        nome = personagem.get("imagem", "")
        ident = str(personagem.get("id", ""))
        candidatos = []

        if nome:
            if nome.startswith("images/"):
                candidatos.append(nome)
            elif nome.startswith("slaves/") or nome.startswith("slave/"):
                candidatos.append("images/" + nome)
            else:
                candidatos.append("images/slaves/" + nome)

        # A Nami foi renomeada de download.jfif para Nami.jfif.
        if ident == "nami":
            candidatos.extend((
                "images/slaves/Nami.jfif",
                "images/slaves/download.jfif",
            ))

        for extensao in (".png", ".jpg", ".jpeg", ".webp", ".jfif"):
            candidatos.append("images/slaves/" + ident + extensao)
            candidatos.append("images/slaves/" + ident.capitalize() + extensao)

        for caminho in candidatos:
            if renpy.loadable(caminho):
                return caminho
        return None


    def subsolo_visual_personagem_md(personagem):
        """Posicao e tamanho individuais, compartilhados por sprite e clique."""
        if personagem is None:
            return (675, 370, 450, 750)
        x, y = personagem.get("posicao_md", (675, 370))
        largura, altura = personagem.get("tamanho_md", (450, 750))
        return (int(x), int(y), int(largura), int(altura))


    def subsolo_abrir_quartos_md():
        subsolo_sincronizar_personagens_md()
        renpy.show_screen("painel_quartos_subsolo_md")
        renpy.restart_interaction()


    def subsolo_entrar_quarto_md(personagem_id):
        """Fecha a lista e entra no quarto associado ao personagem."""
        personagem = subsolo_buscar_personagem_md(personagem_id)
        if personagem is None or not subsolo_personagem_adquirido_md(personagem):
            renpy.notify("Personagem indisponivel.")
            return

        if renpy.store.comodo_atual != "subsolo":
            renpy.hide_screen("painel_quartos_subsolo_md")
            return

        renpy.retain_after_load()
        renpy.store.quarto_escravo_selecionado_md = personagem_id
        renpy.hide_screen("painel_quartos_subsolo_md")
        trocar_comodo_10min("quarto_escravo")


    def subsolo_conversar_quarto_md(personagem_id):
        personagem = subsolo_buscar_personagem_md(personagem_id)
        if personagem is None or not subsolo_personagem_adquirido_md(personagem):
            renpy.notify("Personagem indisponivel.")
            return

        if personagem.get("ultimo_dialogo_dia_md", -1) == renpy.store.dia_atual:
            renpy.notify("Voce ja conversou com este personagem hoje.")
            return

        renpy.retain_after_load()
        personagem["ultimo_dialogo_dia_md"] = renpy.store.dia_atual
        personagem["ultima_fala_md"] = subsolo_fala_conversa_md(personagem)
        renpy.restart_interaction()


    def subsolo_treinar_do_quarto_md(personagem_id):
        personagem = subsolo_buscar_personagem_md(personagem_id)
        if personagem is None or not subsolo_personagem_adquirido_md(personagem):
            renpy.notify("Personagem indisponivel.")
            return
        renpy.store.personagem_treinamento_id_md = personagem_id
        renpy.store.origem_treino_subsolo_md = "quarto"
        renpy.hide_screen("conversa_personagem_quarto_md")
        renpy.show_screen("painel_treinamentos_md")
        renpy.restart_interaction()


    def subsolo_retornar_treino_md():
        renpy.hide_screen("painel_treinamentos_md")
        renpy.hide_screen("minigame_treinamento_md")
        if renpy.store.origem_treino_subsolo_md == "quarto":
            renpy.show_screen("conversa_personagem_quarto_md")
        else:
            renpy.show_screen("painel_personagens_subsolo_md")
        renpy.restart_interaction()



    # Catalogo de nomes: identifica arquivos ja enviados e nomes futuros.
    # A extensao pode ser .jfif, .png, .jpg, .jpeg ou .webp.
    CATEGORIAS_CENAS_QUARTO_MD = (
        ("cowgirl", "Cowgirl"),
        ("missionary", "Missionary"),
        ("doggystyle", "Doggystyle"),
        ("boobjob", "Boob Job"),
    )

    ARQUIVOS_CENAS_QUARTO_MD = {
        "nami": {
            "cowgirl": ("cowgirl_nami", "cowgirl_climax_nami"),
            "missionary": (
                "missionary_perna_levantada_nami",
                "missionary_perna_levantada_climax_nami",
            ),
            "doggystyle": ("doggystyle_nami", "doggy_style_nami"),
            "boobjob": ("boobjob_Nami", "boobjob_Nami_climax"),
        },
        "robin": {
            "cowgirl": ("cowgirl_robin", "cowgirl_climax_robin"),
            "missionary": ("missionary_robin", "missionary_perna_levantada_robin"),
            "doggystyle": ("doggystyle_robin", "doggy_style_robin"),
            "boobjob": ("boobjob_robin", "boobjob_Robin"),
        },
    }

    def subsolo_arquivos_cena_md(personagem_id, categoria):
        """Devolve so as imagens da categoria que existem no disco."""
        bases = ARQUIVOS_CENAS_QUARTO_MD.get(personagem_id, {}).get(categoria, ())
        # Personagens novos seguem convencao categoria_id e
        # categoria_climax_id, sem precisar editar este arquivo.
        if not bases:
            bases = (
                "{}_{}".format(categoria, personagem_id),
                "{}_climax_{}".format(categoria, personagem_id),
                "{}_{}_climax".format(categoria, personagem_id),
            )
        arquivos = []
        for base in bases:
            for ext in (".jfif", ".png", ".jpg", ".jpeg", ".webp"):
                caminho = "images/cenas/" + base + ext
                if renpy.loadable(caminho):
                    arquivos.append(caminho)
                    break
        return arquivos

screen personagem_no_quarto_md():
    # Personagem aparece sobre o mapa do quarto e e clicavel.
    if comodo_atual == "quarto_escravo":
        $ pessoa = subsolo_buscar_personagem_md(quarto_escravo_selecionado_md)
        if subsolo_personagem_adquirido_md(pessoa):
            $ imagem = subsolo_imagem_quarto_md(pessoa)
            if imagem:
                $ sx, sy, sw, sh = subsolo_visual_personagem_md(pessoa)
                imagebutton:
                    # Hitbox usa a mesma posicao e escala do sprite.
                    idle Solid("#00000000", xysize=(sw, sh))
                    hover Solid("#00000000", xysize=(sw, sh))
                    xpos sx
                    ypos sy
                    action Show("conversa_personagem_quarto_md")
                    tooltip "Conversar com {}".format(pessoa.get("nome", "Personagem"))
            else:
                textbutton "Conversar com {}".format(pessoa.get("nome", "Personagem")):
                    xpos 815
                    ypos 600
                    action Show("conversa_personagem_quarto_md")


screen conversa_personagem_quarto_md():
    modal True
    zorder 260
    $ pessoa = subsolo_buscar_personagem_md(quarto_escravo_selecionado_md)
    add Solid("#0000008C")
    frame:
        xalign 0.5
        yalign 0.80
        xsize 1040
        background Solid("#251018F4")
        padding (35, 28)
        vbox:
            spacing 18
            if pessoa is not None:
                text pessoa.get("nome", "Personagem"):
                    xalign 0.5
                    size 38
                    bold True
                    color "#E9C477"
                text "Obediencia: {}/100".format(pessoa.get("obediencia", 0)):
                    xalign 0.5
                    size 25

                if pessoa.get("ultimo_dialogo_dia_md", -1) == dia_atual:
                    frame:
                        xfill True
                        background Solid("#3B2933")
                        padding (18, 12)
                        text pessoa.get("ultima_fala_md", subsolo_fala_conversa_md(pessoa)):
                            size 25
                            color "#F1E8D8"
                            xmaximum 940

                hbox:
                    xalign 0.5
                    spacing 22
                    textbutton "Conversar":
                        text_size 27
                        action Function(subsolo_conversar_quarto_md, pessoa["id"])
                    textbutton "Treinar":
                        text_size 27
                        action Function(subsolo_treinar_do_quarto_md, pessoa["id"])
                    textbutton "Sexo":
                        text_size 27
                        action Show("painel_intimidade_quarto_md")
                    textbutton "Sair":
                        text_size 27
                        action Hide("conversa_personagem_quarto_md")
            else:
                textbutton "Sair":
                    action Hide("conversa_personagem_quarto_md")
    key "K_ESCAPE" action Hide("conversa_personagem_quarto_md")


screen painel_intimidade_quarto_md():
    # Galeria de arquivos locais; nenhuma imagem e criada pelo Ren'Py.
    # Desvinculada das estatisticas de obediencia.
    modal True
    zorder 280

    $ pessoa = subsolo_buscar_personagem_md(quarto_escravo_selecionado_md)

    add Solid("#000000C7")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 900
        padding (42, 36)
        background Solid("#281C29FA")

        vbox:
            spacing 22

            text "CENAS":
                xalign 0.5
                size 43
                bold True
                color "#E9C477"

            if pessoa is None:
                text "Nenhum personagem selecionado.":
                    xalign 0.5
                    size 25
            else:
                text pessoa.get("nome", "Personagem"):
                    xalign 0.5
                    size 30
                    color "#F1E8D8"

                text "Escolha uma categoria:":
                    xalign 0.5
                    size 25
                    color "#E9C477"

                for categoria_id, nome_categoria in CATEGORIAS_CENAS_QUARTO_MD:
                    $ arquivos = subsolo_arquivos_cena_md(pessoa["id"], categoria_id)

                    textbutton "{}  {}".format(
                        nome_categoria,
                        "({} imagem{})".format(len(arquivos), "" if len(arquivos) == 1 else "s")
                        if arquivos else "(sem arquivo)"
                    ):
                        xalign 0.5
                        text_size 28
                        sensitive bool(arquivos)
                        action Show("visualizador_cena_quarto_md", categoria=categoria_id, indice=0)

            textbutton "Voltar a conversa":
                xalign 0.5
                text_size 27
                action Hide("painel_intimidade_quarto_md")

    key "K_ESCAPE" action Hide("painel_intimidade_quarto_md")
    key "game_menu" action Hide("painel_intimidade_quarto_md")


screen visualizador_cena_quarto_md(categoria, indice=0, dialogo_indice=0):
    # Cada imagem tem um roteiro com varias falas de Alaric e da personagem.
    modal True
    zorder 300

    $ arquivos = subsolo_arquivos_cena_md(quarto_escravo_selecionado_md, categoria)
    $ posicao = max(0, min(indice, len(arquivos) - 1)) if arquivos else 0
    $ pessoa = subsolo_buscar_personagem_md(quarto_escravo_selecionado_md)
    $ arquivo_atual = arquivos[posicao] if arquivos else None
    $ falas = subsolo_dialogos_cena_md(quarto_escravo_selecionado_md, categoria, arquivo_atual)
    $ passo = max(0, min(dialogo_indice, len(falas) - 1)) if falas else 0
    $ etapa_atual = subsolo_etapa_cena_md(arquivo_atual) if arquivo_atual else ""
    $ tem_mais_fala = bool(falas) and passo + 1 < len(falas)
    $ tem_proxima_imagem = bool(arquivos) and posicao + 1 < len(arquivos)

    add Solid("#09080D")

    if arquivos:
        add Transform(arquivos[posicao], xysize=(1920, 1080), fit="contain")
    else:
        text "Nenhuma imagem cadastrada nesta categoria.":
            xalign 0.5
            yalign 0.5
            size 32
            color "#FFFFFF"

    frame:
        xpos 40
        ypos 30
        background Solid("#251018E8")
        padding (20, 12)

        hbox:
            spacing 25

            textbutton "Voltar ao menu":
                text_size 25
                action Hide("visualizador_cena_quarto_md")

            if arquivos:
                text "Imagem {} / {}  |  Fala {} / {}".format(
                    posicao + 1, len(arquivos),
                    passo + 1 if falas else 0, len(falas)
                ):
                    yalign 0.5
                    size 24
                    color "#F1E8D8"

                if posicao > 0 or passo > 0:
                    textbutton "Anterior":
                        text_size 25
                        action If(
                            passo > 0,
                            Show("visualizador_cena_quarto_md", categoria=categoria,
                                indice=posicao, dialogo_indice=passo - 1),
                            Show("visualizador_cena_quarto_md", categoria=categoria,
                                indice=posicao - 1, dialogo_indice=0)
                        )

    # Caixa inferior exibe nome e uma fala por vez.
    if arquivo_atual and pessoa is not None:
        frame:
            xalign 0.5
            ypos 812
            xsize 1640
            ysize 220
            padding (30, 17)
            background Solid("#251018E8")

            vbox:
                spacing 13

                if falas:
                    text falas[passo][0]:
                        size 31
                        bold True
                        color "#E9C477"

                    text falas[passo][1]:
                        size 29
                        color "#FFFFFF"
                        xmaximum 1530
                else:
                    text "Nenhum dialogo cadastrado.":
                        size 29
                        color "#F1E8D8"

                hbox:
                    spacing 18
                    if tem_mais_fala:
                        textbutton "Continuar":
                            text_size 25
                            action Show("visualizador_cena_quarto_md",
                                        categoria=categoria, indice=posicao,
                                        dialogo_indice=passo + 1)
                    elif tem_proxima_imagem:
                        textbutton "Proxima imagem":
                            text_size 25
                            action Show("visualizador_cena_quarto_md",
                                        categoria=categoria, indice=posicao + 1,
                                        dialogo_indice=0)
                    else:
                        textbutton "Finalizar":
                            text_size 25
                            action Hide("visualizador_cena_quarto_md")

    key "K_ESCAPE" action Hide("visualizador_cena_quarto_md")
    key "game_menu" action Hide("visualizador_cena_quarto_md")


screen painel_quartos_subsolo_md():

    modal True
    zorder 220

    add Solid("#000000C9")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1120
        background Solid("#251018F7")
        padding (40, 32)

        vbox:
            spacing 20

            text "QUARTOS DO SUBSOLO":
                xalign 0.5
                size 43
                bold True
                color "#E9C477"

            text "Selecione um personagem para visitar seu quarto.":
                xalign 0.5
                size 26
                color "#F1E8D8"

            if not subsolo_personagens_disponiveis_md():
                text "Nenhum personagem disponivel.":
                    xalign 0.5
                    size 29
                    color "#FFFFFF"

            else:
                viewport:
                    xsize 1015
                    ysize 620
                    mousewheel True
                    draggable True
                    scrollbars "vertical"

                    vbox:
                        spacing 15

                        for personagem in subsolo_personagens_disponiveis_md():
                            $ imagem = subsolo_imagem_quarto_md(personagem)
                            $ obediencia = personagem.get("obediencia", 0)
                            $ disponivel_treino = subsolo_pode_treinar_md(personagem)

                            frame:
                                xsize 980
                                background Solid("#3B2933")
                                padding (15, 15)

                                hbox:
                                    spacing 24

                                    if imagem:
                                        add Transform(
                                            imagem,
                                            xysize=(165, 205),
                                            fit="contain"
                                        )
                                    else:
                                        frame:
                                            xsize 165
                                            ysize 205
                                            background Solid("#59414B")
                                            text "Sem retrato":
                                                xalign 0.5
                                                yalign 0.5
                                                size 22
                                                color "#E9C477"

                                    vbox:
                                        spacing 13

                                        text personagem.get("nome", "Sem nome"):
                                            size 33
                                            bold True
                                            color "#FFFFFF"

                                        text "Obediencia: {}/100".format(obediencia):
                                            size 26
                                            color "#E9C477"

                                        text ("Treinamento disponivel hoje"
                                            if disponivel_treino else
                                            "Treinamento realizado hoje"):
                                            size 22
                                            color "#D6C7BB"

                                        textbutton "Entrar no quarto":
                                            text_size 27
                                            action Function(
                                                subsolo_entrar_quarto_md,
                                                personagem["id"]
                                            )

            hbox:
                xalign 0.5
                spacing 25
                textbutton "Catalogo de personagens":
                    text_size 27
                    action Show("painel_catalogo_subsolo_md")

                textbutton "Voltar ao Subsolo":
                    text_size 27
                    action Hide("painel_quartos_subsolo_md")

    key "K_ESCAPE" action Hide("painel_quartos_subsolo_md")


# Catalogo automatico de novos personagens com quarto bloqueado.
screen painel_catalogo_subsolo_md():
    modal True
    zorder 240

    add Solid("#000000D9")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1130
        padding (40, 32)
        background Solid("#251018F7")

        vbox:
            spacing 20

            text "CATALOGO DO SUBSOLO":
                xalign 0.5
                size 42
                bold True
                color "#E9C477"

            text "Retratos encontrados em game/images/slaves/.":
                xalign 0.5
                size 25
                color "#F1E8D8"

            if not subsolo_personagens_catalogo_md():
                text "Nenhuma personagem aguardando aquisicao.":
                    xalign 0.5
                    size 27
                    color "#FFFFFF"

            else:
                viewport:
                    xsize 1040
                    ysize 610
                    mousewheel True
                    draggable True
                    scrollbars "vertical"

                    vbox:
                        spacing 15

                        for pessoa in subsolo_personagens_catalogo_md():
                            $ retrato = subsolo_imagem_quarto_md(pessoa)
                            $ preco = pessoa.get("preco_aquisicao_md", PRECO_NOVO_PERSONAGEM_SUBSOLO_MD)

                            frame:
                                xsize 980
                                background Solid("#3B2933")
                                padding (15, 15)

                                hbox:
                                    spacing 24

                                    if retrato:
                                        add Transform(retrato, xysize=(165, 205), fit="contain")
                                    else:
                                        text "Sem retrato":
                                            size 23

                                    vbox:
                                        spacing 12

                                        text pessoa.get("nome", "Sem nome"):
                                            size 31
                                            bold True
                                            color "#FFFFFF"

                                        text "Custo: {} ouro".format(formatar_ouro(preco)):
                                            size 26
                                            color "#E9C477"

                                        textbutton "Adquirir e liberar quarto":
                                            text_size 25
                                            sensitive ouro >= preco
                                            action Function(subsolo_adquirir_personagem_md, pessoa["id"])

            textbutton "Voltar":
                xalign 0.5
                text_size 28
                action Hide("painel_catalogo_subsolo_md")

    key "K_ESCAPE" action Hide("painel_catalogo_subsolo_md")
