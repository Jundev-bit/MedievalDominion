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
# Catalogo global para cenas narrativas nao sexuais de todos os personagens.
# NPCs podem ter variantes <id>/local/ e <id>/mansao/ com o mesmo numero.
# Somente cenas com inicio e final completos aparecem no menu.
# "climax" tambem e aceito como nome do desfecho narrativo.

init python:
    import re as _md_narrativa_re

    MD_NARRATIVA_EXTENSOES = (".webm", ".png", ".webp", ".jpg", ".jpeg", ".jfif")
    # Novo caminho unico para imagens e videos narrativos; os caminhos
    # anteriores continuam aceitos para compatibilidade.
    MD_NARRATIVA_PREFIXOS = (
        "images/cenas/narrativas/",
        "images/cenas_narrativas/",
        "videos/cenas_narrativas/",
    )

    def md_narrativa_ident(valor):
        return _md_narrativa_re.sub(r"[^a-z0-9]+", "_", str(valor or "").lower()).strip("_")

    def md_narrativa_catalogar(ident, arquivos, fase=None):
        """Retorna [(numero, inicio, final)] em ordem numerica.
        Cenas gerais valem em qualquer local; pares completos da fase atual
        tem prioridade sobre pares gerais do mesmo numero.
        """
        ident = md_narrativa_ident(ident)
        if not ident or fase not in (None, "local", "mansao"):
            return []
        dados = {}
        for caminho in sorted(arquivos, key=lambda p: (p.lower(), p)):
            for ordem_prefixo, prefixo in enumerate(MD_NARRATIVA_PREFIXOS):
                if not caminho.lower().startswith(prefixo):
                    continue
                partes = caminho[len(prefixo):].split("/")
                if len(partes) not in (2, 3) or md_narrativa_ident(partes[0]) != ident:
                    break
                if len(partes) == 3:
                    if fase is None or partes[1].lower() != fase:
                        break
                    especificidade = 1
                else:
                    especificidade = 0
                arquivo = partes[-1].lower()
                m = _md_narrativa_re.match(r"^(?:cena|scene)_(\d+)_(inicio|start|final|end|climax)(\.[a-z0-9]+)$", arquivo)
                if not m:
                    break
                numero, etapa, extensao = m.groups()
                numero = int(numero)
                if numero < 1 or extensao not in MD_NARRATIVA_EXTENSOES:
                    break
                etapa = "inicio" if etapa in ("inicio", "start") else "final"
                prioridade = (MD_NARRATIVA_EXTENSOES.index(extensao), ordem_prefixo)
                grupo = dados.setdefault((especificidade, numero), {})
                atual = grupo.get(etapa)
                if atual is None or prioridade < atual[0]:
                    grupo[etapa] = (prioridade, caminho)
                break
        completos = {}
        for (especificidade, numero), etapas in sorted(dados.items()):
            if "inicio" in etapas and "final" in etapas:
                completos[numero] = (numero, etapas["inicio"][1], etapas["final"][1])
        return [completos[numero] for numero in sorted(completos)]

    # Cache de videos; nao recria Movie a cada atualizacao da tela.
    MD_NARRATIVA_ARQUIVOS = tuple(renpy.list_files())
    MD_NARRATIVA_FILMES = {
        arquivo: Movie(play=arquivo, loop=True)
        for arquivo in MD_NARRATIVA_ARQUIVOS
        if arquivo.lower().startswith(MD_NARRATIVA_PREFIXOS)
        and arquivo.lower().endswith(".webm")
    }

    def md_narrativa_catalogo(ident, fase=None):
        return md_narrativa_catalogar(ident, MD_NARRATIVA_ARQUIVOS, fase)

    def md_narrativa_contexto(ident, fase):
        if fase is None:
            return True
        return md_acoes_contexto_md(ident) and fase == md_acoes_fase_md(ident)

    def md_narrativa_pode_abrir(ident, fase, numero):
        if fase is None:
            return True
        return md_acoes_pode_abrir_md(ident, "gallery", numero, fase)

    def md_narrativa_midia(arquivo):
        return MD_NARRATIVA_FILMES.get(arquivo, arquivo)


screen md_cenas_narrativas_menu(personagem_id, nome_personagem, fase=None):
    modal True
    zorder 320
    $ cenas = md_narrativa_catalogo(personagem_id, fase) if md_narrativa_contexto(personagem_id, fase) else []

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
                            $ titulo = reputacao_texto_md("Cena {}", "Scene {}").format(numero)
                            if fase is not None:
                                $ titulo += reputacao_texto_md(" | {} corações", " | {} hearts").format(md_acoes_requisito_momento_md(numero))
                            textbutton titulo:
                                xalign 0.5
                                text_size 28
                                sensitive md_narrativa_pode_abrir(personagem_id, fase, numero)
                                action Show("md_cenas_narrativas_visualizador", numero=numero, inicio=inicio, final=final, personagem_id=personagem_id, fase=fase)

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


screen md_cenas_narrativas_visualizador(numero, inicio, final, personagem_id=None, fase=None):
    modal True
    zorder 330
    default fase_final = False
    default ocultar = False

    if not md_narrativa_pode_abrir(personagem_id, fase, numero):
        timer 0.01 action Hide("md_cenas_narrativas_visualizador")
    else:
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
