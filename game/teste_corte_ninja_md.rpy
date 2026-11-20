# -*- coding: utf-8 -*-
# =============================================================
# MEDIEVAL DOMINION - PROTOTIPO INDEPENDENTE: CORTE NINJA
# =============================================================
# Instale APENAS este arquivo em game/.
# Nao modifica o treinamento existente nem o progresso real dos NPCs.
# O botao "TESTAR CORTE NINJA" aparece automaticamente no subsolo.
# Arraste o mouse com o botao esquerdo pressionado para cortar.
# Vermelho = +10; preto = -10. Dificuldade cresce automaticamente.
# Meta: 100 pontos antes do tempo acabar.
# =============================================================

init python:

    import time as fnmd_tempo

    # ALTERE AQUI OS PARAMETROS DO TESTE.
    FNMD_DURACAO = 45.0           # Duracao total em segundos

    # DIFICULDADE PROGRESSIVA (niveis 1 a 5; sobe a cada 9 segundos)
    # No nivel 1: 28% pretos, intervalo 0.62s e velocidade 1.00x.
    # No nivel 5: 68% pretos, intervalo 0.30s e velocidade 1.72x.
    FNMD_MAX_NIVEL = 5
    FNMD_ETAPA_SEGUNDOS = 9.0    # Diminuir = aumentar dificuldade mais cedo
    FNMD_INTERVALO = 0.62         # Intervalo inicial entre lancamentos
    FNMD_REDUCAO_INTERVALO = 0.08 # Reducao do intervalo por nivel
    FNMD_CHANCE_PRETO = 0.28      # Chance inicial de bola preta (28%)
    FNMD_AUMENTO_PRETO = 0.10     # +10 pontos percentuais por nivel
    FNMD_AUMENTO_VELOCIDADE = 0.18 # +18% de velocidade por nivel
    FNMD_CHANCE_DUPLA = 0.30      # A partir do nivel 3: chance de lancar 2 bolas

    FNMD_PONTOS_VERMELHO = 5    # Ganho ao cortar vermelho
    FNMD_PENALIDADE_PRETO = 10    # Perda ao cortar preto
    FNMD_PENALIDADE_PERDIDO = 1   # Perda ao deixar vermelho cair (0 = nenhuma)
    FNMD_GRAVIDADE = 1040.0       # Gravidade dos circulos
    FNMD_LARGURA = 1920
    FNMD_ALTURA = 1080

    def fnmd_segmento_toca_circulo(x1, y1, x2, y2, cx, cy, raio):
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


    class FNMDPalco(renpy.Displayable):
        """Desenha os alvos e o rastro do corte sem imagens externas."""

        def __init__(self, jogo, **kwargs):
            super(FNMDPalco, self).__init__(**kwargs)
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


    class FNMDJogo(object):
        """Estado temporario deste teste: nao altera saves do jogo."""

        def __init__(self):
            self.palco = FNMDPalco(self)
            self.estado = "inicio"
            self.pontos = 50
            self.segundos = FNMD_DURACAO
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
            self.intervalo_atual = FNMD_INTERVALO
            self.chance_preto_atual = FNMD_CHANCE_PRETO
            self.fator_velocidade = 1.0
            self.lancamentos = 0

        def atualizar_dificuldade(self):
            # A dificuldade depende do tempo de jogo, nao da pontuacao.
            # Assim, nao diminui quando uma bola preta e cortada.
            decorridos = FNMD_DURACAO - self.segundos
            novo_nivel = min(
                FNMD_MAX_NIVEL,
                self.nivel_inicial + int(decorridos / FNMD_ETAPA_SEGUNDOS)
            )
            self.nivel = max(1, novo_nivel)
            degraus = self.nivel - 1
            self.intervalo_atual = max(
                0.18, FNMD_INTERVALO - degraus * FNMD_REDUCAO_INTERVALO
            )
            self.chance_preto_atual = min(
                0.85, FNMD_CHANCE_PRETO + degraus * FNMD_AUMENTO_PRETO
            )
            self.fator_velocidade = (
                1.0 + degraus * FNMD_AUMENTO_VELOCIDADE
            )

        def comecar(self, nivel_inicial=None):
            # Ao reiniciar, preserva a dificuldade escolhida.
            if nivel_inicial is not None:
                self.nivel_inicial = max(1, min(FNMD_MAX_NIVEL, int(nivel_inicial)))
            self.estado = "jogando"
            self.pontos = 10
            self.segundos = FNMD_DURACAO
            self.cortados = 0
            self.bombas = 0
            self.perdidos = 0
            self.alvos = []
            self.efeitos = []
            self.trilha = []
            self.arrastando = False
            self.mouse_anterior = None
            self.ultimo_tick = fnmd_tempo.monotonic()
            self.tempo_spawn = 0.0
            self.nivel = self.nivel_inicial
            self.intervalo_atual = FNMD_INTERVALO
            self.chance_preto_atual = FNMD_CHANCE_PRETO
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
                "y": float(FNMD_ALTURA + raio),
                "vx": float(renpy.random.randint(-195, 195)) * velocidade,
                "vy": -float(renpy.random.randint(1190, 1400)) * velocidade,
                # Escala a gravidade junto com a velocidade: arcos
                # continuam alcancaveis, mas duram menos tempo.
                "gravidade": FNMD_GRAVIDADE * velocidade * velocidade,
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
            self.trilha.append((float(x), float(y), fnmd_tempo.monotonic()))

        def mover_risco(self, x, y):
            if not self.arrastando or self.estado != "jogando":
                return
            agora = fnmd_tempo.monotonic()
            atual = (float(x), float(y))
            if self.mouse_anterior is not None and atual != self.mouse_anterior:
                self.cortar_segmento(self.mouse_anterior, atual, agora)
                self.trilha.append((atual[0], atual[1], agora))
            self.mouse_anterior = atual
            renpy.redraw(self.palco, 0)

        def finalizar_risco(self):
            self.arrastando = False
            self.mouse_anterior = None

        def registrar_corte(self, alvo, agora):
            preto = alvo["preto"]
            if preto:
                self.pontos = max(0, self.pontos - FNMD_PENALIDADE_PRETO)
                self.bombas += 1
                texto = "-{}".format(FNMD_PENALIDADE_PRETO)
                cor = "#FF8585"
            else:
                self.pontos = min(100, self.pontos + FNMD_PONTOS_VERMELHO)
                self.cortados += 1
                texto = "+{}".format(FNMD_PONTOS_VERMELHO)
                cor = "#80F0AB"

            self.efeitos.append({
                "x": int(alvo["x"]),
                "y": int(alvo["y"]),
                "texto": texto,
                "cor": cor,
                "fim": agora + 0.65,
            })

            if self.pontos >= 100:
                self.estado = "vitoria"
                self.finalizar_risco()
            elif self.pontos <= 0:
                self.estado = "derrota"
                self.finalizar_risco()

        def cortar_segmento(self, anterior, atual, agora):
            if self.estado != "jogando":
                return
            x1, y1 = anterior
            x2, y2 = atual
            if (x2 - x1) ** 2 + (y2 - y1) ** 2 < 14 ** 2:
                return

            for alvo in list(self.alvos):
                if fnmd_segmento_toca_circulo(
                    x1, y1, x2, y2,
                    alvo["x"], alvo["y"], alvo["r"] + 5
                ):
                    self.alvos.remove(alvo)
                    self.registrar_corte(alvo, agora)
                    if self.estado != "jogando":
                        break

        def atualizar(self):
            agora = fnmd_tempo.monotonic()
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
                self.estado = "derrota"
                self.finalizar_risco()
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
                        and renpy.random.random() < FNMD_CHANCE_DUPLA):
                    self.criar_alvo()

            # Fisica: arremesso em arco e queda pela gravidade.
            for alvo in list(self.alvos):
                alvo["x"] += alvo["vx"] * delta
                alvo["y"] += alvo["vy"] * delta
                alvo["vy"] += alvo["gravidade"] * delta

                if alvo["vy"] > 0 and alvo["y"] > FNMD_ALTURA + alvo["r"] + 10:
                    self.alvos.remove(alvo)
                    if not alvo["preto"]:
                        self.perdidos += 1
                        self.pontos = max(0, self.pontos - FNMD_PENALIDADE_PERDIDO)
                        if self.pontos == 0:
                            self.estado = "derrota"
                            self.finalizar_risco()

            # Testa o caminho percorrido pelo mouse, nao apenas o ultimo ponto.
            if self.arrastando and self.estado == "jogando":
                self.mover_risco(*renpy.get_mouse_pos())

            renpy.redraw(self.palco, 0)


# Este botao e automaticamente incorporado a HUD SOMENTE no subsolo.
# Nao e necessario editar sandbox_npcs.rpy ou treinamento_global.rpy.
init 10 python:
    if "botao_teste_corte_ninja_md" not in config.overlay_screens:
        config.overlay_screens.append("botao_teste_corte_ninja_md")


screen botao_teste_corte_ninja_md():
    zorder 90

    if (getattr(renpy.store, "comodo_atual", "") == "subsolo"
        and renpy.get_screen("exploracao_salao")
        and not renpy.get_screen("teste_corte_ninja_md")
        and not renpy.get_screen("painel_treinamentos_md")
        and not renpy.get_screen("minigame_treinamento_md")
        and not renpy.get_screen("painel_personagens_subsolo_md")):

        textbutton "TESTAR CORTE NINJA":
            xpos 1410
            ypos 910
            xsize 350
            ysize 76
            text_size 27
            text_color "#FFE4A7"
            text_hover_color "#FFFFFF"
            background Solid("#291A23EE")
            hover_background Solid("#52303CEE")
            padding (20, 15)
            action Show("teste_corte_ninja_md")
            tooltip "Protótipo independente; não afeta os personagens"


screen teste_corte_ninja_md():
    modal True
    zorder 400
    default jogo = FNMDJogo()

    # Usa a sala do subsolo quando disponivel; funciona sem ela tambem.
    add Solid("#15131B")
    if renpy.loadable("images/backgrounds/sala_tor.png"):
        add "images/backgrounds/sala_tor.png" xysize (1920, 1080)
    add Solid("#090710BA")

    add jogo.palco xysize (1920, 1080)

    # Atualizacao de movimento e leitura continua do arrastar.
    timer 0.033 repeat True action Function(jogo.atualizar)
    key "K_ESCAPE" action Hide("teste_corte_ninja_md")

    # HUD superior - informacoes compactas para nao obstruir o jogo.
    frame:
        xpos 32
        ypos 28
        xsize 740
        padding (24, 15)
        background Solid("#1C141FEE")

        vbox:
            spacing 9
            text "CORTE NINJA  |  TESTE":
                size 31
                bold True
                color "#EBC784"
            text "Vermelho +10     Preto -10     Arraste para cortar":
                size 22
                color "#F1E8D8"
            fixed:
                xsize 675
                ysize 28
                add Solid("#5A303A") xysize (675, 28)
                if jogo.pontos > 0:
                    add Solid("#55B779") xysize (int(675 * jogo.pontos / 100.0), 28)
            text "Progresso: {}/100     Acertos: {}     Pretos: {}".format(
                jogo.pontos, jogo.cortados, jogo.bombas):
                size 24
                color "#FFFFFF"
            text "Dificuldade: {}/{}     Pretos: {}%     Velocidade: {:.2f}x".format(
                jogo.nivel, FNMD_MAX_NIVEL,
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
            textbutton "Sair do teste":
                xalign 0.5
                text_size 23
                action Hide("teste_corte_ninja_md")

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
                text "CORTE NINJA":
                    xalign 0.5
                    size 52
                    bold True
                    color "#EBC784"
                text "Segure o botão esquerdo e mova o mouse pelos círculos para cortá-los.":
                    xalign 0.5
                    xmaximum 760
                    text_align 0.5
                    size 27
                text "VERMELHO +10    |    PRETO -10":
                    xalign 0.5
                    size 31
                    bold True
                    color "#E7B1A8"
                text "Começa com 50 pontos. Alcance 100 antes do tempo acabar. Se chegar a 0, perde.":
                    xalign 0.5
                    xmaximum 760
                    text_align 0.5
                    size 25
                text "A cada 9 segundos: mais bolas pretas e bolas mais rápidas. A partir do nível 3, também surgem pares de bolas.":
                    xalign 0.5
                    xmaximum 760
                    text_align 0.5
                    size 23
                    color "#EBC784"
                text "Escolha a dificuldade inicial para comparar:":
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
                    textbutton "DIFÍCIL":
                        text_size 26
                        text_color "#EBC784"
                        action Function(jogo.comecar, 3)
                textbutton "Voltar ao subsolo":
                    xalign 0.5
                    text_size 24
                    action Hide("teste_corte_ninja_md")

    # Resultado e reinicio, sem mexer nas habilidades ou saves do jogo.
    if jogo.estado in ("vitoria", "derrota"):
        add Solid("#000000A0")
        frame:
            xalign 0.5
            yalign 0.5
            xsize 830
            padding (54, 38)
            background Solid("#281C29F7")
            vbox:
                spacing 21
                if jogo.estado == "vitoria":
                    text "VITÓRIA!":
                        xalign 0.5
                        size 48
                        color "#8DF0AD"
                else:
                    text "FIM DO TESTE":
                        xalign 0.5
                        size 48
                        color "#FF9696"
                text "Progresso final: {}/100".format(jogo.pontos):
                    xalign 0.5
                    size 29
                text "Vermelhos cortados: {}".format(jogo.cortados):
                    xalign 0.5
                    size 27
                text "Pretos cortados: {}".format(jogo.bombas):
                    xalign 0.5
                    size 27
                text "Vermelhos perdidos: {}".format(jogo.perdidos):
                    xalign 0.5
                    size 27
                textbutton "TENTAR NOVAMENTE":
                    xalign 0.5
                    text_size 30
                    text_color "#EBC784"
                    action Function(jogo.comecar)
                textbutton "Voltar ao subsolo":
                    xalign 0.5
                    text_size 25
                    action Hide("teste_corte_ninja_md")
