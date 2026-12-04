# =============================================================
# MEDIEVAL DOMINION - COLETA DE ERVAS NO MAPA DA FLORESTA 
# =============================================================
default md_pontos_ervas = {
    "vermelha": {
        "nome": "Erva Vermelha",
        "item_id": "erva_vermelha",
        "x": 330,
        "y": 610,
        "respawn_em": 0,
        "ativa": True,
    },
    "azul": {
        "nome": "Erva Azul",
        "item_id": "erva_azul",
        "x": 910,
        "y": 500,
        "respawn_em": 0,
        "ativa": True,
    },
    "verde": {
        "nome": "Erva Verde",
        "item_id": "erva_verde",
        "x": 1450,
        "y": 650,
        "respawn_em": 0,
        "ativa": True,
    },
}

# Tempo necessario para o brilho reaparecer.
default md_tempo_respawn_ervas = 120

# Tempo gasto ao colher uma erva. Coloque 0 se nao quiser custo.
default md_tempo_coleta_ervas = 10

init python:
    def md_tempo_total_minutos():

        s = renpy.store

        dia = int(s.dia_atual)
        hora = int(s.hora_atual)
        minuto = int(s.minuto_atual)

        return (dia - 1) * 1440 + hora * 60 + minuto

    def md_atualizar_respawn_ervas():
        """Reativa automaticamente os pontos quando o tempo necessario passou."""
        agora = md_tempo_total_minutos()
        for chave, ponto in renpy.store.md_pontos_ervas.items():
            if (not ponto.get("ativa", True)) and agora >= int(ponto.get("respawn_em", 0)):
                ponto["ativa"] = True
                ponto["respawn_em"] = 0

    def md_ponto_erva_ativo(chave):
        md_atualizar_respawn_ervas()
        ponto = renpy.store.md_pontos_ervas[chave]
        return bool(ponto.get("ativa", True))

    def md_entregar_item_coleta(item_id, quantidade=1):
        """Entrega o item usando o sistema existente do projeto."""
        s = renpy.store

        # Integracao principal com o inventario do projeto.
        if hasattr(s, "adicionar_item"):
            try:
                s.adicionar_item(item_id, quantidade)
                return True
            except Exception:
                pass

        # Fallback simples caso o inventario use um dicionario bruto.
        if hasattr(s, "inventario_quantidades") and isinstance(s.inventario_quantidades, dict):
            atual = int(s.inventario_quantidades.get(item_id, 0))
            s.inventario_quantidades[item_id] = atual + int(quantidade)
            return True

        # Se nao houver integracao, nao perde o clique: apenas notifica.
        renpy.notify("Item coletado, mas a integracao com o inventario precisa ser ajustada.")
        return False

    def md_coletar_erva(chave):
        md_atualizar_respawn_ervas()
        ponto = renpy.store.md_pontos_ervas[chave]

        if not ponto.get("ativa", True):
            renpy.notify("Esse ponto ainda nao reapareceu.")
            renpy.restart_interaction()
            return

        nome = ponto.get("nome", "Erva")
        item_id = ponto.get("item_id", chave)

        # Apenas consome o ponto quando a entrega ao inventario funcionar.
        if not md_entregar_item_coleta(item_id, 1):
            return

        # Some do mapa e agenda o respawn.
        ponto["ativa"] = False
        ponto["respawn_em"] = md_tempo_total_minutos() + int(renpy.store.md_tempo_respawn_ervas)

        # Opcional: consumir tempo ao coletar.
        if int(getattr(renpy.store, "md_tempo_coleta_ervas", 0)) > 0:
            if hasattr(renpy.store, "avancar_tempo"):
                try:
                    renpy.store.avancar_tempo(int(renpy.store.md_tempo_coleta_ervas))
                except Exception:
                    pass

        renpy.notify("Voce coletou 1 {}.".format(nome))
        renpy.restart_interaction()

    def md_debug_respawn_ervas():
        """Forca a atualizacao e pode ser usada em testes."""
        md_atualizar_respawn_ervas()
        renpy.restart_interaction()

screen md_pontos_coleta_floresta():

    zorder 25

    for chave, ponto in md_pontos_ervas.items():

        if md_ponto_erva_ativo(chave):

            button:
                xpos ponto["x"]
                ypos ponto["y"]
                xsize 140
                ysize 140

                background None
                hover_background None

                action Function(md_encontro_acao_erva_md, chave)

                add Movie(
                    play="videos/brilho_estrela_coleta.webm",
                    side_mask=True,
                    loop=True
                ):
                    xsize 280
                    ysize 280
                    fit "contain"
                    xalign 0.5
                    yalign 0.5
                    
#=================================================================================================================================================
# MEDIEVAL DOMINION - MINERACAO
#=================================================================================================================================================
default md_pontos_minerios = {
    "ferro": {
        "nome": "Ferro", "item_id": "ferro",
        "x": 310, "y": 570, "ativa": True, "respawn_em": 0,
    },
    "cobre": {
        "nome": "Cobre", "item_id": "cobre",
        "x": 880, "y": 440, "ativa": True, "respawn_em": 0,
    },
    "bronze": {
        "nome": "Bronze", "item_id": "bronze",
        "x": 1440, "y": 640, "ativa": True, "respawn_em": 0,
    },
}

default md_tempo_respawn_minerios = 120
# 10 minutos por clique, como a coleta de ervas.
default md_tempo_mineracao = 10

init python:
    def md_mina_atualizar_respawn():
        agora = md_tempo_total_minutos()
        for ponto in renpy.store.md_pontos_minerios.values():
            if not ponto["ativa"] and agora >= ponto["respawn_em"]:
                ponto["ativa"] = True
                ponto["respawn_em"] = 0

    def md_mina_coletar(chave):
        md_mina_atualizar_respawn()
        ponto = renpy.store.md_pontos_minerios[chave]
        if not ponto["ativa"]:
            renpy.notify("Este veio ainda nao reapareceu.")
            return

        # Reaproveita a integracao de inventario que ja funcionou na floresta.
        sucesso = md_entregar_item_coleta(ponto["item_id"], 1)
        if not sucesso:
            renpy.notify("Nao foi possivel adicionar o minerio ao inventario.")
            return

        ponto["ativa"] = False
        ponto["respawn_em"] = md_tempo_total_minutos() + renpy.store.md_tempo_respawn_minerios
        if renpy.store.md_tempo_mineracao > 0:
            avancar_tempo(renpy.store.md_tempo_mineracao)
        renpy.notify("Voce minerou 1 {}.".format(ponto["nome"]))
        renpy.restart_interaction()

screen md_pontos_coleta_mina():
    zorder 25
    # Verifica o respawn enquanto o jogador permanece na mina.
    timer 1.0 repeat True action [
        Function(md_mina_atualizar_respawn),
        Function(renpy.restart_interaction)
    ]

    for chave, ponto in md_pontos_minerios.items():
        if ponto["ativa"]:
            button:
                xpos ponto["x"]
                ypos ponto["y"]
                xsize 140
                ysize 140
                background None
                hover_background None
                tooltip __("Minerar 1 {}").format(__(ponto["nome"]))
                action Function(md_encontro_acao_minerio_md, chave)

                add Movie(
                    play="videos/brilho_estrela_coleta.webm",
                    side_mask=True,
                    loop=True
                ):
                    xsize 140
                    ysize 140
                    fit "contain"
                    xalign 0.5
                    yalign 0.5                    






# ==============================================================
# PONTOS VISUAIS NAS AREAS PROFUNDAS (SEM ITENS POR ENQUANTO)
# ==============================================================
# Entradas "floresta" e "mina" continuam com a coleta original.
# Os niveis adicionais mostram tres brilhos clicaveis cada.
# Nao geram itens, nao consomem tempo e nao modificam o inventario.

init python:
    MD_POSICOES_COLETA_PROFUNDA = {
        "floresta_fundo": ((310, 470), (930, 430), (1500, 590)),
        "floresta_fundo_deep": ((380, 550), (1020, 375), (1510, 520)),
        "floresta_fundo_abyss": ((290, 575), (895, 435), (1505, 530)),
        "mina_deeper_2": ((320, 500), (900, 400), (1480, 580)),
        "mina_more_deeper_3": ((360, 570), (975, 400), (1500, 520)),
        "mina_abyss_4": ((325, 520), (890, 370), (1475, 585)),
    }
    # Compatibilidade com saves que ainda usam o nome anterior.
    MD_POSICOES_COLETA_PROFUNDA["mina_fundo"] = MD_POSICOES_COLETA_PROFUNDA["mina_deeper_2"]

    def md_coleta_profunda_pendente_md(local, indice):
        # Sem entrega de itens e sem respawn: apenas feedback visual.
        renpy.notify("Ponto de coleta {}: item ainda nao definido.".format(indice + 1))


screen md_pontos_coleta_profundidade_md(local):
    zorder 25

    # Os tres brilhos de cada nivel profundo agora entregam recursos reais.
    # Cada ponto reaparece apos 120 minutos do tempo do jogo.
    for indice, posicao in enumerate(MD_POSICOES_COLETA_PROFUNDA.get(local, ())):
        if md_ponto_profundo_ativo_md(local, indice):
            button:
                xpos posicao[0]
                ypos posicao[1]
                xsize 140
                ysize 140
                background None
                hover_background None
                action Function(md_encontro_acao_profunda_md, local, indice)
                tooltip "Collect resource (random encounter possible)"

                add Movie(
                    play="videos/brilho_estrela_coleta.webm",
                    side_mask=True,
                    loop=True
                ):
                    xsize 140
                    ysize 140
                    fit "contain"
                    xalign 0.5
                    yalign 0.5
