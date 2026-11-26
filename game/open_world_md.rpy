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
            "manha": "world_map_manha.webp",
            "tarde": "world_map_tarde.webp",
            "evening": "world_map_evening.webp",
            "noite": "world_map_noite.webp",
        },
        "taverna": {
            "manha": "taverna_manha.webp",
            "tarde": "taverna_tarde.webp",
            "evening": "taverna_evening.webp",
            "noite": "taverna_noite.webp",
        },
        # O ponto 'Mercado' do mapa abre a Praca (Plaza).
        "mercado": {
            "manha": "Plaza.webp",
            "tarde": "Plaza_tarde.webp",
            "evening": "Plaza_entardecer.webp",
            "noite": "Plaza_noite.webp",
        },
        "igreja": {
            "manha": "igreja_salvacao.webp",
            "tarde": "igreja_salvacao_tarde.webp",
            "evening": "igreja_salvacao_evening.webp",
            "noite": "igreja_salvacao_noite.webp",
        },
        # Estabelecimentos acessiveis pelo menu lateral da Praca.
        "mercado_escravos": {
            "manha": "slave_market.webp",
            "tarde": "slave_market.webp",
            "evening": "slave_market.webp",
            "noite": "slave_market.webp",
        },
        "loja_pocoes": {
            "manha": "loja_pocoes_manha_1920x1080.webp",
            "tarde": "loja_pocoes_tarde_1920x1080.webp",
            "evening": "loja_pocoes_evening_1920x1080.webp",
            "noite": "loja_pocoes_noite_1920x1080.webp",
        },
        "ferreiro_cidade": {
            "manha": "ferreiro_manha.webp",
            "tarde": "ferreiro_tarde.webp",
            "evening": "ferreiro_evening.webp",
            # Ainda nao existe ferreiro_noite.webp no repositorio.
            "noite": "ferreiro_evening.webp",
        },
        "loja_mercadorias": {
            "manha": "loja_mercadorias_gerais_manha_1920x1080.webp",
            "tarde": "loja_mercadorias_gerais_tarde_1920x1080.webp",
            "evening": "loja_mercadorias_gerais_evening_1920x1080.webp",
            "noite": "loja_mercadorias_gerais_noite_1920x1080.webp",
        },
        # Novos cenarios do push "mais cenas" (22/11/2026).
        "coliseu": {
            "manha": "coliseu_manha.webp",
            "tarde": "coliseu_tarde.webp",
            "evening": "coliseu_entardecer.webp",
            "noite": "coliseu_noite.webp",
        },
        "casa_aristocrata": {
            "manha": "Aristocrata_house_manha.webp",
            "tarde": "Aristocrata_house_tarde.webp",
            "evening": "Aristocrata_house_evening.webp",
            "noite": "Aristocrata_house_noite.webp",
        },
        "guilda_assassinos": {
            "manha": "guilda_assassinos_manha.webp",
            "tarde": "guilda_assassinos_tarde.webp",
            "evening": "guilda_assassinos_entardecer.webp",
            "noite": "guilda_assassinos_noite.webp",
        },
        "floresta": {
            "manha": "floresta_manha.webp",
            "tarde": "floresta_tarde.webp",
            "evening": "floresta_evening.webp",
            "noite": "floresta_noite.webp",
        },
        # Ainda existe somente mina.webp: usa a mesma arte em todos os horarios.
        "mina": {
            "manha": "mina.webp",
            "tarde": "mina.webp",
            "evening": "mina.webp",
            "noite": "mina.webp",
        },
    }

    def imagem_open_world_md(local):
        """Resolve a iluminacao de cada cenario exterior."""
        opcoes = ARQUIVOS_OPEN_WORLD_MD.get(local)
        if not opcoes:
            return "images/backgrounds/exterior/world_map_manha.webp"

        periodo = periodo_cenario_mansao_md()

        # Em ingles, utilizar a arte traduzida do mapa quando disponivel.
        if local == "mapa_mundo" and _preferences.language == "english":
            ingles = {
                "manha": "world_map_manha_eng.webp",
                "tarde": "world_map_tarde_eng.webp",
                "noite": "world_map_night_eng.webp",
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

        return "images/backgrounds/exterior/world_map_manha.webp"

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
