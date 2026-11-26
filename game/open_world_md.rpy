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

    # Arquivos EXATOS confirmados em images/backgrounds/exterior/.
    # Cada local recebe a variante correta segundo o relogio do jogo.
    # Manha 06-11h | Tarde 12-16h | Evening 17-18h | Noite 19-05h.
    ARQUIVOS_OPEN_WORLD_MD = {
        "mapa_mundo": {
            "manha": "world_map_manha.png",
            "tarde": "world_map_tarde.png",
            "evening": "world_map_entardecer.png",
            "noite": "world_map_noite.png",
        },
        "taverna": {
            "manha": "taverna_manha.png",
            "tarde": "taverna_tarde.png",
            "evening": "taverna_evening.png",
            "noite": "taverna_noite.png",
        },
        # O ponto 'Mercado' do mapa abre a Praca (Plaza).
        "mercado": {
            "manha": "Plaza.png",
            "tarde": "Plaza_tarde.png",
            "evening": "Plaza_entardecer.png",
            "noite": "Plaza_noite.png",
        },
        "igreja": {
            "manha": "igreja_salvacao.png",
            "tarde": "igreja_salvacao_tarde.png",
            "evening": "igreja_salvacao_evening.png",
            "noite": "igreja_salvacao_noite.png",
        },
        # Estabelecimentos acessiveis pelo menu lateral da Praca.
        "mercado_escravos": {
            "manha": "slave_market.png",
            "tarde": "slave_market.png",
            "evening": "slave_market.png",
            "noite": "slave_market.png",
        },
        "loja_pocoes": {
            "manha": "loja_pocoes_manha_1920x1080.png",
            "tarde": "loja_pocoes_tarde_1920x1080.png",
            "evening": "loja_pocoes_evening_1920x1080.png",
            "noite": "loja_pocoes_noite_1920x1080.png",
        },
        "ferreiro_cidade": {
            "manha": "ferreiro_manha.png",
            "tarde": "ferreiro_tarde.png",
            "evening": "ferreiro_evening.png",
            # Ainda nao existe ferreiro_noite.png no repositorio.
            "noite": "ferreiro_evening.png",
        },
        "loja_mercadorias": {
            "manha": "loja_mercadorias_gerais_manha_1920x1080.png",
            "tarde": "loja_mercadorias_gerais_tarde_1920x1080.png",
            "evening": "loja_mercadorias_gerais_evening_1920x1080.png",
            "noite": "loja_mercadorias_gerais_noite_1920x1080.png",
        },
        # Novos cenarios do push "mais cenas" (22/11/2026).
        "coliseu": {
            "manha": "coliseu_manha.png",
            "tarde": "coliseu_tarde.png",
            "evening": "coliseu_entardecer.png",
            "noite": "coliseu_noite.png",
        },
        "casa_aristocrata": {
            "manha": "Aristocrata_house_manha.png",
            "tarde": "Aristocrata_house_tarde.png",
            "evening": "Aristocrata_house_evening.png",
            "noite": "Aristocrata_house_noite.png",
        },
        "guilda_assassinos": {
            "manha": "guilda_assassinos_manha.png",
            "tarde": "guilda_assassinos_tarde.png",
            "evening": "guilda_assassinos_entardecer.png",
            "noite": "guilda_assassinos_noite.png",
        },
        "floresta": {
            "manha": "floresta_manha.png",
            "tarde": "floresta_tarde.png",
            "evening": "floresta_evening.png",
            "noite": "floresta_noite.png",
        },
        # Ainda existe somente mina.png: usa a mesma arte em todos os horarios.
        "mina": {
            "manha": "mina.png",
            "tarde": "mina.png",
            "evening": "mina.png",
            "noite": "mina.png",
        },
    }

    def imagem_open_world_md(local):
        """Resolve a iluminacao de cada cenario exterior."""
        opcoes = ARQUIVOS_OPEN_WORLD_MD.get(local)
        if not opcoes:
            return "images/backgrounds/exterior/world_map_manha.png"

        periodo = periodo_cenario_mansao_md()

        # Em ingles, utilizar a arte traduzida do mapa quando disponivel.
        if local == "mapa_mundo" and _preferences.language == "english":
            ingles = {
                "manha": "world_map_manha_eng.png",
                "tarde": "world_map_tarde_eng.png",
                "noite": "world_map_night_eng.png",
            }
            arquivo = ingles.get(periodo)
            if arquivo:
                caminho = "images/backgrounds/exterior/" + arquivo
                if renpy.loadable(caminho):
                    return caminho

        for arquivo in (opcoes.get(periodo), opcoes.get("manha")):
            if arquivo:
                caminho = "images/backgrounds/exterior/" + arquivo
                if renpy.loadable(caminho):
                    return caminho

        return "images/backgrounds/exterior/world_map_manha.png"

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

                if local_id == "mansao_valerius":
                    action Function(trocar_comodo_10min, "salao")
                elif local_id in ARQUIVOS_OPEN_WORLD_MD:
                    # Cada destino com imagem cadastrada abre seu proprio cenario.
                    action Function(trocar_comodo_10min, local_id)
                else:
                    action Show("painel_local_em_breve_md", nome_local=nome)

                tooltip __(nome)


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

            text __(nome_local):
                xalign 0.5
                size 39
                bold True
                color "#E9C477"

            text __("Em breve"):
                xalign 0.5
                size 31
                color "#FFFFFF"

            textbutton __("Voltar ao mapa"):
                xalign 0.5
                text_size 27
                action Hide("painel_local_em_breve_md")

    key "K_ESCAPE" action Hide("painel_local_em_breve_md")
    key "game_menu" action Hide("painel_local_em_breve_md")
