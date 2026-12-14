# -*- coding: utf-8 -*-
# Partículas ambientais. O calendário absoluto do save determina a estação.

init python:
    from math import cos as md_estacao_cosseno, sin as md_estacao_seno, tau as MD_ESTACAO_VOLTA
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

    # Contornos de pétalas individuais de frente, de lado e dobradas.
    MD_ESTACAO_CONTORNOS_PETALA = (
        ((57, 87), (
            ((43, 86), (19, 69), (15, 50)),
            ((10, 31), (20, 15), (33, 13)),
            ((42, 9), (46, 11), (50, 14)),
            ((57, 12), (62, 7), (73, 13)),
            ((89, 19), (89, 42), (78, 59)),
            ((70, 73), (64, 84), (57, 87)),
        )),
        ((28, 88), (
            ((22, 68), (26, 43), (41, 25)),
            ((52, 12), (70, 7), (79, 15)),
            ((85, 23), (77, 43), (61, 57)),
            ((46, 70), (34, 73), (28, 88)),
        )),
        ((64, 87), (
            ((43, 84), (18, 65), (13, 46)),
            ((7, 28), (22, 19), (34, 22)),
            ((38, 23), (42, 28), (46, 25)),
            ((51, 17), (68, 18), (76, 30)),
            ((87, 50), (73, 65), (69, 75)),
            ((65, 80), (64, 83), (64, 87)),
        )),
    )

    def md_estacao_curva_md(inicio, segmentos):
        pontos = []
        for controle_a, controle_b, destino in segmentos:
            for passo in range(12):
                t = passo / 12.0
                u = 1.0 - t
                peso_inicio, peso_a, peso_b, peso_fim = u ** 3, 3 * u * u * t, 3 * u * t * t, t ** 3
                x = peso_inicio * inicio[0] + peso_a * controle_a[0] + peso_b * controle_b[0] + peso_fim * destino[0]
                y = peso_inicio * inicio[1] + peso_a * controle_a[1] + peso_b * controle_b[1] + peso_fim * destino[1]
                pontos.append((x, y))
            inicio = destino
        return pontos

    class MDPetalaEstacao(renpy.Displayable):
        def __init__(self, contorno, sombra, luz):
            super(MDPetalaEstacao, self).__init__()
            self.base, trechos = contorno
            self.contorno = md_estacao_curva_md(self.base, trechos)
            self.sombra = sombra
            self.luz = luz

        def render(self, width, height, st, at):
            textura = renpy.Render(96, 96)
            tinta = textura.canvas()
            # Camadas próximas criam um degradê suave e mantêm a borda fina.
            for camada in range(19):
                luz = camada / 18.0
                escala = 1.0 - 0.76 * luz
                centro_x, centro_y = 48.0 + 4.0 * luz, 43.0 - 9.0 * luz
                cor = tuple(round(sombra + (claro - sombra) * luz)
                            for sombra, claro in zip(self.sombra, self.luz))
                pontos = [(round(centro_x + (x - centro_x) * escala),
                           round(centro_y + (y - centro_y) * escala)) for x, y in self.contorno]
                tinta.polygon(cor, pontos)
            base_x, base_y = self.base
            veia = tuple(round((escuro * 2 + claro * 3) / 5)
                         for escuro, claro in zip(self.sombra, self.luz))
            tinta.lines(veia, False, [(base_x, base_y - 3), (round((base_x + 48) / 2), 67), (49, 54), (47, 45)], 1)
            return textura

    class MDCristalEstacao(renpy.Displayable):
        def __init__(self, comprimentos, angulo):
            super(MDCristalEstacao, self).__init__()
            self.comprimentos = comprimentos
            self.angulo = angulo

        def render(self, width, height, st, at):
            textura = renpy.Render(96, 96)
            tinta = textura.canvas()
            centro = (48, 48)
            for indice, tamanho in enumerate(self.comprimentos):
                angulo = self.angulo + indice * MD_ESTACAO_VOLTA / 6
                dx, dy = md_estacao_cosseno(angulo), md_estacao_seno(angulo)
                ponta = (round(48 + tamanho * dx), round(48 + tamanho * dy))
                tinta.line((229, 239, 252), centro, ponta, 2)
                for proporcao in (0.45, 0.70):
                    x, y = 48 + tamanho * proporcao * dx, 48 + tamanho * proporcao * dy
                    for lado in (-1, 1):
                        ramo = angulo + lado * MD_ESTACAO_VOLTA / 6
                        comprimento = tamanho * (0.30 if proporcao < 0.5 else 0.22)
                        folha = (round(x + comprimento * md_estacao_cosseno(ramo)),
                                 round(y + comprimento * md_estacao_seno(ramo)))
                        tinta.line((213, 229, 246), (round(x), round(y)), folha, 2)
            tinta.circle((246, 250, 255), centro, 2)
            return textura

    class MDParticulasEstacao(renpy.Displayable):
        def __init__(self, texturas, tamanhos, opacidade, queda, vento, quantidade, semente):
            super(MDParticulasEstacao, self).__init__()
            sorte = MD_EstacaoRandom(semente)
            # Pequeno conjunto de partículas reaproveitado durante a animação.
            self.sprites = []
            for textura in texturas:
                for _ in range(4):
                    tamanho = sorte.randint(*tamanhos)
                    self.sprites.append(Transform(
                        textura, xysize=(tamanho, tamanho), fit="contain",
                        alpha=sorte.uniform(*opacidade),
                        rotate=sorte.randrange(360),
                        rotate_pad=False,
                    ))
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
            tuple(MDPetalaEstacao(contorno, (173, 106, 124), (239, 193, 196))
                  for contorno in MD_ESTACAO_CONTORNOS_PETALA), (23, 42),
            (0.54, 0.78), (33, 65), (-12, 16), 42, 110,
        ),
        "verao": MDParticulasEstacao(
            tuple(MDPetalaEstacao(contorno, (107, 129, 83), (185, 201, 143))
                  for contorno in MD_ESTACAO_CONTORNOS_PETALA), (22, 40),
            (0.54, 0.78), (36, 72), (-17, 10), 40, 220,
        ),
        "outono": MDParticulasEstacao(
            tuple(MDPetalaEstacao(contorno, (163, 87, 45), (230, 159, 91))
                  for contorno in MD_ESTACAO_CONTORNOS_PETALA), (23, 42),
            (0.54, 0.78), (39, 78), (5, 24), 44, 330,
        ),
        "inverno": MDParticulasEstacao(
            (MDCristalEstacao((38, 32, 41, 35, 39, 34), 0.0),
             MDCristalEstacao((32, 40, 32, 39, 35, 41), 0.35),
             MDCristalEstacao((42, 34, 38, 41, 33, 37), 0.7)), (13, 26),
            (0.12, 0.30), (24, 53), (-8, 15), 49, 440,
        ),
    }

screen md_efeito_estacao_md():
    add MD_ESTACOES_EFEITOS[md_estacao_atual_md()]
