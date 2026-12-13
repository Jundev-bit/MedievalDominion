# ==========================================
# MEDIEVAL DOMINION - SISTEMA DE ALQUIMIA
# ==========================================

# BOTAO SOBRE O CALDEIRAO

screen botao_alquimia_md():

    imagebutton:

        xpos 1000
        ypos 610

        xanchor 0.5
        yanchor 0.5

        idle Transform(
            "images/ui/hud/maker_pot.png",
            xysize=(120, 120)
        )

        hover Transform(
            "images/ui/hud/maker_pot.png",
            xysize=(130, 130)
        )

        action Show("painel_alquimia_md")

        tooltip "Criar Poções"


# ==========================================
# MEDIEVAL DOMINION - RECEITAS DE ALQUIMIA
# ==========================================

init python:

    RECEITAS_ALQUIMIA_MD = {
        "pocao_vida": ("erva_vermelha", "erva_verde"),
        "pocao_mana": ("erva_azul", "erva_verde"),
        "pocao_ataque": ("erva_vermelha", "erva_azul"),
        "pocao_defesa": ("erva_verde", "erva_verde"),

        # Receitas temporárias para testar novas raridades.
        "pocao_teste_rara": ("erva_vermelha", "erva_vermelha"),
        "pocao_teste_epica": ("erva_azul", "erva_azul"),
    }


    # LISTAR APENAS OS INGREDIENTES DO ARMAZEM

    def listar_ingredientes_alquimia_md():

        return [
            item_id
            for item_id, dados in ITENS_INVENTARIO.items()
            if dados["categoria"] == "Erva"
            and quantidade_armazem(item_id) > 0
        ]


    # AGRUPAR QUANTIDADES (INCLUSIVE RECEITAS COM ERVAS REPETIDAS)

    def alquimia_quantidades_md(pocao_id):

        ingredientes = {}

        for item_id in RECEITAS_ALQUIMIA_MD.get(pocao_id, ()):
            ingredientes[item_id] = ingredientes.get(item_id, 0) + 1

        return ingredientes


    def alquimia_tem_materiais_md(pocao_id):

        if pocao_id not in RECEITAS_ALQUIMIA_MD:
            return False

        return all(
            quantidade_armazem(item_id) >= quantidade
            for item_id, quantidade in alquimia_quantidades_md(pocao_id).items()
        )


    def alquimia_pode_iniciar_md(pocao_id, selecionados):

        if pocao_id not in RECEITAS_ALQUIMIA_MD or not md_lyra_receita_disponivel_md(pocao_id):
            return False

        if pocao_id not in ITENS_INVENTARIO:
            return False

        if sorted(selecionados) != sorted(RECEITAS_ALQUIMIA_MD[pocao_id]):
            return False

        if not alquimia_tem_materiais_md(pocao_id):
            return False

        return inventario_quantidades.get(pocao_id, 0) < LIMITE_PESSOAL


    def alquimia_remover_selecao_md(selecionados, item_id):

        itens = list(selecionados)

        if item_id in itens:
            itens.remove(item_id)

        return tuple(itens)


    # FABRICAR SOMENTE APOS AS TRES ETAPAS DO QTE

    def alquimia_finalizar_md(pocao_id):

        if pocao_id not in RECEITAS_ALQUIMIA_MD:
            return False

        if pocao_id not in ITENS_INVENTARIO:
            return False

        if inventario_quantidades.get(pocao_id, 0) >= LIMITE_PESSOAL:
            return False

        # ENTREGAR POCAO AO INVENTARIO PESSOAL

        return adicionar_item(pocao_id, 1)


# ==========================================
# MENU PRINCIPAL DE ALQUIMIA
# ==========================================

screen painel_alquimia_md():

    modal True
    zorder 200

    default pocao_selecionada = None
    default ingredientes_selecionados = ()
    default pagina_pocoes_md = 0
    default pagina_ingredientes_md = 0

    $ receita = RECEITAS_ALQUIMIA_MD.get(pocao_selecionada, ())
    $ pode_criar = alquimia_pode_iniciar_md(pocao_selecionada, ingredientes_selecionados)

    # Cinco receitas por pagina: correspondem aos cinco cartoes da arte.
    $ catalogo_pocoes_md = [p for p in RECEITAS_ALQUIMIA_MD if p in ITENS_INVENTARIO and p in IMAGENS_ITENS and md_lyra_receita_disponivel_md(p)]
    $ total_paginas_pocoes_md = max(1, (len(catalogo_pocoes_md) + 4) // 5)
    $ pagina_atual_pocoes_md = min(max(0, pagina_pocoes_md), total_paginas_pocoes_md - 1)
    $ pocoes_da_pagina_md = catalogo_pocoes_md[pagina_atual_pocoes_md * 5:pagina_atual_pocoes_md * 5 + 5]

    # Dez tipos de ingredientes por pagina do inventario compartilhado.
    $ catalogo_ervas_md = listar_ingredientes_alquimia_md()
    $ total_paginas_ervas_md = max(1, (len(catalogo_ervas_md) + 9) // 10)
    $ pagina_atual_ervas_md = min(max(0, pagina_ingredientes_md), total_paginas_ervas_md - 1)
    $ ervas_da_pagina_md = catalogo_ervas_md[pagina_atual_ervas_md * 10:pagina_atual_ervas_md * 10 + 10]

    add Solid("#000000BB")

    add Transform(
        ("images/ui/menu/menu_alquimia_eng.png" if _preferences.language == "english" else "images/ui/menu/menu_alquimia.png"),
        xysize=(1600, 900),
        fit="contain"
    ):

        xalign 0.5
        yalign 0.5


    # Lista alinhada aos cartoes desenhados no menu de alquimia.
    # Nomes compactos evitam transbordar no fundo em ingles.
    vbox:

        xpos (465 if _preferences.language == "english" else 420)
        ypos 212
        spacing 16

        for pocao_id in pocoes_da_pagina_md:

            if pocao_id in ITENS_INVENTARIO and pocao_id in IMAGENS_ITENS:

                # Calcular o texto antes do button: screen properties nao
                # podem vir depois de instrucoes Python dentro do button.
                $ nome_exibido = __(ITENS_INVENTARIO[pocao_id]["nome"])
                $ velocidade_exibida = alquimia_multiplicador_velocidade_md(pocao_id)
                $ bonus_velocidade = int(round((velocidade_exibida - 1.0) * 100))
                $ dica_pocao = nome_exibido + (" (+{}% {})".format(bonus_velocidade, __("velocidade")) if bonus_velocidade > 0 else "")

                button:

                    xsize (318 if _preferences.language == "english" else 375)
                    ysize 71

                    background (Solid("#D9B66A44") if pocao_selecionada == pocao_id else None)
                    hover_background Solid("#D9B66A33")

                    action [
                        SetScreenVariable("pocao_selecionada", pocao_id),
                        SetScreenVariable("ingredientes_selecionados", ())
                    ]

                    tooltip dica_pocao

                    hbox:

                        spacing (7 if _preferences.language == "english" else 12)
                        yalign 0.5

                        add Transform(
                            IMAGENS_ITENS[pocao_id],
                            xysize=((49, 60) if _preferences.language == "english" else (65, 65)),
                            fit="contain"
                        )

                        text (md_nome_receita_alquimia_md(pocao_id, True) if _preferences.language == "english" else __(ITENS_INVENTARIO[pocao_id]["nome"])):

                            yalign 0.5
                            xmaximum (246 if _preferences.language == "english" else 260)
                            size (19 if _preferences.language == "english" else 22)
                            color "#F4D9A0"
                            bold True


    # Seta desenhada abaixo da lista de pocoes: proxima pagina, com retorno ao inicio.
    if total_paginas_pocoes_md > 1:
        button:
            xpos 542
            ypos 651
            xsize 91
            ysize 71
            background None
            hover_background Solid("#FFD70018")
            action SetScreenVariable("pagina_pocoes_md", (pagina_atual_pocoes_md + 1) % total_paginas_pocoes_md)
            tooltip __("Próxima página de poções") + " ({}/{})".format(pagina_atual_pocoes_md + 1, total_paginas_pocoes_md)

    # SLOTS DOS INGREDIENTES

    if pocao_selecionada is not None:

        $ posicoes_ingredientes = ((972, 251), (1369, 251))

        for indice, item_id in enumerate(receita):

            $ preenchido = ingredientes_selecionados.count(item_id) >= receita[:indice + 1].count(item_id)

            button:

                xpos posicoes_ingredientes[indice][0]
                ypos posicoes_ingredientes[indice][1]

                xanchor 0.5
                yanchor 0.5
                xsize 110
                ysize 110

                background None
                hover_background Solid("#FFD70022")

                sensitive preenchido

                action SetScreenVariable(
                    "ingredientes_selecionados",
                    alquimia_remover_selecao_md(ingredientes_selecionados, item_id)
                )

                tooltip __(ITENS_INVENTARIO[item_id]["nome"])

                add Transform(
                    IMAGENS_ITENS[item_id],
                    xysize=(95, 95),
                    fit="contain",
                    alpha=(1.0 if preenchido else 0.25)
                ):

                    xalign 0.5
                    yalign 0.5


        # PREVIA DO RESULTADO NO TERCEIRO SLOT

        add Transform(
            IMAGENS_ITENS[pocao_selecionada],
            xysize=(105, 105),
            fit="contain"
        ):

            xpos 1172
            ypos 470
            xanchor 0.5
            yanchor 0.5


    # INGREDIENTES DO ARMAZEM
    # Manter as coordenadas ajustadas no codigo local.

    hbox:

        xpos 450
        ypos 785
        spacing 16

        for item_id in ervas_da_pagina_md:

            $ disponivel = max(0, quantidade_armazem(item_id) - ingredientes_selecionados.count(item_id))

            button:

                xsize 86
                ysize 86

                background None
                hover_background Solid("#FFD70033")

                sensitive (
                    disponivel > 0
                    and receita.count(item_id) > ingredientes_selecionados.count(item_id)
                )

                action SetScreenVariable(
                    "ingredientes_selecionados",
                    ingredientes_selecionados + (item_id,)
                )

                tooltip __(ITENS_INVENTARIO[item_id]["nome"])

                fixed:

                    xysize (86, 86)

                    add Transform(
                        IMAGENS_ITENS[item_id],
                        xysize=(76, 76),
                        fit="contain",
                        alpha=(1.0 if disponivel > 0 else 0.35)
                    ):

                        xalign 0.5
                        yalign 0.5

                    text str(disponivel):

                        xalign 0.95
                        yalign 0.95

                        size 24
                        bold True
                        color "#FFFFFF"

                        outlines [(2, "#000000", 0, 0)]


    # Setas laterais da barra de inventario (ate 10 materiais por pagina).
    if total_paginas_ervas_md > 1:
        button:
            xpos 356
            ypos 807
            xsize 70
            ysize 95
            background None
            hover_background Solid("#FFD70018")
            action SetScreenVariable("pagina_ingredientes_md", (pagina_atual_ervas_md - 1) % total_paginas_ervas_md)
            tooltip __("Página anterior de ingredientes")

        button:
            xpos 1462
            ypos 807
            xsize 76
            ysize 95
            background None
            hover_background Solid("#FFD70018")
            action SetScreenVariable("pagina_ingredientes_md", (pagina_atual_ervas_md + 1) % total_paginas_ervas_md)
            tooltip __("Próxima página de ingredientes")

    # BOTAO DE CRIAR POCAO

    button:

        xpos 930
        ypos 598

        xsize 480
        ysize 84

        background None
        hover_background Solid("#ffd90000")
        insensitive_background Solid("#00000000")

        sensitive pode_criar

        # O desafio ritmico substitui a antiga sequencia de setas.
        # O proprio inicializador desconta os ingredientes e abre a tela.
        action Function(
            iniciar_osu_alquimia_md,
            pocao_selecionada,
            ingredientes_selecionados
        )

        tooltip __("Criar poção")


    # FECHAR MENU

    textbutton __("Voltar"):

        xpos 1700
        ypos 950

        text_size 30
        text_color "#E9C477"

        action Hide("painel_alquimia_md")

    key "K_ESCAPE" action Hide("painel_alquimia_md")


# O antigo QTE de setas foi substituido pelo desafio de circulos
# definido em game/alquimia_ritmo_md.rpy. Ingredientes e receita
# permanecem gerenciados pelas funcoes acima.


# ==========================================
# MEDIEVAL DOMINION - SISTEMA DE FORJA
# ==========================================

# BOTAO DE ACESSO A FORJA

screen botao_blacksmith_md():

    imagebutton:

        xpos 1140
        ypos 690

        xanchor 0.5
        yanchor 0.5

        idle Transform(
            "images/ui/hud/init_forge.png",
            xysize=(120, 120)
        )

        hover Transform(
            "images/ui/hud/init_forge.png",
            xysize=(130, 130)
        )

        action Show("painel_blacksmith_md")

        tooltip "Forjar Itens"
# ==========================================
# MENU PRINCIPAL DA FORJA
# ==========================================


# ==========================================
# MEDIEVAL DOMINION - RECEITAS DE FORJA
# ==========================================

init python:

    RECEITAS_FORJA_MD = {

        "espada_cobre": ("cobre", "cobre"),

        "espada_ferro": ("ferro", "ferro"),

        "elmo_ferro": ("ferro", "bronze"),

        "peitoral_ferro": ("ferro", "ferro")

    }


    # LISTAR SOMENTE METAIS DO ARMAZEM

    def listar_materiais_forja_md():
        """Lista apenas materiais das receitas desbloqueadas."""
        permitidos = set()
        for projeto_id in md_forja_projetos_disponiveis_md():
            permitidos.update(RECEITAS_FORJA_MD[projeto_id])
        return [
            item_id for item_id, dados in ITENS_INVENTARIO.items()
            if dados["categoria"] == "Material"
            and item_id in permitidos
            and quantidade_armazem(item_id) > 0
        ]


    # CALCULAR QUANTIDADES NECESSARIAS

    def forja_quantidades_md(projeto_id):

        materiais = {}

        for item_id in RECEITAS_FORJA_MD.get(projeto_id, ()):

            materiais[item_id] = (
                materiais.get(item_id, 0) + 1
            )

        return materiais


    # VERIFICAR SE PODE FABRICAR

    def forja_pode_fabricar_md(projeto_id, selecionados):

        if projeto_id not in RECEITAS_FORJA_MD:
            return False

        if projeto_id not in CATALOGO_EQUIPAMENTOS:
            return False

        # A checagem na funcao impede forjar itens bloqueados por saves,
        # consoles, selecoes antigas ou chamadas diretas do minigame.
        if not md_forja_receita_disponivel_md(projeto_id):
            return False

        if sorted(selecionados) != sorted(
            RECEITAS_FORJA_MD[projeto_id]
        ):
            return False

        if inventario_equipamentos.get(projeto_id, 0) >= LIMITE_PESSOAL:
            return False

        return all(

            quantidade_armazem(item_id) >= quantidade

            for item_id, quantidade in
            forja_quantidades_md(projeto_id).items()

        )


    # REMOVER MATERIAL SELECIONADO

    def forja_remover_material_md(selecionados, item_id):

        materiais = list(selecionados)

        if item_id in materiais:

            materiais.remove(item_id)

        return tuple(materiais)


    # FABRICAR EQUIPAMENTO

    def forja_pode_usar_padrao_pena_md(projeto_id):
        return projeto_id in (
            "espada_cobre", "espada_ferro",
            "espada_longa_cobre_ferro", "espada_longa_ferro_aco",
        ) and bool(md_forja_imagens_etapas_md(projeto_id))


    def fabricar_equipamento_forja_md(projeto_id, selecionados, padrao_pena=False):

        if (
            renpy.get_screen("minigame_forja_md")
            or renpy.get_screen("minigame_forja_espada_md")
        ):
            return

        if not forja_pode_fabricar_md(projeto_id, selecionados):
            return

        if padrao_pena and not forja_pode_usar_padrao_pena_md(projeto_id):
            return

        jogo = ForjaPrecisaoMD(projeto_id, padrao_pena=padrao_pena)

        # CONSUMIR MATERIAIS

        if not consumir_armazem(forja_quantidades_md(projeto_id)):
            return

        # LIMPAR OS SLOTS

        renpy.set_screen_variable(
            "materiais_selecionados",
            (),
            screen="painel_blacksmith_md"
        )

        renpy.set_screen_variable(
            "mensagem_forja",
            "",
            screen="painel_blacksmith_md"
        )

        # ABRIR MINIGAME

        renpy.show_screen(
            "minigame_forja_espada_md"
            if md_forja_imagens_etapas_md(projeto_id)
            else "minigame_forja_md",
            jogo=jogo
        )

        renpy.restart_interaction()


# ==========================================
# MEDIEVAL DOMINION - MINIGAME DA FORJA
# ==========================================

init python:

    import time as tempo_forja_md
    import math as math_forja_md

    # DIFICULDADE POR RARIDADE

    FORJA_AREA_VERDE_MD = {

        "comum": 0.40,
        "incomum": 0.30,
        "raro": 0.20,
        "epico": 0.12,
        "lendario": 0.06,

    }


    class ForjaPrecisaoMD(object):

        def __init__(self, projeto_id, padrao_pena=False):

            self.projeto_id = projeto_id
            self.padrao_pena = padrao_pena

            self.raridade = CATALOGO_EQUIPAMENTOS[projeto_id].get(
                "raridade", "comum"
            )

            self.area_verde = FORJA_AREA_VERDE_MD.get(
                self.raridade, 0.40
            )

            self.acertos = 0
            self.total_marteladas = 12 if md_forja_imagens_etapas_md(projeto_id) else 7
            self.erros = 0
            self.posicao = 0.0

            self.fase = "preparar"
            self.mensagem = ""

            self.inicio = tempo_forja_md.monotonic() + 3.0

            self.contagem = 3
            self.proxima_martelada = 0.0

            # VELOCIDADE PROGRESSIVA DA BARRA
            fator = 1.0 - md_bonus_reforma_percentual_md("ferreiro", 10, 20) / 100.0
            self.tempo_travessia = 1.20 / fator
            self.tempo_minimo = 0.45 / fator

            # CONTROLE DO MOVIMENTO SEM SALTOS
            self.ciclo_marcador = 0.0
            self.ultimo_update = self.inicio


        # Sample the same monotonic clock for rendering and hit detection.
        # Rendering does not mutate gameplay or restart the screen.
        def ciclo_no_instante_md(self, agora):
            if self.fase != "jogar":
                return self.ciclo_marcador
            delta = max(0.0, agora - self.ultimo_update)
            return (self.ciclo_marcador + delta / self.tempo_travessia) % 2.0

        def posicao_no_instante_md(self, agora):
            return 1.0 - abs(1.0 - self.ciclo_no_instante_md(agora))

        def janela_acerto_md(self):
            if not getattr(self, "padrao_pena", False):
                return 0.5, self.area_verde

            centros = (0.34, 0.64, 0.47, 0.70, 0.30, 0.55)
            larguras = (0.26, 0.22, 0.18, 0.15)
            return centros[self.acertos % len(centros)], larguras[min(3, self.acertos // 3)]

        # MOVIMENTAR MARCADOR

        def atualizar(self, agora=None):

            if self.fase not in ("preparar", "jogar"):
                return

            if agora is None:
                agora = tempo_forja_md.monotonic()

            if self.fase == "preparar":
                self.contagem = max(
                    0,
                    int(math_forja_md.ceil(self.inicio - agora))
                )

                if agora < self.inicio:
                    return

                self.fase = "jogar"
                self.ultimo_update = agora
                return

            # Commit the sampled position before a hit changes the speed.
            self.ciclo_marcador = self.ciclo_no_instante_md(agora)
            self.ultimo_update = agora
            self.posicao = 1.0 - abs(1.0 - self.ciclo_marcador)


        # REALIZAR MARTELADA

        def martelar(self):

            agora = tempo_forja_md.monotonic()
            self.atualizar(agora)

            if self.fase != "jogar" or agora < self.proxima_martelada:
                return

            self.proxima_martelada = agora + 0.35

            # ACERTO
            centro_alvo, largura_alvo = self.janela_acerto_md()
            if abs(self.posicao - centro_alvo) <= largura_alvo / 2.0:

                self.acertos += 1

                # AUMENTAR A VELOCIDADE EM 7% POR ACERTO
                self.tempo_travessia = max(
                    self.tempo_minimo,
                    self.tempo_travessia * 0.93
                )

                self.mensagem = "Martelada correta!"

                # VITORIA APOS COMPLETAR TODAS AS MARTELADAS
                if self.acertos >= self.total_marteladas:

                    item_resultado = self.projeto_id

                    # ESPADA DE FERRO: QUALIDADE DEFINIDA PELOS ERROS
                    if self.projeto_id == "espada_ferro":
                        qualidade = md_forja_qualidade_por_erros_md(self.erros)
                        item_resultado = "espada_ferro_" + qualidade

                    if inventario_equipamentos.get(item_resultado, 0) >= LIMITE_PESSOAL:
                        self.falhar("Inventário de equipamentos cheio.")
                        return

                    renpy.retain_after_load()

                    inventario_equipamentos[item_resultado] = (
                        inventario_equipamentos.get(item_resultado, 0) + 1
                    )

                    self.fase = "sucesso"
                    self.mensagem = (
                        CATALOGO_EQUIPAMENTOS[item_resultado]["nome"]
                        + " fabricada com sucesso!"
                    )

            # ERRO
            else:

                self.erros += 1

                if self.projeto_id == "espada_ferro":
                    # NAO FALHA POR ERRAR: SO REDUZ A QUALIDADE
                    qualidade = md_forja_qualidade_por_erros_md(self.erros)
                    self.mensagem = (
                        "Martelada incorreta! Qualidade atual: "
                        + FORJA_NOMES_QUALIDADE_MD[qualidade]
                    )
                else:
                    # OUTROS EQUIPAMENTOS MANTEM O LIMITE ANTIGO
                    self.mensagem = "Martelada incorreta!"
                    if self.erros >= 3:
                        self.falhar("Você atingiu o limite de erros.")

        # FALHA NA FABRICACAO

        def falhar(self, motivo):

            if self.fase not in ("preparar", "jogar"):
                return

            self.fase = "falha"

            self.mensagem = (

                motivo

                + "\nOs materiais foram perdidos."

            )


# ==========================================
# INTERFACE DO MINIGAME DA FORJA
# ==========================================

screen minigame_forja_md(jogo):

    modal True
    zorder 300

    add Solid("#000000CC")

    if jogo.fase == "preparar":

        timer 0.10 repeat True modal True action Function(jogo.atualizar)


    # CONTAGEM REGRESSIVA

    if jogo.fase == "preparar":

        vbox:

            xalign 0.5
            yalign 0.5
            spacing 25

            text __("PREPARE-SE"):

                xalign 0.5
                size 55
                bold True
                color "#E9C477"

            text str(jogo.contagem):

                xalign 0.5
                size 150
                bold True
                color "#F4D9A0"


    # MINIGAME ATIVO

    elif jogo.fase == "jogar":

        key "K_SPACE" action Function(jogo.martelar)

        frame:

            xalign 0.5
            yalign 0.5

            xsize 1100

            padding (45, 40)

            background Solid("#251018F5")

            vbox:

                xalign 0.5

                spacing 30

                text __("FORJA"):

                    xalign 0.5
                    size 50
                    bold True
                    color "#E9C477"

                text __(CATALOGO_EQUIPAMENTOS[jogo.projeto_id]["nome"]):

                    xalign 0.5
                    size 32
                    color "#F4D9A0"

                text __("Raridade: {}").format(jogo.raridade.capitalize()):

                    xalign 0.5
                    size 25
                    color "#E9C477"


                # CONTADOR DE ACERTOS

                text __("Marteladas: {}/7").format(jogo.acertos):

                    xalign 0.5
                    size 35
                    color "#69D68B"


                hbox:

                    xalign 0.5
                    spacing 12

                    for i in range(7):

                        add Solid(

                            "#36965A" if i < jogo.acertos
                            else "#4A3930"

                        ):

                            xysize (110, 24)


                # CONTADOR DE ERROS

                text __("Erros: {}/3").format(jogo.erros):

                    xalign 0.5
                    size 32
                    color "#FF5555"


                # BARRA DE PRECISAO

                fixed:

                    xsize 900
                    ysize 60

                    xalign 0.5

                    # AREA VERMELHA

                    add Solid("#9C3434"):

                        xysize (900, 50)
                        yalign 0.5

                    # AREA VERDE

                    add Solid("#3FAD60"):

                        xsize int(900 * jogo.area_verde)
                        ysize 50

                        xalign 0.5
                        yalign 0.5

                    # MARCADOR MOVEL

                    add MDForjaMarcadorFluidoMD(jogo, visual=False):
                        xpos 0
                        ypos 0


                text __("Pressione ESPAÇO na área verde"):

                    xalign 0.5
                    size 30
                    color "#FFFFFF"


                fixed:

                    xsize 900
                    ysize 40

                    text jogo.mensagem:

                        xalign 0.5
                        yalign 0.5

                        size 28
                        color "#F4D9A0"


    # RESULTADO FINAL

    else:

        frame:

            xalign 0.5
            yalign 0.5

            xsize 850

            padding (45, 40)

            background Solid("#251018F5")

            vbox:

                xalign 0.5
                spacing 30

                text ("SUCESSO!" if jogo.fase == "sucesso" else "FALHA!"):

                    xalign 0.5
                    size 60
                    bold True

                    color (

                        "#69D68B" if jogo.fase == "sucesso"
                        else "#FF5555"

                    )

                text jogo.mensagem:

                    xalign 0.5
                    xmaximum 760
                    text_align 0.5

                    size 34
                    color "#F4D9A0"

                textbutton __("Voltar"):

                    xalign 0.5
                    text_size 30

                    action Hide("minigame_forja_md")


    # CANCELAR MINIGAME

    key "game_menu" action If(

        jogo.fase in ("preparar", "jogar"),

        Function(jogo.falhar, "Tentativa cancelada."),

        Hide("minigame_forja_md")

    )

    key "rollback" action NullAction()
    key "rollforward" action NullAction()


# ==========================================
# MENU PRINCIPAL DA FORJA
# ==========================================

screen painel_blacksmith_md():

    modal True
    zorder 200

    default projeto_selecionado = None
    default materiais_selecionados = ()
    default mensagem_forja = ""
    default pagina_projetos_forja_md = 0
    default pagina_materiais_forja_md = 0

    $ receita = RECEITAS_FORJA_MD.get(projeto_selecionado, ())
    $ pode_forjar = forja_pode_fabricar_md(projeto_selecionado, materiais_selecionados)

    # Seis projetos por pagina, alinhados com os cartoes da arte.
    $ catalogo_projetos_forja_md = md_forja_projetos_disponiveis_md()
    $ total_paginas_projetos_md = max(1, (len(catalogo_projetos_forja_md) + 5) // 6)
    $ pagina_atual_projetos_md = min(max(0, pagina_projetos_forja_md), total_paginas_projetos_md - 1)
    $ projetos_da_pagina_md = catalogo_projetos_forja_md[pagina_atual_projetos_md * 6:pagina_atual_projetos_md * 6 + 6]

    # Barra inferior: ate dez materiais do armazem por pagina.
    $ catalogo_materiais_forja_md = listar_materiais_forja_md()
    $ total_paginas_materiais_md = max(1, (len(catalogo_materiais_forja_md) + 9) // 10)
    $ pagina_atual_materiais_md = min(max(0, pagina_materiais_forja_md), total_paginas_materiais_md - 1)
    $ materiais_da_pagina_md = catalogo_materiais_forja_md[pagina_atual_materiais_md * 10:pagina_atual_materiais_md * 10 + 10]

    add Solid("#000000BB")

    add Transform(
        ("images/ui/menu/menu_smith_eng.png" if _preferences.language == "english" else "images/ui/menu/menu_smith.png"),
        xysize=(1600, 900),
        fit="contain"
    ):

        xalign 0.5
        yalign 0.5


    # ==========================================
    # LISTA DE PROJETOS DE FORJA
    # ==========================================

    # O menu tem seis cartoes. Paginar evita que a lista vaze sobre a seta.
    vbox:
        xpos 390
        ypos 210
        spacing 16


        for projeto_id in projetos_da_pagina_md:

            $ dados = CATALOGO_EQUIPAMENTOS[projeto_id]

            button:

                xsize 317
                ysize 70

                background (
                    Solid("#D9B66A44")
                    if projeto_selecionado == projeto_id
                    else None
                )

                hover_background Solid("#D9B66A33")
                tooltip __(dados["nome"])

                action [

                    SetScreenVariable(
                        "projeto_selecionado",
                        projeto_id
                    ),

                    SetScreenVariable(
                        "materiais_selecionados",
                        ()
                    ),

                    SetScreenVariable(
                        "mensagem_forja",
                        ""
                    )

                ]

                hbox:

                    spacing 8
                    yalign 0.5

                    fixed:

                        xsize 51
                        ysize 65

                        if dados.get("imagem") and renpy.loadable(dados["imagem"]):

                            add Transform(
                                dados["imagem"],
                                xysize=(48, 62),
                                fit="contain"
                            )

                        else:

                            text "Sem imagem":

                                xalign 0.5
                                yalign 0.5
                                size 14
                                color "#D9C7AD"

                    text (md_nome_projeto_forja_md(projeto_id, True) if _preferences.language == "english" else __(dados["nome"])):

                        yalign 0.5
                        xmaximum 246
                        size 19
                        color "#F4D9A0"
                        bold True

    
    # Seta central inferior dos projetos: avancar, reiniciando apos a ultima pagina.
    if total_paginas_projetos_md > 1:
        button:
            xpos 529
            ypos 697
            xsize 86
            ysize 69
            background None
            hover_background Solid("#FFD70018")
            action SetScreenVariable("pagina_projetos_forja_md", (pagina_atual_projetos_md + 1) % total_paginas_projetos_md)
            tooltip __("Próxima página de projetos") + " ({}/{})".format(pagina_atual_projetos_md + 1, total_paginas_projetos_md)

    # ==========================================
    # SLOTS DOS MATERIAIS
    # ==========================================

    if projeto_selecionado in catalogo_projetos_forja_md:

        # O layout possui apenas dois slots. Materiais iguais ficam num
        # unico slot com contador, mesmo em receitas de 3, 4 ou 5 unidades.
        $ posicoes_materiais = ((930, 251), (1319, 251))
        $ materiais_exibidos_md = list(dict.fromkeys(receita))

        for indice, item_id in enumerate(materiais_exibidos_md):

            $ quantidade_exigida_md = receita.count(item_id)
            $ quantidade_selecionada_md = materiais_selecionados.count(item_id)
            $ preenchido = quantidade_selecionada_md >= quantidade_exigida_md

            button:

                xpos posicoes_materiais[indice][0]
                ypos posicoes_materiais[indice][1]

                xanchor 0.5
                yanchor 0.5

                xsize 110
                ysize 110

                background None
                hover_background Solid("#FFD70022")

                sensitive preenchido

                action SetScreenVariable(

                    "materiais_selecionados",

                    forja_remover_material_md(
                        materiais_selecionados,
                        item_id
                    )

                )

                tooltip "{}: {}/{}".format(__(ITENS_INVENTARIO[item_id]["nome"]), quantidade_selecionada_md, quantidade_exigida_md)

                add Transform(

                    IMAGENS_ITENS[item_id],

                    xysize=(95, 95),

                    fit="contain",

                    alpha=(1.0 if preenchido else 0.25)

                ):

                    xalign 0.5
                    yalign 0.5

                text "{}/{}".format(quantidade_selecionada_md, quantidade_exigida_md):
                    xpos 64
                    ypos 79
                    size 23
                    bold True
                    color "#F4D9A0"
                    outlines [(2, "#000000", 0, 0)]

        # ==========================================
        # PREVIA DO EQUIPAMENTO
        # ==========================================

        $ equipamento = CATALOGO_EQUIPAMENTOS[projeto_selecionado]

        fixed:

            xpos 1130
            ypos 484

            xanchor 0.5
            yanchor 0.5

            xsize 110
            ysize 110

            if equipamento.get("imagem") and renpy.loadable(equipamento["imagem"]):

                add Transform(
                    equipamento["imagem"],
                    xysize=(105, 105),
                    fit="contain"
                ):

                    xalign 0.5
                    yalign 0.5

            else:

                text __(equipamento["nome"]):

                    xalign 0.5
                    yalign 0.5
                    text_align 0.5
                    xmaximum 110

                    size 16
                    color "#F4D9A0"


    # ==========================================
    # INVENTARIO DE MATERIAIS DA FORJA
    # ==========================================

    hbox:

        xpos 410
        ypos 805

        spacing 14

        for item_id in materiais_da_pagina_md:

            $ disponivel = max(0, quantidade_armazem(item_id) - materiais_selecionados.count(item_id))

            button:

                xsize 86
                ysize 86

                background None
                hover_background Solid("#FFD70033")

                sensitive (

                    disponivel > 0

                    and receita.count(item_id) >
                    materiais_selecionados.count(item_id)

                )

                action SetScreenVariable(

                    "materiais_selecionados",

                    materiais_selecionados + (item_id,)

                )

                tooltip __(ITENS_INVENTARIO[item_id]["nome"])

                fixed:

                    xysize (86, 86)

                    add Transform(

                        IMAGENS_ITENS[item_id],

                        xysize=(76, 76),

                        fit="contain",

                        alpha=(1.0 if disponivel > 0 else 0.35)

                    ):

                        xalign 0.5
                        yalign 0.5


                    text str(disponivel):

                        xalign 0.95
                        yalign 0.95

                        size 24
                        bold True
                        color "#FFFFFF"

                        outlines [(2, "#000000", 0, 0)]



    # Setas ja desenhadas nas laterais do inventario da forja.
    if total_paginas_materiais_md > 1:
        button:
            xpos 348
            ypos 807
            xsize 61
            ysize 95
            background None
            hover_background Solid("#FFD70018")
            action SetScreenVariable("pagina_materiais_forja_md", (pagina_atual_materiais_md - 1) % total_paginas_materiais_md)
            tooltip __("Página anterior de materiais")

        button:
            xpos 1430
            ypos 807
            xsize 74
            ysize 95
            background None
            hover_background Solid("#FFD70018")
            action SetScreenVariable("pagina_materiais_forja_md", (pagina_atual_materiais_md + 1) % total_paginas_materiais_md)
            tooltip __("Próxima página de materiais")

    # ==========================================
    # BOTAO FORJAR ITEM
    # ==========================================

    button:

        xpos 880
        ypos 600

        xsize 500
        ysize 105

        background None

        hover_background Solid("#FFD70033")

        insensitive_background Solid("#00000066")

        sensitive pode_forjar

        action Function(

            fabricar_equipamento_forja_md,

            projeto_selecionado,

            materiais_selecionados

        )

        tooltip __("Forjar equipamento")

    if forja_pode_usar_padrao_pena_md(projeto_selecionado):
        textbutton reputacao_texto_md("Forjar padrão de pena", "Forge a Feather Pattern"):
            xpos 1130
            xanchor 0.5
            ypos 556
            xysize (400, 43)
            background Solid("#481E18")
            hover_background Solid("#733C23")
            insensitive_background Solid("#2B1E1A")
            text_xalign 0.5
            text_yalign 0.5
            text_size 25
            text_color "#F4D9A0"
            text_insensitive_color "#A2948A"
            sensitive pode_forjar
            action Function(fabricar_equipamento_forja_md, projeto_selecionado, materiais_selecionados, padrao_pena=True)
            tooltip reputacao_texto_md("Desafio com alvo móvel e padrão progressivo", "Challenge with a shifting target and a pattern that builds as you hit")


    # ==========================================
    # MENSAGEM DE CONFIRMACAO
    # ==========================================

    if mensagem_forja:

        frame:

            xalign 0.5
            ypos 30

            padding (30, 15)

            background Solid("#251018EE")

            text mensagem_forja:

                size 28
                bold True
                color "#F4D9A0"


    # ==========================================
    # FECHAR MENU
    # ==========================================

    textbutton __("Voltar"):

        xpos 1700
        ypos 950

        text_size 30
        text_color "#E9C477"

        action Hide("painel_blacksmith_md")

    key "K_ESCAPE" action Hide("painel_blacksmith_md")


# ==========================================
# MEDIEVAL DOMINION - DESTILARIA
# ==========================================

default destilaria_receita_cerveja_md = False
default destilaria_dominadas_md = {}
default destilaria_metas_md = {}
default destilaria_estoque_md = {}
default destilaria_ultimo_dia_md = 0
default destilaria_relatorio_md = {}
default destilaria_pedidos_ingredientes_md = []
default mansao_ultimo_dia_alimentacao_md = 0


init 1 python:

    # INGREDIENTES DA DESTILARIA

    INGREDIENTES_DESTILARIA_MD = {

        "mel": "Mel",
        "agua": "Água",
        "cevada": "Cevada",
        "lupulo": "Lúpulo",
        "uvas": "Uvas",
        "acucar": "Açúcar",

    }

    for ingrediente_id, nome in INGREDIENTES_DESTILARIA_MD.items():

        ITENS_INVENTARIO[ingrediente_id] = {

            "nome": nome,
            "curto": nome,
            "descricao": "Ingrediente utilizado na destilaria.",
            "utilidade": "Fabricação de bebidas.",
            "categoria": "Ingrediente",

        }

        # ICONE PROVISORIO ATE ADICIONARMOS AS ARTES

        IMAGENS_ITENS[ingrediente_id] = Text(
            nome,
            size=19,
            color="#F4D9A0",
            outlines=[(2, "#000000", 0, 0)]
        )


    # RECEITAS DE BEBIDAS

    RECEITAS_DESTILARIA_MD = {

        "hidromel": {
            "nome": "Hidromel",
            "ingredientes": {"mel": 2, "agua": 1},
            "preco": 50,
        },

        "cerveja": {
            "nome": "Cerveja",
            "ingredientes": {"cevada": 1, "lupulo": 1},
            "preco": 40,
        },

        "vinho": {
            "nome": "Vinho",
            "ingredientes": {"uvas": 1, "acucar": 1},
            "preco": 70,
        },

        "whisky": {
            "nome": "Whisky",
            "ingredientes": {"cevada": 2, "agua": 1},
            "preco": 90,
        },

    }


    # CONFIGURACAO DA DESTILARIA

    DESTILARIA_LIMITE_MANUAL_MD = 15
    DESTILARIA_REPUTACAO_BEBIDAS_MD = {"hidromel": 1, "cerveja": 1, "vinho": 2, "whisky": 3}
    DESTILARIA_PRECO_RECEITA_CERVEJA_MD = 1500

    def destilaria_bebida_liberada_md(bebida_id):
        nivel = DESTILARIA_REPUTACAO_BEBIDAS_MD.get(bebida_id)
        if nivel is None or reputacao_nivel_familia_md() < nivel:
            return False
        return bebida_id != "cerveja" or renpy.store.destilaria_receita_cerveja_md

    def destilaria_requisito_bebida_md(bebida_id):
        nivel = DESTILARIA_REPUTACAO_BEBIDAS_MD[bebida_id]
        texto = reputacao_texto_md("Reputação Valerius: Nv. {}", "Valerius Reputation: Lv. {}").format(nivel)
        if bebida_id == "cerveja" and not renpy.store.destilaria_receita_cerveja_md:
            texto += reputacao_texto_md(" | Receita na loja da Mira: 1.500 ouro", " | Recipe at Mira's shop: 1,500 gold")
        return texto

    def destilaria_comprar_receita_cerveja_md():
        s = renpy.store
        if s.comodo_atual != "loja_mercadorias" or s.destilaria_receita_cerveja_md:
            return
        if not gastar_ouro(DESTILARIA_PRECO_RECEITA_CERVEJA_MD, "Beer Recipe - Mira's Shop"):
            return
        renpy.retain_after_load()
        s.destilaria_receita_cerveja_md = True
        renpy.notify(reputacao_texto_md("Receita de cerveja adquirida!", "Beer recipe acquired!"))
        renpy.restart_interaction()


    # CAPACIDADE AUTOMATICA POR NIVEL

    def destilaria_capacidade_md():
        return 25

    def destilaria_limite_metas_md():
        if not negocio_ativo_md("bebidas"):
            return 0
        return min(destilaria_capacidade_md(), trabalhadores_destilaria_md, trabalhadores_total_md)

    # CALCULAR QUANTOS INGREDIENTES SAO NECESSARIOS

    def destilaria_materiais_md(bebida_id, quantidade):

        receita = RECEITAS_DESTILARIA_MD[bebida_id]

        return {

            item_id: custo * quantidade

            for item_id, custo in receita["ingredientes"].items()

        }


    # CALCULAR QUANTAS BEBIDAS PODEM SER PRODUZIDAS

    def destilaria_possiveis_md(bebida_id):

        if not destilaria_bebida_liberada_md(bebida_id):
            return 0

        receita = RECEITAS_DESTILARIA_MD[bebida_id]

        return min(

            quantidade_armazem(item_id) // custo

            for item_id, custo in receita["ingredientes"].items()

        )


    # ALTERAR META DE PRODUCAO AUTOMATICA

    def destilaria_ajustar_meta_md(bebida_id, ajuste):

        if not destilaria_bebida_liberada_md(bebida_id) or not destilaria_dominadas_md.get(bebida_id, False):
            return

        atual = destilaria_metas_md.get(bebida_id, 0)

        outras = sum(

            quantidade

            for chave, quantidade in destilaria_metas_md.items()

            if chave != bebida_id and destilaria_bebida_liberada_md(chave)

        )

        limite = max(0, destilaria_limite_metas_md() - outras)

        renpy.retain_after_load()

        destilaria_metas_md[bebida_id] = max(
            0, (atual + ajuste if ajuste < 0 else max(atual, min(limite, atual + ajuste)))
        )

        renpy.restart_interaction()


# ==========================================
# BOTAO DE ACESSO A DESTILARIA
# ==========================================

screen botao_destilaria_md():

    imagebutton:

        xpos 1320
        ypos 450

        xanchor 0.5
        yanchor 0.5

        idle Transform(
            "images/ui/hud/init_distillery.png",
            xysize=(120, 120)
        )

        hover Transform(
            "images/ui/hud/init_distillery.png",
            xysize=(130, 130)
        )

        action Show("painel_destilaria_md")

        tooltip "Produzir Bebidas"


# ==========================================
# MENU PRINCIPAL DA DESTILARIA
# ==========================================


# ==========================================
# MENU PRINCIPAL DA DESTILARIA
# ==========================================

screen painel_destilaria_md():

    modal True
    zorder 200

    default bebida_selecionada = "hidromel"
    default lote_manual = 1
    default pagina_bebidas = 0

    # INFORMACOES DA RECEITA

    $ receita = RECEITAS_DESTILARIA_MD[bebida_selecionada]
    $ liberada = destilaria_bebida_liberada_md(bebida_selecionada)
    $ dominada = liberada and destilaria_dominadas_md.get(bebida_selecionada, False)
    $ meta = destilaria_metas_md.get(bebida_selecionada, 0)
    $ possiveis = destilaria_possiveis_md(bebida_selecionada)
    $ capacidade = destilaria_limite_metas_md()
    $ total_metas = sum(qtd for chave, qtd in destilaria_metas_md.items() if destilaria_bebida_liberada_md(chave))
    $ estoque = destilaria_estoque_md.get(bebida_selecionada, 0)

    # PAGINACAO DAS BEBIDAS

    $ bebidas = list(RECEITAS_DESTILARIA_MD)
    $ total_paginas = max(1, (len(bebidas) + 3) // 4)
    $ pagina = min(pagina_bebidas, total_paginas - 1)
    $ bebidas_visiveis = bebidas[pagina * 4:pagina * 4 + 4]

    $ nomes_gravados = ("hidromel", "cerveja", "vinho", "whisky")

    add Solid("#000000AA")

    fixed:

        xalign 0.5
        yalign 0.5

        xysize (1600, 960)

        # IMAGEM PRINCIPAL DO MENU

        add Transform(
            ("images/ui/menu/distillery_EN.png" if _preferences.language == "english" else "images/ui/menu/panel_distillery.png"),
            xysize=(1600, 960)
        )


        # ==========================================
        # CAPACIDADE DE PRODUCAO AUTOMATICA
        # ==========================================

        text __("Produção automática configurada: {}/{}").format(
            total_metas, capacidade
        ):

            xpos 800
            ypos 165

            xanchor 0.5
            yanchor 0.5

            size 25
            color "#F4D9A0"


        # ==========================================
        # LISTA DE BEBIDAS
        # ==========================================

        for indice in range(4):

            $ pos_y = 185 + indice * 117

            if indice < len(bebidas_visiveis):

                $ bebida_id = bebidas_visiveis[indice]
                $ desbloqueada = destilaria_bebida_liberada_md(bebida_id)
                $ aprendida = desbloqueada and destilaria_dominadas_md.get(bebida_id, False)

                button:

                    xpos 48
                    ypos pos_y

                    xsize 410
                    ysize 102

                    padding (0, 0)

                    background (
                        Solid("#DBA54A22")
                        if bebida_selecionada == bebida_id
                        else Solid("#00000022")
                    )

                    hover_background Solid("#FFD70033")

                    action [

                        SetScreenVariable(
                            "bebida_selecionada",
                            bebida_id
                        ),

                        SetScreenVariable(
                            "lote_manual", 1
                        )

                    ]

                    fixed:

                        xysize (410, 102)

                        # No modo ingles, nomes impressos no fundo sao
                        # usados sem desenhar texto por cima.
                        if bebida_id != nomes_gravados[indice]:

                            add Solid("#451923"):

                                xpos 12
                                ypos 12

                                xysize (380, 49)

                            text __(RECEITAS_DESTILARIA_MD[bebida_id]["nome"]):

                                xpos 24
                                ypos 24

                                size 31
                                color "#F4D9A0"


                        # STATUS DA RECEITA

                        text (
                            reputacao_texto_md("Bloqueada", "Locked")
                            if not desbloqueada
                            else (__("Receita dominada") if aprendida else __("Não dominada"))
                        ):

                            xpos 24
                            ypos 65

                            size 23

                            color (
                                "#69D68B"
                                if aprendida
                                else "#D9C7AD"
                            )


                        # INDICADOR DA BEBIDA SELECIONADA

                        if not desbloqueada:
                            fixed:
                                xpos 350
                                ypos 18
                                xysize (48, 48)
                                use cadeado_negocio_md(tamanho=48)

                        elif bebida_selecionada == bebida_id:

                            text "◆":

                                xpos 365
                                ypos 22

                                size 26
                                color "#E9C477"

            else:

                add Solid("#291018"):

                    xpos 60
                    ypos (pos_y + 12)

                    xysize (385, 78)


        # ==========================================
        # SETA DE PROXIMA PAGINA
        # ==========================================

        button:

            xpos 205
            ypos 665

            xsize 100
            ysize 48

            background None

            hover_background Solid("#FFD70033")
            insensitive_background Solid("#00000044")

            sensitive total_paginas > 1

            action [

                SetScreenVariable(
                    "pagina_bebidas",
                    (pagina + 1) % total_paginas
                ),

                SetScreenVariable(
                    "bebida_selecionada",
                    bebidas[((pagina + 1) % total_paginas) * 4]
                ),

                SetScreenVariable("lote_manual", 1)

            ]

            tooltip __("Próxima página de bebidas")


        text "{}/{}".format(pagina + 1, total_paginas):

            xpos 255
            ypos 735

            xanchor 0.5

            size 20
            color "#E9C477"


        # ==========================================
        # INFORMACOES DA BEBIDA
        # ==========================================

        text __(receita["nome"]):

            xpos 510
            ypos 193

            size 42
            bold True
            color "#E9C477"


        text __("Preço de venda: {} ouro por unidade").format(
            receita["preco"]
        ):

            xpos 510
            ypos 252

            size 27
            color "#F4D9A0"


        text __("Estoque para venda: {}").format(estoque):

            xpos 510
            ypos 290

            size 27
            color "#69D68B"


        # ==========================================
        # INGREDIENTES NECESSARIOS
        # ==========================================

        text __("INGREDIENTES NECESSÁRIOS"):

            xpos 510
            ypos 350

            size 25
            color "#E9C477"


        for indice, (item_id, custo) in enumerate(
            receita["ingredientes"].items()
        ):

            $ necessario = custo * lote_manual
            $ disponivel = quantidade_armazem(item_id)

            text "{}: {} / {}".format(
                __(ITENS_INVENTARIO[item_id]["nome"]),
                disponivel,
                necessario
            ):

                xpos 510
                ypos (387 + indice * 35)

                size 26

                color (
                    "#69D68B"
                    if disponivel >= necessario
                    else "#FF6666"
                )


        # ==========================================
        # PRODUCAO MANUAL
        # ==========================================

        text __("PRODUÇÃO MANUAL"):

            xpos 510
            ypos 482

            size 27
            color "#E9C477"


        # DIMINUIR QUANTIDADE MANUAL

        textbutton "-":

            xpos 512
            ypos 518

            xsize 46
            ysize 40

            padding (0, 0)

            background Solid("#51231E")
            hover_background Solid("#86503A")

            text_size 28
            text_color "#E9C477"

            text_xalign 0.5
            text_yalign 0.5

            sensitive lote_manual > 1

            action SetScreenVariable(
                "lote_manual",
                max(1, lote_manual - 1)
            )


        # QUANTIDADE MANUAL

        text str(lote_manual):

            xpos 598
            ypos 538

            xanchor 0.5
            yanchor 0.5

            size 32
            color "#F4D9A0"


        # AUMENTAR QUANTIDADE MANUAL

        textbutton "+":

            xpos 640
            ypos 518

            xsize 46
            ysize 40

            padding (0, 0)

            background Solid("#51231E")
            hover_background Solid("#86503A")

            text_size 28
            text_color "#E9C477"

            text_xalign 0.5
            text_yalign 0.5

            sensitive lote_manual < DESTILARIA_LIMITE_MANUAL_MD

            action SetScreenVariable(
                "lote_manual",

                min(
                    DESTILARIA_LIMITE_MANUAL_MD,
                    lote_manual + 1
                )
            )


        # RECOMPENSA

        text __("Recompensa na vitória: {} bebidas").format(
            lote_manual * 2
        ):

            xpos 510
            ypos 565

            size 25
            color "#69D68B"


        # ==========================================
        # BOTAO INICIAR FABRICACAO
        # ==========================================

        textbutton __("Iniciar fabricação"):

            xpos 515
            ypos 595

            xsize 505
            ysize 60

            padding (0, 0)

            background None
            hover_background Solid("#FFD70033")
            insensitive_background Solid("#00000066")

            text_size 29
            text_color "#F4D9A0"
            text_insensitive_color "#A99B87"

            text_xalign 0.5
            text_yalign 0.5

            sensitive liberada and possiveis >= lote_manual

            action Function(

                iniciar_destilaria_manual_md,

                bebida_selecionada,
                lote_manual

            )


        # ==========================================
        # PRODUCAO AUTOMATICA
        # ==========================================

        text __("PRODUÇÃO AUTOMÁTICA"):

            xpos 510
            ypos 704

            size 25
            color "#E9C477"


        # DIMINUIR PRODUCAO AUTOMATICA

        button:

            xpos 512
            ypos 732

            xsize 46
            ysize 41

            background None
            hover_background Solid("#FFD70033")
            insensitive_background Solid("#00000066")

            sensitive dominada and meta > 0

            action Function(

                destilaria_ajustar_meta_md,

                bebida_selecionada,
                -1

            )


        # QUANTIDADE AUTOMATICA

        text (
            __("{} por dia").format(meta)
            if dominada
            else __("Bloqueada")
        ):

            xpos 657
            ypos 752

            xanchor 0.5
            yanchor 0.5

            size 27

            color (
                "#F4D9A0"
                if dominada
                else "#A99B87"
            )


        # AUMENTAR PRODUCAO AUTOMATICA

        button:

            xpos 758
            ypos 732

            xsize 46
            ysize 41

            background None
            hover_background Solid("#FFD70033")
            insensitive_background Solid("#00000066")

            sensitive dominada and total_metas < capacidade

            action Function(

                destilaria_ajustar_meta_md,

                bebida_selecionada,
                1

            )


        # PREVISAO DE VENDAS

        if dominada:

            text __("Venda diária máxima: {} ouro").format(
                meta * receita["preco"]
            ):

                xpos 510
                ypos 790

                size 26
                color "#E9C477"

        elif not liberada:

            text destilaria_requisito_bebida_md(bebida_selecionada):
                xpos 510
                ypos 790
                xmaximum 680
                size 23
                color "#E9C477"

        else:

            text __("Vença o minigame para liberar a produção automática."):

                xpos 510
                ypos 790

                xmaximum 680

                size 23
                color "#D9C7AD"


        # ==========================================
        # RELATORIO DO ULTIMO DIA
        # ==========================================

        if destilaria_relatorio_md:

            text __("Último fechamento: {} bebidas vendidas | {} ouro").format(

                destilaria_relatorio_md.get("vendidas", 0),
                destilaria_relatorio_md.get("ouro", 0)

            ):

                xpos 800
                ypos 855

                xanchor 0.5

                size 27
                color "#69D68B"


        # ==========================================
        # VOLTAR
        # ==========================================

        textbutton "Buy Ingredients":
            xpos 70
            ypos 860
            text_size 27
            text_color "#E9C477"
            action Show("painel_ingredientes_destilaria_md")

        textbutton __("Voltar"):

            xpos 1420
            ypos 860

            text_size 29
            text_color "#E9C477"

            action Hide("painel_destilaria_md")


    key "K_ESCAPE" action Hide("painel_destilaria_md")



# ==========================================
# MINIGAME DE TEMPERATURA
# ==========================================

init python:

    import time as tempo_destilaria_md
    import math as math_destilaria_md


    class DestilariaTemperaturaMD(object):

        def __init__(self, bebida_id, quantidade):

            self.bebida_id = bebida_id
            self.quantidade = quantidade

            self.area_verde = 0.14
            self.progresso = 50.0

            self.marcador = 0.5
            self.centro_verde = 0.5

            self.destino = self.sortear_destino_verde()

            self.aquecendo = False

            # QUANTO MAIOR O LOTE, MAIOR A VELOCIDADE

            self.intervalo = max(
                5,
                40 - quantidade * 2
            )

            self.velocidade_verde = (
                0.13 * 40.0 / self.intervalo
            )

            self.velocidade_marcador = max(
                0.35,
                self.velocidade_verde + 0.13
            )

            # A area verde usa velocidade media 20% maior, sem alterar o controle.
            self.fator_velocidade_verde = 1.20
            self.tempo_variacao_verde = 0.0
            self.tempo_ate_finta_verde = renpy.random.uniform(0.55, 1.20)
            self.tempo_finta_verde = 0.0
            self.velocidade_atual = 0.0
            self.suavidade = 0.07

            self.fase = "preparar"
            self.mensagem = ""

            agora = tempo_destilaria_md.monotonic()

            self.inicio = agora + 3.0
            self.ultimo_tick = agora
            self.contagem = 3


        def sortear_destino_verde(self):
            # Sorteia qualquer lado com espaco para um deslocamento perceptivel.
            centro = self.centro_verde
            faixas = []
            if centro - 0.20 >= 0.08:
                faixas.append((0.08, centro - 0.20))
            if centro + 0.20 <= 0.92:
                faixas.append((centro + 0.20, 0.92))
            minimo, maximo = renpy.random.choice(faixas)
            return renpy.random.uniform(minimo, maximo)

        def movimentar_area_verde(self, delta):
            # Finta: recua sem trocar o destino original, depois retoma o percurso.
            # Valores padrao permitem carregar partidas anteriores a esta mudanca.
            if not hasattr(self, "tempo_ate_finta_verde"):
                self.tempo_ate_finta_verde = renpy.random.uniform(0.55, 1.20)
            if not hasattr(self, "tempo_finta_verde"):
                self.tempo_finta_verde = 0.0

            velocidade = self.velocidade_verde * self.fator_velocidade_verde
            distancia = self.destino - self.centro_verde
            direcao = 1.0 if distancia > 0.0 else -1.0
            espaco_recuo = (self.centro_verde - 0.08 if direcao > 0
                            else 0.92 - self.centro_verde)

            if self.tempo_finta_verde <= 0.0:
                self.tempo_ate_finta_verde = max(0.0, self.tempo_ate_finta_verde - delta)
                if (self.tempo_ate_finta_verde <= 0.0
                        and abs(distancia) >= 0.05 and espaco_recuo >= 0.06):
                    self.tempo_finta_verde = renpy.random.uniform(0.22, 0.40)

            if self.tempo_finta_verde > 0.0:
                duracao = min(delta, self.tempo_finta_verde,
                            max(0.0, espaco_recuo) / velocidade)
                self.centro_verde -= direcao * velocidade * duracao
                self.centro_verde = max(0.08, min(0.92, self.centro_verde))
                self.tempo_finta_verde -= duracao
                delta -= duracao

                if self.tempo_finta_verde <= 1e-8 or espaco_recuo - velocidade * duracao <= 1e-8:
                    self.tempo_finta_verde = 0.0
                    self.tempo_ate_finta_verde = renpy.random.uniform(0.55, 1.20)
                if delta <= 1e-8:
                    return

            distancia = self.destino - self.centro_verde
            passo = velocidade * delta
            if abs(distancia) <= passo:
                self.centro_verde = self.destino
                self.destino = self.sortear_destino_verde()
            else:
                self.centro_verde += passo if distancia > 0.0 else -passo

        def atualizar(self):

            if self.fase not in ("preparar", "jogar"):
                return

            agora = tempo_destilaria_md.monotonic()

            if self.fase == "preparar":

                self.contagem = max(

                    0,

                    int(math_destilaria_md.ceil(
                        self.inicio - agora
                    ))

                )

                if agora < self.inicio:
                    return

                self.fase = "jogar"
                self.ultimo_tick = agora

                return

            # TEMPO REAL ENTRE ATUALIZACOES

            delta = min(

                0.10,

                max(0.0, agora - self.ultimo_tick)

            )

            self.ultimo_tick = agora


            # MOVIMENTAR A AREA VERDE: 15% a 25% mais rapida, media de 20%.
            # getattr permite retomar saves anteriores a esta alteracao.
            self.tempo_variacao_verde = getattr(self, "tempo_variacao_verde", 0.0) - delta
            if self.tempo_variacao_verde <= 0.0:
                self.fator_velocidade_verde = renpy.random.uniform(1.60, 1.80)
                self.tempo_variacao_verde = renpy.random.uniform(0.6, 1.4)

            self.movimentar_area_verde(delta)


            # MOVIMENTAR O MARCADOR DO JOGADOR
            velocidade_alvo = (
                self.velocidade_marcador
                if self.aquecendo
                else -self.velocidade_marcador
            )

            suavizacao = (
                1.0 - math_destilaria_md.exp(
                    -delta / self.suavidade
                )
            )

            self.velocidade_atual += (
                velocidade_alvo - self.velocidade_atual
            ) * suavizacao

            self.marcador += self.velocidade_atual * delta

            self.marcador = max(
                0.0, min(1.0, self.marcador)
            )

            # CALCULAR O PROGRESSO
            dentro = (

                abs(self.marcador - self.centro_verde)

                <= self.area_verde / 2.0

            )

            if dentro:

                self.progresso += 10.0 * delta

            else:

                self.progresso -= 15.0 * delta

            self.progresso = max(
                0.0, min(100.0, self.progresso)
            )


            # RESULTADO

            if self.progresso >= 100.0:

                self.vencer()

            elif self.progresso <= 0.0:

                self.falhar(reputacao_texto_md("A fabricação falhou.", "Distillation failed."))


        # PRESSIONAR OU SOLTAR ESPACO

        def controlar_temperatura(self, aquecer):

            self.atualizar()

            if self.fase in ("preparar", "jogar"):

                self.aquecendo = aquecer


        # VITORIA

        def vencer(self):

            if self.fase != "jogar":
                return

            self.fase = "sucesso"

            recompensa = self.quantidade * 2

            primeira_vez = not destilaria_dominadas_md.get(
                self.bebida_id, False
            )

            renpy.retain_after_load()

            destilaria_dominadas_md[self.bebida_id] = True

            destilaria_estoque_md[self.bebida_id] = (

                destilaria_estoque_md.get(
                    self.bebida_id, 0
                ) + recompensa

            )

            self.mensagem = (
                reputacao_texto_md("{} bebidas produzidas!", "{} drinks produced!").format(recompensa)
                + "\nEnviadas ao estoque comercial."
            )

            if primeira_vez:

                self.mensagem += (
                    "\nReceita dominada!"
                    "\nProdução automática desbloqueada."
                )


        # DERROTA

        def falhar(self, motivo):

            if self.fase not in ("preparar", "jogar"):
                return

            self.fase = "falha"

            self.mensagem = (

                motivo

                + "\nOs ingredientes foram perdidos."

            )


    # INICIAR FABRICACAO MANUAL

    def iniciar_destilaria_manual_md(bebida_id, quantidade):

        if renpy.get_screen("minigame_destilaria_md"):
            return

        if bebida_id not in RECEITAS_DESTILARIA_MD or not destilaria_bebida_liberada_md(bebida_id):
            return

        if not 1 <= quantidade <= DESTILARIA_LIMITE_MANUAL_MD:
            return

        if destilaria_possiveis_md(bebida_id) < quantidade:
            return

        renpy.retain_after_load()

        if not consumir_armazem(
            destilaria_materiais_md(bebida_id, quantidade)
        ):
            return

        jogo = DestilariaTemperaturaMD(
            bebida_id,
            quantidade
        )

        renpy.show_screen(
            "minigame_destilaria_md",
            jogo=jogo
        )

        renpy.restart_interaction()


# ==========================================
# INTERFACE DO MINIGAME DA DESTILARIA
# ==========================================

screen minigame_destilaria_md(jogo):

    modal True
    zorder 300

    add Solid("#000000CC")

    if jogo.fase in ("preparar", "jogar"):

        timer 0.02 repeat True modal True action Function(jogo.atualizar)

        key "K_SPACE" action Function(
            jogo.controlar_temperatura,
            True
        )

        key "keyup_K_SPACE" action Function(
            jogo.controlar_temperatura,
            False
        )

    if jogo.fase == "preparar":

        vbox:

            xalign 0.5
            yalign 0.5
            spacing 25

            text __("PREPARE-SE"):

                xalign 0.5
                size 55
                color "#E9C477"

            text str(jogo.contagem):

                xalign 0.5
                size 150
                color "#F4D9A0"

    elif jogo.fase == "jogar":

        fixed:
            xysize (1100, 739)
            align (0.5, 0.5)

            $ painel = md_arte_menu_idioma_md("images/minigame_destilaria/destilaria_minigame_painel_limpo")
            add Transform(painel, xysize=(1100, 739))

            text __(RECEITAS_DESTILARIA_MD[jogo.bebida_id]["nome"]):
                xalign 0.5
                ypos 235
                size 32
                color "#F4D9A0"

            # Replace the example reward baked into the panel with the actual yield.
            add Transform(painel, crop=(220, 422, 290, 78), xysize=(480, 52)) xalign 0.5 ypos 295
            text reputacao_texto_md("Recompensa: {} bebidas", "Reward: {} drinks").format(jogo.quantidade * 2):
                xalign 0.5
                ypos 306
                size 29
                color "#E9C477"

            fixed:
                xysize (940, 80)
                xalign 0.5
                ypos 366

                add Transform("images/minigame_destilaria/destilaria_barra_vermelha.png", xysize=(960, 78)):
                    xalign 0.5
                    yalign 0.5

                add Transform("images/minigame_destilaria/destilaria_area_verde.png", xysize=(max(1, int(940 * jogo.area_verde)), 61)):
                    xpos int(jogo.centro_verde * 940)
                    xanchor 0.5
                    yalign 0.5

                add Transform("images/minigame_destilaria/destilaria_marcador_branco.png", xysize=(18, 80)):
                    xpos int(jogo.marcador * 940)
                    xanchor 0.5
                    yalign 0.5

            text reputacao_texto_md("Progresso: {:.0f}%", "Progress: {:.0f}%").format(jogo.progresso):
                xalign 0.5
                ypos 535
                size 35
                color ("#FF5555" if jogo.progresso <= 20 else "#69D68B")

            bar:
                value StaticValue(jogo.progresso, 100.0)
                xysize (918, 29)
                xalign 0.5
                ypos 595
                left_bar Solid("#36965A")
                right_bar Solid("#4A2930")

    else:

        frame:

            xalign 0.5
            yalign 0.5

            xsize 850

            padding (45, 40)

            background Solid("#251018F5")

            vbox:

                spacing 30
                xalign 0.5

                text (
                    reputacao_texto_md("SUCESSO!", "SUCCESS!")
                    if jogo.fase == "sucesso"
                    else reputacao_texto_md("FALHA!", "FAILED!")
                ):

                    xalign 0.5
                    size 60
                    bold True

                    color (
                        "#69D68B"
                        if jogo.fase == "sucesso"
                        else "#FF5555"
                    )

                text jogo.mensagem:

                    xalign 0.5
                    xmaximum 760
                    text_align 0.5
                    size 32
                    color "#F4D9A0"

                textbutton __("Voltar"):

                    xalign 0.5
                    text_size 30

                    action Hide("minigame_destilaria_md")

    key "game_menu" action If(

        jogo.fase in ("preparar", "jogar"),

        Function(jogo.falhar, reputacao_texto_md("Tentativa cancelada.", "Attempt canceled.")),

        Hide("minigame_destilaria_md")

    )

    key "rollback" action NullAction()
    key "rollforward" action NullAction()


# ==========================================
# PRODUCAO AUTOMATICA E VENDAS
# ==========================================

init python:

    # Purchase prices are editable balance values, per ingredient.
    DESTILARIA_PRECOS_INGREDIENTES_MD = {
        "mel": 8, "agua": 2, "cevada": 6, "lupulo": 6, "uvas": 10, "acucar": 4,
    }

    def destilaria_comprar_ingrediente_md(item_id, quantidade):
        s = renpy.store
        if not negocio_ativo_md("bebidas") or s.comodo_atual != "destilaria":
            return False
        if item_id not in DESTILARIA_PRECOS_INGREDIENTES_MD or quantidade not in (1, 10, 25):
            return False
        if quantidade > md_armazem_vagas_md(item_id):
            renpy.notify(reputacao_texto_md("Sem espaço para este pedido no armazém.", "Not enough warehouse space for this order."))
            return False
        preco = DESTILARIA_PRECOS_INGREDIENTES_MD[item_id] * quantidade
        if not gastar_ouro(preco, "Distillery Ingredients: " + INGREDIENTES_DESTILARIA_MD[item_id]):
            return False
        renpy.retain_after_load()
        s.destilaria_pedidos_ingredientes_md.append((s.dia_atual + 1, item_id, quantidade))
        renpy.notify("Order placed. Delivery tomorrow.")
        renpy.restart_interaction()
        return True

    def destilaria_entregar_ingredientes_md(dia):
        s = renpy.store
        pendentes = []
        for entrega, item_id, quantidade in s.destilaria_pedidos_ingredientes_md:
            if entrega <= dia:
                vagas = max(0, md_armazem_capacidade_md() - quantidade_armazem(item_id))
                recebido = min(quantidade, vagas)
                if recebido:
                    s.armazem_quantidades[item_id] = quantidade_armazem(item_id) + recebido
                if recebido < quantidade:
                    pendentes.append((dia + 1, item_id, quantidade - recebido))
            else:
                pendentes.append((entrega, item_id, quantidade))
        s.destilaria_pedidos_ingredientes_md[:] = pendentes

    def mansao_custo_alimentacao_md():
        return md_alimentacao_por_morador_md() * (len(md_moradores_ids_md()) + len(subsolo_personagens_disponiveis_md()))

    def mansao_processar_alimentacao_md(dia):
        s = renpy.store
        if dia <= s.mansao_ultimo_dia_alimentacao_md:
            return
        renpy.retain_after_load()
        s.mansao_ultimo_dia_alimentacao_md = dia
        custo = md_alimentacao_por_morador_md()
        for npc in md_moradores_ids_md():
            if s.ouro >= custo:
                gastar_ouro(custo, "Household Upkeep: " + md_morador_nome_md(npc), dia=dia)
            else:
                md_morador_perder_afinidade_md(npc)
                renpy.notify(reputacao_texto_md("{}: alimentação não paga, afinidade -10.", "{}: unpaid meals, affinity -10.").format(md_morador_nome_md(npc)))

        # Record individual meal expenses for everyone housed in the manor.
        # Do not deduct gold twice or impose additional relationship penalties.
        for pessoa in subsolo_personagens_disponiveis_md():
            if s.ouro >= custo:
                gastar_ouro(custo, "Household Upkeep: " + pessoa["nome"], dia=dia)
            else:
                renpy.notify(reputacao_texto_md("{}: alimentação não paga por falta de ouro.", "{}: meal expense unpaid due to insufficient gold.").format(pessoa["nome"]))


    def destilaria_processar_dias_md(dia_anterior, novo_dia):

        global destilaria_ultimo_dia_md
        global destilaria_relatorio_md

        inicio = max(

            dia_anterior + 1,

            destilaria_ultimo_dia_md + 1

        )

        for dia in range(inicio, novo_dia + 1):

            # PROCESSAR SALARIOS E MORAL DO DIA

            mansao_processar_alimentacao_md(dia)
            trabalhadores_processar_dia_md(dia)
            destilaria_entregar_ingredientes_md(dia)
            if not negocio_ativo_md("bebidas"):
                destilaria_ultimo_dia_md = dia
                continue

            # CALCULAR PRODUCAO CONFORME A MORAL

            capacidade = trabalhadores_capacidade_destilaria_md()

            produzidas = 0
            vendidas = 0
            receita_ouro = 0

            # PRODUCAO AUTOMATICA

            for bebida_id, receita in RECEITAS_DESTILARIA_MD.items():

                if not destilaria_bebida_liberada_md(bebida_id):
                    continue

                if not destilaria_dominadas_md.get(
                    bebida_id, False
                ):
                    continue

                meta = destilaria_metas_md.get(
                    bebida_id, 0
                )

                quantidade = min(

                    meta,

                    capacidade,

                    destilaria_possiveis_md(bebida_id)

                )

                if quantidade <= 0:
                    continue

                materiais = destilaria_materiais_md(
                    bebida_id,
                    quantidade
                )

                if not consumir_armazem(materiais):
                    continue

                destilaria_estoque_md[bebida_id] = (

                    destilaria_estoque_md.get(
                        bebida_id, 0
                    ) + quantidade

                )

                capacidade -= quantidade
                produzidas += quantidade


            # VENDER BEBIDAS DO ESTOQUE COMERCIAL

            for bebida_id, receita in RECEITAS_DESTILARIA_MD.items():

                quantidade = destilaria_estoque_md.get(
                    bebida_id, 0
                )

                if quantidade <= 0:
                    continue

                receita_ouro += (

                    quantidade * md_destilaria_preco_venda_md(bebida_id)

                )

                vendidas += quantidade

                destilaria_estoque_md[bebida_id] = 0


            # SALVAR RESULTADO DIARIO

            destilaria_relatorio_md = {

                "dia": dia,
                "produzidas": produzidas,
                "vendidas": vendidas,
                "ouro": receita_ouro,

            }

            destilaria_ultimo_dia_md = dia

            # REGISTRAR AS VENDAS NO DIA CORRETO

            if receita_ouro > 0:

                ganhar_ouro(
                    receita_ouro,
                    "Venda de bebidas",
                    dia=dia
                )


# =============================================================
# MEDIEVAL DOMINION - LOJA DE MERCADORIAS DA MIRA
# Integra com inventario_global, economia_global e relacionamentos
# =============================================================

init python:

    # Preços de compra e revenda em ouro. None indica item sem revenda.
    MIRA_MERCADORIAS_MD = {
        "erva_vermelha": (30, 8),
        "erva_azul": (30, 8),
        "erva_verde": (30, 8),
        "ferro": (70, 22),
        "cobre": (50, 17),
        "bronze": (100, 30),
        "rosa": (45, None),
        "chocolate": (80, None),
        "buque_flores": (125, None),
    }

    # Valor padrao compartilhado com o sistema de presentes da Silas.
    MIRA_PRESENTES_MD = PRESENTES_SILAS

    def mira_itens_mercado_md(vendendo=False):
        return [
            item_id for item_id, precos in MIRA_MERCADORIAS_MD.items()
            if item_id in ITENS_INVENTARIO and (not vendendo or precos[1] is not None)
        ]

    def mira_mercado_comprar_md(item_id):
        if item_id not in mira_itens_mercado_md():
            renpy.notify("Mercadoria indisponivel.")
            return

        preco = MIRA_MERCADORIAS_MD[item_id][0]
        if renpy.store.ouro < preco:
            renpy.notify("Ouro insuficiente.")
            return
        if renpy.store.inventario_quantidades.get(item_id, 0) >= LIMITE_PESSOAL:
            renpy.notify("Limite deste item no inventario.")
            return

        if not gastar_ouro(preco, "Compra na loja da Mira"):
            return

        if not adicionar_item(item_id, 1):
            # Reembolso em caso de falha para nao perder ouro.
            ganhar_ouro(preco, "Estorno - Loja da Mira")
            renpy.notify("Sem espaco para a mercadoria; compra estornada.")
            return

        renpy.notify("Comprou 1 {}.".format(ITENS_INVENTARIO[item_id]["nome"]))
        renpy.restart_interaction()

    def mira_mercado_vender_md(item_id):
        if item_id not in mira_itens_mercado_md(vendendo=True):
            renpy.notify("A loja nao compra essa mercadoria.")
            return
        if renpy.store.inventario_quantidades.get(item_id, 0) < 1:
            renpy.notify("Voce nao possui este item.")
            return
        if not remover_item(item_id, 1):
            renpy.notify("Nao foi possivel remover o item.")
            return

        preco = MIRA_MERCADORIAS_MD[item_id][1]
        ganhar_ouro(preco, "Venda na loja da Mira")
        renpy.notify("Vendeu 1 {}.".format(ITENS_INVENTARIO[item_id]["nome"]))
        renpy.restart_interaction()

    def mira_interacao_loja_md(tipo, item_id=None):
        s = renpy.store
        dia = s.dia_atual
        chave = ("mira", tipo)
        if s.romance_interacoes_diarias.get(chave, -1) == dia:
            renpy.notify("Voce ja realizou esta interacao com Mira hoje.")
            return False

        if (tipo == "presentear" and s.mira_coracoes >= 5
                and s.mira_confianca >= 100):
            renpy.notify("Relacionamento no nivel maximo.")
            return False

        ganho = 0
        if tipo == "conversar":
            ganho = md_bonus_conversa_salao_md("mira", 2) if md_morador_no_quarto_md("mira") else 2
            s.mira_confianca = min(100, s.mira_confianca + 1)
            mensagem = md_eventos_fala_md("mira", "conversar")
        elif tipo == "flertar":
            if s.mira_coracoes * 100 + s.mira_afinidade < 30:
                renpy.notify("Voce precisa de 30 pontos de afinidade para flertar.")
                return False
            ganho = 5
            mensagem = md_eventos_fala_md("mira", "flertar")
        elif tipo == "presentear":
            if item_id not in MIRA_PRESENTES_MD or item_id not in ITENS_INVENTARIO:
                renpy.notify("Presente indisponivel.")
                return False
            if s.inventario_quantidades.get(item_id, 0) < 1:
                renpy.notify("Voce nao possui esse presente.")
                return False
            if not remover_item(item_id, 1):
                renpy.notify("Nao foi possivel entregar o presente.")
                return False
            premio = MIRA_PRESENTES_MD[item_id]
            ganho = premio["afinidade"]
            s.mira_confianca = min(100, s.mira_confianca + premio["confianca"])
            mensagem = "Mira agradece pelo presente."
        else:
            return False

        renpy.retain_after_load()
        s.mira_conhecida = True
        s.mira_afinidade = min(100, s.mira_afinidade + ganho)
        s.romance_interacoes_diarias[chave] = dia
        if renpy.get_screen("md_mira_loja_menu_global"):
            renpy.set_screen_variable("fala", mensagem, screen="md_mira_loja_menu_global")
        renpy.notify(__("{} Afinidade +{}.").format(__(mensagem), ganho))
        renpy.restart_interaction()
        return True


# Clique invisivel sobre a Mira ja desenhada no fundo da loja.
screen md_mira_loja_personagem_global():
    # Sem sprite extra: o retrato aparece apenas na conversa.
    zorder 30
    if not md_morador_em_casa_md("mira"):
        button:
            xpos 1040
            ypos 220
            xsize 550
            ysize 730
            background None
            hover_background None
            action [SetVariable("mira_conhecida", True), Show("md_mira_loja_menu_global")]
            tooltip "Conversar com Mira"


screen md_mira_loja_menu_global():
    modal True
    zorder 220
    default fala = md_eventos_fala_md("mira", "saudacao")
    default secao = ""

    add Solid("#00000088")

    $ imagem_mira = "images/npcs/mira_normal.png" if renpy.loadable("images/npcs/mira_normal.png") else None
    if imagem_mira:
        add Transform(imagem_mira, xysize=(620, 900), fit="contain"):
            xpos -180
            ypos 300
            zoom 2.0

    use md_botao_convite_morador_md("mira")

    frame:
        xpos 650
        ypos 675
        xsize 1170
        ysize 365
        background md_painel_conversa_abas_md()
        padding (30, 46, 30, 24)

        vbox:
            spacing 12
            text "Mira - {}/5 coracoes".format(mira_coracoes):
                size 36
                color "#E9C477"
            text fala:
                size 25
                color "#FFFFFF"
                xmaximum 1090

            hbox:
                spacing 22
                imagebutton:
                    idle md_botao_conversa_arte_md("conversa", 240)
                    hover md_botao_conversa_arte_md("conversa", 240, 0.14)
                    insensitive md_botao_conversa_arte_md("conversa", 240, -0.30)
                    action SetScreenVariable("secao", "conversa")
                imagebutton:
                    idle md_botao_conversa_arte_md("missao", 240)
                    hover md_botao_conversa_arte_md("missao", 240, 0.14)
                    insensitive md_botao_conversa_arte_md("missao", 240, -0.30)
                    action [Function(md_mira_renovar_entrega_md), Show("md_missoes_npc_md", npc="mira")]
                imagebutton:
                    idle md_botao_conversa_arte_md("loja", 240)
                    hover md_botao_conversa_arte_md("loja", 240, 0.14)
                    insensitive md_botao_conversa_arte_md("loja", 240, -0.30)
                    action SetScreenVariable("secao", "loja")
                imagebutton:
                    idle md_botao_conversa_arte_md("sair", 180)
                    hover md_botao_conversa_arte_md("sair", 180, 0.14)
                    insensitive md_botao_conversa_arte_md("sair", 180, -0.30)
                    action Hide("md_mira_loja_menu_global")

            if secao == "conversa":
                frame:
                    xsize 1080
                    padding (16, 12)
                    background md_fundo_barra_conversa_md()
                    hbox:
                        spacing 24
                        imagebutton:
                            idle md_botao_conversa_arte_md("eventos", 170)
                            hover md_botao_conversa_arte_md("eventos", 170, 0.14)
                            insensitive md_botao_conversa_arte_md("eventos", 170, -0.30)
                            action Show("md_eventos_coracoes_md", npc="mira")
                        imagebutton:
                            idle md_botao_conversa_arte_md("conversar", 170)
                            hover md_botao_conversa_arte_md("conversar", 170, 0.14)
                            insensitive md_botao_conversa_arte_md("conversar", 170, -0.30)
                            action Function(mira_interacao_loja_md, "conversar")
                        imagebutton:
                            idle md_botao_conversa_arte_md("flertar", 155)
                            hover md_botao_conversa_arte_md("flertar", 155, 0.14)
                            insensitive md_botao_conversa_arte_md("flertar", 155, -0.30)
                            action Function(mira_interacao_loja_md, "flertar")
                        imagebutton:
                            idle md_botao_conversa_arte_md("presentear", 180)
                            hover md_botao_conversa_arte_md("presentear", 180, 0.14)
                            insensitive md_botao_conversa_arte_md("presentear", 180, -0.30)
                            action [Hide("md_mira_loja_menu_global"), Show("md_mira_loja_presentes_global")]
                        use md_botao_acoes_npc_md("mira")
            elif secao == "loja":
                frame:
                    xsize 1080
                    padding (16, 12)
                    background md_fundo_barra_conversa_md()
                    hbox:
                        spacing 45
                        if md_missoes_estado_md("silas_pacote") == "andamento":
                            textbutton __("Pacote de Silas"):
                                yalign 0.5
                                text_size 23
                                action Function(md_missoes_pegar_pacote_md)
                        for modo in ("comprar", "vender"):
                            use md_botao_loja_arte_md(modo, [Hide("md_mira_loja_menu_global"), Show("md_mira_loja_comercio_global", modo=modo)])

    key "K_ESCAPE" action Hide("md_mira_loja_menu_global")

screen md_mira_loja_presentes_global():
    modal True
    zorder 220
    add Solid("#000000BB")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 740
        background Solid("#211923F5")
        padding (35, 30)
        vbox:
            spacing 18
            text "Presentear Mira":
                size 38
                color "#F1D296"
            for item_id, ganho in MIRA_PRESENTES_MD.items():
                if item_id in ITENS_INVENTARIO:
                    textbutton __("{} ({} no inventario)").format(
                        ITENS_INVENTARIO[item_id]["nome"],
                        inventario_quantidades.get(item_id, 0)
                    ):
                        action Function(mira_interacao_loja_md, "presentear", item_id)
            textbutton __("Voltar"):
                action [Hide("md_mira_loja_presentes_global"), Show("md_mira_loja_menu_global")]
    key "K_ESCAPE" action [Hide("md_mira_loja_presentes_global"), Show("md_mira_loja_menu_global")]


screen md_mira_loja_comercio_global(modo="comprar"):
    modal True
    zorder 220
    add Solid("#000000BB")

    $ voltar = [Hide("md_mira_loja_comercio_global"), Show("md_mira_loja_menu_global")]
    $ vendendo = modo == "vender"
    $ modo_arte = "vender" if vendendo else "comprar"
    $ transacao = mira_mercado_vender_md if vendendo else mira_mercado_comprar_md
    $ indice_preco = 1 if vendendo else 0
    $ rotulo_acao = __("Vender") if vendendo else __("Comprar")
    $ titulo = reputacao_texto_md("Vender mercadorias", "Sell goods") if vendendo else reputacao_texto_md("Comprar mercadorias", "Buy goods")
    $ arte_voltar = "images/ui/menu/reformas/botao.svg"
    $ arte_moedas = "images/menu_conversa/botao_comprar.png"

    frame:
        align (0.5, 0.5)
        xsize 1320
        padding (42, 94, 42, 82)
        background Frame("images/menu_conversa/fundo_menu.png", 64, 52)

        vbox:
            spacing 16

            fixed:
                xysize (1236, 75)
                text titulo:
                    align (0.5, 0.45)
                    size 46
                    bold True
                    color "#FFE4A5"
                    outlines [(2, "#331407", 0, 0), (3, "#160808BB", 1, 2)]

                frame:
                    align (1.0, 0.45)
                    padding (1, 1)
                    background Solid("#9B6539")
                    frame:
                        xminimum 184
                        padding (11, 5, 14, 5)
                        background Solid("#28170E")
                        hbox:
                            spacing 11
                            yalign 0.5
                            add Transform(arte_moedas, crop=(73, 38, 139, 100), xysize=(52, 38)):
                                yalign 0.5
                            vbox:
                                text reputacao_texto_md("OURO", "GOLD"):
                                    size 16
                                    bold True
                                    kerning 1.2
                                    color "#E8B866"
                                text formatar_ouro(ouro):
                                    size 26
                                    bold True
                                    color "#FFF0C6"

                add Solid("#A77846"):
                    align (0.5, 1.0)
                    xysize (1236, 2)

            vpgrid:
                cols 3
                xysize (1236, 358 if vendendo else 546)
                spacing 18
                mousewheel True
                draggable True

                for item_id in mira_itens_mercado_md(vendendo=vendendo):
                    $ nome = __(ITENS_INVENTARIO[item_id]["nome"])
                    $ imagem = IMAGENS_ITENS.get(item_id)
                    $ preco = MIRA_MERCADORIAS_MD[item_id][indice_preco]
                    $ preco_texto = __("{} ouro").format(formatar_ouro(preco))
                    $ qtd = inventario_quantidades.get(item_id, 0)
                    $ quantidade_texto = reputacao_texto_md("Possui: {}", "Owned: {}").format(qtd)
                    $ pode_negociar = qtd > 0 if vendendo else ouro >= preco and qtd < LIMITE_PESSOAL
                    $ descricao = "{} · {} · {}".format(rotulo_acao, nome, preco_texto)
                    if vendendo:
                        $ descricao += " · " + quantidade_texto
                    button:
                        xysize (400, 170)
                        padding (2, 2)
                        background Solid("#7B553C")
                        hover_background Solid("#F0B960")
                        insensitive_background Solid("#513940")
                        alt descricao
                        sensitive pode_negociar
                        action Function(transacao, item_id)

                        fixed:
                            add Solid("#301D22")
                            if imagem:
                                add Transform(imagem, xysize=(146, 146), fit="contain"):
                                    pos (9, 10)

                            add Solid("#6D4B3C"):
                                pos (156, 20)
                                xysize (1, 126)

                            vbox:
                                xpos 168
                                yalign 0.5
                                xmaximum 220
                                spacing 6
                                text nome:
                                    size 24
                                    bold True
                                    color "#FFF0D1"
                                hbox:
                                    spacing 10
                                    text preco_texto:
                                        size 24
                                        color "#EDC076"
                                    if vendendo:
                                        text quantidade_texto:
                                            yalign 0.5
                                            size 19
                                            color ("#E6CDB4" if qtd > 0 else "#B3A29B")
                                add Transform(md_botao_conversa_arte_md(modo_arte, 158, 0.0 if pode_negociar else -0.30), xysize=(158, 43))

            if not vendendo:
                $ nome_receita = reputacao_texto_md("Receita de cerveja", "Beer recipe")
                $ preco_receita = __("{} ouro").format(formatar_ouro(DESTILARIA_PRECO_RECEITA_CERVEJA_MD))
                $ estado_receita = reputacao_texto_md("Adquirida", "Purchased") if destilaria_receita_cerveja_md else preco_receita
                $ pode_comprar_receita = not destilaria_receita_cerveja_md and ouro >= DESTILARIA_PRECO_RECEITA_CERVEJA_MD and comodo_atual == "loja_mercadorias"

                button:
                    xysize (1236, 84)
                    padding (2, 2)
                    background Solid("#7B553C")
                    hover_background Solid("#F0B960")
                    insensitive_background Solid("#513940")
                    sensitive pode_comprar_receita
                    alt "{} · {}".format(nome_receita, estado_receita)
                    action Function(destilaria_comprar_receita_cerveja_md)

                    fixed:
                        add Solid("#301D22")
                        add Transform("images/ui/hud/livro_relatorio.png", xysize=(63, 63), fit="contain"):
                            xpos 15
                            yalign 0.5
                        vbox:
                            xpos 94
                            yalign 0.5
                            spacing 4
                            text nome_receita:
                                size 24
                                bold True
                                color "#FFF0D1"
                            text estado_receita:
                                size 23
                                color "#EDC076"
                        if not destilaria_receita_cerveja_md:
                            add Transform(md_botao_conversa_arte_md("comprar", 158, 0.0 if pode_comprar_receita else -0.30), xysize=(158, 43)):
                                align (1.0, 0.5)
                                xoffset -16

            button:
                xysize (208, 58)
                padding (0, 0)
                background Transform(arte_voltar, xysize=(208, 58))
                hover_background Transform(arte_voltar, xysize=(208, 58), matrixcolor=BrightnessMatrix(0.15))
                alt __("Voltar")
                action voltar
                hbox:
                    align (0.5, 0.5)
                    spacing 11
                    text "‹":
                        yalign 0.5
                        size 34
                        color "#E7AF57"
                    text __("Voltar"):
                        yalign 0.5
                        size 25
                        bold True
                        style "md_painel_arte_text"

    key "K_ESCAPE" action voltar


# ==============================================================
# MEDIEVAL DOMINION - LOJAS ESPECIALIZADAS: LYRA E FREYA
# ==============================================================
# Lyra compra ervas e vende pocoes a precos elevados.
# Freya compra minerios e vende armas a precos elevados.
# Armas usam inventario_equipamentos; demais usam inventario_quantidades.

init python:
    MD_LOJAS_ESPECIALIZADAS = {
        "lyra": {
            "nome": "Lyra - Loja de Pocoes",
            "compra": {
                "erva_vermelha": 18,
                "erva_azul": 22,
                "erva_verde": 16,
            },
            "venda": {
                "pocao_vida": 320,
                "pocao_mana": 360,
                "pocao_ataque": 580,
                "pocao_defesa": 580,
            },
        },
        "freya": {
            "nome": "Freya - Ferraria",
            "compra": {
                "ferro": 35,
                "cobre": 28,
                "bronze": 45,
            },
            "venda": {
                "espada_cobre": 850,
                "espada_ferro": 1400,
                # Receitas de ferro sao adquiridas separadamente para a forja.
                # Aco/obsidiana ficam reservados para versoes futuras.
            },
        },
    }


    # Seleciona a arte real que estiver disponivel no projeto.
    # Imagens JPG sao aceitas e os PNGs half continuam como fallback.
    def md_retrato_loja_especializada(loja):
        base = "lyra" if loja == "lyra" else "freya"
        for candidato in (
            "images/npcs/{}_normal.png".format(base),
            "images/npcs/{}_normal.jpg".format(base),
            "images/npcs/{}_normal_half.png".format(base),
            "images/npcs/{}_normal_half.jpg".format(base),
            "images/npcs/{}_fullbody.jpg".format(base),
        ):
            if renpy.loadable(candidato):
                return candidato
        return None

    def md_loja_social_interagir(loja, tipo, item_id=None):
        s = renpy.store
        chave = (loja, tipo)
        nome = "Lyra" if loja == "lyra" else "Freya"
        falas = {
            "lyra": {
                "conversar": "Lyra: Minhas pocoes exigem ingredientes de alta qualidade.",
                "flertar": "Lyra sorri: Voce sabe como impressionar uma alquimista.",
                "presentear": "Lyra: Que presente encantador! Obrigada.",
            },
            "freya": {
                "conversar": "Freya: Uma boa espada comeca com um bom metal.",
                "flertar": "Freya sorri: Voce e mais ousado do que parece.",
                "presentear": "Freya: Eu nao esperava isso. Obrigada!",
            },
        }
        fala = None
        if s.romance_interacoes_diarias.get(chave, -1) == s.dia_atual:
            fala = "Voce ja realizou esta interacao hoje."
        elif tipo == "flertar" and (getattr(s, loja + "_afinidade") + 100 * getattr(s, loja + "_coracoes")) < 30:
            fala = __("Voce precisa de 30 de afinidade para flertar com {}.").format(nome)
        elif tipo == "presentear":
            if (getattr(s, loja + "_coracoes") >= 5
                    and getattr(s, loja + "_confianca") >= 100):
                fala = "Relacionamento no nivel maximo."
            elif item_id not in PRESENTES_SILAS:
                fala = "Escolha um presente valido."
            elif s.inventario_quantidades.get(item_id, 0) < 1:
                fala = "Voce nao possui esse presente."
            elif not remover_item(item_id, 1):
                fala = "Nao foi possivel entregar o presente."
        if fala is None:
            premio = PRESENTES_SILAS.get(item_id, {}) if tipo == "presentear" else {}
            ganho = (md_bonus_conversa_salao_md(loja, 2) if md_morador_no_quarto_md(loja) else 2) if tipo == "conversar" else (5 if tipo == "flertar" else premio.get("afinidade", 0))
            renpy.retain_after_load()
            setattr(s, loja + "_conhecida", True)
            setattr(s, loja + "_afinidade", min(100, getattr(s, loja + "_afinidade") + ganho))
            if tipo in ("conversar", "presentear"):
                ganho_conf = 1 if tipo == "conversar" else premio.get("confianca", 0)
                setattr(s, loja + "_confianca", min(100, getattr(s, loja + "_confianca") + ganho_conf))
            s.romance_interacoes_diarias[chave] = s.dia_atual
            fala_base = md_eventos_fala_md(loja, tipo) if tipo in ("conversar", "flertar") else falas[loja][tipo]
            fala = __("{} (+{} afinidade)").format(__(fala_base), ganho)
        if renpy.get_screen("md_loja_especializada_menu"):
            renpy.set_screen_variable("fala", __(fala), screen="md_loja_especializada_menu")
        renpy.notify(__(fala))
        renpy.restart_interaction()
        return fala

    def md_loja_especializada_itens(loja, modo):
        dados = MD_LOJAS_ESPECIALIZADAS.get(loja, {})
        tabela = dados.get("venda" if modo == "comprar" else "compra", {})
        catalogo = CATALOGO_EQUIPAMENTOS if loja == "freya" and modo == "comprar" else ITENS_INVENTARIO
        return [item_id for item_id in tabela if item_id in catalogo]

    def md_loja_especializada_nome(loja, modo, item_id):
        if loja == "freya" and modo == "comprar":
            return CATALOGO_EQUIPAMENTOS[item_id]["nome"]
        return ITENS_INVENTARIO[item_id]["nome"]

    def md_loja_especializada_quantidade(loja, modo, item_id):
        if loja == "freya" and modo == "comprar":
            return inventario_equipamentos.get(item_id, 0)
        return inventario_quantidades.get(item_id, 0)

    def md_loja_especializada_transacao(loja, modo, item_id):
        dados = MD_LOJAS_ESPECIALIZADAS.get(loja)
        if not dados or modo not in ("comprar", "vender"):
            return False
        tabela = dados["venda" if modo == "comprar" else "compra"]
        if item_id not in tabela:
            return False
        preco = tabela[item_id]
        nome = md_loja_especializada_nome(loja, modo, item_id)
        if modo == "comprar" and loja == "freya" and (item_id == "espada_aco" or "obsidiana" in item_id):
            renpy.notify("Equipamento reservado para versao futura.")
            return False
        if modo == "comprar" and loja == "freya" and renpy.store.freya_coracoes < md_loja_coracoes_requisito_md(loja, item_id):
            renpy.notify("Coracoes insuficientes com Freya para esta arma.")
            return False
        if modo == "comprar":
            if renpy.store.ouro < preco:
                renpy.notify("Ouro insuficiente.")
                return False
            if loja == "freya":
                if inventario_equipamentos.get(item_id, 0) >= LIMITE_PESSOAL:
                    renpy.notify("Limite de equipamentos atingido.")
                    return False
                if not gastar_ouro(preco, "Compra na ferraria de Freya"):
                    return False
                inventario_equipamentos[item_id] = inventario_equipamentos.get(item_id, 0) + 1
            else:
                if inventario_quantidades.get(item_id, 0) >= LIMITE_PESSOAL:
                    renpy.notify("Inventario cheio para este item.")
                    return False
                if not gastar_ouro(preco, "Compra na loja de Lyra"):
                    return False
                if not adicionar_item(item_id, 1):
                    ganhar_ouro(preco, "Estorno de compra na loja de Lyra")
                    renpy.notify("Compra estornada: sem espaco.")
                    return False
            renpy.notify("Comprou 1 {}.".format(nome))
        else:
            if inventario_quantidades.get(item_id, 0) < 1:
                renpy.notify("Voce nao possui esse material.")
                return False
            if not remover_item(item_id, 1):
                renpy.notify("Nao foi possivel vender este material.")
                return False
            ganhar_ouro(preco, "Venda de material para {}".format(loja.capitalize()))
            renpy.notify("Vendeu 1 {}.".format(nome))
        renpy.restart_interaction()
        return True


# Hotspots invisiveis: Lyra e Freya ja aparecem nos fundos das lojas.
# Os retratos grandes continuam aparecendo nas conversas.
default md_loja_conversa_ativa = False

screen md_loja_npc_especializada(loja):
    zorder 30
    if not md_morador_em_casa_md(loja):
        button:
            xpos 1040
            ypos 220
            xsize 550
            ysize 730
            background None
            hover_background None
            action [
                SetVariable("lyra_conhecida" if loja == "lyra" else "freya_conhecida", True),
                SetVariable("md_loja_conversa_ativa", True),
                Show("md_loja_especializada_menu", loja=loja)
            ]
            tooltip ("Conversar com Lyra" if loja == "lyra" else "Conversar com Freya")


screen md_loja_especializada_menu(loja):
    modal True
    zorder 220
    default fala = md_eventos_fala_md(loja, "saudacao")
    default secao = ""

    add Solid("#00000088")
    $ imagem_npc = md_retrato_loja_especializada(loja)
    if imagem_npc:
        add Transform(imagem_npc, xysize=(620, 900), fit="contain"):
            xpos -180
            ypos 300
            zoom 2.0

    use md_botao_convite_morador_md(loja)

    frame:
        xpos 650
        ypos 675
        xsize 1170
        ysize 365
        background md_painel_conversa_abas_md()
        padding (30, 46, 30, 24)

        vbox:
            spacing 12
            text "{} - {}/5 coracoes".format(
                "Lyra" if loja == "lyra" else "Freya",
                lyra_coracoes if loja == "lyra" else freya_coracoes
            ):
                size 36
                color "#E9C477"

            text fala:
                size 25
                color "#FFFFFF"
                xmaximum 1090

            hbox:
                spacing 22
                imagebutton:
                    idle md_botao_conversa_arte_md("conversa", 240)
                    hover md_botao_conversa_arte_md("conversa", 240, 0.14)
                    insensitive md_botao_conversa_arte_md("conversa", 240, -0.30)
                    action SetScreenVariable("secao", "conversa")
                imagebutton:
                    idle md_botao_conversa_arte_md("missao", 240)
                    hover md_botao_conversa_arte_md("missao", 240, 0.14)
                    insensitive md_botao_conversa_arte_md("missao", 240, -0.30)
                    action Show("md_missoes_npc_md", npc=loja)
                imagebutton:
                    idle md_botao_conversa_arte_md("loja", 240)
                    hover md_botao_conversa_arte_md("loja", 240, 0.14)
                    insensitive md_botao_conversa_arte_md("loja", 240, -0.30)
                    action SetScreenVariable("secao", "loja")
                imagebutton:
                    idle md_botao_conversa_arte_md("sair", 180)
                    hover md_botao_conversa_arte_md("sair", 180, 0.14)
                    insensitive md_botao_conversa_arte_md("sair", 180, -0.30)
                    action [
                        SetVariable("md_loja_conversa_ativa", False),
                        Hide("md_loja_especializada_menu")
                    ]

            if secao == "conversa":
                frame:
                    xsize 1080
                    padding (16, 12)
                    background md_fundo_barra_conversa_md()
                    hbox:
                        spacing 24
                        imagebutton:
                            idle md_botao_conversa_arte_md("eventos", 170)
                            hover md_botao_conversa_arte_md("eventos", 170, 0.14)
                            insensitive md_botao_conversa_arte_md("eventos", 170, -0.30)
                            action Show("md_eventos_coracoes_md", npc=loja)
                        imagebutton:
                            idle md_botao_conversa_arte_md("conversar", 170)
                            hover md_botao_conversa_arte_md("conversar", 170, 0.14)
                            insensitive md_botao_conversa_arte_md("conversar", 170, -0.30)
                            action Function(md_loja_social_interagir, loja, "conversar")
                        imagebutton:
                            idle md_botao_conversa_arte_md("flertar", 155)
                            hover md_botao_conversa_arte_md("flertar", 155, 0.14)
                            insensitive md_botao_conversa_arte_md("flertar", 155, -0.30)
                            action Function(md_loja_social_interagir, loja, "flertar")
                        imagebutton:
                            idle md_botao_conversa_arte_md("presentear", 180)
                            hover md_botao_conversa_arte_md("presentear", 180, 0.14)
                            insensitive md_botao_conversa_arte_md("presentear", 180, -0.30)
                            action [Hide("md_loja_especializada_menu"), Show("md_loja_especializada_presentes", loja=loja)]
                        use md_botao_acoes_npc_md(loja)

            elif secao == "loja":
                frame:
                    xsize 1080
                    padding (16, 12)
                    background md_fundo_barra_conversa_md()
                    hbox:
                        spacing 45
                        for modo in ("comprar", "vender"):
                            use md_botao_loja_arte_md(modo, [Hide("md_loja_especializada_menu"), Show("md_loja_especializada_comercio", loja=loja, modo=modo)])
                        use md_botao_loja_arte_md("receitas", [Hide("md_loja_especializada_menu"), Show("md_loja_{}_receitas_md".format(loja))])

    key "K_ESCAPE" action [
        SetVariable("md_loja_conversa_ativa", False),
        Hide("md_loja_especializada_menu")
    ]

screen md_loja_especializada_presentes(loja):
    modal True
    zorder 220
    add Solid("#000000BB")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 740
        background Solid("#251018F5")
        padding (35, 30)
        vbox:
            spacing 18
            text ("Presentear Lyra" if loja == "lyra" else "Presentear Freya"):
                size 38
                color "#E9C477"
            for item_id in ("rosa", "chocolate", "buque_flores"):
                if item_id in ITENS_INVENTARIO:
                    textbutton __("{} (Possui: {})").format(ITENS_INVENTARIO[item_id]["nome"], inventario_quantidades.get(item_id, 0)):
                        sensitive inventario_quantidades.get(item_id, 0) > 0
                        action [
                            Function(md_loja_social_interagir, loja, "presentear", item_id),
                            Hide("md_loja_especializada_presentes"),
                            Show("md_loja_especializada_menu", loja=loja)
                        ]
            textbutton __("Voltar"):
                action [Hide("md_loja_especializada_presentes"), Show("md_loja_especializada_menu", loja=loja)]
    key "K_ESCAPE" action [Hide("md_loja_especializada_presentes"), Show("md_loja_especializada_menu", loja=loja)]


screen md_loja_especializada_comercio(loja, modo="comprar"):
    modal True
    zorder 220
    add Solid("#000000BB")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1040
        background Solid("#211923F5")
        padding (40, 30)
        vbox:
            spacing 18
            text ("{} - {}".format("Comprar" if modo == "comprar" else "Vender", MD_LOJAS_ESPECIALIZADAS[loja]["nome"])):
                size 35
                color "#F1D296"
            text __("Ouro: {}").format(formatar_ouro(ouro)):
                size 27
                color "#F1D296"
            for item_id in md_loja_especializada_itens(loja, modo):
                $ preco = MD_LOJAS_ESPECIALIZADAS[loja]["venda" if modo == "comprar" else "compra"][item_id]
                $ qtd = md_loja_especializada_quantidade(loja, modo, item_id)
                $ nome = md_loja_especializada_nome(loja, modo, item_id)
                textbutton __("{} | {} ouro | Possui: {}").format(nome, preco, qtd):
                    sensitive ((ouro >= preco and qtd < LIMITE_PESSOAL and (loja != "freya" or freya_coracoes >= md_loja_coracoes_requisito_md(loja, item_id))) if modo == "comprar" else (qtd > 0))
                    action Function(md_loja_especializada_transacao, loja, modo, item_id)
            if loja == "freya" and modo == "comprar":
                text __("Ferro: 3 coracoes | Aco: 4 coracoes (em breve) | Obsidiana: 5 coracoes (em breve)") size 20 color "#E9C477"
            textbutton __("Voltar"):
                action [Hide("md_loja_especializada_comercio"), Show("md_loja_especializada_menu", loja=loja)]
    key "K_ESCAPE" action [Hide("md_loja_especializada_comercio"), Show("md_loja_especializada_menu", loja=loja)]

# Ingredient orders, delivered into the existing warehouse at the next day change.
screen painel_ingredientes_destilaria_md():
    modal True
    zorder 240

    $ ingles = _preferences.language == "english"
    $ fechar = Hide("painel_ingredientes_destilaria_md")
    $ pode_comprar = negocio_ativo_md("bebidas") and comodo_atual == "destilaria"

    add Solid("#000000B9")
    fixed:
        xysize (1122, 1338)
        at md_painel_arte_central_md(0.76)

        add Transform("images/ui/menu/distillery_menu_ingred_eng.png" if ingles else "images/ui/menu/distillery_menu_ingred.png", crop=(0, 0, 1122, 1338))

        add Solid("#1F080A"):
            pos (437, 357)
            xysize (326, 52)
        text reputacao_texto_md("Ouro: {}", "Gold: {}").format(formatar_ouro(ouro)):
            style "md_painel_arte_text"
            pos (451, 383)
            yanchor 0.5
            size 30
            xmaximum 303

        # The ingredient icons and names are printed in this order.
        for item_id, linha_y in zip(("mel", "agua", "cevada", "lupulo", "uvas", "acucar"), (475, 583, 689, 796, 904, 1012)):
            $ preco = DESTILARIA_PRECOS_INGREDIENTES_MD[item_id]
            $ estoque = quantidade_armazem(item_id)
            $ pendente = md_armazem_pendentes_md(item_id)
            $ vagas = md_armazem_vagas_md(item_id)
            $ nome = __(INGREDIENTES_DESTILARIA_MD[item_id])

            add Solid("#2B1216"):
                pos (180, linha_y + 28)
                xysize (345, 37)
            text reputacao_texto_md("Estoque: {}  |  Pendente: {}", "Stock: {}  |  Pending: {}").format(estoque, pendente):
                style "md_painel_arte_text"
                pos (183, linha_y + 46)
                yanchor 0.5
                size 24
                xmaximum 340

            for lote, botao_x, largura in ((1, 538, 155), (10, 707, 158), (25, 880, 172)):
                $ custo = preco * lote
                $ rotulo = "+{} ({}g)".format(lote, custo)
                $ descricao = reputacao_texto_md("Comprar {} de {} por {} ouro", "Buy {} {} for {} gold").format(lote, nome, custo)
                use md_painel_arte_botao_md((botao_x, linha_y, largura, 57), Function(destilaria_comprar_ingrediente_md, item_id, lote), descricao, pode_comprar and ouro >= custo and vagas >= lote, rotulo)

        use md_painel_arte_botao_md((1007, 156, 92, 89), fechar, reputacao_texto_md("Fechar", "Close"))
        use md_painel_arte_botao_md((369, 1160, 383, 97), fechar, reputacao_texto_md("Voltar", "Back"))

    key "K_ESCAPE" action fechar
    key "game_menu" action fechar
