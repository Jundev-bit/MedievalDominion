# ==========================================
# MEDIEVAL DOMINION - NAVEGACAO DA MANSAO
# ==========================================

default comodo_atual = "salao"

init python:

    CENARIOS_MANSAO = {
        "salao": "images/backgrounds/salao_principal_nivel_1_abandonado.png",
        "escritorio": "images/backgrounds/escritorio_nivel_1_abandonado.png",
        "armazem": "images/backgrounds/armazem_nivel_1_abandonado.png",
        "cozinha": "images/backgrounds/cozinha nv 1.png",
        "master_room": "images/backgrounds/master_room nv 1.png",
        "hospedes": "images/backgrounds/quarto_de_hospedes_nivel_1_abandonado.png",
        "alquimia": "images/backgrounds/alquimia_01_abandonada.png",
        "ferreiro": "images/backgrounds/ferreiro_nivel_1_abandonado.png",
        "andar_superior": "images/backgrounds/master_room nv 1.png",
        "corredor_superior": "images/backgrounds/corredor_nivel_1.png",
        "banheiro": "images/backgrounds/banheiro_nivel_1.png",
        "subsolo": "images/backgrounds/corredor_under.png",
        "quarto_escravo": "images/backgrounds/quarto_esc.png",
        "prisao_escravo": "images/backgrounds/prisao_esc.png",
        "sala_torturar": "images/backgrounds/sala_tor.png",
        "sala_refeicao": "images/backgrounds/salao_refeicao_nivel_1_abandonado.png",
        "bebida_destilaria": "images/backgrounds/destilaria_nivel_2.png"
    }


screen barra_navegacao(nome, destino, posicao):

    button:
        xpos 35
        ypos (800 + posicao * 65)

        xsize 420
        ysize 90

        background None

        $ negocio_id = negocio_do_comodo_md(destino)
        $ bloqueado = negocio_id is not None and not negocio_ativo_md(negocio_id)

        action Function(trocar_comodo_10min, destino)
        tooltip ("Bloqueado - comprar acesso" if bloqueado else nome)

        fixed:
            xsize 420
            ysize 90

            # Imagem da barra
            add Transform(
                "images/ui/hud/painel_viagem.png",
                xysize=(420, 90)
            )

            # Nome do local centralizado
            text nome:
                xalign 0.5
                yalign 0.5
                xsize 360
                text_align 0.5
                size 30
                bold True
                color ("#B4A9A3" if bloqueado else "#F4D9A0")
                outlines [(2, "#29130F", 0, 0)]

            if bloqueado:
                add Solid("#00000077") xysize (420, 90)
                fixed:
                    xpos 355
                    ypos 20
                    xysize (48, 48)
                    use cadeado_negocio_md(48)


screen menu_navegacao_mansao():

    zorder 30

    if comodo_atual == "salao":

        use barra_navegacao("Escritório", "escritorio", 0)
        use barra_navegacao("Armazém", "armazem", 1)
        use barra_navegacao("Cozinha", "cozinha", 2)
        use barra_navegacao("Sala de Refeição", "sala_refeicao", 3)

    elif comodo_atual == "escritorio":

        use barra_reformas_escritorio

        use barra_acao_master("Dívida", "painel_divida_md", 1)
        use barra_acao_master("Trabalhadores", "painel_trabalhadores_md", 2)
        use barra_navegacao("Voltar ao Salão", "salao", 3)

    elif comodo_atual == "corredor_superior":

        use barra_navegacao("Master Room", "master_room", 0)
        use barra_acao_master("Quarto de Hóspedes", "painel_quartos_hospedes_md", 1)
        use barra_navegacao("Alquimia", "alquimia", 2)
        use barra_navegacao("Banheiro", "banheiro", 3)

    # ACOES DO QUARTO PRINCIPAL
    elif comodo_atual == "master_room":

        use barra_acao_master("Dormir", "painel_dormir_master", 0)

        use barra_acao_master("Chamar NPC", "painel_chamar_npc_master", 1)
            
        use barra_navegacao("Voltar ao Corredor","corredor_superior", 2)


    # OUTROS COMODOS DO ANDAR SUPERIOR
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

        use barra_registro_armazem

    elif comodo_atual in ("cozinha"):

        use barra_navegacao("Voltar ao Salão", "salao", 0)
        use barra_navegacao("Armazém", "armazem", 1)
        use barra_navegacao("Sala de Refeição", "sala_refeicao", 2)
    
    elif comodo_atual in ("ferreiro"):

        use barra_navegacao("Voltar ao Salão", "salao", 0)
    
    elif comodo_atual in ("destilaria"):

        use barra_navegacao("Armazém", "armazem", 0)
    elif comodo_atual in ("sala_refeicao"):

        use barra_navegacao("Cozinha", "cozinha", 0)
        use barra_navegacao("Voltar ao Salão", "salao", 1)

    elif comodo_atual in ("subsolo"):

        use barra_navegacao("Quarto do Escravo", "quarto_escravo", 0)
        use barra_navegacao("Sala de Tortura", "sala_torturar", 1)
        use barra_navegacao("Voltar ao Salão", "salao", 2)

    elif comodo_atual in ("quarto_escravo", "sala_torturar"):

        use barra_navegacao("Voltar ao Subsolo", "subsolo", 0)    

    elif comodo_atual == "sala_torturar":

        use barra_acao_master("Treinamentos", "painel_treinamentos_md", 0)

        use barra_navegacao("Voltar ao Subsolo", "subsolo", 1)    
        

screen barra_registro_armazem():

    button:
        xpos 35
        ypos 940

        xsize 420
        ysize 90

        background None
        action Show("armazem_deposito")

        fixed:
            xsize 420
            ysize 90

            add Transform(
                "images/ui/hud/painel_viagem.png",
                xysize=(420, 90)
            )

            text "Registro do Armazém":
                xalign 0.5
                yalign 0.5
                xsize 360
                text_align 0.5
                size 28
                bold True
                color "#F4D9A0"
                outlines [(2, "#29130F", 0, 0)]