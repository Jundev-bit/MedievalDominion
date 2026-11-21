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
