define MD_CONVERSA_TRANSICAO_MD = Dissolve(0.35)

init python:
    def md_arte_menu_idioma_md(base):
        return reputacao_texto_md(base + ".png", base + "_eng.png")

    def md_botao_conversa_arte_md(nome, largura, brilho=0.0):
        return Transform(
            md_arte_menu_idioma_md("images/menu_conversa/botao_" + nome),
            xysize=(largura, 52),
            matrixcolor=BrightnessMatrix(brilho)
        )

    def md_botao_quarto_arte_md(nome, rotulo_ingles=None, brilho=0.0):
        caminho = "images/menu_conversa/botao_" + nome + ".png"
        tamanho = (186, 52)
        imagem = Transform(caminho, crop=(295, 138, 1612, 440), xysize=tamanho)

        if rotulo_ingles and _preferences.language == "english":
            # Recobre o rotulo original com a textura do proprio botao.
            faixa = Transform(caminho, crop=(865, 455, 920, 22), xysize=(107, 27))
            rotulo = Text(rotulo_ingles, size=18, bold=True, color="#FFE2A2")
            centro = Fixed(Transform(rotulo, align=(0.5, 0.5)), xysize=(107, 27))
            imagem = Composite(tamanho, (0, 0), imagem, (65, 12), faixa, (65, 12), centro)

        return Transform(imagem, matrixcolor=BrightnessMatrix(brilho))

    def md_fundo_barra_conversa_md():
        caminho = "images/menu_conversa/barra_inferior.png"
        return Composite(
            (1080, 76),
            (24, 0), Solid("#33201D", xysize=(1032, 76)),
            (0, 0), Transform(caminho, crop=(0, 0, 54, 115), xysize=(24, 76)),
            (1056, 0), Transform(caminho, crop=(2002, 0, 54, 115), xysize=(24, 76))
        )

    def md_painel_conversa_abas_md():
        base = "images/menu_conversa/menu_conversa"
        caminho = md_arte_menu_idioma_md(base)
        # Keep the ornament from the complete illustration above the live buttons.
        largura, altura = reputacao_texto_md((2170, 78), (2048, 74))
        return Composite(
            (1170, 365),
            (0, 0), Transform("images/menu_conversa/fundo_menu.png", xysize=(1170, 365)),
            (0, 0), Transform(caminho, crop=(0, 0, largura, altura), xysize=(1170, 39))
        )


screen md_botao_loja_arte_md(nome, acao):
    imagebutton:
        idle md_botao_conversa_arte_md(nome, 192)
        hover md_botao_conversa_arte_md(nome, 192, 0.14)
        insensitive md_botao_conversa_arte_md(nome, 192, -0.30)
        action acao


define MD_CTB_ARTE_UI_MD = "images/menu_combat/medieval_dominion_"
define MD_CTB_BARRAS_UI_MD = {
    "HP": "barra_hp_vermelha",
    "MP": "barra_mp_azul",
    "CTB": "barra_ctb_amarela",
}

style md_quest_vscrollbar is vscrollbar:
    xsize 12
    base_bar Solid("#482C29")
    thumb Solid("#AD8450")
    unscrollable "hide"
