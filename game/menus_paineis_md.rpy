# -*- coding: utf-8 -*-

# Positions are measured in the panel artwork's coordinate space.
transform md_painel_arte_central_md(escala):
    zoom escala
    align (0.5, 0.5)

style md_painel_arte_button:
    padding (0, 0)
    background None
    hover_background Solid("#FFD87C38")
    insensitive_background Solid("#17070BA8")

style md_painel_arte_text:
    color "#FFF1BE"
    outlines [(2, "#21090E", 0, 0)]

screen md_painel_arte_botao_md(area_botao, acao, descricao, habilitado=True, rotulo=None):
    $ largura, altura = area_botao[2:]
    button:
        area area_botao
        style "md_painel_arte_button"
        action acao
        sensitive habilitado
        alt descricao
        if rotulo is not None:
            fixed:
                xysize (largura, altura)
                add Solid("#530C11" if habilitado else "#270C13"):
                    align (0.5, 0.5)
                    xysize (largura - 34, altura - 22)
                text rotulo:
                    style "md_painel_arte_text"
                    align (0.5, 0.5)
                    size 25
                    color ("#FFF1BE" if habilitado else "#C1A99C")

screen md_slave_status_md(ident):
    modal True
    zorder 284

    $ pessoa = subsolo_buscar_personagem_md(ident)
    $ fechar = Hide("md_slave_status_md")
    if comodo_atual == "quarto_escravo" and quarto_escravo_selecionado_md == ident and subsolo_personagem_adquirido_md(pessoa):
        $ ingles = _preferences.language == "english"
        $ retrato = subsolo_imagem_quarto_md(pessoa)
        $ obediencia = max(0, min(100, pessoa.get("obediencia", 0)))
        $ barras_y = (285, 406, 527, 642, 756) if ingles else (281, 402, 522, 636, 749)

        add Solid("#000000BB")
        fixed:
            xysize (1473, 1068)
            at md_painel_arte_central_md(0.91)

            add Transform("images/ui/menu/slave_status_eng.png" if ingles else "images/ui/menu/slave_status.png", xysize=(1473, 1068))

            text pessoa["nome"]:
                style "md_painel_arte_text"
                substitute False
                size 36
                bold True
                pos (236, 215)
                anchor (0.5, 0.5)
                xmaximum 340
                text_align 0.5

            if retrato:
                add Transform(retrato, xysize=(355, 605), fit="contain"):
                    pos (236, 550)
                    anchor (0.5, 0.5)

            for chave, barra_y in zip(MD_FORMACAO_CATALOGO_MD, barras_y):
                $ valor = md_formacao_valor_md(pessoa, chave)
                bar:
                    value StaticValue(valor, 100)
                    pos (921, barra_y + 5)
                    xysize (351, 24)
                    left_bar Solid("#D9A538")
                    right_bar Solid("#090606")
                    thumb None

                # Replace the printed 0/100 while keeping the original frame.
                add Solid("#21080E"):
                    pos (1283, barra_y - 9)
                    xysize (120, 52)
                text "{}/100".format(valor):
                    style "md_painel_arte_text"
                    size 28
                    pos (1399, barra_y + 16)
                    anchor (1.0, 0.5)

            text reputacao_texto_md("Obediência  {}/100", "Obedience  {}/100").format(obediencia):
                style "md_painel_arte_text"
                pos (501, 901)
                size 28
            bar:
                value StaticValue(obediencia, 100)
                pos (501, 948)
                xysize (390, 18)
                left_bar Solid("#D9A538")
                right_bar Solid("#4B242A")
                thumb None

            use md_painel_arte_botao_md((1362, 81, 78, 76), fechar, reputacao_texto_md("Fechar", "Close"))
            use md_painel_arte_botao_md((84, 920 if ingles else 914, 315, 70), fechar, reputacao_texto_md("Voltar", "Back"))
    else:
        timer 0.01 action fechar

    key "K_ESCAPE" action fechar
    key "game_menu" action fechar
