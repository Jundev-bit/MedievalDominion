# -*- coding: utf-8 -*-
# MEDIEVAL DOMINION - FORJA VISUAL DA ESPADA DE FERRO
# Esta tela usa a classe ForjaPrecisaoMD em negocios_global.rpy.
# Consumo de materiais e recompensa permanecem no sistema original.

init 2 python:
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


screen minigame_forja_espada_md(jogo):
    modal True
    zorder 300

    on "show" action Function(
        md_forja_espada_preparar_efeitos_md, jogo
    )

    $ etapa_visual = min(4, jogo.acertos // 3)
    $ img_atual, img_proxima, alpha_proxima = forja_blend_espada_md(jogo)
    $ acertos_na_etapa = min(3, jogo.acertos % 3)
    $ idade_golpe = md_forja_tempo_fx.monotonic() - getattr(jogo, "md_forja_golpe_tempo", -999.0)
    $ golpe_certo = getattr(jogo, "md_forja_golpe_acerto", False)
    $ golpe_id = getattr(jogo, "md_forja_golpe_contador", 0)
    $ categoria_forja = CATALOGO_EQUIPAMENTOS[jogo.projeto_id]["tipo"]
    $ armadura_forja = categoria_forja in ("peitoral", "elmo", "botas")
    $ sprite_forja_tamanho = (430, 450) if armadura_forja else (175, 490)
    $ sprite_forja_rotacao = 0 if armadura_forja else 90

    add Solid("#100A0BEF")

    # BIGORNA - coordenadas 1920x1080.
    add "images/minigame_forja/bigorna_topdown.png":
        xpos 240
        ypos 40
        xysize (1440, 720)

    # Duas camadas na MESMA posicao.
    # A atual fica visivel e a proxima surge progressivamente,
    # evitando a espada ficar semitransparente sobre a bigorna.
    fixed:
        xpos 950
        ypos 135
        xsize 500
        ysize 500

        if img_atual:
            add Transform(
                img_atual,
                xysize=sprite_forja_tamanho,
                fit="contain",
                rotate=sprite_forja_rotacao,
                zoom=0.90
            ):
                xalign 0.5
                yalign 0.5

        if img_proxima and alpha_proxima > 0.0:
            add Transform(
                img_proxima,
                xysize=sprite_forja_tamanho,
                fit="contain",
                rotate=sprite_forja_rotacao,
                zoom=0.90,
                alpha=alpha_proxima
            ):
                xalign 0.5
                yalign 0.5

            # FUMACA CONTINUA
        if jogo.fase in ("preparar", "jogar"):
            add "md_forja_fumaca_fx":
                xalign 0.5
                yalign 0.5
                alpha 0.60

        # FAISCAS AO ACERTAR
        if golpe_certo and 0.0 <= idade_golpe < 1.4:
            if golpe_id % 2 == 0:
                add "md_forja_faiscas_fx_a":
                    xalign 0.5
                    yalign 0.5
            else:
                add "md_forja_faiscas_fx_b":
                    xalign 0.5
                    yalign 0.5

        # Hammer has its own redraw loop.
        if 0.0 <= idade_golpe < 0.40:
            add MDForjaMarteloFluidoMD(jogo):
                xpos 0
                ypos 0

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

    # Refresh the countdown only; marker and hammer render independently.
    if jogo.fase == "preparar":
        timer 0.10 repeat True action Function(jogo.atualizar)
    elif 0.0 <= idade_golpe < 1.45:
        # One cleanup refresh after the effects, not 50 screen rebuilds/sec.
        timer max(0.01, 1.45 - idade_golpe) action Function(jogo.atualizar)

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
                text __("Acerte 3 marteladas em cada etapa."):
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

                text __("Etapa {} / 5  |  Marteladas: {} / {}  |  Nesta etapa: {} / 3  |  Erros: {} / 3").format(
                    etapa_visual + 1,
                    jogo.acertos,
                    jogo.total_marteladas,
                    acertos_na_etapa,
                    jogo.erros
                ):
                    xalign 0.5
                    size 27
                    color "#F4D9A0"

                # Barra de precisao original.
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

                text jogo.mensagem:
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
                text jogo.mensagem:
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
