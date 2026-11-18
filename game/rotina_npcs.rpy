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
            "tamanho": (400, 780),

            # HORARIO INICIAL, HORARIO FINAL, LOCAL
            # Os limites sao inclusivos; os intervalos sao deslocamentos.
            "horarios": [
                (800, 900, "cozinha"),
                (910, 1100, "salao"),
                (1110, 1400, "armazem"),
                (1410, 1500, "sala_refeicao"),
                (1510, 1700, "corredor_superior"),
                (1710, 1800, "cozinha"),
                (1810, 1900, "banheiro"),
                (1910, 750, "hospedes"),
            ],

            # Posicoes iniciais, ajustaveis por comodo.
            "posicoes": {
                "cozinha": (965, 400),
                "salao": (965, 400),
                "armazem": (965, 400),
                "sala_refeicao": (965, 400),
                "corredor_superior": (965, 400),
                "banheiro": (965, 400),
                "hospedes": (965, 400),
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

            $ posicao = dados_npc["posicoes"].get(comodo_atual, (965, 400))

            imagebutton:

                idle Transform(
                    dados_npc["imagem"],
                    xysize=dados_npc["tamanho"],
                    fit="contain"
                )

                hover Transform(
                    dados_npc["imagem"],
                    xysize=dados_npc["tamanho"],
                    fit="contain"
                )

                xpos posicao[0]
                ypos posicao[1]

                action [
                    SetVariable(
                        dados_npc["variavel_conhecida"],
                        True
                    ),
                    Show(dados_npc["tela_conversa"])
                ]

                tooltip "Conversar com {}".format(dados_npc["nome"])
