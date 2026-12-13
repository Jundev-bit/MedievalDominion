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

    # Coordenadas do contato do martelo dentro de cada quadro da animação.
    MD_FORJA_MARTELO_CONTATO_MD = (267, 411)

    class MDForjaMarteloFluidoMD(renpy.Displayable):
        quadro_largura = 432
        quadro_altura = 470
        total_quadros_golpe = 17
        duracao = 0.35
        primeiro_quadro_faisca = 6
        total_quadros_faisca = 7

        def __init__(self, jogo, **kwargs):
            renpy.Displayable.__init__(self, **kwargs)
            self.jogo = jogo
            atlas = renpy.displayable("images/minigame_forja/martelada_forja_quadros.png")
            self.quadros = [
                Transform(atlas, crop=(
                    (indice % 6) * self.quadro_largura,
                    (indice // 6) * self.quadro_altura,
                    self.quadro_largura,
                    self.quadro_altura,
                ))
                for indice in range(self.total_quadros_golpe + self.total_quadros_faisca)
            ]

        def visit(self):
            return self.quadros

        def render(self, width, height, st, at):
            idade = md_forja_tempo_fx.monotonic() - getattr(self.jogo, "md_forja_golpe_tempo", -999.0)
            if not 0.0 <= idade < self.duracao:
                return renpy.Render(self.quadro_largura, self.quadro_altura)

            duracao_quadro = self.duracao / self.total_quadros_golpe
            indice = min(int(idade / duracao_quadro), self.total_quadros_golpe - 1)
            renpy.redraw(self, (indice + 1) * duracao_quadro - idade)

            # As últimas células repetem os quadros do impacto sem a faísca.
            quadro_faisca = indice - self.primeiro_quadro_faisca
            if not self.jogo.md_forja_golpe_acerto and 0 <= quadro_faisca < self.total_quadros_faisca:
                indice = self.total_quadros_golpe + quadro_faisca
            return renpy.render(self.quadros[indice], width, height, st, at)

        def per_interact(self):
            renpy.redraw(self, 0)

    def md_forja_espada_preparar_efeitos_md(jogo):
        # A regiao verde desenhada no asset ocupa cerca de 20% do trilho.
        # Mantem a regra de pontuacao alinhada ao visual da barra.
        jogo.area_verde = 0.20
        jogo.md_forja_golpe_tempo = -999.0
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
            jogo.md_forja_golpe_acerto = jogo.acertos > antes_acertos


image md_forja_fumaca_fx = Movie(
    play="videos/minigame_forja/efeito_fumaca_renpy.webm",
    side_mask=True,
    loop=True,
    channel="md_forja_fumaca_fx",
    size=(390, 250)
)
