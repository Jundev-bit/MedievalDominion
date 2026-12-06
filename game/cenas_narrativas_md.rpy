# -*- coding: utf-8 -*-
# MEDIEVAL DOMINION - CENAS NARRATIVAS NUMERADAS
# Galeria de acontecimentos narrativos (sem conteudo sexual).
# Cada personagem tem seu proprio catalogo; nenhuma lista fixa de slots.
# Recursos:
#   images/cenas/npc/<id>/cena_1_inicio.png
#   images/cenas/npc/<id>/cena_1_final.webp
#   images/cenas/escravos/<id>/cena_2_inicio.webm
#   images/cenas/escravos/<id>/cena_2_final.webp
#   images/cenas/monstros/<id>/cena_1_inicio.webp
#   images/cenas/monstros/<id>/cena_1_final.webp
# Caminhos anteriores permanecem aceitos para compatibilidade.
# Catalogo global para cenas narrativas nao sexuais de todos os personagens.
# NPCs podem ter variantes <id>/local/ e <id>/mansao/ com o mesmo numero.
# Somente cenas com inicio e final completos aparecem no menu.
# "climax" tambem e aceito como nome do desfecho narrativo.

init python:
    import re as _md_narrativa_re

    MD_NARRATIVA_EXTENSOES = (".webm", ".png", ".webp", ".jpg", ".jpeg", ".jfif")
    # Um catalogo, tres grupos de personagens. As raizes legadas
    # continuam disponiveis para os pares narrativos ja instalados.
    MD_NARRATIVA_RAIZES = {
        "npc": "images/cenas/npc/",
        "escravos": "images/cenas/escravos/",
        "monstros": "images/cenas/monstros/",
    }
    MD_NARRATIVA_LEGADO = (
        "images/cenas/narrativas/",
        "images/cenas_narrativas/",
        "videos/cenas_narrativas/",
    )
    MD_NARRATIVA_PREFIXOS = tuple(MD_NARRATIVA_RAIZES.values()) + MD_NARRATIVA_LEGADO
    MD_NARRATIVA_MONSTROS = {
        "encontro_fantasma_f": "fantasma",
        "encontro_lagarto_f": "lagarto",
        "encontro_orc_f": "orc",
        "encontro_zumbi_f": "zombie",
    }

    def md_narrativa_tipo(fase=None, tipo=None):
        return tipo if tipo in MD_NARRATIVA_RAIZES else ("npc" if fase is not None else "escravos")

    def md_narrativa_ident(valor):
        return _md_narrativa_re.sub(r"[^a-z0-9]+", "_", str(valor or "").lower()).strip("_")

    def md_narrativa_catalogar(ident, arquivos, fase=None, tipo=None):
        """Retorna [(numero, inicio, final)] em ordem numerica.
        Cenas gerais valem em qualquer local; pares completos da fase atual
        tem prioridade sobre pares gerais do mesmo numero.
        """
        ident = md_narrativa_ident(ident)
        if not ident or fase not in (None, "local", "mansao"):
            return []
        tipo = md_narrativa_tipo(fase, tipo)
        ids = {ident}
        if tipo == "monstros":
            ids.add(MD_NARRATIVA_MONSTROS.get(ident, ident))
        prefixos = (MD_NARRATIVA_RAIZES[tipo],) + MD_NARRATIVA_LEGADO
        dados = {}
        for caminho in sorted(arquivos, key=lambda p: (p.lower(), p)):
            for ordem_prefixo, prefixo in enumerate(prefixos):
                if not caminho.lower().startswith(prefixo):
                    continue
                partes = caminho[len(prefixo):].split("/")
                if len(partes) not in (2, 3) or md_narrativa_ident(partes[0]) not in ids:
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
                prioridade = MD_NARRATIVA_EXTENSOES.index(extensao)
                grupo = dados.setdefault((especificidade, -ordem_prefixo, md_narrativa_ident(partes[0]), numero), {})
                atual = grupo.get(etapa)
                if atual is None or prioridade < atual[0]:
                    grupo[etapa] = (prioridade, caminho)
                break
        completos = {}
        for (especificidade, ordem_raiz, pasta_id, numero), etapas in sorted(dados.items()):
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

    def md_narrativa_catalogo(ident, fase=None, tipo=None):
        return md_narrativa_catalogar(ident, MD_NARRATIVA_ARQUIVOS, fase, tipo)

    def md_narrativa_contexto(ident, fase, tipo=None):
        tipo = md_narrativa_tipo(fase, tipo)
        if tipo == "monstros":
            return md_galeria_monstra_disponivel_md(ident)
        if tipo == "npc":
            return md_acoes_contexto_md(ident) and fase == md_acoes_fase_md(ident)
        return True

    def md_narrativa_pode_abrir(ident, fase, numero, tipo=None):
        if not md_narrativa_contexto(ident, fase, tipo):
            return False
        if md_narrativa_tipo(fase, tipo) == "npc":
            return md_acoes_pode_abrir_md(ident, "gallery", numero, fase)
        return True

    def md_narrativa_midia(arquivo):
        return MD_NARRATIVA_FILMES.get(arquivo, arquivo)


screen md_cenas_narrativas_menu(personagem_id, nome_personagem, fase=None, tipo=None):
    modal True
    zorder 320
    $ cenas = md_narrativa_catalogo(personagem_id, fase, tipo) if md_narrativa_contexto(personagem_id, fase, tipo) else []

    add Solid("#000000C7")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 900
        padding (42, 36)
        background Solid("#281C29FA")

        vbox:
            spacing 20

            text reputacao_texto_md("CENAS", "SCENES"):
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
                                sensitive md_narrativa_pode_abrir(personagem_id, fase, numero, tipo)
                                action Show("md_cenas_narrativas_visualizador", numero=numero, inicio=inicio, final=final, personagem_id=personagem_id, fase=fase, tipo=tipo)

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


screen md_cenas_narrativas_visualizador(numero, inicio, final, personagem_id=None, fase=None, tipo=None):
    modal True
    zorder 330
    default fase_final = False
    default ocultar = False

    if not md_narrativa_pode_abrir(personagem_id, fase, numero, tipo):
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
