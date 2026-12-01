# -*- coding: utf-8 -*-
# MEDIEVAL DOMINION - EFEITOS VISUAIS DA FORJA (SEM MUDAR O SISTEMA DE ITENS)
# Adicione este arquivo como game/forja_efeitos_md.rpy.

init python:
    import time as md_forja_tempo_fx

    class MDForjaMarcadorFluidoMD(renpy.Displayable):
        """Only the small marker is redrawn, not the screen or its movies."""
        def __init__(self, jogo, visual=True, **kwargs):
            renpy.Displayable.__init__(self, **kwargs)
            self.jogo = jogo
            self.visual = visual
            self.marcador = Transform("images/minigame_forja/marcador_precisao.png", xysize=(38, 118), fit="contain") if visual else Solid("#FFFFFF")

        def visit(self):
            return [self.marcador]

        def render(self, width, height, st, at):
            w, h = (908, 182) if self.visual else (908, 60)
            mw, mh = (38, 118) if self.visual else (8, 60)
            trilho_inicio, trilho_distancia = (128, 667) if self.visual else (4, 892)
            posicao = self.jogo.posicao_no_instante_md(md_forja_tempo_fx.monotonic())
            marcador = renpy.render(self.marcador, mw, mh, st, at)
            desenho = renpy.Render(w, h)
            desenho.blit(marcador, (int(round(trilho_inicio + posicao * trilho_distancia - mw / 2.0)), (h - mh) // 2))
            if self.jogo.fase == "jogar":
                renpy.redraw(self, 0)
            return desenho

        def per_interact(self):
            renpy.redraw(self, 0)

    class MDForjaMarteloFluidoMD(renpy.Displayable):
        """Animate the hammer separately, without rebuilding the forge screen."""
        def __init__(self, jogo, **kwargs):
            renpy.Displayable.__init__(self, **kwargs)
            self.jogo = jogo
            self.sprite = renpy.displayable("images/minigame_forja/martelo_forja.png")

        def visit(self):
            return [self.sprite]

        def render(self, width, height, st, at):
            desenho = renpy.Render(500, 500)
            idade = md_forja_tempo_fx.monotonic() - getattr(self.jogo, "md_forja_golpe_tempo", -999.0)
            if 0.0 <= idade < 0.40:
                fator = idade / 0.14 if idade < 0.14 else max(0.0, (0.40 - idade) / 0.26)
                sprite = Transform(self.sprite, xysize=(210, 290), fit="contain", rotate=-40 + 48 * fator)
                quadro = renpy.render(sprite, 210, 290, st, at)
                w, h = quadro.get_size()
                desenho.blit(quadro, (int(250 - w / 2.0), int(105 + 95 * fator - h / 2.0)))
                renpy.redraw(self, 0.016)
            return desenho

        def per_interact(self):
            renpy.redraw(self, 0)

    def md_forja_espada_preparar_efeitos_md(jogo):
        # A regiao verde desenhada no asset ocupa cerca de 20% do trilho.
        # Mantem a regra de pontuacao alinhada ao visual da barra.
        jogo.area_verde = 0.20
        jogo.md_forja_golpe_tempo = -999.0
        jogo.md_forja_golpe_contador = 0
        jogo.md_forja_golpe_acerto = False

    def md_forja_espada_golpe_md(jogo):
        antes_acertos = jogo.acertos
        antes_erros = jogo.erros
        # A classe ForjaPrecisaoMD continua realizando a validacao,
        # o progresso, os erros, a aceleracao e a recompensa.
        jogo.martelar()

        # Executa a animacao so quando a martelada foi realmente registrada
        # (respeita o cooldown de 0.35 s do minigame).
        if jogo.acertos != antes_acertos or jogo.erros != antes_erros:
            jogo.md_forja_golpe_tempo = md_forja_tempo_fx.monotonic()
            jogo.md_forja_golpe_contador = getattr(jogo, "md_forja_golpe_contador", 0) + 1
            jogo.md_forja_golpe_acerto = jogo.acertos > antes_acertos


# Imagens de video declaradas no init, como exige o Ren'Py.
# Os canais sao independentes para fumaça e faiscas simultaneas.
image md_forja_fumaca_fx = Movie(
    play="videos/minigame_forja/efeito_fumaca_renpy.webm",
    side_mask=True,
    loop=True,
    channel="md_forja_fumaca_fx",
    size=(390, 250)
)

image md_forja_faiscas_fx_a = Movie(
    play="videos/minigame_forja/efeito_faiscas_renpy.webm",
    side_mask=True,
    loop=False,
    channel="md_forja_faiscas_fx_a",
    size=(390, 260)
)

image md_forja_faiscas_fx_b = Movie(
    play="videos/minigame_forja/efeito_faiscas_renpy.webm",
    side_mask=True,
    loop=False,
    channel="md_forja_faiscas_fx_b",
    size=(390, 260)
)
