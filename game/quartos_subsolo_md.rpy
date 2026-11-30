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

# Desfecho escolhido na galeria; reinicia ao abrir uma nova pose.
default desfecho_cena_subsolo_md = None

init python:

    def subsolo_imagem_quarto_md(personagem):
        """Procura retratos em images/slaves, com fallback entre nomes."""
        if not personagem:
            return None
        nome = str(personagem.get("imagem") or "").replace("\\", "/").strip()
        ident = str(personagem.get("id", "")).strip().lower().replace(" ", "_")
        candidatos = []

        if nome:
            if nome.startswith("images/"):
                candidatos.append(nome)
            elif nome.startswith("slaves/") or nome.startswith("slave/"):
                candidatos.append("images/" + nome)
            else:
                candidatos.append("images/slaves/" + nome)
                candidatos.append("images/slave/" + nome)

        # Prefer the exact path discovered in either supported rank layout.
        for pessoa_id, _, caminho, rank in subsolo_catalogo_retratos_md():
            if pessoa_id == ident and renpy.loadable(caminho):
                return caminho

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


    # Old saved actions cannot launch training from the bedroom.
    def subsolo_treinar_do_quarto_md(personagem_id):
        renpy.notify("Training is only available in the torture room.")


    def subsolo_retornar_treino_md():
        renpy.hide_screen("painel_treinamentos_md")
        renpy.hide_screen("minigame_treinamento_md")
        if renpy.store.origem_treino_subsolo_md == "quarto":
            renpy.show_screen("conversa_personagem_quarto_md")
        else:
            renpy.show_screen("painel_personagens_subsolo_md")
        renpy.restart_interaction()



    # ==========================================================
    # GALERIA AUTOMATICA POR PERSONAGEM
    # ==========================================================
    # Agora busca tanto arquivos soltos em images/cenas/ (formato
    # legado) quanto pastas individuais:
    #   images/cenas/nami/boobjob_Nami.jfif
    #   images/cenas/robin/cowgirl_robin.jfif
    #   images/cenas/orc/cowgirl.png
    #   images/cenas/lagarto/cowgirl.png
    #   images/cenas/zombie/cowgirl_.png
    #   images/cenas/fantasma/cowgirl.png
    #
    # Pastas isolam as cenas: um arquivo sem o nome do personagem
    # pertence exclusivamente a personagem nomeada pela pasta.
    # Os nomes de categorias, etapas e arquivos sao dinamicos.
    # ==========================================================

    CATEGORIAS_CENAS_QUARTO_MD = (
        ("cowgirl", "Cowgirl"),
        ("missionary", "Missionary"),
        ("doggystyle", "Doggystyle"),
        ("boobjob", "Boob Job"),
    )

    EXTENSOES_CENAS_QUARTO_MD = (".png", ".webp", ".jpg", ".jpeg", ".jfif")

    # IDs de combate e nomes de NPCs podem nao coincidir com a pasta.
    # A busca continua compatível com personagens do Subsolo e banheiro.
    PASTAS_CENAS_PERSONAGENS_MD = {
        "encontro_orc_f": "orc",
        "orc_cacadora": "orc",
        "encontro_lagarto_f": "lagarto",
        "lagarto_cacadora": "lagarto",
        "encontro_zumbi_f": "zombie",
        "zumbi_cacadora": "zombie",
        "zumbi": "zombie",
        "encontro_fantasma_f": "fantasma",
        "fantasma_feminino": "fantasma",
    }

    def subsolo_normalizar_nome_cena_md(nome):
        """Normaliza caminho ou arquivo, sem renomear nada no disco."""
        resultado = str(nome or "").strip().lower()
        for separador in (" ", "-", "."):
            resultado = resultado.replace(separador, "_")
        while "__" in resultado:
            resultado = resultado.replace("__", "_")
        return resultado.strip("_")

    def subsolo_categoria_arquivo_md(nome_pose):
        """Agrupa grafias alternativas de uma mesma categoria."""
        apelidos = {
            "missionary_perna_levantada": "missionary",
            "misisonary": "missionary",
            "misionary": "missionary",
            "misionaryu": "missionary",
            "doggy_style": "doggystyle",
            "doggstyle": "doggystyle",
            "cowngirl": "cowgirl",
            "brojob": "blowjob",
            "boob_job": "boobjob",
            "paizuri": "boobjob",
        }
        nome_pose = subsolo_normalizar_nome_cena_md(nome_pose)
        if nome_pose in apelidos:
            return apelidos[nome_pose]
        # Aceita por exemplo 'misisonary_perna_levantada' como Missionary.
        for alternativa, canonical in apelidos.items():
            if nome_pose.startswith(alternativa + "_"):
                return canonical + nome_pose[len(alternativa):] if canonical != "missionary" else "missionary"
        return nome_pose

    def catalogo_cenas_por_personagem_md(personagem_id, nome_personagem):
        """Catalogo compartilhado por Subsolo e banheiro.

        Pastas: images/cenas/<personagem>/<pose>[_climax].png
        Legado: images/cenas/<pose>_<personagem>.png
        Retorna {categoria: [imagem_inicio, imagem_climax, ...]}.
        Os arquivos de outras pastas nunca sao misturados.
        """
        nomes = set(
            subsolo_normalizar_nome_cena_md(nome)
            for nome in (personagem_id, nome_personagem)
            if nome
        )
        nomes.discard("")
        if not nomes:
            return {}

        pastas = set(nomes)
        for nome in nomes:
            alias = PASTAS_CENAS_PERSONAGENS_MD.get(nome)
            if alias:
                pastas.add(alias)
        # Tambem aceita os IDs genericos dos personagens de combate.
        for nome in nomes:
            if nome.startswith("encontro_"):
                variante = nome[len("encontro_"):]
                if variante.endswith("_f") or variante.endswith("_m"):
                    variante = variante[:-2]
                pastas.add(PASTAS_CENAS_PERSONAGENS_MD.get(variante, variante))

        nomes = sorted(nomes, key=len, reverse=True)
        prioridades = {ext: i for i, ext in enumerate(EXTENSOES_CENAS_QUARTO_MD)}
        marcadores_etapa = {"inicio", "start", "intro", "climax", "final", "end", "ending"}
        prefixo = "images/cenas/"
        grupos = {}

        for caminho in renpy.list_files():
            if not caminho.lower().startswith(prefixo):
                continue
            relativo = caminho[len(prefixo):]
            partes_caminho = relativo.split("/")
            if len(partes_caminho) == 1:
                # Arquivos soltos ainda exigem nome do personagem no arquivo.
                pasta = None
                arquivo = partes_caminho[0]
            elif len(partes_caminho) == 2:
                pasta = subsolo_normalizar_nome_cena_md(partes_caminho[0])
                if pasta not in pastas:
                    continue
                arquivo = partes_caminho[1]
            else:
                # Apenas uma pasta por personagem para evitar misturar
                # subpastas auxiliares ou outros tipos de recursos.
                continue

            if "." not in arquivo:
                continue
            base, extensao = arquivo.rsplit(".", 1)
            extensao = "." + extensao.lower()
            if extensao not in prioridades:
                continue
            base_normalizada = subsolo_normalizar_nome_cena_md(base)
            segmentos = [parte for parte in base_normalizada.split("_") if parte]
            if not segmentos:
                continue
            etapa = "climax" if ("climax" in segmentos or
                                "final" in segmentos or
                                "ending" in segmentos) else "inicio"
            sem_etapa = "_".join(x for x in segmentos if x not in marcadores_etapa)

            # Mesmo dentro de uma pasta, nomes legados com personagem
            # no prefixo ou sufixo seguem funcionando.
            pose = None
            for nome in nomes:
                if sem_etapa.startswith(nome + "_"):
                    pose = sem_etapa[len(nome) + 1:]
                    break
                if sem_etapa.endswith("_" + nome):
                    pose = sem_etapa[:-(len(nome) + 1)]
                    break
            if not pose:
                if pasta is None:
                    continue
                pose = sem_etapa

            categoria = subsolo_categoria_arquivo_md(pose)
            if not categoria:
                continue
            # Preferir a pasta correspondente se a mesma imagem ainda
            # existir solta na raiz; nunca duplicar a mesma etapa/arquivo.
            prioridade_origem = 0 if pasta else 1
            dado = (
                0 if etapa == "inicio" else 1,
                categoria,
                base_normalizada,
                prioridade_origem,
                prioridades[extensao],
                caminho,
            )
            grupo = grupos.setdefault(categoria, {})
            chave = (base_normalizada, etapa)
            if chave not in grupo or dado[3:5] < grupo[chave][3:5]:
                grupo[chave] = dado

        return {
            categoria: [
                item[5] for item in sorted(
                    grupo.values(), key=lambda item: (item[0], item[1], item[2], item[3], item[4])
                )
            ]
            for categoria, grupo in grupos.items()
        }


    def subsolo_catalogo_cenas_md(personagem_id):
        """Mantem o catalogo antigo dos quartos do Subsolo."""
        pessoa = subsolo_buscar_personagem_md(personagem_id)
        if pessoa is None:
            return {}
        return catalogo_cenas_por_personagem_md(
            pessoa.get("id", ""), pessoa.get("nome", "")
        )

    def subsolo_categorias_cenas_md(personagem_id):
        """Lista categorias antigas e todas as poses novas descobertas."""
        catalogo = subsolo_catalogo_cenas_md(personagem_id)
        resultado = [
            (categoria, titulo, catalogo.get(categoria, []))
            for categoria, titulo in CATEGORIAS_CENAS_QUARTO_MD
        ]
        fixas = set(categoria for categoria, titulo in CATEGORIAS_CENAS_QUARTO_MD)

        for categoria in sorted(catalogo):
            if categoria not in fixas:
                titulo = categoria.replace("_", " ").title()
                resultado.append((categoria, titulo, catalogo[categoria]))

        return resultado


    def subsolo_arquivos_cena_md(personagem_id, categoria):
        """Retorna as imagens da pose selecionada na ordem correta."""
        return subsolo_catalogo_cenas_md(personagem_id).get(categoria, [])


screen personagem_no_quarto_md():
    # Personagem aparece sobre o mapa do quarto e e clicavel.
    if comodo_atual == "quarto_escravo":
        $ pessoa = subsolo_buscar_personagem_md(quarto_escravo_selecionado_md)
        if subsolo_personagem_adquirido_md(pessoa) and md_formacao_em_aula_md(pessoa):
            text reputacao_texto_md("{} está em aula: {}. Retorno: {}.", "{} is attending a lesson: {}. Returns: {}.").format(pessoa["nome"], md_formacao_local_md(pessoa["md_aula_profissional"]["habilidade"]), calendario_data_texto_md(pessoa["md_aula_profissional"]["fim"])):
                xalign 0.5
                ypos 710
                size 25
                color "#F4D9A0"
                outlines [(2, "#220A12", 0, 0)]
        elif subsolo_personagem_adquirido_md(pessoa):
            $ imagem = subsolo_imagem_quarto_md(pessoa)
            if imagem:
                $ sx, sy, sw, sh = subsolo_visual_personagem_md(pessoa)
                imagebutton:
                    # Hitbox usa a mesma posicao e escala do sprite.
                    idle Solid("#00000000", xysize=(sw, sh))
                    hover Solid("#00000000", xysize=(sw, sh))
                    xpos sx
                    ypos sy
                    action [
                        Function(md_relacionamentos_registrar_subsolo_md, pessoa["id"]),
                        Show("conversa_personagem_quarto_md")
                    ]
                    tooltip "Conversar com {}".format(pessoa.get("nome", "Personagem"))
            else:
                textbutton __("Conversar com {}").format(pessoa.get("nome", "Personagem")):
                    xpos 815
                    ypos 600
                    action [
                        Function(md_relacionamentos_registrar_subsolo_md, pessoa["id"]),
                        Show("conversa_personagem_quarto_md")
                    ]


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
                text __(pessoa.get("nome", "Personagem")):
                    xalign 0.5
                    size 38
                    bold True
                    color "#E9C477"
                text __("Obediencia: {}/100").format(pessoa.get("obediencia", 0)):
                    xalign 0.5
                    size 25

                if pessoa.get("ultimo_dialogo_dia_md", -1) == dia_atual:
                    frame:
                        xfill True
                        background Solid("#3B2933")
                        padding (18, 12)
                        text __(pessoa.get("ultima_fala_md", subsolo_fala_conversa_md(pessoa))):
                            size 25
                            color "#F1E8D8"
                            xmaximum 940

                hbox:
                    xalign 0.5
                    spacing 22
                    textbutton "Conversar":
                        text_size 27
                        action Function(subsolo_conversar_quarto_md, pessoa["id"])
                    textbutton reputacao_texto_md("Treinamento", "Training"):
                        text_size 27
                        sensitive md_formacao_contexto_md(pessoa)
                        action Show("md_formacao_profissional_painel", ident=pessoa["id"])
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
                text __(pessoa.get("nome", "Personagem")):
                    xalign 0.5
                    size 30
                    color "#F1E8D8"

                text __("Escolha uma categoria:"):
                    xalign 0.5
                    size 25
                    color "#E9C477"

                $ categorias_disponiveis = subsolo_categorias_cenas_md(pessoa["id"])

                for categoria_id, nome_categoria, arquivos in categorias_disponiveis:

                    textbutton "{}  {}".format(
                        nome_categoria,
                        "({} imagem{})".format(len(arquivos), "" if len(arquivos) == 1 else "s")
                        if arquivos else "(sem arquivo)"
                    ):
                        xalign 0.5
                        text_size 28
                        sensitive bool(arquivos)
                        # Abre a imagem inicial com fade out/in.
                        # A etapa de climax so aparece depois da escolha.
                        action [
                            SetVariable("desfecho_cena_subsolo_md", None),
                            Hide("painel_intimidade_quarto_md"),
                            Hide("conversa_personagem_quarto_md"),
                            Show("visualizador_cena_quarto_md",
                                categoria=categoria_id,
                                indice=0,
                                dialogo_indice=0,
                                aguardando_escolha=False),
                            With(Fade(0.3, 0.12, 0.35))
                        ]

            textbutton __("Voltar a conversa"):
                xalign 0.5
                text_size 27
                action Hide("painel_intimidade_quarto_md")

    key "K_ESCAPE" action Hide("painel_intimidade_quarto_md")
    key "game_menu" action Hide("painel_intimidade_quarto_md")


screen visualizador_cena_quarto_md(categoria, indice=0, dialogo_indice=0,
                                aguardando_escolha=False):
    # Dialogo avanca com clique esquerdo, Espaco ou Enter (key "dismiss").
    # A imagem de climax so aparece depois de escolher uma opcao.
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
        etapa_atual == "climax" and desfecho_cena_subsolo_md is None
    ))

    # Imagens continuam centralizadas e com fundo da tela transparente.
    # Se so existir imagem de climax, ela nao aparece antes da escolha.
    if arquivo_atual and not (
        etapa_atual == "climax" and desfecho_cena_subsolo_md is None
    ):
        add Transform(
            arquivo_atual,
            xysize=(1920, 1080),
            fit="contain",
            xalign=0.5,
            yalign=0.5
        )
    elif not arquivo_atual:
        text "Nenhuma imagem cadastrada nesta categoria.":
            xalign 0.5
            yalign 0.5
            size 30
            color "#FFFFFF"

    # Menu aparece somente apos terminar TODAS as falas do inicio.
    # Os botoes sao as unicas acoes que mudam a arte para o climax.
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
                        SetVariable("desfecho_cena_subsolo_md", "inside"),
                        Show("visualizador_cena_quarto_md",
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
                        SetVariable("desfecho_cena_subsolo_md", "outside"),
                        Show("visualizador_cena_quarto_md",
                            categoria=categoria,
                            indice=indice_climax,
                            dialogo_indice=0,
                            aguardando_escolha=False),
                        With(Fade(0.3, 0.12, 0.35))
                    ]

    # Caixa de dialogo existente: sem botoes Continuar/Anterior.
    # Ajuste transparencia, tamanho e posicao aqui.
    elif arquivo_atual and pessoa is not None:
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
                    text __("Nenhum dialogo cadastrado."):
                        size 23
                        color "#F1E8D8"

    # Mesmo atalho de avancar dialogo usado pelo Ren'Py padrao.
    # Com o menu aberto nao existe key dismiss, portanto nao
    # ha como passar automaticamente para a imagem de climax.
    if not menu_desfecho:
        if tem_mais_fala:
            key "dismiss" action Show(
                "visualizador_cena_quarto_md",
                categoria=categoria,
                indice=posicao,
                dialogo_indice=passo + 1,
                aguardando_escolha=False
            )
        elif etapa_atual == "inicio" and proxima_inicial is not None:
            key "dismiss" action [
                Show("visualizador_cena_quarto_md",
                    categoria=categoria,
                    indice=proxima_inicial,
                    dialogo_indice=0,
                    aguardando_escolha=False),
                With(Fade(0.2, 0.08, 0.25))
            ]
        elif etapa_atual == "inicio" and indice_climax is not None:
            key "dismiss" action Show(
                "visualizador_cena_quarto_md",
                categoria=categoria,
                indice=posicao,
                dialogo_indice=passo,
                aguardando_escolha=True
            )
        else:
            # Nao ha climax cadastrado ou acabaram as falas finais.
            key "dismiss" action [
                SetVariable("desfecho_cena_subsolo_md", None),
                Hide("visualizador_cena_quarto_md"),
                Show("conversa_personagem_quarto_md"),
                Show("painel_intimidade_quarto_md")
            ]

    # Esc ainda permite sair da cena, sem controles sobre a imagem.
    key "K_ESCAPE" action [
        SetVariable("desfecho_cena_subsolo_md", None),
        Hide("visualizador_cena_quarto_md"),
        Show("conversa_personagem_quarto_md"),
        Show("painel_intimidade_quarto_md")
    ]
    key "game_menu" action [
        SetVariable("desfecho_cena_subsolo_md", None),
        Hide("visualizador_cena_quarto_md"),
        Show("conversa_personagem_quarto_md"),
        Show("painel_intimidade_quarto_md")
    ]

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

            text __("Selecione um personagem para visitar seu quarto."):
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

                                        text __("Obediencia: {}/100").format(obediencia):
                                            size 26
                                            color "#E9C477"

                                        text ("Treinamento disponivel hoje"
                                            if disponivel_treino else
                                            "Treinamento realizado hoje"):
                                            size 22
                                            color "#D6C7BB"

                                        textbutton __("Entrar no quarto"):
                                            text_size 27
                                            action Function(
                                                subsolo_entrar_quarto_md,
                                                personagem["id"]
                                            )
                                        textbutton reputacao_texto_md("Libertar", "Emancipate"):
                                            text_size 24
                                            action Show("md_artista_libertacao_md", ident=personagem["id"])

            hbox:
                xalign 0.5
                spacing 25
                textbutton reputacao_texto_md("Artistas livres", "Free artists"):
                    text_size 27
                    action Show("md_artistas_painel_md")
                textbutton __("Voltar ao Subsolo"):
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

                                        text __("Custo: {} ouro").format(formatar_ouro(preco)):
                                            size 26
                                            color "#E9C477"

                                        text "Disponivel no leilao semanal de Highbridge.":
                                            size 22
                                            color "#D6C7BB"

            textbutton __("Voltar"):
                xalign 0.5
                text_size 28
                action Hide("painel_catalogo_subsolo_md")

    key "K_ESCAPE" action Hide("painel_catalogo_subsolo_md")
