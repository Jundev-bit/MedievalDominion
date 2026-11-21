# -*- coding: utf-8 -*-
# ==============================================================
# MEDIEVAL DOMINION - HIGHBRIDGE / MUNDO ABERTO
# ==============================================================
# Integra o mapa e a Taverna ao sandbox existente.
# O HUD principal permanece em game/hud.rpy, sem modificacoes.
#
# Areas clicaveis usam as coordenadas da imagem 1920x1080.
# Para ajustar um ponto no mapa, edite apenas x, y, largura e altura
# em PONTOS_MAPA_HIGHBRIDGE_MD.
# ==============================================================

init python:

    # Os nomes acompanham os rotulos impressos na arte do mapa.
    # Formato: (id, nome, x, y, largura, altura)
    PONTOS_MAPA_HIGHBRIDGE_MD = (
        ("coliseu", "Coliseu", 470, 193, 174, 57),
        ("palacio_real", "Palacio Real", 1265, 196, 225, 57),
        ("casa_aristocrata", "Casa Aristocrata", 1435, 303, 225, 65),
        ("mansao_valerius", "Mansao Valerius", 839, 407, 225, 78),
        ("taverna", "Taverna", 422, 484, 213, 70),
        ("igreja", "Igreja", 1250, 469, 205, 66),
        ("mercado", "Mercado", 1035, 664, 220, 72),
        ("guilda_assassinos", "Guilda dos Assassinos", 1415, 659, 250, 86),
        ("floresta", "Floresta", 484, 802, 219, 79),
        ("mina", "Mina", 1305, 870, 200, 78),
    )

    # Os quatro arquivos para cada local ja existem no repositorio.
    # Manha    06:00-11:59
    # Tarde    12:00-16:59
    # Evening  17:00-18:59
    # Noite    19:00-05:59
    ARQUIVOS_OPEN_WORLD_MD = {
        "mapa_mundo": "world_map",
        "taverna": "taverna",
    }

    def imagem_open_world_md(local):
        """Retorna a variante de iluminacao correspondente ao horario."""
        nome = ARQUIVOS_OPEN_WORLD_MD.get(local)
        if not nome:
            return None

        periodo = periodo_cenario_mansao_md()
        caminho = "images/backgrounds/exterior/{}_{}.png".format(nome, periodo)
        if renpy.loadable(caminho):
            return caminho

        # Mantem uma imagem valida se faltar alguma variacao futura.
        return "images/backgrounds/exterior/{}_manha.png".format(nome)


# Hotspots invisiveis por cima dos nomes ja desenhados na arte.
# Nao cria uma segunda HUD nem substitui a navegação existente.
screen pontos_mapa_highbridge_md():

    zorder 15

    if comodo_atual == "mapa_mundo":

        for local_id, nome, x, y, largura, altura in PONTOS_MAPA_HIGHBRIDGE_MD:

            button:
                xpos x
                ypos y
                xsize largura
                ysize altura
                padding (0, 0)
                background Solid("#00000000")
                hover_background Solid("#E9C47722")

                if local_id == "taverna":
                    action Function(trocar_comodo_10min, "taverna")
                elif local_id == "mansao_valerius":
                    action Function(trocar_comodo_10min, "salao")
                else:
                    action Show("painel_local_em_breve_md", nome_local=nome)

                tooltip nome


# Demais destinos ficam visiveis e clicaveis, mas ainda sem cenario.
screen painel_local_em_breve_md(nome_local):

    modal True
    zorder 220

    add Solid("#000000BB")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 800
        padding (42, 38)
        background Solid("#251018F5")

        vbox:
            xalign 0.5
            spacing 25

            text nome_local:
                xalign 0.5
                size 39
                bold True
                color "#E9C477"

            text "Em breve":
                xalign 0.5
                size 31
                color "#FFFFFF"

            textbutton "Voltar ao mapa":
                xalign 0.5
                text_size 27
                action Hide("painel_local_em_breve_md")

    key "K_ESCAPE" action Hide("painel_local_em_breve_md")
    key "game_menu" action Hide("painel_local_em_breve_md")
