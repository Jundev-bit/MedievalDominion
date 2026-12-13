# ==========================================
# MEDIEVAL DOMINION - NAVEGACAO DA MANSAO
# ==========================================

default comodo_atual = "salao"

init python:

    CENARIOS_MANSAO = {
        "salao": "images/backgrounds/hall/salao_principal_nivel_1_abandonado_resultado.webp",
        "escritorio": "images/backgrounds/office/escritorio_nivel_1_abandonado_resultado.webp",
        "armazem": "images/backgrounds/warehouse/armazem_nivel_1_abandonado_resultado.webp",
        "cozinha": "images/backgrounds/cozinha nv 1_resultado.webp",
        "master_room": "images/backgrounds/master/master_room nv 1_resultado.webp",
        "hospedes": "images/backgrounds/hospede/quarto_de_hospedes_nivel_1_abandonado_resultado.webp",
        "alquimia": "images/backgrounds/alquimia/alquimia_01_abandonada_resultado.webp",
        "ferreiro": "images/backgrounds/ferreiro/ferreiro_nivel_1_abandonado_resultado.webp",
        "andar_superior": "images/backgrounds/master/master_room nv 1_resultado.webp",
        "corredor_superior": "images/backgrounds/corredor/corredor_nivel_1_resultado.webp",
        "banheiro": "images/backgrounds/banheiro/banheiro_nivel_1_resultado.webp",
        "subsolo": "images/backgrounds/corredor/subsolo_resultado.webp",
        "quarto_escravo": "images/backgrounds/quarto_escravo/quarto_escravo_resultado.webp",
        "prisao_escravo": "images/backgrounds/prisao_escravo/prisao_escravo_resultado.webp",
        "sala_torturar": "images/backgrounds/sala_torturar/sala_torturar_resultado.webp",
        "sala_refeicao": "images/backgrounds/salao_refeicao/salao_refeicao_nivel_1_abandonado_resultado.webp",
        "bebida_destilaria": "images/backgrounds/destilaria/destilaria_nivel_2_resultado.webp"
    }


transform md_ampliar_barra_subsolo_md(posicao):
    # Mantém a borda inferior da pilha na posição original.
    ypos (781 + posicao * 66)
    zoom 1.10


screen barra_navegacao(nome, destino, posicao):

    # Verificar se o negocio esta bloqueado
    $ negocio_id = negocio_do_comodo_md(destino)
    $ bloqueado = negocio_id is not None and not negocio_ativo_md(negocio_id)

    button:
        xpos 35
        # Cinco escolhas da Praca devem caber em 1920x1080.
        ypos (600 + posicao * 90 if comodo_atual == "mercado" else 800 + posicao * 65)
        at ([md_ampliar_barra_subsolo_md(posicao)] if comodo_atual == "subsolo" else [])

        xsize 420
        ysize (60 if comodo_atual == "subsolo" else 90)

        background None

        action Function(trocar_comodo_10min, destino)
        tooltip ("Bloqueado - comprar acesso" if bloqueado else nome)

        fixed:
            xsize 420
            ysize (60 if comodo_atual == "subsolo" else 90)

            add Transform(
                "images/ui/hud/painel_viagem.png",
                xysize=(420, 60 if comodo_atual == "subsolo" else 90)
            )

            text __(nome):
                xalign 0.5
                yalign 0.5
                xsize 360
                text_align 0.5
                size 30
                bold True
                color ("#B4A9A3" if bloqueado else "#F4D9A0")
                outlines [(2, "#29130F", 0, 0)]

            if bloqueado:
                add Solid("#00000000") xysize (420, 60 if comodo_atual == "subsolo" else 90)

                fixed:
                    xpos 355
                    ypos 20
                    xysize (48, 48)

                    use cadeado_negocio_md(48)


screen menu_navegacao_mansao():

    zorder 30

    if comodo_atual == "taverna":

        # O HUD principal continua controlado por game/hud.rpy.
        use barra_navegacao("Voltar ao Mapa", "mapa_mundo", 0)

    elif comodo_atual == "mercado":

        # Mercado no mapa abre a Praca (Plaza), central comercial.
        use barra_navegacao("Mercado de Escravos", "mercado_escravos", 0)
        use barra_navegacao("Loja de Poções", "loja_pocoes", 1)
        use barra_navegacao("Ferreiro", "ferreiro_cidade", 2)
        use barra_navegacao("Loja de Mercadorias", "loja_mercadorias", 3)
        use barra_navegacao("Voltar ao Mapa", "mapa_mundo", 4)

    elif comodo_atual in ("mercado_escravos", "loja_pocoes", "ferreiro_cidade", "loja_mercadorias"):

        # Os quatro estabelecimentos retornam diretamente a Praca.
        use barra_navegacao("Voltar à Praça", "mercado", 0)

    elif comodo_atual in (
        "igreja", "coliseu", "casa_aristocrata", "guilda_assassinos",
        "guilda_aventureiros", "quartel_soldados", "floresta", "mina",
    ):

        # Locais independentes de Highbridge: retorno ao mapa.
        use barra_navegacao("Voltar ao Mapa", "mapa_mundo", 0)

    elif comodo_atual == "salao":

        use barra_navegacao("Escritório", "escritorio", 0)
        use barra_navegacao("Armazém", "armazem", 1)
        use barra_navegacao("Cozinha", "cozinha", 2)
        use barra_navegacao("Sala de Refeição", "sala_refeicao", 3)

    elif comodo_atual == "escritorio":

        use barra_reformas_escritorio

        use barra_acao_master(reputacao_texto_md("Trabalhadores", "Workers"), "painel_trabalhadores_md", 1)
        use barra_navegacao(reputacao_texto_md("Voltar ao Salão", "Back to Hall"), "salao", 2)

    elif comodo_atual == "corredor_superior":

        use barra_navegacao("Master Room", "master_room", 0)
        use barra_acao_master("Quarto de Hóspedes", "painel_quartos_hospedes_md", 1)
        use barra_navegacao("Alquimia", "alquimia", 2)
        use barra_navegacao("Banheiro", "banheiro", 3)

    # ACOES DO QUARTO PRINCIPAL
    elif comodo_atual == "master_room":

        use md_botao_tutorial_md
        use barra_acao_master("Dormir", "painel_dormir_master", 0)

        use barra_acao_master("Chamar NPC", "painel_chamar_npc_master", 1)
            
        use barra_navegacao("Voltar ao Corredor","corredor_superior", 2)


    # OUTROS COMODOS DO ANDAR SUPERIOR
    elif comodo_atual == "hospedes" and quarto_hospede_atual_md == "vespera":

        use barra_navegacao(reputacao_texto_md("Voltar ao Subsolo", "Back to the Basement"), "subsolo", 0)

    elif comodo_atual in ("hospedes", "alquimia", "banheiro"):

        use barra_navegacao(
            "Voltar ao Corredor",
            "corredor_superior",
            0
        )

    elif comodo_atual == "armazem":

        use barra_navegacao("Forja", "ferreiro", 0)
        use barra_navegacao("Voltar ao Salão", "salao", 1)
        use barra_navegacao("Cozinha", "cozinha", 2)
        use barra_navegacao("Destilaria", "destilaria", 3)

        # Registro agora acessado pelo livro no canto superior esquerdo.

    elif comodo_atual in ("cozinha"):

        use barra_navegacao("Voltar ao Salão", "salao", 0)
        use barra_navegacao("Armazém", "armazem", 1)
        use barra_navegacao("Sala de Refeição", "sala_refeicao", 2)
    
    elif comodo_atual in ("ferreiro"):

        use barra_navegacao("Voltar ao Salão", "salao", 0)
        use barra_navegacao("Armazém", "armazem", 1)
    
    elif comodo_atual in ("destilaria"):

        use barra_navegacao("Armazém", "armazem", 0)
        
    elif comodo_atual in ("sala_refeicao"):

        use barra_navegacao("Cozinha", "cozinha", 0)
        use barra_navegacao("Voltar ao Salão", "salao", 1)

    elif comodo_atual in ("subsolo"):

        # Quatro botoes, incluindo a gestao da prisao com seu mapa.
        use barra_abrir_quartos_subsolo_md(0)
        use barra_navegacao(reputacao_texto_md("Sala de Tortura", "Torture Room"), "sala_torturar", 1)
        use barra_acao_master(reputacao_texto_md("Aposentos", "Guest rooms"), "painel_quartos_hospedes_md", 2)
        use barra_navegacao(reputacao_texto_md("Voltar ao Salão", "Back to Hall"), "salao", 3)

    elif comodo_atual == "quarto_escravo":

        use barra_navegacao("Voltar ao Subsolo", "subsolo", 0)

    elif comodo_atual == "sala_torturar":

        use barra_acao_master(reputacao_texto_md("Treinamentos", "Training"), "painel_personagens_subsolo_md", 0)

        use barra_navegacao("Voltar ao Subsolo", "subsolo", 1)


# O cadastro de personagens e sincronizado antes de abrir o painel.
screen barra_abrir_quartos_subsolo_md(posicao):
    button:
        xpos 35
        ypos (800 + posicao * 65)
        at ([md_ampliar_barra_subsolo_md(posicao)] if comodo_atual == "subsolo" else [])
        xsize 420
        ysize (60 if comodo_atual == "subsolo" else 90)
        background None
        action Function(subsolo_abrir_quartos_md)
        fixed:
            xsize 420
            ysize (60 if comodo_atual == "subsolo" else 90)
            add Transform("images/ui/hud/painel_viagem.png", xysize=(420, 60 if comodo_atual == "subsolo" else 90))
            text reputacao_texto_md("Quarto do Escravo", "Basement Rooms"):
                xalign 0.5
                yalign 0.5
                xsize 360
                text_align 0.5
                size 30
                bold True
                color "#F4D9A0"
                outlines [(2, "#29130F", 0, 0)]
