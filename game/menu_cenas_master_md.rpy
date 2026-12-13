define MD_MENU_CENAS_MASTER_ARTE_MD = "images/ui/menu/menu_cenas.png"

screen md_menu_cenas_master_voltar_md(y, voltar):
    if _preferences.language != "english":
        add Transform(MD_MENU_CENAS_MASTER_ARTE_MD, crop=(500, 417, 43, 38), xysize=(150, 38)) pos (525, y + 15)
        text "Voltar" xcenter 599 ycenter y + 32 size 30 bold True style "md_painel_arte_text"

    use md_painel_arte_botao_md((446, y, 307, 65), voltar, reputacao_texto_md("Voltar", "Back"))


screen md_acoes_master_arte_md(nome, coracoes, itens, voltar):
    $ arte = MD_MENU_CENAS_MASTER_ARTE_MD
    fixed:
        xysize (1199, 493)
        align (0.5, 0.5)
        add Transform(arte, crop=(0, 0, 1199, 493))

        # Remove da arte os rótulos de exemplo antes de exibir os dados da visita.
        add Transform(arte, crop=(908, 34, 72, 59), xysize=(617, 59)) pos (291, 34)
        add Transform(arte, crop=(733, 123, 62, 38), xysize=(244, 38)) pos (478, 123)
        add Transform(arte, crop=(246, 160, 165, 42)) pos (81, 160)

        text "{} – {}".format(reputacao_texto_md("AÇÕES", "ACTIONS"), nome):
            xcenter 599
            ypos 41
            xmaximum 1000
            size 39
            bold True
            style "md_painel_arte_text"
            substitute False

        text reputacao_texto_md("Corações: {}/5", "Hearts: {}/5").format(coracoes):
            xcenter 599
            ycenter 142
            size 30
            style "md_painel_arte_text"

        viewport:
            area (84, 162, 1031, 218)
            mousewheel True
            draggable True
            vbox:
                spacing 12
                for titulo, habilitado, acao in itens:
                    textbutton titulo:
                        xfill True
                        padding (10, 3)
                        background None
                        hover_background Solid("#FFD87C26")
                        text_size 29
                        text_color "#FFF1BE"
                        sensitive habilitado
                        action acao

        use md_menu_cenas_master_voltar_md(402, voltar)


screen md_cenas_master_arte_md(personagem_id, nome_personagem, fase, tipo, cenas, pagina, voltar):
    $ arte = MD_MENU_CENAS_MASTER_ARTE_MD
    $ quantidade_por_pagina = 10
    $ cenas_da_pagina = cenas[pagina * quantidade_por_pagina:(pagina + 1) * quantidade_por_pagina]
    $ seta = (1080, 811, 66, 103)

    fixed:
        xysize (1199, 776)
        align (0.5, 0.5)
        add Transform(arte, crop=(0, 500, 1199, 776))
        add Transform(arte, crop=(729, 606, 100, 41), xysize=(255, 41)) pos (472, 106)
        add Transform(arte, crop=(998, 652, 74, 483), xysize=(796, 483)) pos (202, 152)
        add Transform(arte, crop=(1014, 811, 66, 103)) pos (1080, 311)

        if _preferences.language != "english":
            add Transform(arte, crop=(742, 522, 64, 57), xysize=(263, 57)) pos (468, 22)
            text "CENAS" xcenter 599 ycenter 52 size 48 bold True style "md_painel_arte_text"

        text nome_personagem:
            xcenter 599
            ycenter 122
            xmaximum 930
            size 30
            style "md_painel_arte_text"
            substitute False

        if not cenas_da_pagina:
            text reputacao_texto_md("Nenhuma cena narrativa disponível.", "No story scenes available."):
                xcenter 599
                ycenter 219
                size 29
                style "md_painel_arte_text"

        for indice, (numero, inicio, final) in enumerate(cenas_da_pagina):
            $ y = 152 + indice * 48
            $ habilitado = md_narrativa_pode_abrir(personagem_id, fase, numero, tipo)
            $ titulo = reputacao_texto_md("Cena {}", "Scene {}").format(numero)
            $ requisito = reputacao_texto_md("{} corações", "{} hearts").format(md_acoes_requisito_momento_md(numero, fase)) if fase is not None else ""
            $ abrir = Show("md_cenas_narrativas_visualizador", numero=numero, inicio=inicio, final=final, personagem_id=personagem_id, fase=fase, tipo=tipo, nome_personagem=nome_personagem)

            add Transform(arte, crop=(205, 652, 789, 47)) pos (205, y)
            add Transform(arte, crop=(230, 658, 89, 37), xysize=(164, 37)) pos (326, y + 6)
            add Transform(arte, crop=(803, 658, 165, 37)) pos (650, y + 6)
            if not requisito:
                add Transform(arte, crop=(590, 658, 27, 37)) pos (611, y + 6)

            use md_painel_arte_botao_md((207, y + 2, 784, 43), abrir, "{} {}".format(titulo, requisito).strip(), habilitado)

            text titulo:
                xcenter (403 if requisito else 599)
                ycenter y + 23
                size 25
                style "md_painel_arte_text"
                color ("#FFF1BE" if habilitado else "#C1A99C")
            if requisito:
                text requisito:
                    xcenter 737
                    ycenter y + 23
                    size 25
                    style "md_painel_arte_text"
                    color ("#FFF1BE" if habilitado else "#C1A99C")

        if pagina > 0:
            imagebutton:
                pos (51, 311)
                idle Transform(arte, crop=seta, xzoom=-1)
                hover Transform(arte, crop=seta, xzoom=-1, matrixcolor=BrightnessMatrix(0.14))
                alt reputacao_texto_md("Página anterior", "Previous page")
                action SetScreenVariable("pagina", pagina - 1)

        if (pagina + 1) * quantidade_por_pagina < len(cenas):
            imagebutton:
                pos (1080, 311)
                idle Transform(arte, crop=seta)
                hover Transform(arte, crop=seta, matrixcolor=BrightnessMatrix(0.14))
                alt reputacao_texto_md("Próxima página", "Next page")
                action SetScreenVariable("pagina", pagina + 1)

        use md_menu_cenas_master_voltar_md(675, voltar)
