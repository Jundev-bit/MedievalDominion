# -*- coding: utf-8 -*-
# Non-explicit resident memories: portraits, daily life, travel, friendship.
# This gallery does not read other scene directories.
init 5 python:
    MD_GALERIA_MONSTRAS_RAIZ_MD = "images/galeria_moradoras/"
    MD_GALERIA_MONSTRAS_CATEGORIAS_MD = (
        ("retratos", "Retratos", "Portraits"),
        ("cotidiano", "Cotidiano", "Daily life"),
        ("viagens", "Viagens", "Travel"),
        ("amizade", "Amizade", "Friendship"),
    )
    MD_GALERIA_MONSTRAS_EXT_MD = (".png", ".jpg", ".jpeg", ".webp", ".webm")
    MD_GALERIA_MONSTRAS_ARQUIVOS_MD = {}
    for arquivo in sorted(renpy.list_files(), key=lambda p: (p.casefold(), p)):
        if not arquivo.startswith(MD_GALERIA_MONSTRAS_RAIZ_MD):
            continue
        partes = arquivo[len(MD_GALERIA_MONSTRAS_RAIZ_MD):].split("/")
        if (len(partes) != 3 or partes[0] not in MD_MONSTRAS_MD
                or partes[1] not in tuple(c[0] for c in MD_GALERIA_MONSTRAS_CATEGORIAS_MD)
                or not arquivo.lower().endswith(MD_GALERIA_MONSTRAS_EXT_MD)):
            continue
        MD_GALERIA_MONSTRAS_ARQUIVOS_MD.setdefault((partes[0], partes[1]), []).append(arquivo)
    MD_GALERIA_MONSTRAS_FILMES_MD = {
        arquivo: Movie(play=arquivo, loop=True)
        for arquivos in MD_GALERIA_MONSTRAS_ARQUIVOS_MD.values()
        for arquivo in arquivos if arquivo.lower().endswith(".webm")
    }
    MD_GALERIA_MONSTRAS_TRANSICAO_MD = Fade(0.20, 0.05, 0.25, color="#120C12")

    def md_galeria_monstra_disponivel_md(npc):
        return (npc in MD_MONSTRAS_MD and npc in md_monstros_moradoras_md
                and md_morador_no_quarto_md(npc)
                and bool(renpy.get_screen("md_conversa_morador_md")))

    def md_galeria_monstra_arquivos_md(npc, categoria):
        return MD_GALERIA_MONSTRAS_ARQUIVOS_MD.get((npc, categoria), ())

screen md_galeria_monstra_md(npc):
    modal True
    zorder 300
    default categoria = None
    default indice = 0
    if md_galeria_monstra_disponivel_md(npc):
        add Solid("#120C12F5")
        if categoria is None:
            frame:
                align (0.5, 0.5)
                xsize 950
                padding (40, 35)
                background Solid("#251018F5")
                vbox:
                    spacing 20
                    text reputacao_texto_md("GALERIA — {}", "GALLERY — {}").format(md_monstra_nome_md(npc)) size 36 color "#E9C477"
                    for chave, pt, en in MD_GALERIA_MONSTRAS_CATEGORIAS_MD:
                        $ total = len(md_galeria_monstra_arquivos_md(npc, chave))
                        textbutton "{} ({})".format(reputacao_texto_md(pt, en), total):
                            text_size 28
                            sensitive total > 0
                            action [SetScreenVariable("categoria", chave), SetScreenVariable("indice", 0), With(MD_GALERIA_MONSTRAS_TRANSICAO_MD)]
                    if not any(md_galeria_monstra_arquivos_md(npc, c[0]) for c in MD_GALERIA_MONSTRAS_CATEGORIAS_MD):
                        text reputacao_texto_md("Nenhuma lembrança disponível ainda.", "No memories available yet.") size 24
                    textbutton reputacao_texto_md("Voltar", "Back"):
                        action [Hide("md_galeria_monstra_md"), With(MD_GALERIA_MONSTRAS_TRANSICAO_MD)]
        else:
            $ arquivos = md_galeria_monstra_arquivos_md(npc, categoria)
            if arquivos:
                $ arquivo = arquivos[min(indice, len(arquivos) - 1)]
                $ midia = MD_GALERIA_MONSTRAS_FILMES_MD.get(arquivo, arquivo)
                add Transform(midia, xysize=(1920, 960), fit="contain") align (0.5, 0.0)
                frame:
                    xalign 0.5
                    yalign 1.0
                    xsize 1920
                    ysize 120
                    background Solid("#251018F5")
                    hbox:
                        align (0.5, 0.5)
                        spacing 50
                        textbutton reputacao_texto_md("Anterior", "Previous"):
                            sensitive indice > 0
                            action [SetScreenVariable("indice", indice - 1), With(MD_GALERIA_MONSTRAS_TRANSICAO_MD)]
                        text "{} / {}".format(indice + 1, len(arquivos)) size 28 color "#E9C477" yalign 0.5
                        textbutton reputacao_texto_md("Próximo", "Next"):
                            sensitive indice + 1 < len(arquivos)
                            action [SetScreenVariable("indice", indice + 1), With(MD_GALERIA_MONSTRAS_TRANSICAO_MD)]
                        textbutton reputacao_texto_md("Categorias", "Categories"):
                            action [SetScreenVariable("categoria", None), SetScreenVariable("indice", 0), With(MD_GALERIA_MONSTRAS_TRANSICAO_MD)]
                        textbutton reputacao_texto_md("Sair", "Leave"):
                            action [Hide("md_galeria_monstra_md"), With(MD_GALERIA_MONSTRAS_TRANSICAO_MD)]
            else:
                timer 0.01 action SetScreenVariable("categoria", None)
    else:
        timer 0.01 action Hide("md_galeria_monstra_md")
    key "K_ESCAPE" action If(categoria is None, Hide("md_galeria_monstra_md"), [SetScreenVariable("categoria", None), SetScreenVariable("indice", 0)])
