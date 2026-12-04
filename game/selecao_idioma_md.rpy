# -*- coding: utf-8 -*-
# =============================================================
# MEDIEVAL DOMINION - LANGUAGE SELECTION / SELECAO DE IDIOMA
# =============================================================
# O Portugues continua sendo o idioma original do projeto.
# O Ingles usa arquivos separados em game/tl/english/.
# O jogador escolhe ao iniciar o jogo, antes do menu principal.
# =============================================================

label splashscreen:
    call screen selecao_idioma_md

    if _return == "english":
        $ renpy.change_language("english")
    else:
        $ renpy.change_language(None)

    return


screen selecao_idioma_md():
    modal True
    zorder 300
    default idioma_escolhido = None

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

            if idioma_escolhido is None:
                text "Escolha seu idioma / Choose your language":
                    xalign 0.5
                    text_align 0.5
                    size 31
                    color "#F1E8D8"

                textbutton "Português":
                    xalign 0.5
                    text_size 35
                    text_color "#E9C477"
                    action SetScreenVariable("idioma_escolhido", "portuguese")

                textbutton "English":
                    xalign 0.5
                    text_size 35
                    text_color "#E9C477"
                    action SetScreenVariable("idioma_escolhido", "english")
            else:
                $ em_ingles = idioma_escolhido == "english"
                text (
                    "Some images are static, while others are already animated. The remaining images will be animated in future versions."
                    if em_ingles else
                    "Algumas imagens são estáticas, e outras já são animadas. Em futuras versões, as imagens estáticas também serão animadas."
                ):
                    xalign 0.5
                    text_align 0.5
                    xmaximum 790
                    substitute False
                    size 30
                    color "#F1E8D8"

                hbox:
                    xalign 0.5
                    spacing 26

                    textbutton ("Back" if em_ingles else "Voltar"):
                        text_substitute False
                        action SetScreenVariable("idioma_escolhido", None)

                    textbutton ("Continue" if em_ingles else "Continuar"):
                        text_substitute False
                        action Return(idioma_escolhido)
