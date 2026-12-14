# -*- coding: utf-8 -*-
# Partículas ambientais. O calendário absoluto do save determina a estação.

init python:
    from math import sin as md_estacao_seno
    from random import Random as MD_EstacaoRandom

    MD_DIAS_ESTACAO = 60
    MD_ESTACOES = ("primavera", "verao", "outono", "inverno")
    MD_ESTACOES_MAPAS_ABERTOS = {
        "mercado", "coliseu", "floresta", "floresta_fundo",
        "floresta_fundo_deep", "floresta_fundo_abyss",
    }

    def md_estacao_atual_md(dia=None):
        dia = max(1, int(dia_atual if dia is None else dia))
        return MD_ESTACOES[((dia - 1) // MD_DIAS_ESTACAO) % len(MD_ESTACOES)]

    class MDParticulasEstacao(renpy.Displayable):
        def __init__(self, formas, cores, tamanhos, opacidade, queda, vento, quantidade, semente, contorno=None):
            super(MDParticulasEstacao, self).__init__()
            sorte = MD_EstacaoRandom(semente)
            borda = [(1, contorno, 0, 0)] if contorno else []
            # Pequeno conjunto de partículas reaproveitado durante a animação.
            self.sprites = tuple(
                Transform(
                    Text(sorte.choice(formas), font="DejaVuSans.ttf",
                         size=sorte.randint(*tamanhos), color=sorte.choice(cores),
                         outlines=borda),
                    alpha=sorte.uniform(*opacidade),
                    rotate=sorte.randrange(360),
                    rotate_pad=False,
                )
                for _ in range(12)
            )
            self.particulas = tuple(
                (sorte.choice(self.sprites), sorte.random(), sorte.random(),
                 sorte.uniform(*vento), sorte.uniform(*queda), sorte.uniform(12, 38),
                 sorte.uniform(0.55, 1.15), sorte.uniform(0, 6.283))
                for _ in range(quantidade)
            )

        def render(self, width, height, st, at):
            camada = renpy.Render(width, height)
            margem = 64
            campo_x = width + 2 * margem
            campo_y = height + 2 * margem
            for sprite, origem_x, origem_y, vento, queda, amplitude, frequencia, fase in self.particulas:
                x = (origem_x * campo_x + vento * st + amplitude * md_estacao_seno(fase + frequencia * st)) % campo_x
                y = (origem_y * campo_y + queda * st) % campo_y
                desenho = renpy.render(sprite, width, height, 0, 0)
                camada.subpixel_blit(desenho, (x - margem, y - margem))
            renpy.redraw(self, 1.0 / 30.0)
            return camada

        def visit(self):
            return list(self.sprites)

    MD_ESTACOES_EFEITOS = {
        "primavera": MDParticulasEstacao(
            ("❀", "✿"), ("#FFD2E1", "#FFB6D0", "#F69EBC"), (23, 42),
            (0.60, 0.84), (33, 65), (-12, 16), 42, 110, "#873C64A0",
        ),
        "verao": MDParticulasEstacao(
            ("❀", "✿"), ("#C4E5A2", "#B6D987", "#88B86A"), (22, 40),
            (0.59, 0.82), (36, 72), (-17, 10), 40, 220, "#3A6334A0",
        ),
        "outono": MDParticulasEstacao(
            ("❀", "✿"), ("#FFC883", "#F9A657", "#DC793F"), (23, 42),
            (0.61, 0.85), (39, 78), (5, 24), 44, 330, "#7C3D1EA0",
        ),
        "inverno": MDParticulasEstacao(
            ("❄", "❅", "❆"), ("#F8FAFF", "#DDE9FB", "#FFFFFF"), (13, 26),
            (0.12, 0.30), (24, 53), (-8, 15), 49, 440,
        ),
    }

screen md_efeito_estacao_md():
    add MD_ESTACOES_EFEITOS[md_estacao_atual_md()]
