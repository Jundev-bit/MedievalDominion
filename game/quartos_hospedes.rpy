# ==========================================
# MEDIEVAL DOMINION - APOSENTOS DAS MORADORAS
# ==========================================

default quarto_hospede_atual_md = "silas"

# Cada recorte usa os pixels do arquivo de origem e só afeta esta lista.
define MD_APOSENTOS_ROSTOS_MD = {
    "silas": ("images/npcs/Silas_normal.png", (352, 8, 278, 272)),
    "mira": ("images/npcs/mira_normal.png", (365, 5, 288, 284)),
    "lyra": ("images/npcs/lyra_normal.png", (356, 0, 288, 284)),
    "freya": ("images/npcs/freya_normal.png", (382, 0, 284, 279)),
    "laura": ("images/npcs/Laura.png", (352, 46, 326, 320)),
    "sasha": ("images/npcs/Sasha.png", (307, 56, 330, 322)),
    "thokash": ("images/npcs/Thokash.png", (360, 60, 298, 294)),
    "valeria": ("images/npcs/Valeria.png", (375, 8, 265, 259)),
    "vespera": ("images/npcs/vespera.png", (367, 6, 284, 279)),
    "encontro_orc_f": ("images/battle/orc_female_atk.png", (188, 300, 300, 294)),
    "encontro_lagarto_f": ("images/battle/Lagarto_Feminino_Ataque.png", (403, 225, 278, 273)),
    "encontro_zumbi_f": ("images/battle/Zumbi_Feminino_Atk.png", (300, 139, 268, 263)),
    "encontro_fantasma_f": ("images/battle/Fantasma_Feminino_Ataque.png", (503, 108, 269, 264)),
}

init python:

    # NPCS QUE POSSUEM QUARTOS NA MANSAO
    MORADORAS_QUARTOS_MD = (
        "silas",
    )


    def entrar_quarto_hospede_md(npc_id):

        if npc_id not in md_moradores_ids_md():
            return

        renpy.retain_after_load()

        renpy.store.quarto_hospede_atual_md = npc_id

        trocar_comodo_10min("hospedes")


# ==========================================
# JANELA DE SELECAO DOS APOSENTOS
# ==========================================

screen painel_quartos_hospedes_md():
    modal True
    zorder 200
    default monstros = False
    default pagina = 0

    $ habitantes = [npc for npc in md_moradores_ids_md() if (npc in MD_MONSTRAS_MD) == monstros]
    $ ultima_pagina = max(0, (len(habitantes) - 1) // 4)
    $ pagina_atual = min(pagina, ultima_pagina)
    $ moradores_da_pagina = habitantes[pagina_atual * 4:(pagina_atual + 1) * 4]
    $ arte = md_arte_menu_idioma_md("images/ui/menu/menu_quarto")
    $ voltar = Hide("painel_quartos_hospedes_md")
    $ moradores_area = (159, 196, 466, 102)
    $ monstros_area = (636, 196, 464, 102)
    $ seta_area = (1130, 595, 72, 110)

    add Solid("#000000BB")

    fixed:
        xysize (1254, 1254)
        at md_painel_arte_central_md(0.80)
        add arte

        if monstros:
            add Transform(arte, crop=moradores_area, matrixcolor=BrightnessMatrix(-0.06)) pos moradores_area[:2]
            add Transform(arte, crop=monstros_area, matrixcolor=BrightnessMatrix(0.12)) pos monstros_area[:2]
            add Transform(arte, crop=(225, 414, 280, 54)) pos (225, 341)
            text reputacao_texto_md("Monstros:", "Monsters:") pos (235, 344) size 36 style "md_painel_arte_text"

        use md_painel_arte_botao_md(moradores_area, [SetScreenVariable("monstros", False), SetScreenVariable("pagina", 0)], reputacao_texto_md("Moradores", "Residents"))
        use md_painel_arte_botao_md(monstros_area, [SetScreenVariable("monstros", True), SetScreenVariable("pagina", 0)], reputacao_texto_md("Monstros", "Monsters"))

        text str(len(habitantes)) pos (514, 346) size 36 style "md_painel_arte_text"
        text str(md_hospedes_vagas_md()) pos (1050, 346) size 36 style "md_painel_arte_text"

        if not moradores_da_pagina:
            text reputacao_texto_md("Nenhum monstro nos aposentos.", "No monsters in the guest rooms."):
                pos (257, 445)
                size 30
                style "md_painel_arte_text"

        for indice, npc in enumerate(moradores_da_pagina):
            $ y = (405, 544, 684, 824)[indice]
            $ nome = md_morador_nome_md(npc)
            $ rosto = MD_APOSENTOS_ROSTOS_MD.get(npc)

            if rosto and renpy.loadable(rosto[0]):
                $ arquivo, recorte = rosto
                add Transform(arquivo, crop=recorte, xysize=(119, 116)) pos (92, y + 7)

            use md_painel_arte_botao_md((83, y + 2, 810, 128), [voltar, Function(entrar_quarto_hospede_md, npc)], nome)

            text nome:
                xpos 251
                ycenter y + 65
                xmaximum 625
                size 32
                style "md_painel_arte_text"
                substitute False

            if npc not in ("silas", "vespera"):
                textbutton reputacao_texto_md("Encerrar", "End stay"):
                    pos (900, y + 44)
                    xsize 204
                    text_xalign 0.5
                    text_size 25
                    text_color "#FFF1BE"
                    background Solid("#470C14")
                    hover_background Solid("#6F261D")
                    sensitive comodo_atual == "corredor_superior"
                    action Show("md_confirmar_saida_morador_md", npc=npc)

        if pagina_atual < ultima_pagina:
            use md_painel_arte_botao_md(seta_area, SetScreenVariable("pagina", pagina_atual + 1), reputacao_texto_md("Próxima página", "Next page"))
        else:
            add Transform(arte, crop=(1058, 595, 72, 110)) pos seta_area[:2]

        if pagina_atual > 0:
            imagebutton:
                pos (1130, 717)
                idle Transform(arte, crop=seta_area, xzoom=-1)
                hover Transform(arte, crop=seta_area, xzoom=-1, matrixcolor=BrightnessMatrix(0.14))
                alt reputacao_texto_md("Página anterior", "Previous page")
                action SetScreenVariable("pagina", pagina_atual - 1)

        use md_painel_arte_botao_md((380, 1058, 497, 103), voltar, reputacao_texto_md("Voltar", "Back"))

    key "K_ESCAPE" action voltar
    key "game_menu" action voltar
