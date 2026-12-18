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
    "quarto_escravo": 1,
}

# Obras em andamento:
# { "comodo": {"nivel": 2, "fim": 3000} }

default obras_reforma = {}


init python:

    # IMAGENS REAIS DO PROJETO

    CENARIOS_REFORMA = {

        "salao": [
            "images/backgrounds/hall/salao_principal_nivel_1_abandonado_resultado.webp",
            "images/backgrounds/hall/salao_principal_nivel_2_reforma_resultado.webp",
            "images/backgrounds/hall/salao_principal_nivel_3_completo_resultado.webp",
        ],

        "escritorio": [
            "images/backgrounds/office/escritorio_nivel_1_abandonado_resultado.webp",
            "images/backgrounds/office/escritorio_nivel_2_reforma_resultado.webp",
            "images/backgrounds/office/escritorio_nivel_3_completo_resultado.webp",
        ],

        "armazem": [
            "images/backgrounds/warehouse/armazem_nivel_1_abandonado_resultado.webp",
            "images/backgrounds/warehouse/armazem_nivel_2_reforma_resultado.webp",
            "images/backgrounds/warehouse/armazem_nivel_3_completo_resultado.webp",
        ],

        "cozinha": [
            "images/backgrounds/cozinha nv 1_resultado.webp",
            "images/backgrounds/cozinha nv 2_resultado.webp",
            "images/backgrounds/cozinha nv 3_resultado.webp",
        ],

        "master_room": [
            "images/backgrounds/master/master_room nv 1_resultado.webp",
            "images/backgrounds/master/master_room nv 2_resultado.webp",
            "images/backgrounds/master/master_room nv 3_resultado.webp",
        ],

        "hospedes": [
            "images/backgrounds/hospede/quarto_de_hospedes_nivel_1_abandonado_resultado.webp",
            "images/backgrounds/hospede/quarto_de_hospedes_nivel_2_reforma_resultado.webp",
            "images/backgrounds/hospede/quarto_de_hospedes_nivel_3_completo_resultado.webp",
        ],

        "alquimia": [
            "images/backgrounds/alquimia/alquimia_01_abandonada_resultado.webp",
            "images/backgrounds/alquimia/alquimia_02_reforma_resultado.webp",
            "images/backgrounds/alquimia/alquimia_03_completa_resultado.webp",
        ],

        "ferreiro": [
            "images/backgrounds/ferreiro/ferreiro_nivel_1_abandonado_resultado.webp",
            "images/backgrounds/ferreiro/ferreiro_nivel_2_reforma_resultado.webp",
            "images/backgrounds/ferreiro/ferreiro_nivel_3_completo_resultado.webp",
        ],

        "corredor_superior": [
            "images/backgrounds/corredor/corredor_nivel_1_resultado.webp",
            "images/backgrounds/corredor/corredor_nivel_2_resultado.webp",
            "images/backgrounds/corredor/corredor_nivel_3_resultado.webp",
        ],

        "banheiro": [
            "images/backgrounds/banheiro/banheiro_nivel_1_resultado.webp",
            "images/backgrounds/banheiro/banheiro_nivel_2_resultado.webp",
            "images/backgrounds/banheiro/banheiro_nivel_3_resultado.webp",
        ],
        "sala_refeicao": [
            "images/backgrounds/salao_refeicao/salao_refeicao_nivel_1_abandonado_resultado.webp",
            "images/backgrounds/salao_refeicao/salao_refeicao_nivel_2_reforma_resultado.webp",
            "images/backgrounds/salao_refeicao/salao_refeicao_nivel_3_completo_resultado.webp",
        ],
        "destilaria": [
            "images/backgrounds/destilaria/destilaria_nivel_2_resultado.webp",

            "images/backgrounds/destilaria/destilaria_nivel_3_resultado.webp",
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
        ("quarto_escravo", "Quartos do Subsolo"),
    ]

    # TEMPO DE CONSTRUCAO EM DIAS
    # Coloque 0 para reformas instantaneas.

    DIAS_REFORMA = {
        2: 1,
        3: 2,
    }

    # CUSTOS CONFIGURAVEIS
    CUSTOS_REFORMA = {
        2: 10000,
        3: 20000,
    }

    CUSTOS_REFORMA_QUARTOS_SUBSOLO_MD = {
        2: 50000,
        3: 80000,
    }

    def reforma_local_disponivel_md(comodo):
        return (comodo in CENARIOS_REFORMA
                or (comodo == "quarto_escravo" and negocio_ativo_md("escravos")))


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


    def variante_cenario_por_horario_md(comodo, nivel, imagem_original, periodo=None):
        """Seleciona a arte por hora, com fallback seguro para a original."""
        periodo = periodo or periodo_cenario_mansao_md()
        candidatos = []

        # Primeiro tenta a convencao usada nas novas artes enviadas.
        padrao = PADROES_CENARIOS_HORARIO_MD.get(comodo)
        if padrao:
            pasta = imagem_original.rsplit("/", 1)[0]
            candidatos.append(
                pasta + "/" + padrao.format(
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
        if comodo == "subsolo" and (not md_vespera_trabalhando_md() or md_vespera_dialogo_aberto_md()):
            return MD_VESPERA_CORREDOR_VAZIO_MD
        if comodo == "hospedes":
            if quarto_hospede_atual_md == "vespera" and negocio_ativo_md("escravos"):
                return MD_VESPERA_FUNDOS_QUARTO_MD[md_vespera_turno_md()]
            if quarto_hospede_atual_md in md_monstros_moradoras_md:
                return md_monstra_quarto_md(quarto_hospede_atual_md)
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
                __("{} reforma(s) concluida(s)!").format(
                    len(concluidas)
                )
            )

            renpy.restart_interaction()


    def iniciar_reforma(comodo):

        comodo = normalizar_comodo_reforma(comodo)

        concluir_reformas()

        if not reforma_local_disponivel_md(comodo):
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
                __("Reforma bloqueada: reputacao da familia {} nivel {} necessaria (atual: {}).").format(
                    reputacao_nome_familia_md(),
                    proximo_nivel,
                    reputacao_nivel_familia_md()
                )
            )
            return

        custo = md_reforma_custo_md(proximo_nivel, comodo)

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
            if reforma_local_disponivel_md(comodo)
        ]
        candidatos = [
            comodo for comodo in locais
            if nivel_atual_reforma(comodo) == nivel_alvo - 1
        ]
        custo_total = sum(md_reforma_custo_md(nivel_alvo, comodo) for comodo in candidatos)

        motivo = ""
        if any(comodo in obras_reforma for comodo in locais):
            motivo = "Aguarde a conclusao das obras em andamento."
        elif nivel_alvo == 3 and any(
                nivel_atual_reforma(comodo) < 2 for comodo in locais):
            motivo = "Conclua o nivel 2 de todos os locais primeiro."
        elif not candidatos:
            motivo = "Todos os locais ja atingiram este nivel."
        elif not reputacao_atende_reforma_md(nivel_alvo):
            motivo = __("Reputacao familiar nivel {} necessaria.").format(nivel_alvo)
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
                __("Reforma geral iniciada: {} locais para o nivel {}.").format(
                    len(locais), nivel_alvo
                )
            )

        renpy.restart_interaction()
        return True

    # ==========================================
# PAINEL DE REFORMAS
# ==========================================

# The gameplay rules remain in the functions above.
screen painel_reformas_mansao():
    modal True
    zorder 200
    default local_escolhido = "salao"
    default previa = MDReformasPreviaMD()
    $ nivel = nivel_atual_reforma(local_escolhido)
    $ obra = obras_reforma.get(local_escolhido)
    $ proximo = min(3, nivel + 1)
    $ custo = md_reforma_custo_md(proximo, local_escolhido) if nivel < 3 else 0
    $ reputacao_atual = reputacao_nivel_familia_md()
    $ rep_ok = reputacao_atende_reforma_md(proximo)
    $ saldo_ok = ouro >= custo
    $ pode_reformar = nivel < 3 and not obra and rep_ok and saldo_ok and reforma_local_disponivel_md(local_escolhido)
    $ dados_linhas = md_reformas_linhas_ui_md(local_escolhido)
    $ resumo_n2 = resumo_reforma_geral_md(2)
    $ resumo_n3 = resumo_reforma_geral_md(3)

    if obras_reforma:
        timer 0.5 repeat True action Function(concluir_reformas)

    add "images/ui/menu/reformas/painel.svg":
        xysize (1920, 1080)

    text reputacao_texto_md("REFORMAS DA MANSÃO VALERIUS", "VALERIUS MANOR RENOVATIONS"):
        xalign 0.5
        ypos 33
        size 54
        bold True
        color "#FFE4A1"
        outlines [(2, "#6B300E", 0, 2)]

    text reputacao_texto_md("Selecione um ambiente para restaurar.", "Select a room to restore."):
        xalign 0.5
        ypos 103
        size 30
        color "#FFF0D3"

    text reputacao_progresso_texto_md():
        xalign 0.5
        ypos 158
        size 27
        color "#FFE2A0"

    # Every row has its own selectable hitbox and a dynamic level.
    for i, (chave, nome) in enumerate(LOCAIS_REFORMA):
        $ nv = nivel_atual_reforma(chave)
        $ selecionado = chave == local_escolhido
        $ icone = "hospedes" if chave == "quarto_escravo" else chave
        button:
            xpos 75
            ypos (227 + i * 51)
            xysize (520, 48)
            background Frame("images/ui/menu/reformas/linha_ativa.svg" if selecionado else "images/ui/menu/reformas/linha.svg", 20, 16)
            action [SetScreenVariable("local_escolhido", chave), Function(previa.selecionar, chave)]
            fixed:
                xysize (520, 48)
                add ("images/ui/menu/reformas/icone_" + icone + ".svg"):
                    xpos 15
                    yalign 0.5
                    xysize (37, 37)
                text md_reformas_nome_ui_md(chave):
                    xpos 65
                    yalign 0.5
                    size 24
                    color "#FFF1D0"
                text "{}/3".format(nv):
                    xpos 470
                    xanchor 1.0
                    yalign 0.5
                    size 23
                    color ("#92D28C" if nv == 3 else "#E9C477")
                if selecionado:
                    text "›":
                        xpos 495
                        yalign 0.5
                        size 35
                        color "#FFDA78"

    text reputacao_texto_md("Nível atual: {}/3", "Current level: {}/3").format(nivel):
        xpos 737
        ypos 224
        size 38
        bold True
        color "#FFE0A0"
        outlines [(1, "#42141A", 0, 1)]

    # Preview uses the real background for this room, level and time.
    add previa:
        xpos 746
        ypos 282
        xysize (794, 307)

    # Three stages, displayed without changing the actual room level.
    for etapa in range(3):
        add Solid("#7FD64F" if etapa < nivel else "#402B29"):
            xpos 679
            ypos (695 - etapa * 174)
            xysize (14, 165)

    for i, linha in enumerate(dados_linhas):
        text linha[0]:
            xpos 790
            ypos (608 + i * 43)
            yanchor 0.0
            xmaximum 758
            size 23
            color linha[1]
            outlines [(1, "#2D080C", 0, 1)]

    textbutton (reputacao_texto_md("REFORMA CONCLUÍDA", "FULLY RESTORED") if nivel >= 3 else (reputacao_texto_md("OBRA EM ANDAMENTO", "RENOVATION IN PROGRESS") if obra else reputacao_texto_md("Iniciar reforma - Nível {}", "Start renovation - Level {}").format(proximo))):
        xpos 779
        ypos 874
        xysize (725, 66)
        background Frame("images/ui/menu/reformas/botao.svg", 34, 22)
        insensitive_background Frame("images/ui/menu/reformas/botao_bloqueado.svg", 34, 22)
        text_color "#FFF0C1"
        text_insensitive_color "#C7AA7E"
        text_size 30
        text_xalign 0.5
        text_yalign 0.5
        sensitive pode_reformar
        action Function(iniciar_reforma, local_escolhido)

    for alvo, resumo, px in [(2, resumo_n2, 330), (3, resumo_n3, 970)]:
        textbutton reputacao_texto_md("REFORMAR TODOS - NÍVEL {}", "RENOVATE ALL - LEVEL {}").format(alvo):
            xpos px
            ypos 951
            xysize (620, 64)
            background Frame("images/ui/menu/reformas/botao.svg", 34, 22)
            insensitive_background Frame("images/ui/menu/reformas/botao_bloqueado.svg", 34, 22)
            text_color "#FFE9B0"
            text_insensitive_color "#C7AA7E"
            text_size 27
            text_xalign 0.5
            text_yalign 0.5
            sensitive resumo["pode"]
            action Function(iniciar_reforma_geral_md, alvo)
            tooltip md_reformas_lote_dica_ui_md(alvo, resumo)
        text reputacao_texto_md("{} locais | {} ouro", "{} rooms | {} gold").format(len(resumo["locais"]), formatar_ouro(resumo["custo"])):
            xpos (px + 310)
            xanchor 0.5
            ypos 1017
            size 19
            color "#E9C477"

    textbutton reputacao_texto_md("Voltar", "Back"):
        xpos 1640
        ypos 968
        xysize (210, 55)
        background Frame("images/ui/menu/reformas/botao.svg", 34, 22)
        text_color "#FFE9B0"
        text_size 25
        text_xalign 0.5
        text_yalign 0.5
        action Hide("painel_reformas_mansao")

    # Keep the previous wait and developer controls accessible.
    textbutton reputacao_texto_md("Aguardar 1 dia", "Wait 1 day"):
        xpos 72
        ypos 905
        xysize (245, 44)
        text_size 20
        text_color "#F4D9A0"
        action [Function(avancar_tempo, 1440), Function(concluir_reformas)]
    if config.developer:
        textbutton "+20.000":
            xpos 72
            ypos 955
            text_size 20
            text_color "#92D28C"
            action Function(ganhar_ouro, 20000)
        textbutton "+1 Rep":
            xpos 190
            ypos 955
            text_size 20
            text_color "#92D28C"
            action Function(reputacao_adicionar_nivel_md, 1)

    $ dica = GetTooltip()
    if dica:
        frame:
            xpos 1350
            ypos 120
            xmaximum 520
            background Solid("#241014F5")
            padding (15, 10)
            text dica:
                size 20
                color "#FFE9B0"

    key "K_ESCAPE" action Hide("painel_reformas_mansao")
    key "game_menu" action Hide("painel_reformas_mansao")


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