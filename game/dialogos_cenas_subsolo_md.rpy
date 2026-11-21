# -*- coding: utf-8 -*-
# ============================================================
# MEDIEVAL DOMINION - FALAS DAS CENAS DO SUBSOLO
# ============================================================
#
# ESTE E O ARQUIVO ONDE VOCE VAI ESCREVER OS DIALOGOS.
#
# As falas sao separadas por personagem, categoria e etapa:
#   "inicio": aparece na primeira imagem da categoria.
#   "climax": aparece na imagem cujo nome contem "climax".
#
# Troque SOMENTE os textos entre aspas; mantenha as chaves e
# os sinais de pontuacao como estao.
#
# Exemplo: "inicio": "Aqui vai o texto que voce escreveu."
# Para usar aspas dentro da fala, escreva \"texto\".
#
# Quando a imagem da categoria nao existe, o menu continua
# desabilitado ate voce adicionar o arquivo em game/images/cenas.
#
# ============================================================

init python:

    DIALOGOS_CENAS_SUBSOLO_MD = {

        # ===== NAMI =====
        "nami": {

            "cowgirl": {
                "inicio": "[Escreva aqui a fala inicial da Nami: Cowgirl]",
                "climax": "[Escreva aqui a fala final da Nami: Cowgirl]",
            },

            "missionary": {
                "inicio": "[Escreva aqui a fala inicial da Nami: Missionary]",
                "climax": "[Escreva aqui a fala final da Nami: Missionary]",
            },

            "doggystyle": {
                "inicio": "[Escreva aqui a fala inicial da Nami: Doggystyle]",
                "climax": "[Escreva aqui a fala final da Nami: Doggystyle]",
            },

            "boobjob": {
                "inicio": "[Escreva aqui a fala inicial da Nami: Boob Job]",
                "climax": "[Escreva aqui a fala final da Nami: Boob Job]",
            },
        },

        # ===== ROBIN =====
        "robin": {

            "cowgirl": {
                "inicio": "[Escreva aqui a fala inicial da Robin: Cowgirl]",
                "climax": "[Escreva aqui a fala final da Robin: Cowgirl]",
            },

            "missionary": {
                "inicio": "[Escreva aqui a fala inicial da Robin: Missionary]",
                "climax": "[Escreva aqui a fala final da Robin: Missionary]",
            },

            "doggystyle": {
                "inicio": "[Escreva aqui a fala inicial da Robin: Doggystyle]",
                "climax": "[Escreva aqui a fala final da Robin: Doggystyle]",
            },

            "boobjob": {
                "inicio": "[Escreva aqui a fala inicial da Robin: Boob Job]",
                "climax": "[Escreva aqui a fala final da Robin: Boob Job]",
            },
        },
    }


    def subsolo_etapa_cena_md(arquivo):
        """Detecta inicio ou climax pelo nome da imagem, sem depender da posicao."""
        nome = arquivo.rsplit("/", 1)[-1].lower()
        return "climax" if "climax" in nome else "inicio"


    def subsolo_fala_cena_md(personagem_id, categoria, arquivo):
        """Busca a fala para o retrato, categoria e etapa selecionados."""
        etapa = subsolo_etapa_cena_md(arquivo)
        return (
            DIALOGOS_CENAS_SUBSOLO_MD
            .get(personagem_id, {})
            .get(categoria, {})
            .get(etapa, "[Escreva a fala desta cena em dialogos_cenas_subsolo_md.rpy]")
        )
