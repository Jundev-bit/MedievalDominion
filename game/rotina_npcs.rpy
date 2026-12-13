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
                "salao": (800, 360),
                "armazem": (925, 360),
                "banheiro": (925, 360),
                "hospedes": (925, 360),
            },
        },
    }

    # Áreas da Silas pintada no cenário, em coordenadas 1920 × 1080.
    MD_SILAS_AREAS_CENARIO_MD = {
        "cozinha": {1: (490, 310, 425, 720), 2: (575, 320, 375, 640), 3: (880, 370, 300, 370)},
        "salao": {1: (300, 300, 345, 750), 2: (320, 275, 450, 555), 3: (360, 320, 400, 760)},
        "armazem": {1: (260, 240, 515, 815), 3: (280, 245, 525, 825)},
        "banheiro": {1: (465, 195, 245, 820), 2: (1185, 300, 255, 575), 3: (1330, 285, 305, 640)},
    }
    MD_SILAS_HORARIO_ARTE_MD = {"armazem": "tarde", "banheiro": "evening"}

    def md_silas_arte_cenario_md(comodo, cenario_atual=None):
        """Procura uma arte da reforma atual com Silas durante sua rotina."""
        if not npc_presente_md("silas", comodo) or comodo not in CENARIOS_REFORMA:
            return None
        nivel = nivel_atual_reforma(comodo)
        original = CENARIOS_REFORMA[comodo][nivel - 1]
        candidatos = [cenario_atual or imagem_cenario_mansao(comodo), original]
        periodo = MD_SILAS_HORARIO_ARTE_MD.get(comodo)
        if periodo:
            candidatos.append(variante_cenario_por_horario_md(comodo, nivel, original, periodo))
        for cenario in dict.fromkeys(candidatos):
            base = cenario.rsplit(".", 1)[0] + "_silas"
            for extensao in (".png", ".webp", ".jpg", ".jpeg"):
                arte = base + extensao
                if renpy.loadable(arte):
                    return arte
        return None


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
            $ retangulo = posicao + dados_npc["tamanho"]
            if npc_id == "silas" and md_silas_arte_cenario_md(comodo_atual):
                $ retangulo = MD_SILAS_AREAS_CENARIO_MD.get(comodo_atual, {}).get(nivel_atual_reforma(comodo_atual), retangulo)

            button:
                # A arte ou o retrato ficam na camada master.
                area retangulo
                background None
                hover_background None

                if comodo_atual == "banheiro" and npc_id != "silas":
                    action [
                        SetVariable(dados_npc["variavel_conhecida"], True),
                        Show("painel_interacao_banheiro_md", transition=MD_CONVERSA_TRANSICAO_MD, npc_id=npc_id)
                    ]
                else:
                    action [
                        SetVariable(
                            dados_npc["variavel_conhecida"],
                            True
                        ),
                        Show(dados_npc["tela_conversa"], transition=MD_CONVERSA_TRANSICAO_MD)
                    ]

                tooltip __("Conversar com {}").format(dados_npc["nome"])
