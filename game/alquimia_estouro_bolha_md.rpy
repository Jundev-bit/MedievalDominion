# -*- coding: utf-8 -*-
# ==============================================================
# MEDIEVAL DOMINION - EFEITO DE ESTOURO DAS BOLHAS NA ALQUIMIA
# ==============================================================
# Instalar JUNTO de game/alquimia_ritmo_md.rpy e
# game/alquimia_orbes_md.rpy (pacote anterior).
# Nao altera cliques, PRECISAO, notas, receitas nem pontuacao.
# init 2: executa depois da troca visual dos orbes (init 1).

init 2 python:

    import math as matematica_bolhas_md

    ALQUIMIA_BOLHA_DURACAO_MD = 0.65
    ALQUIMIA_BOLHA_QUANTIDADE_MD = 30

    # Tons aquosos harmonizados com cada orbe (azul, verde, vermelho).
    ALQUIMIA_CORES_GOTAS_MD = (
        (75, 191, 255),
        (100, 232, 182),
        (255, 139, 166),
    )

    class AlquimiaRitmoPalcoEstouroMD(AlquimiaRitmoPalcoMD):
        """Efeito visual de bolha estourando ao clicar SOBRE o orbe."""

        def __init__(self, jogo, **kwargs):
            super(AlquimiaRitmoPalcoEstouroMD, self).__init__(jogo, **kwargs)
            self.estouros_bolhas_md = []

        def event(self, ev, x, y, st):
            # Encontrar o orbe clicado entre todos os alvos ativos.
            # A pontuacao continua sendo calculada pelo palco original.
            if (
                self.jogo.fase == "jogar"
                and renpy.map_event(ev, "mousedown_1")
                and 210 <= x <= 1710
                and 205 <= y <= 890
            ):
                agora = tempo_ritmo_alquimia_md.monotonic()
                candidatos = [
                    alvo for alvo in self.jogo.alvos_ativos
                    if (x - alvo["x"]) ** 2 + (y - alvo["y"]) ** 2 <= 67 ** 2
                ]
                if candidatos:
                    alvo = min(
                        candidatos,
                        key=lambda a: (
                            abs(agora - a["tempo_ideal"]),
                            (x - a["x"]) ** 2 + (y - a["y"]) ** 2,
                        )
                    )
                    self.estouros_bolhas_md.append((
                        int(alvo["x"]),
                        int(alvo["y"]),
                        agora,
                        alvo.get("ordem", 0) % 3,
                    ))
                    self.estouros_bolhas_md = self.estouros_bolhas_md[-8:]
                    renpy.redraw(self, 0)

            return super(AlquimiaRitmoPalcoEstouroMD, self).event(ev, x, y, st)

        def render(self, width, height, st, at):
            # A camada abaixo continua desenhando os orbes e anel do osu.
            base = super(AlquimiaRitmoPalcoEstouroMD, self).render(
                width, height, st, at
            )
            agora = tempo_ritmo_alquimia_md.monotonic()
            duracao = ALQUIMIA_BOLHA_DURACAO_MD

            self.estouros_bolhas_md = [
                efeito for efeito in self.estouros_bolhas_md
                if 0.0 <= agora - efeito[2] < duracao
            ]

            if not self.estouros_bolhas_md:
                return base

            resultado = renpy.Render(width, height)
            resultado.blit(base, (0, 0))
            pincel = resultado.canvas()

            for centro_x, centro_y, inicio, cor_indice in self.estouros_bolhas_md:
                tempo = agora - inicio
                progresso = max(0.0, min(1.0, tempo / duracao))
                desaparecer = (1.0 - progresso) ** 1.5
                vermelho, verde, azul = ALQUIMIA_CORES_GOTAS_MD[cor_indice]

                # O anel d'agua se expande e perde opacidade.
                raio_onda = int(48 + 88 * progresso)
                alpha_onda = int(185 * desaparecer)
                if alpha_onda > 0:
                    pincel.circle(
                        (180, 239, 255, alpha_onda),
                        (centro_x, centro_y),
                        raio_onda,
                        4,
                    )

                # Gotas voam em varias direcoes com uma leve gravidade.
                for indice in range(ALQUIMIA_BOLHA_QUANTIDADE_MD):
                    angulo = (
                        2.0 * matematica_bolhas_md.pi * indice
                        / ALQUIMIA_BOLHA_QUANTIDADE_MD
                        + cor_indice * 0.17
                    )
                    velocidade = 130.0 + (indice % 5) * 38.0
                    x_gota = int(
                        centro_x
                        + matematica_bolhas_md.cos(angulo) * velocidade * tempo
                    )
                    y_gota = int(
                        centro_y
                        + matematica_bolhas_md.sin(angulo) * velocidade * tempo
                        + 170.0 * tempo * tempo
                    )
                    raio = max(1, int((4.0 + indice % 4) * (1.0 - 0.55 * progresso)))
                    alpha = int((235 - indice % 4 * 16) * desaparecer)

                    # Cor de cada orbe, com aparencia aquosa translucida.
                    if alpha > 0:
                        pincel.circle(
                            (vermelho, verde, azul, alpha),
                            (x_gota, y_gota),
                            raio,
                        )
                        if raio >= 3:
                            # Reflexo branco na parte superior da gota.
                            pincel.circle(
                                (230, 250, 255, min(245, int(alpha * 0.82))),
                                (x_gota - 1, y_gota - 1),
                                max(1, raio // 3),
                            )

                # Pequeno brilho no centro no instante do estouro.
                if progresso < 0.28:
                    alpha_centro = int(220 * (1.0 - progresso / 0.28))
                    pincel.circle(
                        (225, 250, 255, alpha_centro),
                        (centro_x, centro_y),
                        max(1, int(12 * (1.0 - progresso))),
                    )

            # Continua animando as gotas ate elas desaparecerem.
            renpy.redraw(self, 0.016)
            return resultado

    # O jogo original instancia AlquimiaRitmoPalcoMD ao comecar.
    # Portanto a troca vale para novas partidas sem mexer no original.
    AlquimiaRitmoPalcoMD = AlquimiaRitmoPalcoEstouroMD
