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

        if pocao_id not in RECEITAS_ALQUIMIA_MD:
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

    $ receita = RECEITAS_ALQUIMIA_MD.get(pocao_selecionada, ())
    $ pode_criar = alquimia_pode_iniciar_md(pocao_selecionada, ingredientes_selecionados)

    add Solid("#000000BB")

    add Transform(
        ("images/ui/menu/menu_alquimia_eng.png" if _preferences.language == "english" else "images/ui/menu/menu_alquimia.png"),
        xysize=(1600, 900),
        fit="contain"
    ):

        xalign 0.5
        yalign 0.5


    # LISTA DE POCOES DO LADO DIREITO
    # Coordenadas provisórias: ajustar de acordo com a arte do menu.

    vbox:

        xpos 420
        ypos 212
        spacing 8

        for pocao_id in RECEITAS_ALQUIMIA_MD:

            if pocao_id in ITENS_INVENTARIO and pocao_id in IMAGENS_ITENS:

                button:

                    xsize 375
                    ysize 79

                    background (Solid("#D9B66A44") if pocao_selecionada == pocao_id else None)
                    hover_background Solid("#D9B66A33")

                    action [
                        SetScreenVariable("pocao_selecionada", pocao_id),
                        SetScreenVariable("ingredientes_selecionados", ())
                    ]

                    tooltip __(ITENS_INVENTARIO[pocao_id]["nome"])

                    hbox:

                        spacing 12
                        yalign 0.5

                        add Transform(
                            IMAGENS_ITENS[pocao_id],
                            xysize=(75, 75),
                            fit="contain"
                        )

                        text __(ITENS_INVENTARIO[pocao_id]["nome"]):

                            yalign 0.5
                            xmaximum 260
                            size 22
                            color "#F4D9A0"
                            bold True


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

        xpos 470
        ypos 785
        spacing 16

        for item_id in listar_ingredientes_alquimia_md():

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


    # BOTAO DE CRIAR POCAO

    button:

        xpos 930
        ypos 598

        xsize 480
        ysize 84

        background None
        hover_background Solid("#FFD70022")
        insensitive_background Solid("#00000066")

        sensitive pode_criar

        action [
            Function(iniciar_qte_alquimia_md, pocao_selecionada, ingredientes_selecionados),
            SetScreenVariable("ingredientes_selecionados", ())
        ]

        tooltip "Criar poção"


    # FECHAR MENU

    textbutton "Voltar":

        xpos 1700
        ypos 950

        text_size 30
        text_color "#E9C477"

        action Hide("painel_alquimia_md")

    key "K_ESCAPE" action Hide("painel_alquimia_md")


# ==========================================
# MEDIEVAL DOMINION - MINIGAME DE ALQUIMIA
# ==========================================

init python:

    import time as tempo_qte_alquimia_md
    import math as math_qte_alquimia_md

    SETAS_QTE_ALQUIMIA_MD = {

        "K_UP": "images/ui/hud/seta_norte.png",
        "K_DOWN": "images/ui/hud/seta_sul.png",
        "K_LEFT": "images/ui/hud/seta_leste.png",
        "K_RIGHT": "images/ui/hud/seta_oeste.png",

    }


    class AlquimiaQTEMD(object):

        def __init__(self, pocao_id):

            self.pocao_id = pocao_id

            # CONFIGURACAO DO MINIGAME

            self.quantidades = (5, 6, 7)

            self.rodada = 0
            self.posicao = 0
            self.fase = "preparar"
            self.mensagem = ""

            # GERAR SEQUENCIAS ALEATORIAS

            self.sequencias = [

                tuple(
                    renpy.random.choice(
                        tuple(SETAS_QTE_ALQUIMIA_MD)
                    )
                    for i in range(quantidade)
                )

                for quantidade in self.quantidades

            ]

            # CONTAGEM REGRESSIVA INICIAL

            self.restante = 3.0

            self.prazo = (
                tempo_qte_alquimia_md.monotonic() + 3.0
            )


        # ==========================================
        # INICIAR ETAPA
        # ==========================================

        def iniciar_rodada(self):

            self.fase = "jogar"
            self.posicao = 0
            self.restante = 3.0

            self.prazo = (
                tempo_qte_alquimia_md.monotonic() + 3.0
            )


        # ==========================================
        # ATUALIZAR TEMPORIZADOR
        # ==========================================

        def atualizar(self):

            if self.fase not in ("preparar", "jogar"):
                return

            self.restante = max(
                0.0,
                self.prazo -
                tempo_qte_alquimia_md.monotonic()
            )

            if self.restante <= 0:

                if self.fase == "preparar":

                    self.iniciar_rodada()

                elif self.fase == "jogar":

                    self.falhar("O tempo acabou!")


        # ==========================================
        # VERIFICAR TECLA PRESSIONADA
        # ==========================================

        def pressionar(self, tecla):

            if self.fase != "jogar":
                return

            self.atualizar()

            if self.fase != "jogar":
                return

            sequencia = self.sequencias[self.rodada]

            # TECLA INCORRETA

            if tecla != sequencia[self.posicao]:

                self.falhar("Sequência incorreta!")

                return

            # TECLA CORRETA

            self.posicao += 1

            # ETAPA CONCLUIDA

            if self.posicao >= len(sequencia):

                if self.rodada == 2:

                    if alquimia_finalizar_md(self.pocao_id):

                        self.fase = "sucesso"

                        self.mensagem = (
                            ITENS_INVENTARIO[self.pocao_id]["nome"]
                            + " criada com sucesso!"
                            + "\nIngredientes consumidos."
                            + "\nPoção enviada ao inventário pessoal."
                        )

                    else:

                        self.falhar("Não foi possível fabricar a poção.")

                else:

                    self.rodada += 1

                    self.iniciar_rodada()


        # ==========================================
        # FALHA NO MINIGAME
        # ==========================================

        def falhar(self, motivo):

            self.fase = "falha"

            self.mensagem = (
                motivo
                + "\nNenhuma poção foi criada."
                + "\nOs ingredientes foram perdidos."
            )

            self.restante = 0.0


    # ABRIR MINIGAME

    def iniciar_qte_alquimia_md(pocao_id, selecionados):

        if renpy.get_screen("qte_alquimia_md"):
            return

        if not alquimia_pode_iniciar_md(
            pocao_id,
            selecionados
        ):
            return

        # PREPARAR MINIGAME

        jogo = AlquimiaQTEMD(pocao_id)

        # CONSUMIR INGREDIENTES DO ARMAZEM

        ingredientes = alquimia_quantidades_md(pocao_id)

        if not consumir_armazem(ingredientes):
            return

        # INICIAR MINIGAME

        renpy.show_screen(
            "qte_alquimia_md",
            jogo=jogo
        )

        renpy.restart_interaction()


# ==========================================
# INTERFACE DO MINIGAME
# ==========================================

screen qte_alquimia_md(jogo):

    modal True
    zorder 300

    add Solid("#000000CC")

    # TEMPORIZADOR EM TEMPO REAL

    if jogo.fase in ("preparar", "jogar"):

        timer 0.05 repeat True modal True action Function(
            jogo.atualizar
        )


    # ==========================================
    # CONTAGEM REGRESSIVA
    # ==========================================

    if jogo.fase == "preparar":

        vbox:

            xalign 0.5
            yalign 0.5
            spacing 25

            text "PREPARE-SE":

                xalign 0.5
                size 55
                bold True
                color "#E9C477"

            text str(
                int(math_qte_alquimia_md.ceil(jogo.restante))
            ):

                xalign 0.5
                size 150
                bold True
                color "#F4D9A0"

            text "Pressione as setas na ordem correta":

                xalign 0.5
                size 30
                color "#FFFFFF"


    # ==========================================
    # MINIGAME ATIVO
    # ==========================================

    elif jogo.fase == "jogar":

        key "K_UP" action Function(
            jogo.pressionar, "K_UP"
        )

        key "K_DOWN" action Function(
            jogo.pressionar, "K_DOWN"
        )

        key "K_LEFT" action Function(
            jogo.pressionar, "K_LEFT"
        )

        key "K_RIGHT" action Function(
            jogo.pressionar, "K_RIGHT"
        )


        frame:

            xalign 0.5
            yalign 0.5

            xsize 1100

            padding (45, 40)

            background Solid("#251018F5")

            vbox:

                spacing 35
                xalign 0.5

                text "ALQUIMIA":

                    xalign 0.5
                    size 45
                    bold True
                    color "#E9C477"


                text "Etapa {}/3".format(jogo.rodada + 1):

                    xalign 0.5
                    size 32
                    color "#F4D9A0"


                # TEMPO RESTANTE

                text "{:.1f} segundos".format(jogo.restante):

                    xalign 0.5
                    size 38

                    color (
                        "#FF5555"
                        if jogo.restante <= 1
                        else "#F4D9A0"
                    )


                # BARRA DE TEMPO

                bar:

                    value StaticValue(
                        jogo.restante, 3.0
                    )

                    xalign 0.5
                    xsize 850
                    ysize 20

                    left_bar Solid("#D6AD54")
                    right_bar Solid("#4A2525")


                # SEQUENCIA DE SETAS

                hbox:

                    xalign 0.5
                    spacing 15

                    for i, tecla in enumerate(
                        jogo.sequencias[jogo.rodada]
                    ):

                        frame:

                            xsize 110
                            ysize 110

                            padding (10, 10)

                            background Solid(
                                "#285A39"
                                if i < jogo.posicao
                                else "#765326"
                                if i == jogo.posicao
                                else "#35251D"
                            )

                            add Transform(
                                SETAS_QTE_ALQUIMIA_MD[tecla],
                                xysize=(80, 80),
                                fit="contain"
                            ):

                                xalign 0.5
                                yalign 0.5


                text "Pressione as setas na ordem apresentada":

                    xalign 0.5
                    size 26
                    color "#FFFFFF"


    # ==========================================
    # RESULTADO FINAL
    # ==========================================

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

                text (
                    "SUCESSO!"
                    if jogo.fase == "sucesso"
                    else "FALHA!"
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
                    size 34
                    color "#F4D9A0"


                textbutton "Voltar":

                    xalign 0.5
                    text_size 30

                    action Hide("qte_alquimia_md")


    # CANCELAR MINIGAME

    key "game_menu" action If(
        jogo.fase in ("preparar", "jogar"),
        Function(jogo.falhar, "Tentativa cancelada."),
        Hide("qte_alquimia_md")
    )

    key "rollback" action NullAction()
    key "rollforward" action NullAction()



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

        return [

            item_id

            for item_id, dados in ITENS_INVENTARIO.items()

            if dados["categoria"] == "Material"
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

    def fabricar_equipamento_forja_md(projeto_id, selecionados):

        if renpy.get_screen("minigame_forja_md"):
            return

        if not forja_pode_fabricar_md(projeto_id, selecionados):
            return

        jogo = ForjaPrecisaoMD(projeto_id)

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
            "minigame_forja_md",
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

        def __init__(self, projeto_id):

            self.projeto_id = projeto_id

            self.raridade = CATALOGO_EQUIPAMENTOS[projeto_id].get(
                "raridade", "comum"
            )

            self.area_verde = FORJA_AREA_VERDE_MD.get(
                self.raridade, 0.40
            )

            self.acertos = 0
            self.erros = 0
            self.posicao = 0.0

            self.fase = "preparar"
            self.mensagem = ""

            self.inicio = tempo_forja_md.monotonic() + 3.0

            self.contagem = 3
            self.proxima_martelada = 0.0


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

            ciclo = ((agora - self.inicio) / 1.2) % 2.0

            self.posicao = 1.0 - abs(1.0 - ciclo)


        # REALIZAR MARTELADA

        def martelar(self):

            agora = tempo_forja_md.monotonic()

            self.atualizar(agora)

            if self.fase != "jogar" or agora < self.proxima_martelada:
                return

            self.proxima_martelada = agora + 0.35

            # ACERTO

            if abs(self.posicao - 0.5) <= self.area_verde / 2.0:

                self.acertos += 1

                self.mensagem = "Martelada correta!"

                # VITORIA

                if self.acertos == 7:

                    if inventario_equipamentos.get(self.projeto_id, 0) >= LIMITE_PESSOAL:

                        self.falhar("Inventário de equipamentos cheio.")

                        return

                    inventario_equipamentos[self.projeto_id] = (

                        inventario_equipamentos.get(self.projeto_id, 0) + 1

                    )

                    self.fase = "sucesso"

                    self.mensagem = (

                        CATALOGO_EQUIPAMENTOS[self.projeto_id]["nome"]

                        + " fabricado com sucesso!"

                    )

            # ERRO

            else:

                self.erros += 1

                self.mensagem = "Martelada incorreta!"

                if self.erros == 3:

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

    if jogo.fase in ("preparar", "jogar"):

        timer 0.02 repeat True modal True action Function(jogo.atualizar)


    # CONTAGEM REGRESSIVA

    if jogo.fase == "preparar":

        vbox:

            xalign 0.5
            yalign 0.5
            spacing 25

            text "PREPARE-SE":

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

                text "FORJA":

                    xalign 0.5
                    size 50
                    bold True
                    color "#E9C477"

                text __(CATALOGO_EQUIPAMENTOS[jogo.projeto_id]["nome"]):

                    xalign 0.5
                    size 32
                    color "#F4D9A0"

                text "Raridade: {}".format(jogo.raridade.capitalize()):

                    xalign 0.5
                    size 25
                    color "#E9C477"


                # CONTADOR DE ACERTOS

                text "Marteladas: {}/7".format(jogo.acertos):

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

                text "Erros: {}/3".format(jogo.erros):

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

                    add Solid("#FFFFFF"):

                        xpos int(jogo.posicao * 900)
                        xanchor 0.5

                        yalign 0.5

                        xsize 8
                        ysize 60


                text "Pressione ESPAÇO na área verde":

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

                textbutton "Voltar":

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

    $ receita = RECEITAS_FORJA_MD.get(projeto_selecionado, ())

    $ pode_forjar = forja_pode_fabricar_md(projeto_selecionado, materiais_selecionados)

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

    vbox:

        xpos 380
        ypos 212

        spacing 8

        for projeto_id in RECEITAS_FORJA_MD:

            $ dados = CATALOGO_EQUIPAMENTOS[projeto_id]

            button:

                xsize 375
                ysize 79

                background (
                    Solid("#D9B66A44")
                    if projeto_selecionado == projeto_id
                    else None
                )

                hover_background Solid("#D9B66A33")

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

                    spacing 12
                    yalign 0.5

                    fixed:

                        xsize 75
                        ysize 75

                        if dados.get("imagem") and renpy.loadable(dados["imagem"]):

                            add Transform(
                                dados["imagem"],
                                xysize=(75, 75),
                                fit="contain"
                            )

                        else:

                            text "Sem imagem":

                                xalign 0.5
                                yalign 0.5
                                size 14
                                color "#D9C7AD"

                    text __(dados["nome"]):

                        yalign 0.5
                        xmaximum 260
                        size 22
                        color "#F4D9A0"
                        bold True


    # ==========================================
    # SLOTS DOS MATERIAIS
    # ==========================================

    if projeto_selecionado is not None:

        $ posicoes_materiais = ((930, 251), (1319, 251))

        for indice, item_id in enumerate(receita):

            $ preenchido = materiais_selecionados.count(item_id) >= receita[:indice + 1].count(item_id)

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

                tooltip __(ITENS_INVENTARIO[item_id]["nome"])

                add Transform(

                    IMAGENS_ITENS[item_id],

                    xysize=(95, 95),

                    fit="contain",

                    alpha=(1.0 if preenchido else 0.25)

                ):

                    xalign 0.5
                    yalign 0.5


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

        for item_id in listar_materiais_forja_md():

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

        tooltip "Forjar equipamento"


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

    textbutton "Voltar":

        xpos 1700
        ypos 950

        text_size 30
        text_color "#E9C477"

        action Hide("painel_blacksmith_md")

    key "K_ESCAPE" action Hide("painel_blacksmith_md")


# ==========================================
# MEDIEVAL DOMINION - DESTILARIA
# ==========================================

default destilaria_dominadas_md = {}
default destilaria_metas_md = {}
default destilaria_estoque_md = {}
default destilaria_ultimo_dia_md = 0
default destilaria_relatorio_md = {}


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


    # CAPACIDADE AUTOMATICA POR NIVEL

    def destilaria_capacidade_md():

        nivel = nivel_atual_reforma("destilaria")

        return 50 if nivel >= 3 else 25


    # CALCULAR QUANTOS INGREDIENTES SAO NECESSARIOS

    def destilaria_materiais_md(bebida_id, quantidade):

        receita = RECEITAS_DESTILARIA_MD[bebida_id]

        return {

            item_id: custo * quantidade

            for item_id, custo in receita["ingredientes"].items()

        }


    # CALCULAR QUANTAS BEBIDAS PODEM SER PRODUZIDAS

    def destilaria_possiveis_md(bebida_id):

        receita = RECEITAS_DESTILARIA_MD[bebida_id]

        return min(

            quantidade_armazem(item_id) // custo

            for item_id, custo in receita["ingredientes"].items()

        )


    # ALTERAR META DE PRODUCAO AUTOMATICA

    def destilaria_ajustar_meta_md(bebida_id, ajuste):

        if not destilaria_dominadas_md.get(bebida_id, False):
            return

        atual = destilaria_metas_md.get(bebida_id, 0)

        outras = sum(

            quantidade

            for chave, quantidade in destilaria_metas_md.items()

            if chave != bebida_id

        )

        limite = max(0, destilaria_capacidade_md() - outras)

        renpy.retain_after_load()

        destilaria_metas_md[bebida_id] = max(
            0, min(limite, atual + ajuste)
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
    $ dominada = destilaria_dominadas_md.get(bebida_selecionada, False)
    $ meta = destilaria_metas_md.get(bebida_selecionada, 0)
    $ possiveis = destilaria_possiveis_md(bebida_selecionada)
    $ capacidade = destilaria_capacidade_md()
    $ total_metas = sum(destilaria_metas_md.values())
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
            "images/ui/menu/panel_distillery.png",
            xysize=(1600, 960)
        )


        # ==========================================
        # CAPACIDADE DE PRODUCAO AUTOMATICA
        # ==========================================

        text "Produção automática configurada: {}/{}".format(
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
                $ aprendida = destilaria_dominadas_md.get(bebida_id, False)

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

                        # NOMES DE FUTURAS RECEITAS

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
                            "Receita dominada"
                            if aprendida
                            else "Não dominada"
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

                        if bebida_selecionada == bebida_id:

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

            tooltip "Próxima página de bebidas"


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


        text "Preço de venda: {} ouro por unidade".format(
            receita["preco"]
        ):

            xpos 510
            ypos 252

            size 27
            color "#F4D9A0"


        text "Estoque para venda: {}".format(estoque):

            xpos 510
            ypos 290

            size 27
            color "#69D68B"


        # ==========================================
        # INGREDIENTES NECESSARIOS
        # ==========================================

        text "INGREDIENTES NECESSÁRIOS":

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
                ITENS_INVENTARIO[item_id]["nome"],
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

        text "PRODUÇÃO MANUAL":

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

        text "Recompensa na vitória: {} bebidas".format(
            lote_manual * 2
        ):

            xpos 510
            ypos 565

            size 25
            color "#69D68B"


        # ==========================================
        # BOTAO INICIAR FABRICACAO
        # ==========================================

        textbutton "Iniciar fabricação":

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

            sensitive possiveis >= lote_manual

            action Function(

                iniciar_destilaria_manual_md,

                bebida_selecionada,
                lote_manual

            )


        # ==========================================
        # PRODUCAO AUTOMATICA
        # ==========================================

        text "PRODUÇÃO AUTOMÁTICA":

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
            "{} por dia".format(meta)
            if dominada
            else "Bloqueada"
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

            text "Venda diária máxima: {} ouro".format(
                meta * receita["preco"]
            ):

                xpos 510
                ypos 790

                size 26
                color "#E9C477"

        else:

            text "Vença o minigame para liberar a produção automática.":

                xpos 510
                ypos 790

                xmaximum 680

                size 23
                color "#D9C7AD"


        # ==========================================
        # RELATORIO DO ULTIMO DIA
        # ==========================================

        if destilaria_relatorio_md:

            text "Último fechamento: {} bebidas vendidas | {} ouro".format(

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

        textbutton "Voltar":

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

            self.destino = 0.85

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

            self.velocidade_atual = 0.0
            self.suavidade = 0.07

            self.fase = "preparar"
            self.mensagem = ""

            agora = tempo_destilaria_md.monotonic()

            self.inicio = agora + 3.0
            self.ultimo_tick = agora
            self.contagem = 3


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


            # MOVIMENTAR A AREA VERDE

            distancia = self.destino - self.centro_verde

            passo = self.velocidade_verde * delta

            if abs(distancia) <= passo:

                self.centro_verde = self.destino

                if self.destino > 0.5:

                    self.destino = renpy.random.uniform(
                        0.08, 0.30
                    )

                else:

                    self.destino = renpy.random.uniform(
                        0.70, 0.92
                    )

            else:

                self.centro_verde += (
                    passo if distancia > 0 else -passo
                )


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

                self.falhar("A fabricação falhou.")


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
                "{} bebidas produzidas!".format(recompensa)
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

        if bebida_id not in RECEITAS_DESTILARIA_MD:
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

            text "PREPARE-SE":

                xalign 0.5
                size 55
                color "#E9C477"

            text str(jogo.contagem):

                xalign 0.5
                size 150
                color "#F4D9A0"

    elif jogo.fase == "jogar":

        frame:

            xalign 0.5
            yalign 0.5

            xsize 1100

            padding (45, 40)

            background Solid("#251018F5")

            vbox:

                spacing 30
                xalign 0.5

                text "DESTILARIA":

                    xalign 0.5
                    size 48
                    bold True
                    color "#E9C477"

                text __(RECEITAS_DESTILARIA_MD[jogo.bebida_id]["nome"]):

                    xalign 0.5
                    size 32
                    color "#F4D9A0"

                text "Recompensa: {} bebidas".format(jogo.quantidade * 2):

                    xalign 0.5
                    size 27
                    color "#E9C477"

                # BARRA DE TEMPERATURA

                fixed:

                    xsize 900
                    ysize 65

                    xalign 0.5

                    add Solid("#983B36"):

                        xysize (900, 55)
                        yalign 0.5

                    # AREA VERDE MOVEL

                    add Solid("#43A55B"):

                        xpos int(jogo.centro_verde * 900)

                        xanchor 0.5
                        yalign 0.5

                        xsize int(900 * jogo.area_verde)
                        ysize 55

                    # MARCADOR CONTROLADO PELO JOGADOR

                    add Solid("#FFFFFF"):

                        xpos int(jogo.marcador * 900)

                        xanchor 0.5
                        yalign 0.5

                        xsize 7
                        ysize 65

                text "Segure ou solte ESPAÇO para controlar a temperatura":

                    xalign 0.5
                    size 25
                    color "#FFFFFF"

                # PORCENTAGEM DE PROGRESSO

                text "Progresso: {:.0f}%".format(jogo.progresso):

                    xalign 0.5
                    size 40

                    color (
                        "#FF5555"
                        if jogo.progresso <= 20
                        else "#69D68B"
                    )

                bar:

                    value StaticValue(
                        jogo.progresso, 100.0
                    )

                    xsize 900
                    ysize 30

                    xalign 0.5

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
                    "SUCESSO!"
                    if jogo.fase == "sucesso"
                    else "FALHA!"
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

                textbutton "Voltar":

                    xalign 0.5
                    text_size 30

                    action Hide("minigame_destilaria_md")

    key "game_menu" action If(

        jogo.fase in ("preparar", "jogar"),

        Function(jogo.falhar, "Tentativa cancelada."),

        Hide("minigame_destilaria_md")

    )

    key "rollback" action NullAction()
    key "rollforward" action NullAction()


# ==========================================
# PRODUCAO AUTOMATICA E VENDAS
# ==========================================

init python:

    def destilaria_processar_dias_md(dia_anterior, novo_dia):

        global destilaria_ultimo_dia_md
        global destilaria_relatorio_md

        inicio = max(

            dia_anterior + 1,

            destilaria_ultimo_dia_md + 1

        )

        for dia in range(inicio, novo_dia + 1):

            # PROCESSAR SALARIOS E MORAL DO DIA

            trabalhadores_processar_dia_md(dia)

            # CALCULAR PRODUCAO CONFORME A MORAL

            capacidade = trabalhadores_capacidade_destilaria_md()

            produzidas = 0
            vendidas = 0
            receita_ouro = 0

            # PRODUCAO AUTOMATICA

            for bebida_id, receita in RECEITAS_DESTILARIA_MD.items():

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

                    quantidade * receita["preco"]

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
