# -*- coding: utf-8 -*-
# =============================================================
# MEDIEVAL DOMINION - LANGUAGE SELECTION / SELECAO DE IDIOMA
# =============================================================
# O Portugues continua sendo o idioma original do projeto.
# O Ingles usa arquivos separados em game/tl/english/.
# O jogador escolhe ao iniciar o jogo, antes do menu principal.
# =============================================================

image md_video_abertura = Movie(
    play="videos/intro.webm",
    loop=False,
    keep_last_frame=True,
    size=(config.screen_width, config.screen_height),
)

label splashscreen:
    if renpy.loadable("videos/intro.webm"):
        scene black
        $ renpy.pause(3.0, hard=True)

        show md_video_abertura:
            alpha 0.0
            ease 0.65 alpha 1.0

        # Duração de intro.webm.
        pause 10.0
        hide md_video_abertura
        $ renpy.transition(Dissolve(0.65))

    while True:
        call screen selecao_idioma_md
        $ renpy.change_language("english" if _return == "english" else None)

        call screen selecao_idioma_md(mostrar_aviso=True)
        if _return:
            return


screen selecao_idioma_md(mostrar_aviso=False):
    modal True
    zorder 300

    add Solid("#140C13")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 900
        padding (55, 48)
        background Solid("#301420")

        vbox:
            spacing 28
            xalign 0.5

            text "MEDIEVAL DOMINION":
                xalign 0.5
                size 55
                bold True
                color "#E9C477"

            if not mostrar_aviso:
                text "Escolha seu idioma / Choose your language":
                    xalign 0.5
                    text_align 0.5
                    size 31
                    color "#F1E8D8"

                textbutton "Português":
                    xalign 0.5
                    text_size 35
                    text_color "#E9C477"
                    action Return("portuguese")

                textbutton "English":
                    xalign 0.5
                    text_size 35
                    text_color "#E9C477"
                    action Return("english")
            else:
                text reputacao_texto_md(
                    "Algumas imagens são estáticas, e outras já são animadas. Em futuras versões, as imagens estáticas também serão animadas.",
                    "Some images are static, while others are already animated. The remaining images will be animated in future versions."
                ):
                    xalign 0.5
                    text_align 0.5
                    xmaximum 790
                    size 30
                    color "#F1E8D8"

                hbox:
                    xalign 0.5
                    spacing 26

                    textbutton reputacao_texto_md("Voltar", "Back"):
                        action Return(False)

                    textbutton reputacao_texto_md("Continuar", "Continue"):
                        action Return(True)
