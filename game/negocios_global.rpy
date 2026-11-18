# ==========================================
# MEDIEVAL DOMINION - SISTEMA DE ALQUIMIA
# ==========================================

# BOTAO SOBRE O CALDEIRAO

screen botao_alquimia_md():

    button:

        xpos 1000
        ypos 610

        xanchor 0.5
        yanchor 0.5

        xsize 260
        ysize 70

        background None

        action Show("painel_alquimia_md")

        fixed:

            xsize 260
            ysize 70

            add Transform(
                "images/ui/hud/painel_viagem.png",
                xysize=(260, 70)
            )

            text "Criar Poções":

                xalign 0.5
                yalign 0.5

                size 26
                bold True
                color "#F4D9A0"

        tooltip "Abrir Alquimia"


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
        "images/ui/menu/menu_alquimia.png",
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

                    tooltip ITENS_INVENTARIO[pocao_id]["nome"]

                    hbox:

                        spacing 12
                        yalign 0.5

                        add Transform(
                            IMAGENS_ITENS[pocao_id],
                            xysize=(75, 75),
                            fit="contain"
                        )

                        text ITENS_INVENTARIO[pocao_id]["nome"]:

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

                tooltip ITENS_INVENTARIO[item_id]["nome"]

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

                tooltip ITENS_INVENTARIO[item_id]["nome"]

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

    button:

        xpos 1000
        ypos 610

        xanchor 0.5
        yanchor 0.5

        xsize 260
        ysize 70

        background None

        action Show("painel_blacksmith_md")

        fixed:

            xsize 260
            ysize 70

            add Transform(
                "images/ui/hud/painel_viagem.png",
                xysize=(260, 70)
            )

            text "Forjar Itens":

                xalign 0.5
                yalign 0.5

                size 26
                bold True
                color "#F4D9A0"

        tooltip "Abrir Forja"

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

                text CATALOGO_EQUIPAMENTOS[jogo.projeto_id]["nome"]:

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
        "images/ui/menu/menu_smith.png",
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

                    text dados["nome"]:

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

                tooltip ITENS_INVENTARIO[item_id]["nome"]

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

                text equipamento["nome"]:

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

                tooltip ITENS_INVENTARIO[item_id]["nome"]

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

