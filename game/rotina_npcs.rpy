# ==========================================
# MEDIEVAL DOMINION - ROTINA GLOBAL DOS NPCS
# ==========================================

init python:

    NPCS_ROTINA_MD = {

        "silas": {

            "nome": "Silas Kaede",
            "imagem": "images/npcs/Silas_normal.png",
            "tela_conversa": "conversa_silas",
            "variavel_conhecida": "silas_conhecida",
            "tamanho": (420, 680),

            # HORARIO INICIAL, HORARIO FINAL, LOCAL
            # Os limites sao inclusivos; os intervalos sao deslocamentos.
            "horarios": [
                (800, 1000, "cozinha"),
                (1010, 1400, "salao"),
                (1410, 1800, "armazem"),
                (1810, 1900, "banheiro"),
                (1910, 750, "hospedes"),
            ],

            "posicoes": {
                "cozinha": (925, 360),
                "salao": (925, 360),
                "armazem": (925, 360),
                "banheiro": (925, 360),
                "hospedes": (925, 360),
            },
        },
    }


    # CONVERTER HORARIO HHMM EM MINUTOS DESDE A MEIA-NOITE
    def npc_horario_minutos_md(horario):

        return (horario // 100) * 60 + horario % 100


    # CONSULTAR LOCAL PROGRAMADO DO NPC
    def npc_local_atual_md(npc_id):

        dados = NPCS_ROTINA_MD.get(npc_id)

        if dados is None:
            return None

        agora = (
            renpy.store.hora_atual * 60
            + renpy.store.minuto_atual
        )

        for inicio, fim, local in dados["horarios"]:

            inicio = npc_horario_minutos_md(inicio)
            fim = npc_horario_minutos_md(fim)

            if inicio <= fim:

                if inicio <= agora <= fim:
                    return local

            else:

                # Periodo que atravessa a meia-noite.
                if agora >= inicio or agora <= fim:
                    return local

        # NPC EM DESLOCAMENTO
        return None


    # VERIFICAR PRESENCA DO NPC NO COMODO OU QUARTO INDIVIDUAL
    def npc_presente_md(npc_id, comodo):

        local = npc_local_atual_md(npc_id)

        if local is None or local != comodo:
            return False

        # MOSTRAR APENAS A MORADORA DO QUARTO
        if comodo == "hospedes":

            return (
                npc_id == renpy.store.quarto_hospede_atual_md
            )

        return True


# ==========================================
# EXIBICAO DOS NPCS NOS CENARIOS
# ==========================================

screen npc_rotina_mansao_md():

    for npc_id, dados_npc in NPCS_ROTINA_MD.items():

        if (
            npc_presente_md(npc_id, comodo_atual)
            and not renpy.get_screen(dados_npc["tela_conversa"])
        ):

            $ posicao = dados_npc["posicoes"].get(comodo_atual, (925, 360))

            imagebutton:

                # Area clicavel invisivel. O sprite aparece na master.
                idle Solid("#00000000", xysize=dados_npc["tamanho"])

                hover Solid("#00000000", xysize=dados_npc["tamanho"])

                xpos posicao[0]
                ypos posicao[1]

                # No banheiro, a interacao possui apenas Sex e Sair.
                # Em outros comodos permanece a conversa habitual do NPC.
                if comodo_atual == "banheiro":
                    action [
                        SetVariable(dados_npc["variavel_conhecida"], True),
                        Show("painel_interacao_banheiro_md", npc_id=npc_id)
                    ]
                else:
                    action [
                        SetVariable(
                            dados_npc["variavel_conhecida"],
                            True
                        ),
                        Show(dados_npc["tela_conversa"])
                    ]

                tooltip "Conversar com {}".format(dados_npc["nome"])
