# -*- coding: utf-8 -*-
# ============================================================
# MEDIEVAL DOMINION - CONVERSAS POR NIVEL DE OBEDIENCIA
# ============================================================
# Altere as frases entre aspas para personalizar cada personagem.
#
#  0 = de  0 a 29 pontos: reservada
# 30 = de 30 a 59 pontos: mais receptiva
# 60 = de 60 a 89 pontos: gosta de conversar
# 90 = de 90 a 100 pontos: demonstra afeto
#
# Obediencia controla apenas qual fala aparece. Nao equivale
# a consentimento para outras interacoes.
# ============================================================

init python:

    def subsolo_faixa_obediencia_md(pontos):
        """Faixas sem sobreposicao: 0-29, 30-59, 60-89, 90-100."""
        pontos = max(0, min(100, int(pontos or 0)))
        if pontos >= 90:
            return 90
        if pontos >= 60:
            return 60
        if pontos >= 30:
            return 30
        return 0


    DIALOGOS_CONVERSA_SUBSOLO_MD = {
        "nami": {
            0: "Prefiro ficar sozinha por enquanto. Ainda nao conheco voce direito.",
            30: "Acho que podemos conversar um pouco. Estou comecando a entender voce.",
            60: "Gosto quando voce vem conversar. E bom ter alguem para ouvir minhas historias.",
            90: "Voce se tornou alguem muito especial para mim. Eu gosto muito de estar ao seu lado.",
        },
        "robin": {
            0: "Ainda estou conhecendo este lugar. Talvez possamos conversar depois.",
            30: "Uma conversa tranquila seria agradavel. Posso contar sobre um livro que li.",
            60: "Nossas conversas se tornaram uma parte especial do meu dia.",
            90: "Meu carinho por voce cresceu de maneira sincera. Fico feliz com sua companhia.",
        },
    }


    def subsolo_fala_conversa_md(personagem):
        """Retorna uma fala a partir do personagem e da obediencia atual."""
        if personagem is None:
            return "Personagem indisponivel."
        faixa = subsolo_faixa_obediencia_md(personagem.get("obediencia", 0))
        falas_padrao = {
            0: "Ainda estou conhecendo este lugar. Prefiro conversar com calma.",
            30: "Estou mais a vontade para conversar. Como foi seu dia?",
            60: "E bom poder conversar sem pressa. Gosto da sua companhia.",
            90: "Nossa amizade se fortaleceu muito. Sua presenca e especial para mim.",
        }
        falas_personagem = DIALOGOS_CONVERSA_SUBSOLO_MD.get(
            personagem.get("id"), falas_padrao
        )
        return falas_personagem.get(faixa, falas_padrao[faixa])
