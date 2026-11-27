# ==========================================
# MEDIEVAL DOMINION
# SISTEMA DE REFORMAS DA MANSAO
# ==========================================

# PROGRESSO DE CADA COMODO
# Nivel 1 = abandonado
# Nivel 2 = reforma
# Nivel 3 = completo

default niveis_reforma = {
    "salao": 1,
    "escritorio": 1,
    "armazem": 1,
    "cozinha": 1,
    "master_room": 1,
    "hospedes": 1,
    "alquimia": 1,
    "ferreiro": 1,
    "corredor_superior": 1,
    "banheiro": 1,
    "destilaria": 2,
    "sala_refeicao": 1,
}

# Obras em andamento:
# { "comodo": {"nivel": 2, "fim": 3000} }

default obras_reforma = {}


init python:

    # IMAGENS REAIS DO PROJETO

    CENARIOS_REFORMA = {

        "salao": [
            "images/backgrounds/salao_principal_nivel_1_abandonado_resultado.webp",
            "images/backgrounds/salao_principal_nivel_2_reforma_resultado.webp",
            "images/backgrounds/salao_principal_nivel_3_completo_resultado.webp",
        ],

        "escritorio": [
            "images/backgrounds/escritorio_nivel_1_abandonado_resultado.webp",
            "images/backgrounds/escritorio_nivel_2_reforma_resultado.webp",
            "images/backgrounds/escritorio_nivel_3_completo_resultado.webp",
        ],

        "armazem": [
            "images/backgrounds/armazem_nivel_1_abandonado_resultado.webp",
            "images/backgrounds/armazem_nivel_2_reforma_resultado.webp",
            "images/backgrounds/armazem_nivel_3_completo_resultado.webp",
        ],

        "cozinha": [
            "images/backgrounds/cozinha nv 1_resultado.webp",
            "images/backgrounds/cozinha nv 2_resultado.webp",
            "images/backgrounds/cozinha nv 3_resultado.webp",
        ],

        "master_room": [
            "images/backgrounds/master_room nv 1_resultado.webp",
            "images/backgrounds/master_room nv 2_resultado.webp",
            "images/backgrounds/master_room nv 3_resultado.webp",
        ],

        "hospedes": [
            "images/backgrounds/quarto_de_hospedes_nivel_1_abandonado_resultado.webp",
            "images/backgrounds/quarto_de_hospedes_nivel_2_reforma_resultado.webp",
            "images/backgrounds/quarto_de_hospedes_nivel_3_completo_resultado.webp",
        ],

        "alquimia": [
            "images/backgrounds/alquimia_01_abandonada_resultado.webp",
            "images/backgrounds/alquimia_02_reforma_resultado.webp",
            "images/backgrounds/alquimia_03_completa_resultado.webp",
        ],

        "ferreiro": [
            "images/backgrounds/ferreiro_nivel_1_abandonado_resultado.webp",
            "images/backgrounds/ferreiro_nivel_2_reforma_resultado.webp",
            "images/backgrounds/ferreiro_nivel_3_completo_resultado.webp",
        ],

        "corredor_superior": [
            "images/backgrounds/corredor_nivel_1_resultado.webp",
            "images/backgrounds/corredor_nivel_2_resultado.webp",
            "images/backgrounds/corredor_nivel_3_resultado.webp",
        ],

        "banheiro": [
            "images/backgrounds/banheiro_nivel_1_resultado.webp",
            "images/backgrounds/banheiro_nivel_2_resultado.webp",
            "images/backgrounds/banheiro_nivel_3_resultado.webp",
        ],
        "sala_refeicao": [
            "images/backgrounds/salao_refeicao_nivel_1_abandonado_resultado.webp",
            "images/backgrounds/salao_refeicao_nivel_2_reforma_resultado.webp",
            "images/backgrounds/salao_refeicao_nivel_3_completo_resultado.webp",
        ],
        "destilaria": [
            "images/backgrounds/destilaria_nivel_2_resultado.webp",

            "images/backgrounds/destilaria_nivel_3_resultado.webp",
        ],
    }

    # LOCAIS EXIBIDOS NO MENU

    LOCAIS_REFORMA = [
        ("salao", "Salao Principal"),
        ("escritorio", "Escritorio"),
        ("armazem", "Armazem"),
        ("cozinha", "Cozinha"),
        ("master_room", "Master Room"),
        ("hospedes", "Quarto de Hospedes"),
        ("alquimia", "Alquimia"),
        ("ferreiro", "Forja"),
        ("corredor_superior", "Corredor Superior"),
        ("banheiro", "Banheiro"),
        ("destilaria", "Destilaria"),
        ("sala_refeicao", "Sala de Refeição"),
    ]

    # TEMPO DE CONSTRUCAO EM DIAS
    # Coloque 0 para reformas instantaneas.

    DIAS_REFORMA = {
        2: 1,
        3: 2,
    }

    # CUSTOS CONFIGURAVEIS
    # Zero por enquanto para facilitar os testes.

    CUSTOS_REFORMA = {
        2: 10000,
        3: 20000,
    }


    def normalizar_comodo_reforma(comodo):

        # O destino legado usa o mesmo quarto principal.
        if comodo == "andar_superior":
            return "master_room"

        return comodo


    def nivel_atual_reforma(comodo):

        comodo = normalizar_comodo_reforma(comodo)

        nivel = niveis_reforma.get(comodo, 1)

        if comodo == "destilaria":
            return max(2, nivel)

        return nivel


    
    # Os novos arquivos usam diferentes convencoes de nomes.
    # O modelo abaixo permite conservar as imagens originais de
    # cada nivel e usar automaticamente a variacao por horario.
    #
    # Periodos:
    #   06:00 - 11:59 = manha (original, salvo variantes _manha)
    #   12:00 - 16:59 = tarde
    #   17:00 - 18:59 = evening
    #   19:00 - 05:59 = noite
    PADROES_CENARIOS_HORARIO_MD = {
        "salao": "salao_principal_nivel_{nivel}_{periodo}_resultado.webp",
        "escritorio": "escritorio_nivel_{nivel}_{periodo}_resultado.webp",
        "cozinha": "cozinha_nv{nivel}_{periodo}_resultado.webp",
        "master_room": "master_room_nivel_{nivel}_{periodo}_resultado.webp",
        "hospedes": "quarto_hospedes_nivel_{nivel}_{periodo}_resultado.webp",
        "ferreiro": "ferreiro_nivel_{nivel}_{periodo}_resultado.webp",
        "corredor_superior": "corredor_nivel_{nivel}_{periodo}_resultado.webp",
        "banheiro": "banheiro_nivel_{nivel}_{periodo}_resultado.webp",
        "destilaria": "destilaria_nivel_{nivel}_{periodo}_resultado.webp",
    }


    def periodo_cenario_mansao_md():
        """Retorna o sufixo correspondente ao horario atual do jogo."""
        hora = renpy.store.hora_atual
        if 6 <= hora < 12:
            return "manha"
        if 12 <= hora < 17:
            return "tarde"
        if 17 <= hora < 19:
            return "evening"
        return "noite"


    def variante_cenario_por_horario_md(comodo, nivel, imagem_original):
        """Seleciona a arte por hora, com fallback seguro para a original."""
        periodo = periodo_cenario_mansao_md()
        candidatos = []

        # Primeiro tenta a convencao usada nas novas artes enviadas.
        padrao = PADROES_CENARIOS_HORARIO_MD.get(comodo)
        if padrao:
            candidatos.append(
                "images/backgrounds/" + padrao.format(
                    nivel=nivel, periodo=periodo
                )
            )

        # Algumas areas (Alquimia e Armazem) mantem o nome original
        # e acrescentam somente o sufixo de horario.
        if imagem_original.lower().endswith("_resultado.webp"):
            candidatos.append(
                imagem_original[:-len("_resultado.webp")] + "_" + periodo + "_resultado.webp"
            )

        # Compatibilidade com nomes alternativos para fim da tarde.
        if periodo == "evening":
            candidatos += [
                nome[:-len("_evening_resultado.webp")] + "_fim_da_tarde_resultado.webp"
                for nome in candidatos
                if nome.endswith("_evening_resultado.webp")
            ]

        for candidato in candidatos:
            if renpy.loadable(candidato):
                return candidato

        # Ex.: Sala de Refeicao ainda nao tem artes por horario.
        return imagem_original


    def imagem_cenario_mansao(comodo):
        """Retorna a imagem do comodo pelo nivel de reforma e horario."""
        comodo_reforma = normalizar_comodo_reforma(comodo)

        # Mundo aberto e estabelecimentos comerciais nao usam reformas.
        # Todos acompanham o periodo do dia sem alterar a HUD principal.
        if comodo_reforma in ARQUIVOS_OPEN_WORLD_MD:
            return imagem_open_world_md(comodo_reforma)

        if comodo_reforma in CENARIOS_REFORMA:
            nivel = nivel_atual_reforma(comodo_reforma)

            # Destilaria inicia na reforma de nivel 2.
            if comodo_reforma == "destilaria":
                imagem_original = CENARIOS_REFORMA[comodo_reforma][nivel - 2]
            else:
                imagem_original = CENARIOS_REFORMA[comodo_reforma][nivel - 1]

            return variante_cenario_por_horario_md(
                comodo_reforma, nivel, imagem_original
            )

        # Mapa de artes da exploracao profunda (quatro niveis).
        # A entrada continua usando o sistema open world ja existente.
        # "mina_fundo" e um alias legado para o segundo nivel.
        cenarios_profundos_md = {
            "floresta_fundo": "floresta_fundo",
            "floresta_fundo_deep": "floresta_fundo_deep",
            "floresta_fundo_abyss": "floresta_fundo_abyss",
            "mina_fundo": "mina_deeper_2",
            "mina_deeper_2": "mina_deeper_2",
            "mina_more_deeper_3": "mina_more_deeper_3",
            "mina_abyss_4": "mina_abyss_4",
        }

        if comodo_reforma in cenarios_profundos_md:
            nome = cenarios_profundos_md[comodo_reforma]
            periodo = periodo_cenario_mansao_md()
            # As artes de exploracao podem ficar na pasta exterior
            # (caso da mina) ou diretamente em backgrounds.
            # Primeiro tenta a versao do horario, depois a imagem base.
            for candidato in (
                "images/backgrounds/exterior/{}_{}_resultado.webp".format(nome, periodo),
                "images/backgrounds/exterior/{}_resultado.webp".format(nome),
                "images/backgrounds/{}_{}_resultado.webp".format(nome, periodo),
                "images/backgrounds/{}_resultado.webp".format(nome),
            ):
                if renpy.loadable(candidato):
                    return candidato

            # A imagem da entrada evita KeyError e arquivo ausente,
            # sem interferir em coleta, horario e HUD.
            return imagem_open_world_md(
                "mina" if comodo_reforma.startswith("mina") else "floresta"
            )

        # Cenarios sem etapas de reforma permanecem como estavam.
        return CENARIOS_MANSAO[comodo]

    def minuto_total_jogo():

        return (
            (dia_atual - 1) * 1440
            + hora_atual * 60
            + minuto_atual
        )


    def prazo_obra_formatado(comodo):

        obra = obras_reforma.get(comodo)

        if obra is None:
            return ""

        fim = obra["fim"]

        dia = fim // 1440 + 1
        hora = (fim % 1440) // 60
        minuto = fim % 60

        return "{} - {:02d}:{:02d}".format(
            calendario_data_texto_md(dia), hora, minuto
        )


    def concluir_reformas():

        concluidas = []
        agora = minuto_total_jogo()

        for comodo, obra in list(obras_reforma.items()):

            if agora >= obra["fim"]:

                niveis_reforma[comodo] = obra["nivel"]

                del obras_reforma[comodo]

                concluidas.append(comodo)

        if concluidas:

            renpy.notify(
                "{} reforma(s) concluida(s)!".format(
                    len(concluidas)
                )
            )

            renpy.restart_interaction()


    def iniciar_reforma(comodo):

        comodo = normalizar_comodo_reforma(comodo)

        concluir_reformas()

        if comodo not in CENARIOS_REFORMA:
            renpy.notify("Local indisponivel.")
            return

        if comodo in obras_reforma:
            renpy.notify("Este local ja possui uma obra.")
            return

        nivel = nivel_atual_reforma(comodo)

        if nivel >= 3:
            renpy.notify("Este local ja esta completo.")
            return

        proximo_nivel = nivel + 1

        # A reputacao da familia Valerius libera o acesso a cada nivel.
        # Verificar ANTES de gastar ouro para evitar qualquer cobranca.
        if not reputacao_atende_reforma_md(proximo_nivel):
            renpy.notify(
                "Reforma bloqueada: reputacao da familia {} nivel {} necessaria (atual: {}).".format(
                    reputacao_nome_familia_md(),
                    proximo_nivel,
                    reputacao_nivel_familia_md()
                )
            )
            return

        custo = md_reforma_custo_md(proximo_nivel)

        # Só inicia a obra se conseguir pagar.
        if not gastar_ouro(custo, "Reforma: " + dict(LOCAIS_REFORMA).get(comodo, comodo)):
            return

        duracao = DIAS_REFORMA[proximo_nivel] * 1440

        obras_reforma[comodo] = {
            "nivel": proximo_nivel,
            "fim": minuto_total_jogo() + duracao,
        }

        # Permite obras instantaneas quando duracao = 0.
        if duracao == 0:
            concluir_reformas()
        else:
            renpy.notify("Reforma iniciada!")

        renpy.restart_interaction()

    def resumo_reforma_geral_md(nivel_alvo):
        """Calcula um lote completo sem alterar o save ou gastar ouro."""
        nivel_alvo = int(nivel_alvo)
        if nivel_alvo not in (2, 3):
            return {"locais": [], "custo": 0, "pode": False,
                    "motivo": "Nivel invalido."}

        locais = [
            comodo for comodo, nome in LOCAIS_REFORMA
            if comodo in CENARIOS_REFORMA
        ]
        candidatos = [
            comodo for comodo in locais
            if nivel_atual_reforma(comodo) == nivel_alvo - 1
        ]
        custo_total = len(candidatos) * md_reforma_custo_md(nivel_alvo)

        motivo = ""
        if any(comodo in obras_reforma for comodo in locais):
            motivo = "Aguarde a conclusao das obras em andamento."
        elif nivel_alvo == 3 and any(
                nivel_atual_reforma(comodo) < 2 for comodo in locais):
            motivo = "Conclua o nivel 2 de todos os locais primeiro."
        elif not candidatos:
            motivo = "Todos os locais ja atingiram este nivel."
        elif not reputacao_atende_reforma_md(nivel_alvo):
            motivo = "Reputacao familiar nivel {} necessaria.".format(nivel_alvo)
        elif renpy.store.ouro < custo_total:
            motivo = "Ouro insuficiente para a reforma geral."

        return {
            "locais": candidatos,
            "custo": custo_total,
            "pode": not bool(motivo),
            "motivo": motivo,
        }


    def iniciar_reforma_geral_md(nivel_alvo):
        """Paga um unico lote e inicia todas as obras ao mesmo tempo."""
        nivel_alvo = int(nivel_alvo)
        concluir_reformas()
        resumo = resumo_reforma_geral_md(nivel_alvo)
        if not resumo["pode"]:
            renpy.notify(resumo["motivo"])
            return False

        locais = resumo["locais"]
        custo = resumo["custo"]

        # Transacao unica: sem obras parcialmente pagas.
        if not gastar_ouro(
                custo, "Reforma geral da Mansao - nivel {}".format(nivel_alvo)):
            return False

        renpy.retain_after_load()
        fim = minuto_total_jogo() + int(DIAS_REFORMA[nivel_alvo]) * 1440
        for comodo in locais:
            obras_reforma[comodo] = {
                "nivel": nivel_alvo,
                "fim": fim,
            }

        if int(DIAS_REFORMA[nivel_alvo]) == 0:
            concluir_reformas()
        else:
            renpy.notify(
                "Reforma geral iniciada: {} locais para o nivel {}.".format(
                    len(locais), nivel_alvo
                )
            )

        renpy.restart_interaction()
        return True

    # ==========================================
# PAINEL DE REFORMAS
# ==========================================

screen painel_reformas_mansao():

    modal True
    zorder 200

    default local_escolhido = "salao"

    add Solid("#000000CC")

    # Verifica obras enquanto o painel estiver aberto.
    if obras_reforma:
        timer 0.5 action Function(concluir_reformas) repeat True

    frame:

        xalign 0.5
        yalign 0.5

        xsize 1480
        ysize 960

        background Solid("#251018F5")
        padding (30, 30)

        vbox:
            spacing 16

            text _("REFORMAS DA MANSAO VALERIUS"):
                size 43
                bold True
                color "#F4D9A0"
                xalign 0.5

            text _("Selecione um ambiente para restaurar."):
                size 25
                color "#FFFFFF"
                xalign 0.5

            text reputacao_progresso_texto_md():
                size 24
                color "#E9C477"
                xalign 0.5

            hbox:
                spacing 25

                # LISTA DOS COMODOS

                viewport:

                    xsize 440
                    ysize 555

                    scrollbars "vertical"
                    mousewheel True
                    draggable True

                    vbox:
                        spacing 8

                        for chave, nome in LOCAIS_REFORMA:

                            $ nivel = nivel_atual_reforma(chave)

                            if chave == "destilaria":
                                $ texto_local = __("{} - Etapa {}/2 (Nível {})").format(nome, nivel - 1, nivel)
                            else:
                                $ texto_local = __("{} - Nível {}/3").format(nome, nivel)

                            textbutton texto_local:
                                xsize 405
                                text_size 23
                                text_color "#F4D9A0"

                                action SetScreenVariable(
                                    "local_escolhido",
                                    chave
                                )

                # DETALHES DO LOCAL

                vbox:
                    spacing 18
                    xsize 800

                    $ nivel = nivel_atual_reforma(local_escolhido)

                    text __("Nivel atual: {}/3").format(nivel):
                        size 32
                        color "#E9C477"

                    # PREVIA DO CENARIO ATUAL

                    add Transform(
                        imagem_cenario_mansao(local_escolhido),
                        xysize=(780, 260),
                        fit="contain"
                    )

                    text reputacao_texto_md("Benefício atual: {}", "Current benefit: {}").format(md_bonus_reforma_texto_md(local_escolhido, nivel)):
                        size 21
                        color "#92D28C"
                        xmaximum 780

                    if nivel < 3:
                        text reputacao_texto_md("Próximo benefício: {}", "Next benefit: {}").format(md_bonus_reforma_texto_md(local_escolhido, nivel + 1)):
                            size 21
                            color "#E9C477"
                            xmaximum 780

                    if local_escolhido in obras_reforma:

                        $ obra = obras_reforma[local_escolhido]

                        text _("REFORMA EM ANDAMENTO"):
                            size 28
                            color "#E9C477"

                        text __("Proximo nivel: {}").format(
                            obra["nivel"]
                        ):
                            size 24

                        text __("Conclusao: {}").format(
                            prazo_obra_formatado(local_escolhido)
                        ):
                            size 24

                    elif nivel >= 3:

                        text _("AMBIENTE COMPLETAMENTE RESTAURADO"):
                            size 26
                            color "#92D28C"

                    else:

                        $ proximo = nivel + 1
                        $ custo = md_reforma_custo_md(proximo)
                        $ dias = DIAS_REFORMA[proximo]
                        $ reputacao_atual = reputacao_nivel_familia_md()
                        $ reputacao_suficiente = reputacao_atende_reforma_md(proximo)
                        $ saldo_suficiente = ouro >= custo

                        text __("Saldo: {} moedas  |  Custo: {} moedas").format(
                            formatar_ouro(ouro), formatar_ouro(custo)
                        ):
                            size 23
                            color "#E9C477"

                        text __("Reputacao Valerius: nivel {}  |  Exigido: nivel {}").format(
                            reputacao_atual, proximo
                        ):
                            size 23
                            color ("#92D28C" if reputacao_suficiente else "#FF9292")

                        if not reputacao_suficiente:
                            text _("Reforma bloqueada: aumente a reputacao familiar."):
                                size 22
                                color "#FF9292"
                        elif not saldo_suficiente:
                            text _("Reforma bloqueada: ouro insuficiente."):
                                size 22
                                color "#FF9292"

                        text __("Duracao: {} dia(s)").format(dias):
                            size 23
                            color "#FFFFFF"

                        textbutton __("Iniciar reforma - Nivel {}").format(proximo):
                            text_size 27
                            text_color "#F4D9A0"
                            sensitive reputacao_suficiente and saldo_suficiente
                            action Function(iniciar_reforma, local_escolhido)

            # Reforma geral: o jogador paga apenas pelos locais que
            # ainda precisam atingir o nivel desejado.
            $ resumo_geral_n2 = resumo_reforma_geral_md(2)
            $ resumo_geral_n3 = resumo_reforma_geral_md(3)

            hbox:
                spacing 45
                xalign 0.5

                for nivel_geral, resumo_geral in (
                    (2, resumo_geral_n2),
                    (3, resumo_geral_n3)
                ):
                    vbox:
                        spacing 4

                        textbutton __("REFORMAR TODOS - NIVEL {}").format(nivel_geral):
                            xalign 0.5
                            text_size 24
                            text_color "#F4D9A0"
                            sensitive resumo_geral["pode"]
                            action Function(iniciar_reforma_geral_md, nivel_geral)
                            tooltip resumo_geral["motivo"] 

                        text "{} local(is)  |  {} moedas".format(
                            len(resumo_geral["locais"]),
                            formatar_ouro(resumo_geral["custo"])
                        ):
                            xalign 0.5
                            size 20
                            color ("#92D28C" if resumo_geral["pode"] else "#E1BB8A")

            hbox:
                spacing 30
                xalign 0.5

                # BOTAO PARA TESTAR A PASSAGEM DO TEMPO

                textbutton "Aguardar 1 dia":
                    text_size 25
                    action [
                        Function(avancar_tempo, 1440),
                        Function(concluir_reformas)
                    ]

                
                # Botoes de desenvolvimento para testar requisitos.
                if config.developer:

                    textbutton "TESTE: +20.000 moedas":
                        text_size 25
                        text_color "#92D28C"
                        action Function(ganhar_ouro, 20000)

                    textbutton "TESTE: +1 reputacao":
                        text_size 25
                        text_color "#92D28C"
                        action Function(reputacao_adicionar_nivel_md, 1)
    

                textbutton __("Voltar ao Escritorio"):
                    text_size 25
                    action Hide("painel_reformas_mansao")

    key "K_ESCAPE" action Hide("painel_reformas_mansao")


# ==========================================
# BARRA DOURADA DE ACESSO NO ESCRITORIO
# ==========================================

screen barra_reformas_escritorio():

    button:

        xpos 35
        ypos 800

        xsize 420
        ysize 90

        background None

        action Show("painel_reformas_mansao")

        fixed:
            xsize 420
            ysize 90

            add Transform(
                "images/ui/hud/painel_viagem.png",
                xysize=(420, 90)
            )

            text "Reformas da Mansao":

                xalign 0.5
                yalign 0.5

                xsize 360
                text_align 0.5

                size 28
                bold True
                color "#F4D9A0"

                outlines [(2, "#29130F", 0, 0)]        