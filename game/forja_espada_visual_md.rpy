# -*- coding: utf-8 -*-
# MEDIEVAL DOMINION - FORJA VISUAL DA ESPADA DE FERRO
# Esta tela usa a classe ForjaPrecisaoMD em negocios_global.rpy.
# Consumo de materiais e recompensa permanecem no sistema original.

init 2 python:
    # Os PNGs têm ângulos diferentes entre receitas e etapas. A escala é
    # constante dentro de cada receita para preservar a proporção na transição.
    MD_FORJA_POSES_ESPADAS_MD = {
        "espada_cobre": (0.64, (76.5, 76.2, 76.5, 76.8, 77.2)),
        "espada_ferro": (0.59, (-127.8, -121.7, -122.7, -121.6, -120.7)),
        "espada_longa_cobre_ferro": (0.355, (-90, -90, -90, -90, -90)),
        "espada_longa_ferro_aco": (0.66, (-121.3, -121.0, -120.9, -120.3, -119.5)),
    }

    def md_forja_sprite_etapa_md(projeto_id, imagem, alpha=1.0):
        pose = MD_FORJA_POSES_ESPADAS_MD.get(projeto_id)
        if pose is not None:
            escala, rotacoes = pose
            etapa = FORJA_ARTES_ETAPAS_MD[projeto_id].index(imagem)
            return Transform(
                imagem, zoom=escala, rotate=rotacoes[etapa], rotate_pad=False,
                xoffset=60, alpha=alpha,
            )

        armadura = CATALOGO_EQUIPAMENTOS[projeto_id]["tipo"] in ("peitoral", "elmo", "botas")
        return Transform(
            imagem, xysize=(430, 450) if armadura else (175, 490), fit="contain",
            rotate=0 if armadura else 90, zoom=0.90, alpha=alpha,
        )

    def forja_blend_espada_md(jogo):
        # Cinco etapas para TODAS as receitas com artes cadastradas.
        # O motor usa 12 acertos: uma transicao por cada 3 marteladas.
        etapas = md_forja_imagens_etapas_md(jogo.projeto_id)
        if not etapas:
            return None, None, 0.0

        acertos = min(12, max(0, jogo.acertos))
        if acertos >= 12:
            return etapas[4], None, 0.0

        bloco = acertos // 3
        progresso = (acertos % 3) / 3.0
        return etapas[bloco], etapas[bloco + 1], progresso

    class MDForjaDesenhoPenaMD(renpy.Displayable):
        def __init__(self, acertos, **kwargs):
            super(MDForjaDesenhoPenaMD, self).__init__(**kwargs)
            self.acertos = acertos

        def render(self, width, height, st, at):
            desenho = renpy.Render(380, 176)
            pincel = desenho.canvas()
            opaco = (100, 66, 53, 255)
            ouro = (255, 210, 130, 255)
            pincel.line(opaco, (22, 88), (361, 88), 2)

            for traco in range(12):
                x = 52 + traco * 25
                abertura = (20, 30, 41, 52, 63, 70, 70, 63, 52, 41, 30, 18)[traco]
                ativo = traco < self.acertos
                cor = ouro if ativo else opaco
                peso = 3 if ativo else 2
                if ativo:
                    pincel.line(ouro, (x - 25, 88), (x, 88), 3)

                for lado in (-1, 1):
                    curva = (x - 11, 88 + lado * abertura // 2)
                    ponta = (x - 32, 88 + lado * abertura)
                    pincel.line(cor, (x, 88), curva, peso)
                    pincel.line(cor, curva, ponta, peso)

            return desenho


screen md_forja_trilho_pena_md(jogo):
    $ centro, largura = jogo.janela_acerto_md()
    $ inicio_alvo = 4 + int((centro - largura / 2.0) * 892)
    $ tamanho_alvo = int(largura * 892)

    fixed:
        xalign 0.5
        xysize (908, 60)

        add Solid("#57332C"):
            xysize (908, 60)

        add Solid("#2A1719"):
            pos (4, 4)
            xysize (900, 52)

        add Solid("#43825B"):
            pos (inicio_alvo, 4)
            xysize (tamanho_alvo, 52)

        add MDForjaMarcadorFluidoMD(jogo, visual=False)


screen minigame_forja_espada_md(jogo):
    modal True
    zorder 300

    on "show" action Function(
        md_forja_espada_preparar_efeitos_md, jogo
    )

    $ etapa_visual = min(4, jogo.acertos // 3)
    $ padrao_pena = getattr(jogo, "padrao_pena", False)
    $ img_atual, img_proxima, alpha_proxima = forja_blend_espada_md(jogo)
    $ acertos_na_etapa = min(3, jogo.acertos % 3)
    $ ponto_golpe = (1010, 540)

    add Solid("#100A0BEF")

    add "images/minigame_forja/bigorna_topdown.png":
        align (0.5, 0.5)
        xysize (1080, 540)

    # Duas camadas na MESMA posicao.
    # A atual fica visivel e a proxima surge progressivamente,
    # evitando a espada ficar semitransparente sobre a bigorna.
    fixed:
        pos ponto_golpe
        anchor (0.5, 0.5)
        xsize 500
        ysize 500

        if img_atual:
            add md_forja_sprite_etapa_md(jogo.projeto_id, img_atual):
                align (0.5, 0.5)

        if img_proxima and alpha_proxima > 0.0:
            add md_forja_sprite_etapa_md(jogo.projeto_id, img_proxima, alpha_proxima):
                align (0.5, 0.5)

        if jogo.fase in ("preparar", "jogar"):
            add "md_forja_fumaca_fx":
                xalign 0.5
                yalign 0.5
                alpha 0.60

    add MDForjaMarteloFluidoMD(jogo):
        pos ponto_golpe
        anchor MD_FORJA_MARTELO_CONTATO_MD

    text __("FORJAMENTO - {}").format(__(CATALOGO_EQUIPAMENTOS[jogo.projeto_id]["nome"]).upper()):
        xpos 50
        ypos 34
        size 37
        bold True
        color "#E9C477"
        outlines [(2, "#180A07", 0, 0)]

    text __("ETAPA {} / 5").format(etapa_visual + 1):
        xpos 1590
        ypos 82
        size 32
        color "#F4D9A0"
        outlines [(2, "#180A07", 0, 0)]

    if padrao_pena:
        frame:
            xpos 56
            ypos 175
            xsize 466
            padding (26, 22)
            background Solid("#251018F5")

            vbox:
                xalign 0.5
                spacing 10

                text reputacao_texto_md("Padrão de Pena", "Feather Pattern"):
                    style "md_painel_arte_text"
                    xalign 0.5
                    size 37
                    bold True

                add MDForjaDesenhoPenaMD(jogo.acertos):
                    xalign 0.5

                text reputacao_texto_md("Traços revelados: {}/{}", "Strokes revealed: {}/{}").format(jogo.acertos, jogo.total_marteladas):
                    xalign 0.5
                    size 24
                    color "#F4D9A0"

    if jogo.fase == "preparar":
        timer 0.10 repeat True action Function(jogo.atualizar)

    if jogo.fase == "preparar":
        frame:
            xpos 620
            ypos 290
            xsize 700
            background Solid("#251018ED")
            padding (34, 24)
            vbox:
                xalign 0.5
                spacing 14
                text __("PREPARE-SE"):
                    xalign 0.5
                    size 48
                    bold True
                    color "#E9C477"
                text str(jogo.contagem):
                    xalign 0.5
                    size 106
                    color "#FFFFFF"
                text (reputacao_texto_md("O alvo muda a cada acerto.", "The target shifts after every hit.") if padrao_pena else __("Acerte 3 marteladas em cada etapa.")):
                    xalign 0.5
                    size 26
                    color "#F4D9A0"

    elif jogo.fase == "jogar":
        key "K_SPACE" action Function(md_forja_espada_golpe_md, jogo)

        frame:
            xpos 280
            ypos 780
            xsize 1360
            background Solid("#251018F5")
            padding (28, 20)
            vbox:
                spacing 12
                xalign 0.5

                if padrao_pena:
                    $ resumo = reputacao_texto_md("Acertos: {} / {}  |  Erros: {}", "Hits: {} / {}  |  Mistakes: {}").format(jogo.acertos, jogo.total_marteladas, jogo.erros)
                else:
                    $ resumo = __("Etapa {} / 5  |  Marteladas: {} / {}  |  Nesta etapa: {} / 3  |  Erros: {} / 3").format(etapa_visual + 1, jogo.acertos, jogo.total_marteladas, acertos_na_etapa, jogo.erros)

                text resumo:
                    xalign 0.5
                    size 27
                    color "#F4D9A0"

                if padrao_pena:
                    use md_forja_trilho_pena_md(jogo)
                else:
                    fixed:
                        xalign 0.5
                        xsize 900
                        ysize 182

                        add "images/minigame_forja/barra_precisao_sem_marcador.png":
                            xysize (900, 182)

                        add MDForjaMarcadorFluidoMD(jogo):
                            xpos 0
                            ypos 0

                hbox:
                    xalign 0.5
                    spacing 30
                    text __("Pressione ESPACO na zona verde"):
                        yalign 0.5
                        size 26
                        color "#FFFFFF"
                    textbutton __("MARTELAR"):
                        text_size 26
                        action Function(md_forja_espada_golpe_md, jogo)

                text __(jogo.mensagem):
                    xalign 0.5
                    size 26
                    color "#E9C477"

    else:
        frame:
            xpos 440
            ypos 790
            xsize 1040
            background Solid("#251018F5")
            padding (30, 22)
            vbox:
                xalign 0.5
                spacing 20
                text (__("EQUIPAMENTO CONCLUIDO!") if jogo.fase == "sucesso" else __("FORJAMENTO FALHOU")):
                    xalign 0.5
                    size 40
                    bold True
                    color ("#69D68B" if jogo.fase == "sucesso" else "#FF5555")
                text __(jogo.mensagem):
                    xalign 0.5
                    xmaximum 950
                    text_align 0.5
                    size 27
                    color "#F4D9A0"
                textbutton __("Voltar a forja"):
                    xalign 0.5
                    text_size 27
                    action Hide("minigame_forja_espada_md")

    key "game_menu" action If(
        jogo.fase in ("preparar", "jogar"),
        Function(jogo.falhar, "Tentativa cancelada."),
        Hide("minigame_forja_espada_md")
    )
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
