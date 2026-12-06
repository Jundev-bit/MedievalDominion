# -*- coding: utf-8 -*-
# MEDIEVAL DOMINION - CENAS NARRATIVAS NUMERADAS
# Galeria de acontecimentos narrativos (sem conteudo sexual).
# Cada personagem tem seu proprio catalogo; nenhuma lista fixa de slots.
# Recursos:
#   images/cenas/narrativas/<id>/cena_1_inicio.png
#   images/cenas/narrativas/<id>/cena_1_final.webp
#   images/cenas/narrativas/<id>/cena_2_inicio.webm
#   images/cenas/narrativas/<id>/cena_2_final.webm
# Caminhos anteriores permanecem aceitos para compatibilidade.
# Somente cenas com inicio e final completos aparecem no menu.
# "climax" tambem e aceito como nome do desfecho narrativo.

init python:
    import re as _md_narrativa_re

    MD_NARRATIVA_EXTENSOES = (".webm", ".png", ".webp", ".jpg", ".jpeg")
    # Novo caminho unico para imagens e videos narrativos; os caminhos
    # anteriores continuam aceitos para compatibilidade.
    MD_NARRATIVA_PREFIXOS = (
        "images/cenas/narrativas/",
        "images/cenas_narrativas/",
        "videos/cenas_narrativas/",
    )

    def md_narrativa_ident(valor):
        return _md_narrativa_re.sub(r"[^a-z0-9]+", "_", str(valor or "").lower()).strip("_")

    def md_narrativa_catalogar(ident, arquivos):
        """Retorna [(numero, inicio, final)] em ordem numerica."""
        ident = md_narrativa_ident(ident)
        if not ident:
            return []
        dados = {}
        for caminho in sorted(arquivos, key=lambda p: (p.lower(), p)):
            for prefixo in MD_NARRATIVA_PREFIXOS:
                if not caminho.lower().startswith(prefixo):
                    continue
                partes = caminho[len(prefixo):].split("/")
                if len(partes) != 2 or md_narrativa_ident(partes[0]) != ident:
                    break
                arquivo = partes[1].lower()
                m = _md_narrativa_re.match(r"^(?:cena|scene)_(\d+)_(inicio|start|final|end|climax)(\.[a-z0-9]+)$", arquivo)
                if not m:
                    break
                numero, fase, extensao = m.groups()
                numero = int(numero)
                if numero < 1 or extensao not in MD_NARRATIVA_EXTENSOES:
                    break
                fase = "inicio" if fase in ("inicio", "start") else "final"
                prioridade = MD_NARRATIVA_EXTENSOES.index(extensao)
                grupo = dados.setdefault(numero, {})
                atual = grupo.get(fase)
                if atual is None or prioridade < atual[0]:
                    grupo[fase] = (prioridade, caminho)
                break
        return [
            (numero, fases["inicio"][1], fases["final"][1])
            for numero, fases in sorted(dados.items())
            if "inicio" in fases and "final" in fases
        ]

    # Cache de videos; nao recria Movie a cada atualizacao da tela.
    MD_NARRATIVA_ARQUIVOS = tuple(renpy.list_files())
    MD_NARRATIVA_FILMES = {
        arquivo: Movie(play=arquivo, loop=True)
        for arquivo in MD_NARRATIVA_ARQUIVOS
        if arquivo.lower().startswith(MD_NARRATIVA_PREFIXOS)
        and arquivo.lower().endswith(".webm")
    }

    def md_narrativa_catalogo(ident):
        return md_narrativa_catalogar(ident, MD_NARRATIVA_ARQUIVOS)

    def md_narrativa_midia(arquivo):
        return MD_NARRATIVA_FILMES.get(arquivo, arquivo)


screen md_cenas_narrativas_menu(personagem_id, nome_personagem):
    modal True
    zorder 280
    $ cenas = md_narrativa_catalogo(personagem_id)

    add Solid("#000000C7")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 900
        padding (42, 36)
        background Solid("#281C29FA")

        vbox:
            spacing 20

            text reputacao_texto_md("CENAS NARRATIVAS", "STORY SCENES"):
                xalign 0.5
                size 40
                bold True
                color "#E9C477"

            text nome_personagem:
                xalign 0.5
                size 30
                color "#F1E8D8"

            if cenas:
                viewport:
                    xsize 816
                    ysize 600
                    mousewheel True
                    draggable True
                    scrollbars "vertical"

                    vbox:
                        spacing 14
                        xfill True
                        for numero, inicio, final in cenas:
                            textbutton reputacao_texto_md("Cena {}", "Scene {}").format(numero):
                                xalign 0.5
                                text_size 28
                                action Show("md_cenas_narrativas_visualizador", numero=numero, inicio=inicio, final=final)

            else:
                text reputacao_texto_md("Nenhuma cena narrativa disponivel.", "No story scenes available."):
                    xalign 0.5
                    size 25

            textbutton reputacao_texto_md("Voltar", "Back"):
                xalign 0.5
                text_size 27
                action Hide("md_cenas_narrativas_menu")

    key "K_ESCAPE" action Hide("md_cenas_narrativas_menu")
    key "game_menu" action Hide("md_cenas_narrativas_menu")


screen md_cenas_narrativas_visualizador(numero, inicio, final):
    modal True
    zorder 300
    default fase_final = False
    default ocultar = False

    $ arquivo = final if fase_final else inicio

    add Solid("#000")
    add Transform(md_narrativa_midia(arquivo), xysize=(1920, 1080), fit="contain"):
        align (0.5, 0.5)

    if not ocultar:
        frame:
            xalign 0.5
            yalign 0.98
            padding (28, 18)
            background Solid("#281C29E8")

            hbox:
                spacing 24
                text reputacao_texto_md("Cena {}", "Scene {}").format(numero):
                    color "#E9C477"
                    size 27
                    yalign 0.5
                if fase_final:
                    textbutton reputacao_texto_md("Inicio", "Start"):
                        action SetScreenVariable("fase_final", False)
                else:
                    textbutton reputacao_texto_md("Desfecho", "Ending"):
                        action SetScreenVariable("fase_final", True)
                textbutton reputacao_texto_md("Ocultar (H)", "Hide (H)"):
                    action SetScreenVariable("ocultar", True)
                textbutton reputacao_texto_md("Voltar", "Back"):
                    action Hide("md_cenas_narrativas_visualizador")

    key "K_h" action ToggleScreenVariable("ocultar")
    key "K_ESCAPE" action Hide("md_cenas_narrativas_visualizador")
    key "game_menu" action Hide("md_cenas_narrativas_visualizador")
