
# ==========================================
# MEDIEVAL DOMINION - SISTEMA GLOBAL DE QUESTS
# ==========================================

default progresso_quests_mc = {}

init python:

    LIMITE_QUESTS_MC = 5

    # ==========================================
    # CATALOGO GLOBAL DE MISSOES
    # ==========================================

    CATALOGO_QUESTS_MC = {

        "teste_quest": {
            "nome": "Missão de teste",
            "categoria": "Secundária",
            "descricao": "Missão temporária para testar o sistema de quests.",
            "objetivo": "Complete as três etapas de teste.",
            "quantidade": 3,
            "recompensa_ouro": 100,
            "teste": True,
        },
    }

    # ==========================================
    # MISSOES ADICIONAIS PARA TESTE
    # ==========================================

    for numero in range(2, 21):

        CATALOGO_QUESTS_MC["teste_quest_{}".format(numero)] = {
            "nome": "Missão de teste {}".format(numero),
            "categoria": "Secundária",
            "descricao": "Missão temporária para testar a seleção e o limite de missões.",
            "objetivo": "Complete as três etapas de teste.",
            "quantidade": 3,
            "recompensa_ouro": 100,
            "teste": True,
        }

    # ==========================================
    # MISSOES DE RELACIONAMENTO - SILAS
    # ==========================================

    for coracao in range(1, 6):

        CATALOGO_QUESTS_MC["silas_coracao_{}".format(coracao)] = {
            "nome": "Silas - Elo {}".format(coracao),
            "categoria": "Relacionamento",
            "descricao": "Seu relacionamento com Silas está pronto para evoluir. Passe um momento conversando com ela.",
            "objetivo": "Converse com Silas após aceitar a missão.",
            "quantidade": 1,
            "recompensa_ouro": 0,
            "coracao_silas": coracao,
            "teste": False,
        }

    # ==========================================
    # IDENTIFICAR PROXIMA QUEST DE CORACAO
    # ==========================================

    def quest_coracao_silas_id_mc():

        if silas_coracoes >= 5:
            return None

        return "silas_coracao_{}".format(silas_coracoes + 1)


    # ==========================================
    # VALIDAR REQUISITOS DA QUEST
    # ==========================================

    def quest_requisito_coracao_silas_mc(quest_id):

        dados = CATALOGO_QUESTS_MC.get(quest_id, {})

        coracao = dados.get("coracao_silas")

        if coracao is None:
            return True

        return (
            silas_coracoes < 5
            and silas_afinidade >= 100
            and coracao == silas_coracoes + 1
        )


    # ==========================================
    # DISPONIBILIZAR QUEST DE RELACIONAMENTO
    # ==========================================

    def quest_verificar_coracao_silas_mc():

        quest_id = quest_coracao_silas_id_mc()

        if quest_id is None:
            return False

        if not quest_requisito_coracao_silas_mc(quest_id):
            return False

        if quest_estado_mc(quest_id) != "nao_iniciada":
            return False

        return quest_disponibilizar_mc(quest_id)


    # ==========================================
    # CONSULTAR ESTADO DA MISSAO
    # ==========================================

    def quest_estado_mc(quest_id):

        # Repeatable quests keep active and ready progress across days.
        catalogo = CATALOGO_QUESTS_MC.get(quest_id, {})
        if catalogo.get("externa_md"):
            return md_quest_externa_estado_md(quest_id)
        if catalogo.get("missao_diaria_md", False):
            estados_diarios = {
                "disponivel": "nao_iniciada",
                "andamento": "em_andamento",
                "pronta": "pronta_entrega",
                "concluida": "concluida",
            }
            return estados_diarios.get(md_missoes_estado_md(quest_id), "nao_iniciada")

        dados = progresso_quests_mc.get(quest_id, {})
        return dados.get("estado", "nao_iniciada")


    # ==========================================
    # CONSULTAR PROGRESSO
    # ==========================================

    def quest_progresso_atual_mc(quest_id):

        if CATALOGO_QUESTS_MC.get(quest_id, {}).get("externa_md"):
            return md_quest_externa_progresso_md(quest_id)
        if CATALOGO_QUESTS_MC.get(quest_id, {}).get("missao_diaria_md", False):
            if CATALOGO_QUESTS_MC[quest_id].get("npc_missao_md") == "laura":
                return md_missoes_carnes_md(quest_id)
            return 1 if quest_estado_mc(quest_id) in ("pronta_entrega", "concluida") else 0

        dados = progresso_quests_mc.get(quest_id, {})
        return dados.get("progresso", 0)


    # ==========================================
    # LISTAR MISSOES PRESENTES NO DIARIO
    # ==========================================

    def quest_slots_mc():

        # As aceitas aparecem primeiro. Assim o diario de cinco slots
        # nao esconde uma missao ativa por causa de outras disponiveis.
        ativas = []
        disponiveis = []

        for quest_id, dados in CATALOGO_QUESTS_MC.items():
            if dados.get("teste", False) and not config.developer:
                continue

            estado = quest_estado_mc(quest_id)
            if estado in ("em_andamento", "pronta_entrega"):
                ativas.append(quest_id)
            elif estado == "disponivel":
                disponiveis.append(quest_id)

        return ativas + disponiveis[:max(0, LIMITE_QUESTS_MC - len(ativas))]


    # ==========================================
    # CONTAR MISSOES ACEITAS
    # ==========================================

    def quest_total_ativas_mc():

        # Conta todas as missoes aceitas, inclusive as diarias, mesmo
        # quando a lista visual estiver limitada a cinco entradas.
        total = 0
        for quest_id, dados in CATALOGO_QUESTS_MC.items():
            if dados.get("teste", False) and not config.developer:
                continue
            if quest_estado_mc(quest_id) in ("em_andamento", "pronta_entrega"):
                total += 1
        return total


    # ==========================================
    # DISPONIBILIZAR UMA MISSAO
    # ==========================================

    def quest_disponibilizar_mc(quest_id):

        if quest_id not in CATALOGO_QUESTS_MC:
            return False

        dados = CATALOGO_QUESTS_MC[quest_id]

        if dados.get("missao_diaria_md", False) or dados.get("externa_md"):
            return False

        if not quest_requisito_coracao_silas_mc(quest_id):
            return False

        if dados.get("teste", False) and not config.developer:
            return False

        if quest_estado_mc(quest_id) != "nao_iniciada":
            return False

        if len(quest_slots_mc()) >= LIMITE_QUESTS_MC:
            return False

        renpy.retain_after_load()

        progresso_quests_mc[quest_id] = {
            "estado": "disponivel",
            "progresso": 0,
        }

        renpy.restart_interaction()

        return True


    # ==========================================
    # ACEITAR MISSAO
    # ==========================================

    def quest_iniciar_mc(quest_id):

        if quest_id not in CATALOGO_QUESTS_MC:
            return False

        dados = CATALOGO_QUESTS_MC[quest_id]

        if dados.get("missao_diaria_md", False) or dados.get("externa_md"):
            renpy.notify(reputacao_texto_md("Aceite esta missão conversando com o NPC.", "Accept this quest by talking to the NPC."))
            return False

        if not quest_requisito_coracao_silas_mc(quest_id):
            return False

        if dados.get("teste", False) and not config.developer:
            return False

        estado = quest_estado_mc(quest_id)

        if estado not in ("disponivel", "nao_iniciada"):
            return False

        if not md_quest_tem_vaga_md():
            return False

        renpy.retain_after_load()

        progresso_quests_mc[quest_id] = {
            "estado": "em_andamento",
            "progresso": 0,
        }

        renpy.notify(
            "Missão aceita: {}".format(
                CATALOGO_QUESTS_MC[quest_id]["nome"]
            )
        )

        renpy.restart_interaction()

        return True


    # ==========================================
    # AVANCAR PROGRESSO
    # ==========================================

    def quest_avancar_mc(quest_id, quantidade=1):

        if quest_id not in CATALOGO_QUESTS_MC:
            return False

        if quest_estado_mc(quest_id) != "em_andamento":
            return False

        if quantidade <= 0:
            return False

        renpy.retain_after_load()

        objetivo = CATALOGO_QUESTS_MC[quest_id]["quantidade"]

        atual = quest_progresso_atual_mc(quest_id)

        novo_progresso = min(
            atual + quantidade,
            objetivo
        )

        progresso_quests_mc[quest_id]["progresso"] = novo_progresso

        if novo_progresso >= objetivo:

            progresso_quests_mc[quest_id]["estado"] = "pronta_entrega"

            renpy.notify("Objetivo da missão cumprido!")

        renpy.restart_interaction()

        return True


    # ==========================================
    # ENTREGAR MISSAO
    # ==========================================

    def quest_entregar_mc(quest_id):

        if quest_id not in CATALOGO_QUESTS_MC:
            return False

        if CATALOGO_QUESTS_MC[quest_id].get("missao_diaria_md", False) or CATALOGO_QUESTS_MC[quest_id].get("externa_md"):
            renpy.notify(reputacao_texto_md("Volte ao NPC que pediu a missão para receber a recompensa.", "Return to the quest giver to claim your reward."))
            return False

        if quest_estado_mc(quest_id) != "pronta_entrega":
            return False

        if not quest_requisito_coracao_silas_mc(quest_id):
            return False

        renpy.retain_after_load()

        dados = CATALOGO_QUESTS_MC[quest_id]

        recompensa = dados.get("recompensa_ouro", 0)

        coracao_silas = dados.get("coracao_silas")

        # MARCAR MISSAO COMO CONCLUIDA

        progresso_quests_mc[quest_id]["estado"] = "concluida"

        # RECOMPENSA EM OURO

        if recompensa > 0:

            ganhar_ouro(recompensa, "Recompensa de missão")

        # RECOMPENSA DE RELACIONAMENTO

        if coracao_silas is not None:

            renpy.store.silas_coracoes = min(
                5,
                renpy.store.silas_coracoes + 1
            )

            renpy.store.silas_afinidade = 0

            renpy.notify("Silas: +1 coração!")

        else:

            renpy.notify(
                "Missão concluída: {}".format(
                    dados["nome"]
                )
            )

        # VERIFICAR SE EXISTE QUEST AGUARDANDO SLOT

        quest_verificar_coracao_silas_mc()

        renpy.restart_interaction()

        return True


    # ==========================================
    # NOMES DOS ESTADOS
    # ==========================================

    def quest_nome_estado_mc(quest_id):

        nomes = {
            "nao_iniciada": "Não iniciada",
            "disponivel": "Disponível",
            "em_andamento": "Em andamento",
            "pronta_entrega": "Pronta para entrega",
            "concluida": "Concluída",
        }

        return nomes.get(quest_estado_mc(quest_id), "")


    # ==========================================
    # CORES DOS ESTADOS
    # ==========================================

    def quest_cor_estado_mc(quest_id):

        cores = {
            "disponivel": "#E9C477",
            "em_andamento": "#AFCBEE",
            "pronta_entrega": "#92D28C",
            "concluida": "#92D28C",
        }

        return cores.get(
            quest_estado_mc(quest_id),
            "#B0A0A0"
        )


    # ==========================================
    # PREENCHER SLOTS PARA TESTE
    # ==========================================

    def quest_preencher_testes_mc():

        if not config.developer:
            return

        adicionadas = 0

        for quest_id, dados in CATALOGO_QUESTS_MC.items():

            if len(quest_slots_mc()) >= LIMITE_QUESTS_MC:
                break

            if not dados.get("teste", False):
                continue

            if quest_estado_mc(quest_id) != "nao_iniciada":
                continue

            if quest_disponibilizar_mc(quest_id):
                adicionadas += 1

        if adicionadas > 0:

            renpy.notify(
                "{} nova(s) missão(ões) disponível(is)!".format(
                    adicionadas
                )
            )

        else:

            renpy.notify("Nenhuma nova missão disponível.")

        renpy.restart_interaction()


# ==========================================
# ESTILO DOS BOTOES
# ==========================================

style md_quest_button:

    background Solid("#671C22")
    hover_background Solid("#D4A65A")
    insensitive_background Solid("#301922")


style md_quest_button_text:

    size 24

    color "#F4D28A"
    hover_color "#290C17"
    insensitive_color "#917881"

    xalign 0.5
    yalign 0.5

    text_align 0.5


# ==========================================
# TELA PRINCIPAL DO QUEST LOG
# ==========================================

screen quest_log_mc():

    modal True
    zorder 200

    default quest_selecionada = None

    $ lista_quests = quest_slots_mc()

    # FUNDO ESCURECIDO

    add Solid("#000000DD")

    fixed:

        xsize 1600
        ysize 900

        xalign 0.5
        yalign 0.5

        # ==========================================
        # IMAGEM PRINCIPAL
        # ==========================================

        add ("images/ui/menu/quest_menu_EN.png" if _preferences.language == "english" else "images/ui/menu/menu_quest.png"):

            xysize (1600, 900)

        # ==========================================
        # CINCO SLOTS DE MISSOES
        # ==========================================

        for indice in range(LIMITE_QUESTS_MC):

            $ slot_x = 65
            $ slot_y = 290 + indice * 88

            if indice < len(lista_quests):

                $ quest_id = lista_quests[indice]
                $ dados = md_quest_dados_diario_md(quest_id)

                button:

                    xpos slot_x
                    ypos slot_y

                    xsize 470
                    ysize 76

                    padding (15, 8)

                    background Solid("#00000055")
                    hover_background Solid("#D4A65A44")
                    selected_background Solid("#D4A65A55")

                    selected quest_selecionada == quest_id

                    action SetScreenVariable(
                        "quest_selecionada",
                        quest_id
                    )

                    vbox:

                        spacing 5

                        yalign 0.5

                        text __(dados["nome"]):

                            size 25
                            bold True

                            color "#F4D9A0"

                            xmaximum 435

                        text __(quest_nome_estado_mc(quest_id)):

                            size 19

                            color quest_cor_estado_mc(quest_id)

            else:

                # SLOT VAZIO

                add Solid("#00000033"):

                    xpos slot_x
                    ypos slot_y

                    xsize 470
                    ysize 76

                text __("Nenhuma missão"):

                    xpos (slot_x + 235)
                    ypos (slot_y + 38)

                    xanchor 0.5
                    yanchor 0.5

                    size 22

                    color "#B38A83"

        # ==========================================
        # CONTADOR DE MISSOES ACEITAS
        # ==========================================

        text __("Missões aceitas: {}/{}").format(quest_total_ativas_mc(), LIMITE_QUESTS_MC):

            xpos 300
            ypos 746

            xanchor 0.5

            size 22

            color "#F4D9A0"

        # ==========================================
        # DETALHES DA MISSAO SELECIONADA
        # ==========================================

        if quest_selecionada in lista_quests:

            $ quest = md_quest_dados_diario_md(quest_selecionada)

            $ estado = quest_estado_mc(quest_selecionada)

            $ progresso = quest_progresso_atual_mc(quest_selecionada)

            $ quantidade = quest["quantidade"]

            viewport:

                xpos 620
                ypos 292

                xsize 890
                ysize 390

                mousewheel True
                draggable True

                scrollbars "vertical"

                vbox:

                    spacing 15

                    xmaximum 830

                    # NOME DA MISSAO

                    text __(quest["nome"]):

                        size 36
                        bold True

                        color "#671C22"

                    # CATEGORIA

                    text __("Categoria: {}").format(quest["categoria"]):

                        size 22

                        color "#79502D"

                    # ESTADO ATUAL

                    text __(quest_nome_estado_mc(quest_selecionada)):

                        size 22
                        bold True

                        color "#79502D"

                    add Solid("#A47A45"):

                        xsize 800
                        ysize 2

                    # DESCRICAO

                    text __(quest["descricao"]):

                        size 26

                        color "#40261D"

                        xmaximum 800

                    # OBJETIVO

                    text reputacao_texto_md("Objetivo", "Objective"):

                        size 25
                        bold True

                        color "#671C22"

                    text __(quest["objetivo"]):

                        size 24

                        color "#40261D"

                        xmaximum 800

                    # PROGRESSO

                    text __("Progresso: {}/{}").format(progresso, quantidade):

                        size 23

                        color "#40261D"

                    bar:

                        value StaticValue(
                            progresso,
                            max(1, quantidade)
                        )

                        xsize 650
                        ysize 14

                        left_bar Solid("#73964B")
                        right_bar Solid("#A98D66")

                        left_gutter 0
                        right_gutter 0

                        thumb None
                        thumb_shadow None

                    # ==================================
                    # RECOMPENSA DA MISSAO
                    # ==================================

                    if quest.get("coracao_silas") is not None:

                        text __("Recompensa: +1 coração com Silas"):

                            size 25
                            bold True

                            color "#A52D46"

                    elif quest.get("externa_md"):
                        text quest["recompensa_texto_md"]:
                            size 25
                            bold True
                            color "#80551F"

                    elif quest.get("missao_diaria_md", False):

                        text __("Recompensa: {} ouro, +{} afinidade{}").format(
                            formatar_ouro(quest["recompensa_ouro"]),
                            MD_MISSOES_DIARIAS_CATALOGO_MD[quest_selecionada]["afinidade"],
                            ", +1 confianca" if quest_selecionada == "silas_pacote" else ""
                        ):
                            size 25
                            bold True
                            color "#80551F"

                    else:

                        text __("Recompensa: {} moedas de ouro").format(formatar_ouro(quest["recompensa_ouro"])):

                            size 25
                            bold True

                            color "#80551F"

            # ==========================================
            # BOTAO ACEITAR MISSAO
            # ==========================================

            if estado == "disponivel":

                textbutton __("ACEITAR MISSÃO"):

                    xpos 620
                    ypos 705

                    xsize 320
                    ysize 60

                    style "md_quest_button"

                    # Mantenha clicavel para avisar por que nao pode aceitar.
                    action Function(
                        quest_iniciar_mc,
                        quest_selecionada
                    )

            # ==========================================
            # MISSAO EM ANDAMENTO
            # ==========================================

            elif estado == "em_andamento":

                text __("Missão em andamento"):

                    xpos 620
                    ypos 725

                    size 25
                    bold True

                    color "#79502D"

            # ==========================================
            # BOTAO ENTREGAR MISSAO
            # ==========================================

            elif estado == "pronta_entrega" and (quest.get("missao_diaria_md", False) or quest.get("externa_md")):

                text reputacao_texto_md("Volte ao NPC para entregar esta missão.", "Return to the NPC to turn in this quest."):
                    xpos 620
                    ypos 725
                    size 25
                    bold True
                    color "#79502D"

            elif estado == "pronta_entrega":

                textbutton __("ENTREGAR MISSÃO"):

                    xpos 620
                    ypos 705

                    xsize 340
                    ysize 60

                    style "md_quest_button"

                    action [
                        Function(
                            quest_entregar_mc,
                            quest_selecionada
                        ),
                        SetScreenVariable(
                            "quest_selecionada",
                            None
                        )
                    ]

        else:

            # NENHUMA MISSAO SELECIONADA

            text __("Selecione uma missão para consultar seus detalhes."):

                xpos 620
                ypos 320

                xmaximum 850

                size 28

                color "#79502D"

        # Acesso ao registro independente de seis missoes diarias.
        textbutton reputacao_texto_md("MISSÕES REPETÍVEIS", "REPEATABLE QUESTS"):
            xpos 1100
            ypos 780
            text_size 26
            text_color "#79502D"
            action Show("md_missoes_diario_md")

        # ==========================================
        # BOTAO VOLTAR SOBRE A IMAGEM
        # ==========================================

        button:

            xpos 70
            ypos 802

            xsize 235
            ysize 60

            background None
            hover_background Solid("#FFFFFF22")

            action Hide("quest_log_mc")

    # FECHAR COM ESC

    key "K_ESCAPE" action Hide("quest_log_mc")
