# -*- coding: utf-8 -*-
# Non-explicit memories of adult resident NPCs.
# Separate from other scene directories; no category subfolders required.
init 5 python:
    MD_GALERIA_MONSTRAS_RAIZ_MD = "images/galeria_moradoras/"
    MD_GALERIA_MONSTRAS_EXT_MD = (".png", ".jpg", ".jpeg", ".webp", ".webm")
    MD_GALERIA_MONSTRAS_PASTAS_MD = {
        "fantasma": "encontro_fantasma_f",
        "lagarto": "encontro_lagarto_f",
        "orc": "encontro_orc_f",
        "zombie": "encontro_zumbi_f",
    }
    MD_GALERIA_MONSTRAS_ARQUIVOS_MD = {}
    for arquivo in sorted(renpy.list_files(), key=lambda p: (p.casefold(), p)):
        if not arquivo.startswith(MD_GALERIA_MONSTRAS_RAIZ_MD):
            continue
        partes = arquivo[len(MD_GALERIA_MONSTRAS_RAIZ_MD):].split("/")
        if (len(partes) != 2 or partes[0] not in MD_GALERIA_MONSTRAS_PASTAS_MD
                or not arquivo.lower().endswith(MD_GALERIA_MONSTRAS_EXT_MD)):
            continue
        MD_GALERIA_MONSTRAS_ARQUIVOS_MD.setdefault(MD_GALERIA_MONSTRAS_PASTAS_MD[partes[0]], []).append(arquivo)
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

    def md_galeria_monstra_arquivos_md(npc):
        return MD_GALERIA_MONSTRAS_ARQUIVOS_MD.get(npc, ())

    def md_galeria_monstra_dialogos_md(npc, indice):
        t = reputacao_texto_md
        nome = md_monstra_nome_md(npc)
        falas = (
            ((nome, t("Que bom poder compartilhar estas lembranças.", "It is nice to share these memories.")), ("Alaric", t("Gosto de conhecer melhor a sua história.", "I enjoy learning more about your story."))),
            (("Alaric", t("Cada dia traz uma nova história.", "Every day brings a new story.")), (nome, t("E ainda temos muito para descobrir.", "And there is still so much to discover."))),
            ((nome, t("A mansão mudou bastante desde que cheguei.", "The manor has changed quite a bit since I arrived.")), ("Alaric", t("Espero que aqui você encontre muitas boas lembranças.", "I hope you find many good memories here."))),
            (("Alaric", t("É bom recordar nossas aventuras.", "It is good to remember our adventures.")), (nome, t("Sim. Quero guardar essas lembranças.", "Yes. I want to keep these memories."))),
        )
        return falas[indice % len(falas)]

screen md_galeria_monstra_md(npc):
    modal True
    zorder 300
    default indice = 0
    default fala_indice = 0
    if md_galeria_monstra_disponivel_md(npc):
        add Solid("#120C12")
        $ arquivos = md_galeria_monstra_arquivos_md(npc)
        if arquivos:
            $ atual = min(indice, len(arquivos) - 1)
            $ arquivo = arquivos[atual]
            $ midia = MD_GALERIA_MONSTRAS_FILMES_MD.get(arquivo, arquivo)
            $ falas = md_galeria_monstra_dialogos_md(npc, atual)
            $ nome, fala = falas[min(fala_indice, len(falas) - 1)]
            add Transform(midia, xysize=(1920, 1080), fit="contain") align (0.5, 0.5)
            button:
                xysize (1920, 1080)
                background None
                hover_background None
                action If(fala_indice + 1 < len(falas), SetScreenVariable("fala_indice", fala_indice + 1), If(atual + 1 < len(arquivos), [SetScreenVariable("indice", atual + 1), SetScreenVariable("fala_indice", 0), With(MD_GALERIA_MONSTRAS_TRANSICAO_MD)], [Hide("md_galeria_monstra_md"), With(MD_GALERIA_MONSTRAS_TRANSICAO_MD)]))
            frame:
                xpos 120
                ypos 820
                xsize 1680
                padding (30, 22)
                background Solid("#251018EE")
                vbox:
                    spacing 12
                    hbox:
                        spacing 28
                        text nome size 34 color "#E9C477"
                        text "{} / {}".format(atual + 1, len(arquivos)) size 23 color "#E9C477" yalign 0.5
                    text fala size 28 color "#FFFFFF" xmaximum 1600
                    hbox:
                        spacing 35
                        if fala_indice + 1 < len(falas):
                            textbutton reputacao_texto_md("Continuar", "Continue"):
                                action SetScreenVariable("fala_indice", fala_indice + 1)
                        elif atual + 1 < len(arquivos):
                            textbutton reputacao_texto_md("Próxima lembrança", "Next memory"):
                                action [SetScreenVariable("indice", atual + 1), SetScreenVariable("fala_indice", 0), With(MD_GALERIA_MONSTRAS_TRANSICAO_MD)]
                        else:
                            textbutton reputacao_texto_md("Concluir", "Finish"):
                                action [Hide("md_galeria_monstra_md"), With(MD_GALERIA_MONSTRAS_TRANSICAO_MD)]
                        textbutton reputacao_texto_md("Sair", "Leave"):
                            action [Hide("md_galeria_monstra_md"), With(MD_GALERIA_MONSTRAS_TRANSICAO_MD)]
        else:
            frame:
                align (0.5, 0.5)
                xsize 900
                padding (40, 35)
                background Solid("#251018F5")
                vbox:
                    spacing 20
                    text md_monstra_nome_md(npc) size 36 color "#E9C477"
                    text reputacao_texto_md("Nenhuma lembrança disponível ainda.", "No memories available yet.") size 26
                    textbutton reputacao_texto_md("Voltar", "Back"):
                        action Hide("md_galeria_monstra_md")
    else:
        timer 0.01 action Hide("md_galeria_monstra_md")
    key "K_ESCAPE" action Hide("md_galeria_monstra_md")
