# -*- coding: utf-8 -*-
# Shared NPC scene gallery. Only curated adult, consensual material belongs
# in this dedicated directory; never imports prison/subsoil assets.
# game/images/cenas/npcs/<npc_id>/<fase>/cena_<n>/<arquivo>.

init 5 python:

    MD_ACOES_NPCS_LOCAIS_MD = {
        "silas": "Silas Kaede",
        "kaela": "Kaela Thul",
        "mira": "Mira",
        "freya": "Freya",
        "lyra": "Lyra",
        "vespera": "Vespera",
    }

    # Opt-in for existing free, romanceable NPCs. Future Highbridge entries
    # can opt in through their own "acoes_npc_md": True metadata field.
    MD_ACOES_HIGHBRIDGE_IDS_MD = (
        "laura", "sasha", "thokash", "rona", "nocturna",
        "scarlett", "sword_maiden", "valeria",
    )

    MD_ACOES_EXTENSOES_MD = (".png", ".jpg", ".jpeg", ".webp", ".jfif", ".webm")
    MD_ACOES_PASTA_MD = "images/cenas/npcs/"
    MD_ACOES_MOMENTOS_CORACOES_MD = (3, 4, 5)
    # Fade through a dark frame to avoid abrupt cuts between media types.
    MD_ACOES_TRANSICAO_MD = Fade(0.20, 0.05, 0.25, color="#120C12")

    # Prepare stable movie displayables during init, without starting playback.
    MD_ACOES_FILMES_MD = {
        arquivo: Movie(play=arquivo, loop=True)
        for arquivo in renpy.list_files()
        if arquivo.startswith(MD_ACOES_PASTA_MD)
        and arquivo.lower().endswith(".webm")
        and len(arquivo[len(MD_ACOES_PASTA_MD):].split("/")) in (2, 3, 4)
    }

    def md_acoes_texto_md(pt, en):
        return en if _preferences.language == "english" else pt

    def md_acoes_npc_elegivel_md(npc):
        if npc in MD_ACOES_NPCS_LOCAIS_MD:
            return True
        dados = MD_HIGHBRIDGE_NPCS.get(npc)
        return bool(dados and dados.get("acoes_npc_md", npc in MD_ACOES_HIGHBRIDGE_IDS_MD))

    def md_acoes_nome_md(npc):
        if npc in MD_ACOES_NPCS_LOCAIS_MD:
            return MD_ACOES_NPCS_LOCAIS_MD[npc]
        return MD_HIGHBRIDGE_NPCS.get(npc, {}).get("nome", npc)

    def md_acoes_coracoes_md(npc):
        s = renpy.store
        if npc in MD_HIGHBRIDGE_NPCS:
            return max(0, min(5, int(s.md_highbridge_coracoes.get(npc, 0))))
        return max(0, min(5, int(getattr(s, npc + "_coracoes", 0))))

    def md_acoes_fase_md(npc):
        return "mansao" if npc in md_moradores_recrutados_md else "local"

    def md_acoes_contexto_md(npc):
        if not md_acoes_npc_elegivel_md(npc):
            return False
        s = renpy.store
        if md_acoes_fase_md(npc) == "mansao":
            return md_morador_no_quarto_md(npc) and bool(renpy.get_screen("md_conversa_morador_md"))
        if npc == "vespera":
            return s.comodo_atual == "subsolo" and md_vespera_contexto_md() and bool(renpy.get_screen("md_conversa_morador_md"))
        if npc == "silas":
            return s.comodo_atual == "master_room" and bool(renpy.get_screen("conversa_silas"))
        if npc == "kaela":
            return md_kaela_presente_md() and bool(renpy.get_screen("md_kaela_conversa_md"))
        if npc == "mira":
            return s.comodo_atual == "loja_mercadorias" and bool(renpy.get_screen("md_mira_loja_menu_global"))
        if npc in ("freya", "lyra"):
            local = "ferreiro_cidade" if npc == "freya" else "loja_pocoes"
            return s.comodo_atual == local and bool(renpy.get_screen("md_loja_especializada_menu"))
        return s.comodo_atual == MD_HIGHBRIDGE_NPCS[npc]["local"] and bool(renpy.get_screen("md_highbridge_conversa"))

    def md_acoes_requisito_md(categoria):
        # Existing progression: first category at three hearts, private at four.
        return 4 if categoria.lower() in ("private", "privado") else 3

    def md_acoes_catalogo_md(npc):
        if not md_acoes_npc_elegivel_md(npc):
            return {}
        prefixo = MD_ACOES_PASTA_MD + npc.lower() + "/"
        catalogo = {}
        for arquivo in sorted(renpy.list_files(), key=lambda p: (p.casefold(), p)):
            if not arquivo.startswith(prefixo) or not arquivo.lower().endswith(MD_ACOES_EXTENSOES_MD):
                continue
            partes = arquivo[len(prefixo):].split("/")
            if len(partes) == 1:
                categoria = "gallery"
            elif len(partes) == 2:
                categoria = partes[0]
            elif len(partes) == 3 and partes[0] in ("local", "mansao"):
                categoria = "/".join(partes[:2])
            else:
                continue
            if not categoria or not renpy.loadable(arquivo):
                continue
            catalogo.setdefault(categoria, []).append(arquivo)
        return catalogo

    def md_acoes_categoria_nome_md(categoria):
        if categoria == "gallery":
            return md_acoes_texto_md("Momentos", "Moments")
        if categoria.lower() in ("romantic", "romantico", "romance"):
            return md_acoes_texto_md("Romance", "Romance")
        if categoria.lower() in ("private", "privado"):
            return md_acoes_texto_md("Privado", "Private")
        return categoria.replace("_", " ").replace("-", " ").title()

    def md_acoes_nome_arquivo_md(arquivo):
        nome = arquivo.rsplit("/", 1)[-1].rsplit(".", 1)[0].casefold()
        return "_".join(palavra.strip() for palavra in nome.split("_"))

    def md_acoes_etapas_md(arquivos):
        # The optional farewell artwork is a neutral closing image, not a playable stage.
        despedidas = []
        etapas = []
        for arquivo in arquivos:
            nome = md_acoes_nome_arquivo_md(arquivo)
            if nome in ("farewell", "despedida") and not arquivo.lower().endswith(".webm"):
                despedidas.append(arquivo)
            else:
                etapas.append(arquivo)
        return tuple(etapas), (despedidas[0] if despedidas else None)

    def md_acoes_etapas_momento_md(etapas):
        midias = {}
        for arquivo in etapas:
            nome = md_acoes_nome_arquivo_md(arquivo)
            if nome not in midias or arquivo.lower().endswith(".webm"):
                midias[nome] = arquivo

        nomes = sorted(midias, key=lambda nome: nome.endswith("_climax"))
        return tuple(midias[nome] for nome in nomes)

    def md_acoes_grupos_momentos_md(etapas):
        inicios = {}
        finais = {}
        for arquivo in etapas:
            nome = md_acoes_nome_arquivo_md(arquivo)
            if nome.endswith("_climax"):
                finais.setdefault(nome.removesuffix("_climax"), []).append(arquivo)
            else:
                inicios.setdefault(nome, []).append(arquivo)

        # Some older starts have a numeric order prefix that the ending omits.
        pendentes = {}
        for nome, arquivos in inicios.items():
            if nome in finais:
                arquivos.extend(finais.pop(nome))
            else:
                sem_numero = nome.lstrip("0123456789")
                if sem_numero != nome:
                    pendentes.setdefault(sem_numero.lstrip("_"), []).append(nome)

        for nome, arquivos in finais.items():
            candidatos = pendentes.get(nome, ())
            if len(candidatos) == 1:
                inicios[candidatos[0]].extend(arquivos)
            else:
                inicios[nome] = arquivos
        return inicios

    def md_acoes_momentos_md(catalogo, fase):
        cenas = dict.fromkeys(range(1, len(MD_ACOES_MOMENTOS_CORACOES_MD) + 1), ((), None))
        if fase == "local":
            etapas, despedida = md_acoes_etapas_md(catalogo.get("gallery", ()))
            grupos = md_acoes_grupos_momentos_md(etapas)
            for cena, nome_base in enumerate(sorted(grupos), start=1):
                cenas[cena] = (md_acoes_etapas_momento_md(grupos[nome_base]), despedida)

        prefixo = fase + "/cena_"
        for categoria, arquivos in catalogo.items():
            if categoria.startswith(prefixo):
                numero = categoria[len(prefixo):]
                if numero.isdecimal() and not numero.startswith("0"):
                    etapas, despedida = md_acoes_etapas_md(arquivos)
                    cenas[int(numero)] = (md_acoes_etapas_momento_md(etapas), despedida)
        return cenas

    def md_acoes_requisito_momento_md(cena):
        indice = min(cena, len(MD_ACOES_MOMENTOS_CORACOES_MD)) - 1
        return MD_ACOES_MOMENTOS_CORACOES_MD[indice]

    def md_acoes_dialogos_md(npc, etapa=0, encerramento=False):
        nome = md_acoes_nome_md(npc)
        protagonista = md_acoes_texto_md("Protagonista", "Protagonist")
        if encerramento:
            return (
                (nome, md_acoes_texto_md("Gostei da sua companhia. Até a próxima.", "I enjoyed your company. Until next time.")),
                (protagonista, md_acoes_texto_md("Até logo.", "See you soon.")),
            )
        if etapa:
            return (
                (nome, md_acoes_texto_md("Podemos conversar um pouco mais.", "We can talk a little longer.")),
                (protagonista, md_acoes_texto_md("Claro. Estou gostando da sua companhia.", "Of course. I'm enjoying your company.")),
                (nome, md_acoes_texto_md("Quer continuar conversando ou prefere voltar?", "Would you like to keep talking or head back?")),
            )
        return (
            (nome, md_acoes_texto_md("Que bom passar um tempo com você.", "I'm glad to spend some time with you.")),
            (protagonista, md_acoes_texto_md("Também estou feliz por estar aqui.", "I'm happy to be here too.")),
            (nome, md_acoes_texto_md("Quer ficar mais um pouco?", "Would you like to stay a little longer?")),
        )

    def md_acoes_pode_abrir_md(npc, categoria, cena=None, fase=None):
        if not md_acoes_contexto_md(npc):
            return False
        coracoes = md_acoes_coracoes_md(npc)
        if categoria == "gallery":
            return (fase == md_acoes_fase_md(npc)
                    and isinstance(cena, int)
                    and cena >= 1
                    and coracoes >= md_acoes_requisito_momento_md(cena))
        return (cena is None
                and "/" not in categoria
                and npc not in MD_NPCS_EVENTOS_ACOES_EM_BREVE_MD
                and coracoes >= md_acoes_requisito_md(categoria))

    def md_acoes_abrir_md(npc):
        if not md_acoes_contexto_md(npc):
            return
        renpy.show_screen("md_painel_acoes_npc_md", npc=npc)
        renpy.restart_interaction()


screen md_botao_acoes_npc_md(npc):
    if md_acoes_contexto_md(npc):
        textbutton md_acoes_texto_md("Ações", "Actions"):
            text_size 24
            action Function(md_acoes_abrir_md, npc)


screen md_painel_acoes_npc_md(npc):
    modal True
    zorder 300
    default mostrar_momentos = False
    if not md_acoes_contexto_md(npc):
        timer 0.01 action Hide("md_painel_acoes_npc_md")
    else:
        add Solid("#000000BB")
        frame:
            align (0.5, 0.5)
            xsize 960
            padding (40, 35)
            background Solid("#251018F5")
            vbox:
                spacing 20
                text "{} - {}".format(md_acoes_texto_md("AÇÕES", "ACTIONS"), md_acoes_nome_md(npc)):
                    xalign 0.5
                    size 40
                    color "#E9C477"
                $ fase = md_acoes_fase_md(npc)
                $ catalogo = md_acoes_catalogo_md(npc)
                $ momentos = md_acoes_momentos_md(catalogo, fase)
                $ coracoes = md_acoes_coracoes_md(npc)
                text md_acoes_texto_md("Corações: {}/5", "Hearts: {}/5").format(coracoes):
                    xalign 0.5
                    size 26
                viewport:
                    xsize 880
                    ysize 430
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vbox:
                        spacing 12
                        textbutton md_acoes_texto_md("Cenas narrativas", "Story scenes"):
                            xfill True
                            text_size 26
                            text_color "#E9C477"
                            action Show("md_cenas_narrativas_menu", personagem_id=npc, nome_personagem=md_acoes_nome_md(npc), fase=fase)

                        textbutton md_acoes_texto_md("Momentos | {} | {} corações", "Moments | {} | {} hearts").format(len(momentos), md_acoes_requisito_momento_md(1)):
                            xfill True
                            text_size 26
                            text_color "#E9C477"
                            action ToggleScreenVariable("mostrar_momentos")

                        if mostrar_momentos:
                            hbox:
                                xpos 26
                                spacing 12
                                add Solid("#A27950"):
                                    xsize 2
                                    ysize (42 * len(momentos))
                                    yalign 0.5
                                vbox:
                                    spacing 8
                                    for cena in sorted(momentos):
                                        $ requisito = md_acoes_requisito_momento_md(cena)
                                        $ etapas_cena = momentos[cena][0]
                                        $ titulo_cena = md_acoes_texto_md("Cena {} | {} corações", "Scene {} | {} hearts").format(cena, requisito)
                                        if not etapas_cena:
                                            $ titulo_cena += md_acoes_texto_md(" | Em breve", " | Coming soon")
                                        textbutton titulo_cena:
                                            text_size 24
                                            text_color "#E9C477"
                                            text_insensitive_color "#B69D89"
                                            sensitive bool(etapas_cena) and md_acoes_pode_abrir_md(npc, "gallery", cena, fase)
                                            action Show("md_visualizador_acoes_npc_md", transition=MD_ACOES_TRANSICAO_MD, npc=npc, categoria="gallery", cena=cena, fase=fase)

                        if npc not in MD_NPCS_EVENTOS_ACOES_EM_BREVE_MD:
                            for categoria in sorted(catalogo):
                                if categoria != "gallery" and "/" not in categoria:
                                    $ requisito = md_acoes_requisito_md(categoria)
                                    $ etapas_categoria, despedida_categoria = md_acoes_etapas_md(catalogo[categoria])
                                    textbutton "{} | {} | {}".format(md_acoes_categoria_nome_md(categoria), len(etapas_categoria), md_acoes_texto_md("{} corações", "{} hearts").format(requisito)):
                                        xfill True
                                        text_size 26
                                        text_color "#E9C477"
                                        sensitive bool(etapas_categoria) and md_acoes_pode_abrir_md(npc, categoria)
                                        action Show("md_visualizador_acoes_npc_md", transition=MD_ACOES_TRANSICAO_MD, npc=npc, categoria=categoria, arquivos=tuple(catalogo[categoria]))
                textbutton md_acoes_texto_md("Voltar", "Back"):
                    xalign 0.5
                    text_size 28
                    action Hide("md_painel_acoes_npc_md")
    key "K_ESCAPE" action Hide("md_painel_acoes_npc_md")
    key "game_menu" action Hide("md_painel_acoes_npc_md")


screen md_visualizador_acoes_npc_md(npc, categoria, arquivos=(), cena=None, fase=None):
    modal True
    zorder 310
    default indice = 0
    default dialogo_indice = 0
    default rodada = 0
    default encerramento = False
    default interface_oculta = False

    $ pode_abrir = md_acoes_pode_abrir_md(npc, categoria, cena, fase)
    if pode_abrir and categoria == "gallery":
        $ momentos = md_acoes_momentos_md(md_acoes_catalogo_md(npc), fase)
        $ etapas, despedida = momentos.get(cena, ((), None))
    else:
        $ etapas, despedida = md_acoes_etapas_md(arquivos)
    if not pode_abrir or not etapas:
        timer 0.01 action Hide("md_visualizador_acoes_npc_md")
    else:
        add Solid("#120C12")
        $ posicao = max(0, min(indice, len(etapas) - 1))
        $ arquivo = despedida if encerramento else etapas[posicao]
        $ dialogos = md_acoes_dialogos_md(npc, rodada, encerramento)
        $ fala = dialogos[max(0, min(dialogo_indice, len(dialogos) - 1))]
        $ ultima_fala = dialogo_indice >= len(dialogos) - 1

        if arquivo and renpy.loadable(arquivo) and arquivo.startswith(MD_ACOES_PASTA_MD + npc.lower() + "/"):
            if arquivo in MD_ACOES_FILMES_MD:
                add Transform(MD_ACOES_FILMES_MD[arquivo], xysize=(1920, 870), fit="contain"):
                    xalign 0.5
                    ypos 0
            elif not arquivo.lower().endswith(".webm"):
                add Transform(arquivo, xysize=(1920, 870), fit="contain"):
                    xalign 0.5
                    ypos 0
            else:
                text md_acoes_texto_md("Vídeo indisponível.", "Video unavailable."):
                    align (0.5, 0.4)
                    size 32
        elif encerramento:
            text md_acoes_texto_md("Até a próxima", "Until next time"):
                align (0.5, 0.4)
                size 48
                color "#E9C477"
        else:
            text md_acoes_texto_md("Imagem indisponível.", "Image unavailable."):
                align (0.5, 0.4)
                size 32

        key "hide_windows" action ToggleScreenVariable("interface_oculta")
        if not interface_oculta:
            frame:
                xalign 0.5
                ypos 870
                xsize 1320
                ysize 165
                padding (22, 12)
                background Solid("#251018E8")
                vbox:
                    spacing 7
                    text fala[0]:
                        size 24
                        color "#E9C477"
                        bold True
                    text fala[1]:
                        size 25
                        color "#F1E8D8"
                        xmaximum 1276
                    hbox:
                        xalign 0.5
                        spacing 30
                        if not ultima_fala:
                            textbutton md_acoes_texto_md("Próximo diálogo", "Next dialogue"):
                                action SetScreenVariable("dialogo_indice", dialogo_indice + 1)
                        elif encerramento:
                            textbutton md_acoes_texto_md("Voltar à conversa", "Return to conversation"):
                                action [Hide("md_visualizador_acoes_npc_md"), Hide("md_painel_acoes_npc_md"), With(MD_ACOES_TRANSICAO_MD)]
                        else:
                            $ ultima_etapa = posicao == len(etapas) - 1
                            if categoria != "gallery" or not ultima_etapa:
                                $ proxima = min(posicao + 1, len(etapas) - 1)
                                $ botao_etapa = md_acoes_texto_md("Continuar", "Continue")
                                if categoria == "gallery" and md_acoes_nome_arquivo_md(etapas[proxima]).endswith("_climax"):
                                    $ botao_etapa = md_acoes_texto_md("Ver final", "View ending")
                                textbutton botao_etapa:
                                    action [SetScreenVariable("indice", proxima), SetScreenVariable("rodada", rodada + 1), SetScreenVariable("dialogo_indice", 0), With(MD_ACOES_TRANSICAO_MD)]
                            if categoria != "gallery" or ultima_etapa:
                                textbutton md_acoes_texto_md("Encerrar", "Finish"):
                                    if categoria == "gallery" and not despedida:
                                        action Hide("md_visualizador_acoes_npc_md", transition=MD_ACOES_TRANSICAO_MD)
                                    else:
                                        action [SetScreenVariable("encerramento", True), SetScreenVariable("dialogo_indice", 0), With(MD_ACOES_TRANSICAO_MD)]
                        textbutton md_acoes_texto_md("Voltar", "Back"):
                            action Hide("md_visualizador_acoes_npc_md")
    key "K_ESCAPE" action Hide("md_visualizador_acoes_npc_md")
    key "game_menu" action Hide("md_visualizador_acoes_npc_md")
