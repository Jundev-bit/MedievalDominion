# -*- coding: utf-8 -*-
# =============================================================
# MEDIEVAL DOMINION - TREINAMENTO OFICIAL: CORTE POR ARRASTO
# =============================================================
# Substitui o antigo minigame de clicar nos circulos.
# Com personagem selecionado, corte bolas vermelhas (+10) e
# evite as pretas (-10). A dificuldade aumenta com o tempo.
# A sessao diaria aumenta a obediencia sem precisar atingir 100 pontos.
# =============================================================

init python:

    import time as ctmd_tempo

    # ALTERE AQUI OS PARAMETROS DO TESTE.
    CTMD_DURACAO = 45.0           # Duracao total em segundos

    # DIFICULDADE PROGRESSIVA (niveis 1 a 5; sobe a cada 9 segundos)
    # No nivel 1: 28% pretos, intervalo 0.62s e velocidade 1.00x.
    # No nivel 5: 68% pretos, intervalo 0.30s e velocidade 1.72x.
    CTMD_MAX_NIVEL = 5
    CTMD_ETAPA_SEGUNDOS = 9.0    # Diminuir = aumentar dificuldade mais cedo
    CTMD_INTERVALO = 0.62         # Intervalo inicial entre lancamentos
    CTMD_REDUCAO_INTERVALO = 0.08 # Reducao do intervalo por nivel
    CTMD_CHANCE_PRETO = 0.28      # Chance inicial de bola preta (28%)
    CTMD_AUMENTO_PRETO = 0.10     # +10 pontos percentuais por nivel
    CTMD_AUMENTO_VELOCIDADE = 0.18 # +18% de velocidade por nivel
    CTMD_CHANCE_DUPLA = 0.30      # A partir do nivel 3: chance de lancar 2 bolas

    CTMD_PONTOS_VERMELHO = 10     # Ganho ao cortar vermelho
    CTMD_PENALIDADE_PRETO = 10    # Perda ao cortar preto
    CTMD_PENALIDADE_PERDIDO = 0   # Perda ao deixar vermelho cair (0 = nenhuma)
    CTMD_GRAVIDADE = 1040.0       # Gravidade dos circulos
    CTMD_LARGURA = 1920
    CTMD_ALTURA = 1080

    def ctmd_segmento_toca_circulo(x1, y1, x2, y2, cx, cy, raio):
        """Verifica o corte entre duas posicoes do mouse e um circulo."""
        dx = x2 - x1
        dy = y2 - y1
        comprimento_quadrado = dx * dx + dy * dy
        if comprimento_quadrado < 0.001:
            return False
        t = ((cx - x1) * dx + (cy - y1) * dy) / float(comprimento_quadrado)
        t = max(0.0, min(1.0, t))
        perto_x = x1 + t * dx
        perto_y = y1 + t * dy
        return ((cx - perto_x) ** 2 + (cy - perto_y) ** 2 <= raio ** 2)


    class CTMDPalco(renpy.Displayable):
        """Desenha os alvos e o rastro do corte sem imagens externas."""

        def __init__(self, jogo, **kwargs):
            super(CTMDPalco, self).__init__(**kwargs)
            self.jogo = jogo

        def render(self, width, height, st, at):
            desenho = renpy.Render(width, height)
            canvas = desenho.canvas()

            # Desenha cada alvo: vermelho = seguro; preto = penalidade.
            for alvo in self.jogo.alvos:
                x = int(alvo["x"])
                y = int(alvo["y"])
                r = int(alvo["r"])

                if alvo["preto"]:
                    canvas.circle((5, 5, 9, 230), (x + 6, y + 7), r + 4)
                    canvas.circle((16, 17, 23, 255), (x, y), r)
                    canvas.circle((223, 90, 79, 255), (x, y), r, 5)
                    # Um X torna o perigo reconhecivel mesmo sem cor.
                    canvas.line((244, 137, 123, 255),
                                (x - 15, y - 15), (x + 15, y + 15), 6)
                    canvas.line((244, 137, 123, 255),
                                (x - 15, y + 15), (x + 15, y - 15), 6)
                else:
                    canvas.circle((42, 7, 12, 230), (x + 6, y + 7), r + 4)
                    canvas.circle((207, 47, 59, 255), (x, y), r)
                    canvas.circle((255, 187, 118, 255), (x, y), r, 4)
                    canvas.circle((255, 150, 155, 255),
                                (x - r // 3, y - r // 3), max(6, r // 4))

            # Trilha do movimento com o mouse pressionado.
            trilha = self.jogo.trilha
            if len(trilha) >= 2:
                for i in range(1, len(trilha)):
                    x1, y1, _ = trilha[i - 1]
                    x2, y2, _ = trilha[i]
                    canvas.line((24, 81, 94, 220),
                                (int(x1), int(y1)),
                                (int(x2), int(y2)), 12)
                    canvas.line((212, 250, 250, 255),
                                (int(x1), int(y1)),
                                (int(x2), int(y2)), 5)

            renpy.redraw(self, 0.033)
            return desenho

        def event(self, ev, x, y, st):
            # O campo de jogo capta o arrasto; os botoes da HUD continuam livres.
            if self.jogo.estado != "jogando":
                return None

            if renpy.map_event(ev, "mousedown_1"):
                if y < 205:
                    return None
                self.jogo.iniciar_risco(x, y)
                raise renpy.IgnoreEvent()

            if renpy.map_event(ev, "mouseup_1"):
                if self.jogo.arrastando:
                    self.jogo.finalizar_risco()
                    raise renpy.IgnoreEvent()
                return None

            if self.jogo.arrastando:
                self.jogo.mover_risco(x, y)

            return None


    class CTMDJogo(object):
        """Estado temporario deste teste: nao altera saves do jogo."""

        def __init__(self, tipo="treino_1", personagem_id_md=None):
            self.tipo = tipo
            self.personagem_id_md = personagem_id_md
            self.ganho_obediencia_md = 0
            self.obediencia_antes_md = 0
            self.obediencia_depois_md = 0
            self.fase = "inicio"
            self.resultado_registrado_md = False
            self.palco = CTMDPalco(self)
            self.estado = "inicio"
            self.pontos = 50
            self.segundos = CTMD_DURACAO
            self.cortados = 0
            self.bombas = 0
            self.perdidos = 0
            self.alvos = []
            self.efeitos = []
            self.trilha = []
            self.arrastando = False
            self.mouse_anterior = None
            self.ultimo_tick = None
            self.tempo_spawn = 0.0
            self.nivel_inicial = 1
            self.nivel = 1
            self.intervalo_atual = CTMD_INTERVALO
            self.chance_preto_atual = CTMD_CHANCE_PRETO
            self.fator_velocidade = 1.0
            self.lancamentos = 0

        def atualizar_dificuldade(self):
            # A dificuldade depende do tempo de jogo, nao da pontuacao.
            # Assim, nao diminui quando uma bola preta e cortada.
            decorridos = CTMD_DURACAO - self.segundos
            novo_nivel = min(
                CTMD_MAX_NIVEL,
                self.nivel_inicial + int(decorridos / CTMD_ETAPA_SEGUNDOS)
            )
            self.nivel = max(1, novo_nivel)
            degraus = self.nivel - 1
            self.intervalo_atual = max(
                0.18, CTMD_INTERVALO - degraus * CTMD_REDUCAO_INTERVALO
            )
            self.chance_preto_atual = min(
                0.85, CTMD_CHANCE_PRETO + degraus * CTMD_AUMENTO_PRETO
            )
            self.fator_velocidade = (
                1.0 + degraus * CTMD_AUMENTO_VELOCIDADE
            )

        def comecar(self, nivel_inicial=None):
            # Ao reiniciar, preserva a dificuldade escolhida.
            if nivel_inicial is not None:
                self.nivel_inicial = max(1, min(CTMD_MAX_NIVEL, int(nivel_inicial)))
            self.estado = "jogando"
            self.fase = "jogar"
            self.resultado_registrado_md = False
            self.pontos = 50
            self.segundos = CTMD_DURACAO
            self.cortados = 0
            self.bombas = 0
            self.perdidos = 0
            self.alvos = []
            self.efeitos = []
            self.trilha = []
            self.arrastando = False
            self.mouse_anterior = None
            self.ultimo_tick = ctmd_tempo.monotonic()
            self.tempo_spawn = 0.0
            self.nivel = self.nivel_inicial
            self.intervalo_atual = CTMD_INTERVALO
            self.chance_preto_atual = CTMD_CHANCE_PRETO
            self.fator_velocidade = 1.0
            self.lancamentos = 0
            self.atualizar_dificuldade()
            self.criar_alvo()
            renpy.redraw(self.palco, 0)

        def criar_alvo(self):
            if len(self.alvos) >= 10:
                return

            raio = renpy.random.randint(39, 53)
            velocidade = self.fator_velocidade
            self.alvos.append({
                "x": float(renpy.random.randint(180, 1580)),
                "y": float(CTMD_ALTURA + raio),
                "vx": float(renpy.random.randint(-195, 195)) * velocidade,
                "vy": -float(renpy.random.randint(1190, 1400)) * velocidade,
                # Escala a gravidade junto com a velocidade: arcos
                # continuam alcancaveis, mas duram menos tempo.
                "gravidade": CTMD_GRAVIDADE * velocidade * velocidade,
                "r": raio,
                "preto": renpy.random.random() < self.chance_preto_atual,
            })

        def iniciar_risco(self, x=None, y=None):
            if self.estado != "jogando":
                return
            if x is None or y is None:
                x, y = renpy.get_mouse_pos()
            self.arrastando = True
            self.mouse_anterior = (float(x), float(y))
            self.trilha.append((float(x), float(y), ctmd_tempo.monotonic()))

        def mover_risco(self, x, y):
            if not self.arrastando or self.estado != "jogando":
                return
            agora = ctmd_tempo.monotonic()
            atual = (float(x), float(y))
            if self.mouse_anterior is not None and atual != self.mouse_anterior:
                self.cortar_segmento(self.mouse_anterior, atual, agora)
                self.trilha.append((atual[0], atual[1], agora))
            self.mouse_anterior = atual
            renpy.redraw(self.palco, 0)

        def finalizar_risco(self):
            self.arrastando = False
            self.mouse_anterior = None

        def encerrar(self, resultado="concluido"):
            if self.estado != "jogando":
                return
            self.estado = "concluido"
            self.fase = "concluido"
            self.finalizar_risco()
            subsolo_registrar_resultado_md(self)

        def registrar_corte(self, alvo, agora):
            preto = alvo["preto"]
            if preto:
                self.pontos = max(0, self.pontos - CTMD_PENALIDADE_PRETO)
                self.bombas += 1
                texto = "-{}".format(CTMD_PENALIDADE_PRETO)
                cor = "#FF8585"
            else:
                self.pontos = min(100, self.pontos + CTMD_PONTOS_VERMELHO)
                self.cortados += 1
                texto = "+{}".format(CTMD_PONTOS_VERMELHO)
                cor = "#80F0AB"

            self.efeitos.append({
                "x": int(alvo["x"]),
                "y": int(alvo["y"]),
                "texto": texto,
                "cor": cor,
                "fim": agora + 0.65,
            })

            # A barra mede desempenho, nao o fim do treino.

        def cortar_segmento(self, anterior, atual, agora):
            if self.estado != "jogando":
                return
            x1, y1 = anterior
            x2, y2 = atual
            if (x2 - x1) ** 2 + (y2 - y1) ** 2 < 14 ** 2:
                return

            for alvo in list(self.alvos):
                if ctmd_segmento_toca_circulo(
                    x1, y1, x2, y2,
                    alvo["x"], alvo["y"], alvo["r"] + 5
                ):
                    self.alvos.remove(alvo)
                    self.registrar_corte(alvo, agora)
                    if self.estado != "jogando":
                        break

        def atualizar(self):
            agora = ctmd_tempo.monotonic()
            if self.ultimo_tick is None:
                self.ultimo_tick = agora
                return

            delta = max(0.0, min(0.075, agora - self.ultimo_tick))
            self.ultimo_tick = agora
            self.efeitos = [e for e in self.efeitos if e["fim"] > agora]
            self.trilha = [p for p in self.trilha if agora - p[2] < 0.19]

            if self.estado != "jogando":
                renpy.redraw(self.palco, 0)
                return

            self.segundos = max(0.0, self.segundos - delta)
            if self.segundos <= 0:
                self.encerrar("concluido")
                renpy.redraw(self.palco, 0)
                return

            # A cada etapa: mais bolas pretas, lancamentos mais frequentes
            # e movimento mais rapido. Os alvos ja lancados mantem sua fisica.
            self.atualizar_dificuldade()
            self.tempo_spawn += delta
            while self.tempo_spawn >= self.intervalo_atual:
                self.tempo_spawn -= self.intervalo_atual
                self.criar_alvo()
                self.lancamentos += 1
                # Nos niveis avancados, surgem ocasionalmente duas bolas.
                if (self.nivel >= 3
                        and renpy.random.random() < CTMD_CHANCE_DUPLA):
                    self.criar_alvo()

            # Fisica: arremesso em arco e queda pela gravidade.
            for alvo in list(self.alvos):
                alvo["x"] += alvo["vx"] * delta
                alvo["y"] += alvo["vy"] * delta
                alvo["vy"] += alvo["gravidade"] * delta

                if alvo["vy"] > 0 and alvo["y"] > CTMD_ALTURA + alvo["r"] + 10:
                    self.alvos.remove(alvo)
                    if not alvo["preto"]:
                        self.perdidos += 1
                        self.pontos = max(0, self.pontos - CTMD_PENALIDADE_PERDIDO)
                        # O treino continua mesmo com desempenho zero.

            # Testa o caminho percorrido pelo mouse, nao apenas o ultimo ponto.
            if self.arrastando and self.estado == "jogando":
                self.mover_risco(*renpy.get_mouse_pos())

            renpy.redraw(self.palco, 0)

    # ==========================================================
    # CONFIGURACAO DOS FUNDOS DOS MINIGAMES (1920 x 1080).
    # Fundos individuais: images/cenas/trainer/<id>/<id>01.webp (01, 02, 03).
    # O caminho anterior images/backgrounds/treinamentos/<id>/treino_N continua aceito.
    # Os caminhos abaixo sao os fundos compartilhados de reserva.
    # ==========================================================
    TREINAMENTOS_MD = {
        "treino_1": {
            "nome": "Treino 1",
            "nome_en": "Training 1",
            "imagem": "images/backgrounds/treinamentos/treino_1.webp",
        },
        "treino_2": {
            "nome": "Treino 2",
            "nome_en": "Training 2",
            "imagem": "images/backgrounds/treinamentos/treino_2.webp",
        },
        "treino_3": {
            "nome": "Treino 3",
            "nome_en": "Training 3",
            "imagem": "images/backgrounds/treinamentos/treino_3.webp",
        },
    }

    def treinamento_dados_md(tipo):
        # Compatibilidade com objetos de sessoes antigas.
        if tipo == "chicote":
            tipo = "treino_1"
        return TREINAMENTOS_MD.get(tipo, TREINAMENTOS_MD["treino_1"])

    def treinamento_nome_md(tipo):
        dados = treinamento_dados_md(tipo)
        return dados["nome_en"] if _preferences.language == "english" else dados["nome"]

    def treinamento_fundo_md(tipo, personagem_id=None):
        caminho = treinamento_dados_md(tipo)["imagem"]
        base = caminho.rsplit(".", 1)[0]
        pasta, nome = base.rsplit("/", 1)
        candidatos = []
        # Use the session's character id, not a mutable menu selection.
        if personagem_id:
            ident = str(personagem_id).strip().lower().replace(" ", "_")
            if ident and all(c.isalnum() or c in "_-" for c in ident):
                # Prefer the existing per-character naming convention.
                numero = {"treino_1": "01", "treino_2": "02", "treino_3": "03"}.get(nome, "01")
                candidatos.append("images/cenas/trainer/{}/{}{}".format(ident, ident, numero))
                candidatos.append("{}/{}/{}".format(pasta, ident, nome))

        # Neutral shared background is used if an individual asset is missing.
        candidatos.append(base)
        for candidato in candidatos:
            for extensao in (".webp", ".png", ".jpg", ".jpeg", ".jfif"):
                arquivo = candidato + extensao
                if renpy.loadable(arquivo):
                    return arquivo

        return None

    def iniciar_treinamento_md(tipo):
        if renpy.store.comodo_atual != "sala_torturar":
            renpy.notify("Training is only available in the torture room.")
            return
        if tipo not in TREINAMENTOS_MD:
            renpy.notify("Treinamento indisponivel.")
            return
        pessoa = subsolo_buscar_personagem_md()
        if pessoa is None:
            renpy.notify("Selecione um personagem antes de treinar.")
            return
        if not subsolo_marcar_treino_md(pessoa["id"]):
            return
        jogo = CTMDJogo(tipo, personagem_id_md=pessoa["id"])
        renpy.hide_screen("painel_treinamentos_md")
        renpy.show_screen("minigame_treinamento_md", jogo=jogo)
        renpy.restart_interaction()


screen minigame_treinamento_md(jogo):
    modal True
    zorder 400

    # Fundo selecionado pelo personagem da sessao e pelo tipo de treino.
    $ fundo_treino = treinamento_fundo_md(jogo.tipo, getattr(jogo, "personagem_id_md", None))
    $ nome_treino = treinamento_nome_md(jogo.tipo)
    add Solid("#15131B")
    if fundo_treino:
        add fundo_treino xysize (1920, 1080)
    # Sombra leve para preservar a visibilidade da imagem durante o jogo.
    add Solid("#09071022")

    add jogo.palco xysize (1920, 1080)

    # Atualizacao de movimento e leitura continua do arrastar.
    timer 0.033 repeat True action Function(jogo.atualizar)
    key "K_ESCAPE" action [Hide("minigame_treinamento_md"), Show("painel_treinamentos_md")]
    key "game_menu" action [Hide("minigame_treinamento_md"), Show("painel_treinamentos_md")]
    key "rollback" action NullAction()

    # HUD superior - informacoes compactas para nao obstruir o jogo.
    frame:
        xpos 32
        ypos 28
        xsize 740
        padding (24, 15)
        background Solid("#1C141FEE")

        vbox:
            spacing 9
            text nome_treino.upper():
                size 31
                bold True
                color "#EBC784"
            $ pessoa = subsolo_buscar_personagem_md()
            if pessoa is not None:
                text __("Personagem: {}").format(pessoa["nome"]):
                    size 22
                    color "#EBC784"
            text __("Vermelho +10     Preto -10     Arraste para cortar"):
                size 22
                color "#F1E8D8"
            fixed:
                xsize 675
                ysize 28
                add Solid("#5A303A") xysize (675, 28)
                if jogo.pontos > 0:
                    add Solid("#55B779") xysize (int(675 * jogo.pontos / 100.0), 28)
            text "Desempenho: {}/100     Acertos: {}     Pretos: {}".format(
                jogo.pontos, jogo.cortados, jogo.bombas):
                size 24
                color "#FFFFFF"
            text "Dificuldade: {}/{}     Pretos: {}%     Velocidade: {:.2f}x".format(
                jogo.nivel, CTMD_MAX_NIVEL,
                int(jogo.chance_preto_atual * 100 + 0.5),
                jogo.fator_velocidade):
                size 21
                color "#EBC784"

    frame:
        xpos 1570
        ypos 28
        xsize 308
        padding (18, 15)
        background Solid("#1C141FEE")
        vbox:
            spacing 5
            text "TEMPO RESTANTE":
                size 22
                color "#EBC784"
            text "{} s".format(int(jogo.segundos + 0.99)):
                xalign 0.5
                size 47
                color "#FFFFFF"
            textbutton "Sair do treino":
                xalign 0.5
                text_size 23
                action [Hide("minigame_treinamento_md"), Show("painel_treinamentos_md")]

    # Pop-ups por cortar um alvo.
    for efeito in jogo.efeitos:
        text efeito["texto"]:
            xpos efeito["x"]
            ypos efeito["y"] - 70
            size 38
            bold True
            color efeito["cor"]
            outlines [(2, "#000000", 0, 0)]

    # Tela inicial.
    if jogo.estado == "inicio":
        add Solid("#00000098")
        frame:
            xalign 0.5
            yalign 0.5
            xsize 890
            padding (52, 42)
            background Solid("#281C29F7")
            vbox:
                spacing 24
                text nome_treino.upper():
                    xalign 0.5
                    size 52
                    bold True
                    color "#EBC784"
                text __("Segure o botão esquerdo e mova o mouse pelos círculos para cortá-los."):
                    xalign 0.5
                    xmaximum 760
                    text_align 0.5
                    size 27
                text "VERMELHO +10    |    PRETO -10":
                    xalign 0.5
                    size 31
                    bold True
                    color "#E7B1A8"
                text __("Sessao de 45 segundos. A pontuacao calcula a obediencia; atingir 0 ou 100 nao encerra antes do tempo."):
                    xalign 0.5
                    xmaximum 760
                    text_align 0.5
                    size 25
                text __("A cada 9 segundos: mais bolas pretas e bolas mais rápidas. A partir do nível 3, também surgem pares de bolas."):
                    xalign 0.5
                    xmaximum 760
                    text_align 0.5
                    size 23
                    color "#EBC784"
                text __("Escolha a dificuldade inicial para comparar:"):
                    xalign 0.5
                    size 26
                    color "#FFFFFF"
                hbox:
                    xalign 0.5
                    spacing 22
                    textbutton "NORMAL":
                        text_size 26
                        text_color "#8DF0AD"
                        action Function(jogo.comecar, 1)
                    textbutton __("DIFÍCIL"):
                        text_size 26
                        text_color "#EBC784"
                        action Function(jogo.comecar, 3)
                textbutton __("Voltar aos treinos"):
                    xalign 0.5
                    text_size 24
                    action [Hide("minigame_treinamento_md"), Show("painel_treinamentos_md")]

    # A tentativa diaria termina somente quando acaba o tempo.
    if jogo.estado == "concluido":
        add Solid("#000000A0")
        frame:
            xalign 0.5
            yalign 0.5
            xsize 830
            padding (54, 38)
            background Solid("#281C29F7")
            vbox:
                spacing 21
                text "SESSAO CONCLUIDA":
                    xalign 0.5
                    size 48
                    color "#8DF0AD"
                text "Desempenho final: {}/100".format(jogo.pontos):
                    xalign 0.5
                    size 29
                text "Obediencia: {} -> {} (+{})".format(
                    jogo.obediencia_antes_md,
                    jogo.obediencia_depois_md,
                    jogo.ganho_obediencia_md
                ):
                    xalign 0.5
                    size 30
                    color "#8DF0AD"
                text "Vermelhos cortados: {}".format(jogo.cortados):
                    xalign 0.5
                    size 27
                text "Pretos cortados: {}".format(jogo.bombas):
                    xalign 0.5
                    size 27
                text "Proximo treino: amanha.":
                    xalign 0.5
                    size 25
                    color "#EBC784"
                textbutton __("Voltar aos treinos"):
                    xalign 0.5
                    text_size 25
                    action [Hide("minigame_treinamento_md"), Show("painel_treinamentos_md")]


# =============================================================
# PAINEL OFICIAL: SELECAO DO TREINAMENTO
# =============================================================
screen painel_treinamentos_md():

    modal True
    zorder 200
    $ pessoa = subsolo_buscar_personagem_md()
    $ disponivel = pessoa is not None and subsolo_pode_treinar_md(pessoa)
    $ ingles = _preferences.language == "english"

    add Solid("#111111CC")

    fixed:
        align (0.5, 0.5)
        xysize (1250, 640)

        add "images/ui/menu/training/panel.svg"

        text ("TRAINING" if ingles else "TREINAMENTO"):
            xpos 625
            ypos 68
            xanchor 0.5
            yanchor 0.5
            size 46
            bold True
            color "#E9C477"

        if disponivel:
            text ("Choose the training type" if ingles else "Escolha o tipo de treinamento"):
                xpos 625
                ypos 139
                xanchor 0.5
                yanchor 0.5
                size 23
                color "#D9C7AD"
        else:
            text (("Select a character first." if ingles else "Selecione um personagem.") if pessoa is None else ("Training completed today. Come back tomorrow." if ingles else "Treino de hoje realizado. Volte amanhã.")):
                xpos 625
                ypos 139
                xanchor 0.5
                yanchor 0.5
                size 23
                color "#FFB28E"

        for indice, tipo in enumerate(TREINAMENTOS_MD):
            textbutton treinamento_nome_md(tipo):
                xpos 36
                ypos (180 + indice * 112)
                xysize (1178, 92)
                background "images/ui/menu/training/button.svg"
                hover_background "images/ui/menu/training/button_hover.svg"
                insensitive_background "images/ui/menu/training/button_disabled.svg"
                padding (12, 0)
                text_xalign 0.5
                text_yalign 0.5
                text_size 40
                text_bold True
                text_color "#E9C477"
                text_hover_color "#FFF0C9"
                text_insensitive_color "#806B52"
                sensitive disponivel
                action Function(iniciar_treinamento_md, tipo)

        add Solid("#89633E"):
            xpos 36
            ypos 530
            xysize (1178, 2)

        textbutton ("Back" if ingles else "Voltar"):
            xpos 625
            ypos 584
            xanchor 0.5
            yanchor 0.5
            xysize (240, 60)
            background None
            hover_background None
            text_xalign 0.5
            text_yalign 0.5
            text_size 23
            text_color "#E9C477"
            text_hover_color "#FFF0C9"
            action Function(subsolo_retornar_treino_md)

    key "K_ESCAPE" action Function(subsolo_retornar_treino_md)
    key "game_menu" action Function(subsolo_retornar_treino_md)
