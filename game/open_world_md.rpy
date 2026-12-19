# -*- coding: utf-8 -*-
# ==============================================================
# MEDIEVAL DOMINION - HIGHBRIDGE / MUNDO ABERTO
# ==============================================================
# Integra o mapa e a Taverna ao sandbox existente.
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
        ("guilda_aventureiros", "Guilda dos Aventureiros", 70, 320, 258, 72),
        ("palacio_real", "Palacio Real", 1265, 196, 225, 57),
        ("quartel_soldados", "Quartel dos Soldados", 1030, 298, 226, 67),
        ("casa_aristocrata", "Casa Aristocrata", 1435, 303, 225, 65),
        ("mansao_valerius", "Mansao Valerius", 839, 407, 225, 78),
        ("taverna", "Taverna", 422, 484, 213, 70),
        ("igreja", "Igreja", 1250, 469, 205, 66),
        ("mercado", "Mercado", 1035, 664, 220, 72),
        ("guilda_assassinos", "Guilda dos Assassinos", 1415, 659, 250, 86),
        ("floresta", "Floresta", 484, 802, 219, 79),
        ("mina", "Mina", 1305, 870, 200, 78),
    )

    # A arte inglesa de entardecer usa outros pontos para os rótulos.
    MD_MAPA_EVENING_INGLES_MD = "world_map_evening_resultado.webp"
    MD_MAPA_EVENING_PONTOS_INGLES_MD = {
        "coliseu": (460, 190, 205, 62),
        "guilda_aventureiros": (70, 321, 252, 72),
        "palacio_real": (1275, 198, 242, 56),
        "quartel_soldados": (1033, 302, 214, 64),
        "casa_aristocrata": (1447, 304, 232, 61),
        "mansao_valerius": (842, 397, 217, 71),
        "taverna": (422, 486, 205, 65),
        "igreja": (1274, 468, 194, 64),
        "mercado": (1041, 671, 213, 68),
        "guilda_assassinos": (1422, 663, 229, 66),
        "floresta": (489, 801, 203, 66),
        "mina": (1355, 879, 160, 65),
    }

    # Arquivos EXATOS confirmados em images/backgrounds/exterior/.
    # Cada local recebe a variante correta segundo o relogio do jogo.
    # Manha 06-11h | Tarde 12-16h | Evening 17-18h | Noite 19-05h.
    ARQUIVOS_OPEN_WORLD_MD = {
        "mapa_mundo": {
            "manha": "world_map_manha_resultado.webp",
            "tarde": "world_map_tarde_resultado.webp",
            "evening": "world_map_entardecer_resultado.webp",
            "noite": "world_map_noite_resultado.webp",
        },
        "taverna": {
            "manha": "taverna_manha_resultado.webp",
            "tarde": "taverna_tarde_resultado.webp",
            "evening": "taverna_evening_resultado.webp",
            "noite": "taverna_noite_resultado.webp",
        },
        # O ponto 'Mercado' do mapa abre a Praca (Plaza).
        "mercado": {
            "manha": "plaza_resultado.webp",
            "tarde": "plaza_tarde_resultado.webp",
            "evening": "plaza_entardecer_resultado.webp",
            "noite": "plaza_noite_resultado.webp",
        },
        "igreja": {
            "manha": "igreja_salvacao_resultado.webp",
            "tarde": "igreja_salvacao_tarde_resultado.webp",
            "evening": "igreja_salvacao_evening_resultado.webp",
            "noite": "igreja_salvacao_noite_resultado.webp",
        },
        # Estabelecimentos acessiveis pelo menu lateral da Praca.
        "mercado_escravos": {
            "manha": "slave_market_vivian.png",
            "tarde": "slave_market_vivian.png",
            "evening": "slave_market_vivian.png",
            "noite": "slave_market_vivian.png",
        },
        "loja_pocoes": {
            "manha": "loja_pocoes_manha_1920x1080_resultado.webp",
            "tarde": "loja_pocoes_tarde_1920x1080_resultado.webp",
            "evening": "loja_pocoes_evening_1920x1080_resultado.webp",
        },
        "ferreiro_cidade": {
            "manha": "ferreiro_manha_resultado.webp",
            "tarde": "ferreiro_tarde_resultado.webp",
            "evening": "ferreiro_evening_resultado.webp",
        },
        "loja_mercadorias": {
            "manha": "loja_mercadorias_gerais_manha_1920x1080_resultado.webp",
            "tarde": "loja_mercadorias_gerais_tarde_1920x1080_resultado.webp",
            "evening": "loja_mercadorias_gerais_evening_1920x1080_resultado.webp",
        },
        # Novos cenarios do push "mais cenas" (22/11/2026).
        "coliseu": {
            "manha": "coliseu_manha_resultado.webp",
            "tarde": "coliseu_tarde_resultado.webp",
            "evening": "coliseu_entardecer_resultado.webp",
            "noite": "coliseu_noite_resultado.webp",
        },
        "casa_aristocrata": {
            "manha": "aristocrata_house_manha_resultado.webp",
            "tarde": "aristocrata_house_tarde_resultado.webp",
            "evening": "aristocrata_house_evening_resultado.webp",
            "noite": "aristocrata_house_noite_resultado.webp",
        },
        "guilda_aventureiros": {
            "manha": "guildvent_manha.png",
            "tarde": "guildvent_tarde.png",
            "evening": "guildvent_evening.png",
            "noite": "guildvent_noite.png",
        },
        "quartel_soldados": {
            "manha": "quartel_manha.png",
            "tarde": "quartel_tarde.png",
            "evening": "quartel_evening.png",
            "noite": "quartel_noite.png",
        },
        "guilda_assassinos": {
            "manha": "guilda_assassinos_manha_resultado.webp",
            "tarde": "guilda_assassinos_tarde_resultado.webp",
            "evening": "guilda_assassinos_entardecer_resultado.webp",
            "noite": "guilda_assassinos_noite_resultado.webp",
        },
        "floresta": {
            "manha": "floresta_manha_resultado.webp",
            "tarde": "floresta_tarde_resultado.webp",
            "evening": "floresta_evening_resultado.webp",
            "noite": "floresta_noite_resultado.webp",
        },
        # Ainda existe somente mina.webp: usa a mesma arte em todos os horarios.
        "mina": {
            "manha": "mina_resultado.webp",
            "tarde": "mina_resultado.webp",
            "evening": "mina_resultado.webp",
            "noite": "mina_resultado.webp",
        },
    }

    def imagem_open_world_md(local):
        """Resolve a iluminacao de cada cenario exterior."""
        opcoes = ARQUIVOS_OPEN_WORLD_MD.get(local)
        if not opcoes:
            return "images/backgrounds/exterior/world_map_manha_resultado.webp"

        periodo = periodo_cenario_mansao_md()

        # Em ingles, utilizar a arte traduzida do mapa quando disponivel.
        if local == "mapa_mundo" and _preferences.language == "english":
            ingles = {
                "manha": "world_map_manha_eng_resultado.webp",
                "tarde": "world_map_tarde_eng_resultado.webp",
                "evening": MD_MAPA_EVENING_INGLES_MD,
                "noite": "world_map_night_eng_resultado.webp",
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

        return "images/backgrounds/exterior/world_map_manha_resultado.webp"

# Hotspots invisiveis por cima dos nomes ja desenhados na arte.
# Nao cria uma segunda HUD nem substitui a navegação existente.
screen pontos_mapa_highbridge_md():

    zorder 15

    if comodo_atual == "mapa_mundo":
        $ mapa_evening_ingles = imagem_open_world_md("mapa_mundo").endswith("/" + MD_MAPA_EVENING_INGLES_MD)
        for local_id, nome, x, y, largura, altura in PONTOS_MAPA_HIGHBRIDGE_MD:
            $ area_padrao = (x, y, largura, altura)
            button:
                area (MD_MAPA_EVENING_PONTOS_INGLES_MD.get(local_id, area_padrao) if mapa_evening_ingles else area_padrao)
                padding (0, 0)
                background Solid("#00000000")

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
