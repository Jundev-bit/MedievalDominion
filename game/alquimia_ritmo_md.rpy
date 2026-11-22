# -*- coding: utf-8 -*-
# ==============================================================
# MEDIEVAL DOMINION - ALQUIMIA: MINIGAME DE CIRCULOS RITMICOS
# ==============================================================
# Substitui somente o QTE de setas da Alquimia.
# Cenario da Alquimia continua visivel; nenhum sprite ou video novo.
# Clicar quando o anel exterior encontra o circulo central.
# Valores de dificuldade podem ser ajustados nas constantes abaixo.
# A receita e os ingredientes sao gerenciados em negocios_global.rpy.
# ==============================================================

init python:

    import time as tempo_ritmo_alquimia_md
    import math as matematica_ritmo_alquimia_md

    ALQUIMIA_RITMO_TOTAL_MD = 15
    ALQUIMIA_RITMO_PREPARAR_MD = 2.5
    ALQUIMIA_RITMO_APROXIMAR_MD = 1.10
    ALQUIMIA_RITMO_JANELA_MD = 0.270
    ALQUIMIA_RITMO_INTERVALO_MD = 0.28
    ALQUIMIA_RITMO_NOTA_MAXIMA_MD = 100
    ALQUIMIA_RITMO_APROVACAO_MD = 60.0

    # Raridades temporarias: aumenta em 20% e 30% a velocidade.
    # Multiplicador 1.20 significa tempos originais divididos por 1.20.
    VELOCIDADE_POCOES_ALQUIMIA_MD = {
        "pocao_teste_rara": 1.20,
        "pocao_teste_epica": 1.30,
    }

    def alquimia_multiplicador_velocidade_md(pocao_id):
        return VELOCIDADE_POCOES_ALQUIMIA_MD.get(pocao_id, 1.0)

    PONTOS_ALQUIMIA_RITMO_MD = {
        "PERFECT": 100,
        "NICE": 75,
        "OK": 45,
        "BAD": 15,
        "MISS": 0,
    }

    CORES_ALQUIMIA_RITMO_MD = {
        "PERFECT": "#F5DA83",
        "NICE": "#91DDAD",
        "OK": "#B7D7EE",
        "BAD": "#EAA16F",
        "MISS": "#ED757A",
    }


    class AlquimiaRitmoPalcoMD(renpy.Displayable):
        """Desenha o alvo e o anel de aproximacao sem arquivos extras."""

        def __init__(self, jogo, **kwargs):
            super(AlquimiaRitmoPalcoMD, self).__init__(**kwargs)
            self.jogo = jogo

        def render(self, width, height, st, at):
            desenho = renpy.Render(width, height)
            pincel = desenho.canvas()

            if self.jogo.fase == "jogar" and self.jogo.alvo_ativo:
                x = int(self.jogo.alvo_x)
                y = int(self.jogo.alvo_y)
                agora = tempo_ritmo_alquimia_md.monotonic()

                # No instante ideal, raio externo = raio do alvo.
                restante = self.jogo.tempo_ideal - agora
                proporcao = max(
                    0.0,
                    min(1.0, restante / self.jogo.tempo_aproximacao)
                )

                raio_centro = 54
                raio_externo = int(raio_centro + 92 * proporcao)

                pincel.circle((17, 8, 20, 180), (x + 5, y + 7), 65)
                pincel.circle((82, 28, 46, 225), (x, y), raio_centro)
                pincel.circle((246, 201, 112, 255), (x, y), raio_centro, 5)
                pincel.circle((255, 236, 181, 255), (x, y), raio_externo, 5)
                pincel.circle((250, 224, 170, 220), (x, y), 9)

                # Detalhe no centro, mantendo o visual medieval.
                pincel.circle((246, 201, 112, 160), (x, y), 31, 2)

            if self.jogo.fase == "jogar":
                renpy.redraw(self, 0.016)

            return desenho

        def event(self, ev, x, y, st):
            if self.jogo.fase != "jogar":
                return None

            if renpy.map_event(ev, "mousedown_1"):
                # Nao consumir cliques no HUD nem no botao Abandonar.
                if 210 <= x <= 1710 and 205 <= y <= 890:
                    self.jogo.clicar(x, y)
                    renpy.restart_interaction()
                    raise renpy.IgnoreEvent()

            return None

        def per_interact(self):
            renpy.redraw(self, 0)


    class AlquimiaRitmoJogoMD(object):
        """Pontuacao por precisao em tempo real, independente dos FPS."""

        def __init__(self, pocao_id):
            self.pocao_id = pocao_id
            self.velocidade = alquimia_multiplicador_velocidade_md(pocao_id)
            self.tempo_aproximacao = ALQUIMIA_RITMO_APROXIMAR_MD / self.velocidade
            self.janela_acerto = ALQUIMIA_RITMO_JANELA_MD / self.velocidade
            self.intervalo_alvos = ALQUIMIA_RITMO_INTERVALO_MD / self.velocidade
            self.fase = "preparar"
            self.inicio = tempo_ritmo_alquimia_md.monotonic()
            self.preparar_ate = self.inicio + ALQUIMIA_RITMO_PREPARAR_MD
            self.indice = 0
            self.pontos = 0
            self.combo = 0
            self.maior_combo = 0
            self.acertos = 0
            self.resultados = dict((chave, 0) for chave in PONTOS_ALQUIMIA_RITMO_MD)
            self.ultimo_resultado = ""
            self.ultimo_x = 960
            self.ultimo_y = 500
            self.feedback_ate = 0.0
            self.proximo_alvo = 0.0
            self.alvo_ativo = False
            self.alvo_x = 960
            self.alvo_y = 500
            self.tempo_ideal = 0.0
            self.mensagem = ""
            self.palco = AlquimiaRitmoPalcoMD(self)

        def precisao(self):
            maximo = ALQUIMIA_RITMO_TOTAL_MD * ALQUIMIA_RITMO_NOTA_MAXIMA_MD
            return (100.0 * self.pontos / float(maximo)) if maximo else 0.0

        def iniciar_alvo(self, agora):
            x_anterior, y_anterior = self.alvo_x, self.alvo_y

            for tentativa in range(8):
                x = renpy.random.randint(350, 1570)
                y = renpy.random.randint(285, 775)
                if (x-x_anterior)**2 + (y-y_anterior)**2 > 200**2:
                    break

            self.alvo_x = x
            self.alvo_y = y
            self.tempo_ideal = agora + self.tempo_aproximacao
            self.alvo_ativo = True

        def atualizar(self):
            agora = tempo_ritmo_alquimia_md.monotonic()

            if self.fase == "preparar":
                if agora >= self.preparar_ate:
                    self.fase = "jogar"
                    self.iniciar_alvo(agora)
                return

            if self.fase != "jogar":
                return

            if self.alvo_ativo:
                if agora > self.tempo_ideal + self.janela_acerto:
                    self.registrar("MISS", agora)
            elif agora >= self.proximo_alvo:
                self.iniciar_alvo(agora)

        def clicar(self, x, y):
            if self.fase != "jogar":
                return

            agora = tempo_ritmo_alquimia_md.monotonic()
            self.atualizar()

            if self.fase != "jogar" or not self.alvo_ativo:
                return

            distancia2 = (x-self.alvo_x)**2 + (y-self.alvo_y)**2
            if distancia2 > 67**2:
                # Clique fora do alvo durante a nota ativa.
                self.registrar("MISS", agora)
                return

            desvio = abs(agora - self.tempo_ideal)
            if desvio <= 0.055 / self.velocidade:
                nota = "PERFECT"
            elif desvio <= 0.115 / self.velocidade:
                nota = "NICE"
            elif desvio <= 0.190 / self.velocidade:
                nota = "OK"
            elif desvio <= self.janela_acerto:
                nota = "BAD"
            else:
                nota = "MISS"

            self.registrar(nota, agora)

        def registrar(self, nota, agora):
            if self.fase != "jogar" or not self.alvo_ativo:
                return

            self.alvo_ativo = False
            self.indice += 1
            self.resultados[nota] += 1
            self.pontos += PONTOS_ALQUIMIA_RITMO_MD[nota]

            if nota in ("MISS", "BAD"):
                self.combo = 0
            else:
                self.combo += 1
                self.maior_combo = max(self.maior_combo, self.combo)

            if nota != "MISS":
                self.acertos += 1

            self.ultimo_resultado = nota
            self.ultimo_x = self.alvo_x
            self.ultimo_y = self.alvo_y
            self.feedback_ate = agora + 0.58

            if self.indice >= ALQUIMIA_RITMO_TOTAL_MD:
                self.finalizar()
            else:
                self.proximo_alvo = agora + self.intervalo_alvos

        def finalizar(self):
            if self.fase != "jogar":
                return

            if self.precisao() >= ALQUIMIA_RITMO_APROVACAO_MD:
                if alquimia_finalizar_md(self.pocao_id):
                    self.fase = "sucesso"
                    self.mensagem = "Pocao criada e enviada ao inventario."
                else:
                    self.fase = "falha"
                    self.mensagem = "Nao foi possivel concluir a fabricacao."
            else:
                self.fase = "falha"
                self.mensagem = "Pontuacao insuficiente. Nenhuma pocao criada."

            self.alvo_ativo = False

        def abandonar(self):
            if self.fase in ("sucesso", "falha"):
                return
            self.fase = "falha"
            self.alvo_ativo = False
            self.mensagem = "Tentativa cancelada. Ingredientes consumidos."


    def iniciar_osu_alquimia_md(pocao_id, selecionados):
        """Inicia o jogo sem alterar receitas, custos ou a Forja."""
        if renpy.get_screen("osu_alquimia_md"):
            return False

        if not alquimia_pode_iniciar_md(pocao_id, selecionados):
            return False

        ingredientes = alquimia_quantidades_md(pocao_id)
        if not consumir_armazem(ingredientes):
            return False

        jogo = AlquimiaRitmoJogoMD(pocao_id)
        renpy.retain_after_load()
        renpy.hide_screen("painel_alquimia_md")
        renpy.show_screen("osu_alquimia_md", jogo=jogo)
        renpy.restart_interaction()
        return True


screen osu_alquimia_md(jogo):
    modal True
    zorder 320

    # O menu de Alquimia foi ocultado: a imagem do laboratorio fica visivel.
    if jogo.fase in ("preparar", "jogar"):
        timer 0.04 repeat True action Function(jogo.atualizar)

    if jogo.fase == "preparar":
        frame:
            xalign 0.5
            yalign 0.42
            padding (46, 35)
            background Solid("#251018D9")

            vbox:
                xalign 0.5
                spacing 18

                text _("ALQUIMIA - RITMO"):
                    xalign 0.5
                    size 42
                    bold True
                    color "#E9C477"

                text str(max(1, int(matematica_ritmo_alquimia_md.ceil(
                    jogo.preparar_ate - tempo_ritmo_alquimia_md.monotonic()
                )))):
                    xalign 0.5
                    size 95
                    bold True
                    color "#F4D9A0"

                text _("Clique quando o anel encontrar o circulo."):
                    xalign 0.5
                    size 27
                    color "#FFFFFF"

    elif jogo.fase == "jogar":
        add jogo.palco:
            xysize (1920, 1080)

        frame:
            xalign 0.5
            ypos 42
            padding (28, 12)
            background Solid("#251018CC")

            hbox:
                spacing 48

                text __("Velocidade: {}%").format(int(round(jogo.velocidade * 100))):
                    size 24
                    color ("#E9C477" if jogo.velocidade > 1.0 else "#FFFFFF")

                text __("Alvos: {}/{}").format(jogo.indice, ALQUIMIA_RITMO_TOTAL_MD):
                    size 26
                    color "#F4D9A0"

                text __("Pontos: {}").format(jogo.pontos):
                    size 26
                    color "#FFFFFF"

                text __("Combo: {}").format(jogo.combo):
                    size 26
                    color "#E9C477"

                text __("Precisao: {:.0f}%").format(jogo.precisao()):
                    size 26
                    color "#91DDAD"

        if jogo.ultimo_resultado and tempo_ritmo_alquimia_md.monotonic() < jogo.feedback_ate:
            text __(jogo.ultimo_resultado):
                xpos jogo.ultimo_x
                ypos min(jogo.ultimo_y + 84, 860)
                xanchor 0.5
                size 42
                bold True
                color CORES_ALQUIMIA_RITMO_MD.get(jogo.ultimo_resultado, "#FFFFFF")
                outlines [(2, "#160B17", 0, 0)]

    else:
        add Solid("#00000099")

        frame:
            xalign 0.5
            yalign 0.5
            xsize 830
            padding (45, 32)
            background Solid("#251018F5")

            vbox:
                spacing 20

                text (_("SUCESSO!") if jogo.fase == "sucesso" else _("FALHA!")):
                    xalign 0.5
                    size 55
                    bold True
                    color ("#91DDAD" if jogo.fase == "sucesso" else "#ED757A")

                text __("Precisao final: {:.1f}%").format(jogo.precisao()):
                    xalign 0.5
                    size 30
                    color "#F4D9A0"

                text __("Pontos: {}  |  Maior combo: {}").format(jogo.pontos, jogo.maior_combo):
                    xalign 0.5
                    size 24
                    color "#FFFFFF"

                text __("PERFECT: {}  NICE: {}  OK: {}  BAD: {}  MISS: {}").format(
                    jogo.resultados["PERFECT"],
                    jogo.resultados["NICE"],
                    jogo.resultados["OK"],
                    jogo.resultados["BAD"],
                    jogo.resultados["MISS"]
                ):
                    xalign 0.5
                    size 22
                    color "#E9C477"

                text __(jogo.mensagem):
                    xalign 0.5
                    text_align 0.5
                    xmaximum 720
                    size 26
                    color "#F1E8D8"

                textbutton _("Voltar a Alquimia"):
                    xalign 0.5
                    text_size 29
                    action [
                        Hide("osu_alquimia_md"),
                        Show("painel_alquimia_md")
                    ]

    if jogo.fase in ("preparar", "jogar"):
        textbutton _("Abandonar"):
            xpos 1730
            ypos 55
            text_size 25
            text_color "#F4D9A0"
            action Function(jogo.abandonar)

    key "game_menu" action If(
        jogo.fase in ("preparar", "jogar"),
        Function(jogo.abandonar),
        [Hide("osu_alquimia_md"), Show("painel_alquimia_md")]
    )
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
