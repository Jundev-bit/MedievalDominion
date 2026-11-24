# -*- coding: utf-8 -*-
# ==============================================================
# MEDIEVAL DOMINION - ORBES DO MINIGAME DE ALQUIMIA
# ==============================================================
# Complemento visual para game/alquimia_ritmo_md.rpy.
# Nenhuma regra de pontuacao, cliques, receita ou tempo foi modificada.
# Os orbes alternam nesta ordem: azul, verde, vermelho.
# O aro externo continua indicando o instante correto do clique.

init 1 python:

    ALQUIMIA_ORBES_ARQUIVOS_MD = (
        "images/minigame_alquimia/orbe_azul.png",
        "images/minigame_alquimia/orbe_verde.png",
        "images/minigame_alquimia/orbe_vermelho.png",
    )

    ALQUIMIA_ORBES_TAMANHO_MD = 128
    ALQUIMIA_ORBES_TRANSPARENCIA_MD = 0.84

    class AlquimiaRitmoPalcoOrbesMD(AlquimiaRitmoPalcoMD):
        """Preserva os cliques do palco original e muda so o visual."""

        def __init__(self, jogo, **kwargs):
            super(AlquimiaRitmoPalcoOrbesMD, self).__init__(jogo, **kwargs)
            self.orbes = tuple(
                Transform(
                    arquivo,
                    xysize=(ALQUIMIA_ORBES_TAMANHO_MD,
                            ALQUIMIA_ORBES_TAMANHO_MD),
                    fit="contain",
                    alpha=ALQUIMIA_ORBES_TRANSPARENCIA_MD
                )
                for arquivo in ALQUIMIA_ORBES_ARQUIVOS_MD
            )

        def visit(self):
            # Inclui os sprites na previsao/cache do Ren'Py.
            return list(self.orbes)

        def render(self, width, height, st, at):
            resultado = renpy.Render(width, height)

            if self.jogo.fase == "jogar" and self.jogo.alvo_ativo:
                x = int(self.jogo.alvo_x)
                y = int(self.jogo.alvo_y)
                agora = tempo_ritmo_alquimia_md.monotonic()

                # Mesmos tempos e tamanho do alvo original.
                restante = self.jogo.tempo_ideal - agora
                proporcao = max(
                    0.0,
                    min(1.0, restante / self.jogo.tempo_aproximacao)
                )
                raio_centro = 54
                raio_externo = int(raio_centro + 92 * proporcao)

                # Uma cor diferente a cada nota: azul, verde, vermelho.
                indice_orbe = self.jogo.indice % len(self.orbes)
                sprite = renpy.render(
                    self.orbes[indice_orbe],
                    ALQUIMIA_ORBES_TAMANHO_MD,
                    ALQUIMIA_ORBES_TAMANHO_MD,
                    st,
                    at
                )
                metade = ALQUIMIA_ORBES_TAMANHO_MD // 2
                resultado.blit(sprite, (x - metade, y - metade))

                # Anel de aproximacao: continua mostrando a hora do clique.
                # Desenhado em outra camada para ficar por cima do sprite.
                aro = renpy.Render(width, height)
                pincel = aro.canvas()
                pincel.circle(
                    (255, 236, 181, 255),
                    (x, y),
                    raio_externo,
                    5
                )
                pincel.circle(
                    (246, 201, 112, 155),
                    (x, y),
                    raio_centro,
                    2
                )
                resultado.blit(aro, (0, 0))

            if self.jogo.fase == "jogar":
                renpy.redraw(self, 0.016)

            return resultado

    # A classe de jogo original instancia o nome abaixo ao iniciar.
    # Mantemos seus metodos de clique e sua logica de pontuacao.
    AlquimiaRitmoPalcoMD = AlquimiaRitmoPalcoOrbesMD
