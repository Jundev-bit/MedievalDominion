# ==========================================
# MEDIEVAL DOMINION - MINIGAME DE TREINAMENTO (INTEGRADO AO SUBSOLO)
# ==========================================
init python:
    import time as tempo_treino_md
    # CONFIGURACOES DOS TREINAMENTOS
    TREINAMENTOS_MD = {
        "chicote": {
            "nome": "Chicote",
            "imagem": "images/backgrounds/sala_tor.png",
            "duracao": 2.0,
            "raio": 30,
            "acerto": 10,
            "erro": 10,
            "timeout": 15,
        },
    }
    # DESENHAR O ALVO CIRCULAR
    class AlvoTreinamentoMD(renpy.Displayable):
        def __init__(self, raio, **kwargs):
            super(AlvoTreinamentoMD, self).__init__(**kwargs)
            self.raio = raio
        def render(self, width, height, st, at):
            r = self.raio
            tamanho = r * 2 + 4
            desenho = renpy.Render(tamanho, tamanho)
            canvas = desenho.canvas()
            centro = (r + 2, r + 2)
            canvas.circle(
                (160, 40, 45, 255),
                centro,
                r
            )
            canvas.circle(
                (244, 217, 160, 255),
                centro,
                r,
                4
            )
            canvas.circle(
                (244, 217, 160, 255),
                centro,
                15,
                3
            )
            return desenho
    # ==========================================
    # LOGICA DO MINIGAME
    # ==========================================
    class TreinamentoPrecisaoMD(object):
        def __init__(self, tipo):
            self.tipo = tipo
            self.dados = TREINAMENTOS_MD[tipo]
            self.progresso = 20
            self.acertos = 0
            self.erros = 0
            self.fase = "jogar"
            self.mensagem = "Acerte o alvo!"
            self.x = 0
            self.y = 0
            self.novo_alvo()
        # GERAR ALVO EM POSICAO ALEATORIA
        def novo_alvo(self):
            antigo_x = self.x
            antigo_y = self.y
            for tentativa in range(30):
                self.x = renpy.random.randint(100, 1650)
                self.y = renpy.random.randint(150, 930)
                distancia = (
                    (self.x - antigo_x) ** 2
                    + (self.y - antigo_y) ** 2
                )
                if distancia >= 140 ** 2:
                    break
            self.prazo = (
                tempo_treino_md.monotonic()
                + self.dados["duracao"]
            )
        # ALTERAR PROGRESSO
        def alterar_progresso(self, valor):
            self.progresso = max(
                0,
                min(100, self.progresso + valor)
            )
            if self.progresso >= 100:
                self.fase = "sucesso"
                self.mensagem = "Treinamento concluído!"
                subsolo_registrar_resultado_md(self)
            elif self.progresso <= 0:
                self.fase = "falha"
                self.mensagem = "Treinamento falhou!"
                subsolo_registrar_resultado_md(self)
            else:
                self.novo_alvo()
        # VERIFICAR TEMPO DO ALVO
        def atualizar(self):
            if self.fase != "jogar":
                return
            if tempo_treino_md.monotonic() >= self.prazo:
                self.erros += 1
                self.mensagem = "Tempo esgotado!"
                self.alterar_progresso(
                    -self.dados["timeout"]
                )
        # REGISTRAR CLIQUE
        def clicar(self):
            if self.fase != "jogar":
                return
            if tempo_treino_md.monotonic() >= self.prazo:
                self.atualizar()
                return
            mouse_x, mouse_y = renpy.get_mouse_pos()
            distancia = (
                (mouse_x - self.x) ** 2
                + (mouse_y - self.y) ** 2
            )
            # ACERTO
            if distancia <= self.dados["raio"] ** 2:
                self.acertos += 1
                self.mensagem = "Acertou!"
                self.alterar_progresso(
                    self.dados["acerto"]
                )
            # ERRO
            else:
                self.erros += 1
                self.mensagem = "Errou!"
                self.alterar_progresso(
                    -self.dados["erro"]
                )
    # INICIAR TREINAMENTO
    def iniciar_treinamento_md(tipo):
        if tipo not in TREINAMENTOS_MD:
            return
        if subsolo_buscar_personagem_md() is None:
            renpy.notify("Selecione um personagem primeiro.")
            return
        jogo = TreinamentoPrecisaoMD(tipo)
        renpy.hide_screen("painel_treinamentos_md")
        renpy.show_screen(
            "minigame_treinamento_md",
            jogo=jogo
        )
        renpy.restart_interaction()
# ==========================================
# INTERFACE DO MINIGAME
# ==========================================
screen minigame_treinamento_md(jogo):
    modal True
    zorder 300
    add jogo.dados["imagem"] xysize (1920, 1080)
    add Solid("#00000033")
    if jogo.fase == "jogar":
        timer 0.05 repeat True action Function(jogo.atualizar)
        key "mouseup_1" action Function(jogo.clicar)
        # ALVO
        add AlvoTreinamentoMD(jogo.dados["raio"]):
            xpos jogo.x
            ypos jogo.y
            xanchor 0.5
            yanchor 0.5
    # TITULO DO TREINAMENTO
    text jogo.dados["nome"]:
        xalign 0.5
        ypos 35
        size 42
        color "#E9C477"
        outlines [(2, "#000000", 0, 0)]
    # ==========================================
    # BARRA LATERAL DE PROGRESSO
    # ==========================================
    frame:
        xpos 1780
        ypos 170
        xysize (110, 760)
        padding (0, 0)
        background Solid("#251018EE")
        fixed:
            text "{}%".format(jogo.progresso):
                xalign 0.5
                ypos 20
                size 30
                color "#F4D9A0"
            add Solid("#713030"):
                xpos 30
                ypos 85
                xysize (50, 600)
            if jogo.progresso > 0:
                add Solid("#36965A"):
                    xpos 30
                    ypos 685
                    yanchor 1.0
                    xsize 50
                    ysize int(600 * jogo.progresso / 100)
            text "0%":
                xalign 0.5
                ypos 710
                size 25
                color "#F4D9A0"
    # CONTADOR DE ACERTOS E ERROS
    frame:
        xpos 40
        ypos 35
        padding (25, 15)
        background Solid("#251018EE")
        vbox:
            spacing 10
            text "Acertos: {}".format(jogo.acertos):
                size 27
                color "#69D68B"
            text "Erros: {}".format(jogo.erros):
                size 27
                color "#FF6666"
    # MENSAGEM DE ACERTO OU ERRO
    text jogo.mensagem:
        xalign 0.5
        ypos 1000
        size 30
        color "#FFFFFF"
        outlines [(2, "#000000", 0, 0)]
    # ==========================================
    # RESULTADO
    # ==========================================
    if jogo.fase in ("sucesso", "falha"):
        add Solid("#000000AA")
        frame:
            xalign 0.5
            yalign 0.5
            xsize 800
            padding (45, 40)
            background Solid("#251018F5")
            vbox:
                spacing 25
                text jogo.mensagem:
                    xalign 0.5
                    size 40
                    color (
                        "#69D68B"
                        if jogo.fase == "sucesso"
                        else "#FF6666"
                    )
                text "Acertos: {} | Erros: {}".format(
                    jogo.acertos, jogo.erros
                ):
                    xalign 0.5
                    size 28
                textbutton "Continuar":
                    xalign 0.5
                    text_size 30
                    action [
                        Hide("minigame_treinamento_md"),
                        Show("painel_treinamentos_md")
                    ]
    key "rollback" action NullAction()
    key "game_menu" action [
        Hide("minigame_treinamento_md"),
        Show("painel_treinamentos_md")
    ]
# ==========================================
# SELECAO DE TREINAMENTO
# ==========================================
screen painel_treinamentos_md():
    modal True
    zorder 200
    add Solid("#000000BB")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 900
        padding (45, 35)
        background Solid("#251018F5")
        vbox:
            spacing 25
            text "TREINAMENTOS":
                xalign 0.5
                size 42
                color "#E9C477"
            $ pessoa = subsolo_buscar_personagem_md()
            if pessoa is not None:
                text "Personagem: {}".format(pessoa["nome"]):
                    xalign 0.5
                    size 28
                text "Chicote: {}/100".format(
                    pessoa.get("habilidades", {}).get("chicote", 0)
                ):
                    xalign 0.5
                    size 26
                text "Concluídos: {} | Falhas: {}".format(
                    pessoa.get("treinos_concluidos", 0),
                    pessoa.get("treinos_falhos", 0)
                ):
                    xalign 0.5
                    size 24
            text "Selecione o tipo de treinamento:":
                xalign 0.5
                size 28
            for tipo, dados in TREINAMENTOS_MD.items():
                textbutton dados["nome"]:
                    xalign 0.5
                    text_size 32
                    action Function(
                        iniciar_treinamento_md,
                        tipo
                    )
            textbutton "Voltar":
                xalign 0.5
                text_size 28
                action [
                    Hide("painel_treinamentos_md"),
                    Show("painel_personagens_subsolo_md")
                ]
    key "K_ESCAPE" action [
        Hide("painel_treinamentos_md"),
        Show("painel_personagens_subsolo_md")
    ]
