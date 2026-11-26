# -*- coding: utf-8 -*-
# MEDIEVAL DOMINION - ROTEIRO EDITAVEL DE CENAS
# Cada par (nome, texto) e uma fala. Edite as frases entre aspas.
# Cada cena de inicio possui 7 falas; o climax possui 4.
# 0 = 0-29; 30 = 30-59; 60 = 60-89; 90 = 90-100.
# As imagens inicio e climax possuem roteiros independentes.
# Os roteiros sao limitados na origem e tambem no retorno ao visualizador.
# A obediencia so seleciona textos; nao representa consentimento.

init python:

    DIALOGOS_CENAS_SUBSOLO_MD = {
        "nami": {
            "cowgirl": {
                "inicio": {
                    # Nami - Cowgirl - inicio - nivel 0
                    0: [
                        ("Nami", "Escreva fala 1 de Nami: Cowgirl, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, inicio, faixa 0."),
                        ("Nami", "Escreva fala 2 de Nami: Cowgirl, inicio, faixa 0."),
                        ("Nami", "Escreva fala 3 de Nami: Cowgirl, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 2 de Alaric: Cowgirl, inicio, faixa 0."),
                        ("Nami", "Escreva fala 4 de Nami: Cowgirl, inicio, faixa 0."),
                        ("Nami", "Escreva fala 5 de Nami: Cowgirl, inicio, faixa 0."),
                    ],
                    # Nami - Cowgirl - inicio - nivel 30
                    30: [
                        ("Nami", "Escreva fala 1 de Nami: Cowgirl, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, inicio, faixa 30."),
                        ("Nami", "Escreva fala 2 de Nami: Cowgirl, inicio, faixa 30."),
                        ("Nami", "Escreva fala 3 de Nami: Cowgirl, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 2 de Alaric: Cowgirl, inicio, faixa 30."),
                        ("Nami", "Escreva fala 4 de Nami: Cowgirl, inicio, faixa 30."),
                        ("Nami", "Escreva fala 5 de Nami: Cowgirl, inicio, faixa 30."),
                    ],
                    # Nami - Cowgirl - inicio - nivel 60
                    60: [
                        ("Nami", "Escreva fala 1 de Nami: Cowgirl, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, inicio, faixa 60."),
                        ("Nami", "Escreva fala 2 de Nami: Cowgirl, inicio, faixa 60."),
                        ("Nami", "Escreva fala 3 de Nami: Cowgirl, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 2 de Alaric: Cowgirl, inicio, faixa 60."),
                        ("Nami", "Escreva fala 4 de Nami: Cowgirl, inicio, faixa 60."),
                        ("Nami", "Escreva fala 5 de Nami: Cowgirl, inicio, faixa 60."),
                    ],
                    # Nami - Cowgirl - inicio - nivel 90
                    90: [
                        ("Nami", "Escreva fala 1 de Nami: Cowgirl, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, inicio, faixa 90."),
                        ("Nami", "Escreva fala 2 de Nami: Cowgirl, inicio, faixa 90."),
                        ("Nami", "Escreva fala 3 de Nami: Cowgirl, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 2 de Alaric: Cowgirl, inicio, faixa 90."),
                        ("Nami", "Escreva fala 4 de Nami: Cowgirl, inicio, faixa 90."),
                        ("Nami", "Escreva fala 5 de Nami: Cowgirl, inicio, faixa 90."),
                    ],
                },
                "climax": {
                    # Nami - Cowgirl - climax - nivel 0
                    0: [
                        ("Nami", "Escreva fala 1 de Nami: Cowgirl, climax, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, climax, faixa 0."),
                        ("Nami", "Escreva fala 2 de Nami: Cowgirl, climax, faixa 0."),
                        ("Nami", "Escreva fala 3 de Nami: Cowgirl, climax, faixa 0."),
                    ],
                    # Nami - Cowgirl - climax - nivel 30
                    30: [
                        ("Nami", "Escreva fala 1 de Nami: Cowgirl, climax, faixa 30."),
                        ("Nami", "Escreva fala 1 de Alaric: Cowgirl, climax, faixa 30."),
                        ("Nami", "Escreva fala 2 de Nami: Cowgirl, climax, faixa 30."),
                        ("Nami", "Escreva fala 3 de Nami: Cowgirl, climax, faixa 30."),
                       
                    ],
                    # Nami - Cowgirl - climax - nivel 60
                    60: [
                        ("Nami", "Escreva fala 1 de Nami: Cowgirl, climax, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, climax, faixa 60."),
                        ("Nami", "Escreva fala 2 de Nami: Cowgirl, climax, faixa 60."),
                        ("Nami", "Escreva fala 3 de Nami: Cowgirl, climax, faixa 60."),
                    ],
                    # Nami - Cowgirl - climax - nivel 90
                    90: [
                        ("Nami", "Escreva fala 1 de Nami: Cowgirl, climax, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, climax, faixa 90."),
                        ("Nami", "Escreva fala 2 de Nami: Cowgirl, climax, faixa 90."),
                        ("Nami", "Escreva fala 3 de Nami: Cowgirl, climax, faixa 90."),
                    ],
                },
            },
            "missionary": {
                "inicio": {
                    # Nami - Missionary - inicio - nivel 0
                    0: [
                        ("Nami", "Escreva fala 1 de Nami: Missionary, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, inicio, faixa 0."),
                        ("Nami", "Escreva fala 2 de Nami: Missionary, inicio, faixa 0."),
                        ("Nami", "Escreva fala 3 de Nami: Missionary, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 2 de Alaric: Missionary, inicio, faixa 0."),
                        ("Nami", "Escreva fala 4 de Nami: Missionary, inicio, faixa 0."),
                        ("Nami", "Escreva fala 5 de Nami: Missionary, inicio, faixa 0."),
                    ],
                    # Nami - Missionary - inicio - nivel 30
                    30: [
                        ("Nami", "Escreva fala 1 de Nami: Missionary, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, inicio, faixa 30."),
                        ("Nami", "Escreva fala 2 de Nami: Missionary, inicio, faixa 30."),
                        ("Nami", "Escreva fala 3 de Nami: Missionary, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 2 de Alaric: Missionary, inicio, faixa 30."),
                        ("Nami", "Escreva fala 4 de Nami: Missionary, inicio, faixa 30."),
                        ("Nami", "Escreva fala 5 de Nami: Missionary, inicio, faixa 30."),
                    ],
                    # Nami - Missionary - inicio - nivel 60
                    60: [
                        ("Nami", "Escreva fala 1 de Nami: Missionary, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, inicio, faixa 60."),
                        ("Nami", "Escreva fala 2 de Nami: Missionary, inicio, faixa 60."),
                        ("Nami", "Escreva fala 3 de Nami: Missionary, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 2 de Alaric: Missionary, inicio, faixa 60."),
                        ("Nami", "Escreva fala 4 de Nami: Missionary, inicio, faixa 60."),
                        ("Nami", "Escreva fala 5 de Nami: Missionary, inicio, faixa 60."),
                    ],
                    # Nami - Missionary - inicio - nivel 90
                    90: [
                        ("Nami", "Escreva fala 1 de Nami: Missionary, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, inicio, faixa 90."),
                        ("Nami", "Escreva fala 2 de Nami: Missionary, inicio, faixa 90."),
                        ("Nami", "Escreva fala 3 de Nami: Missionary, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 2 de Alaric: Missionary, inicio, faixa 90."),
                        ("Nami", "Escreva fala 4 de Nami: Missionary, inicio, faixa 90."),
                        ("Nami", "Escreva fala 5 de Nami: Missionary, inicio, faixa 90."),
                    ],
                },
                "climax": {
                    # Nami - Missionary - climax - nivel 0
                    0: [
                        ("Nami", "Escreva fala 1 de Nami: Missionary, climax, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, climax, faixa 0."),
                        ("Nami", "Escreva fala 2 de Nami: Missionary, climax, faixa 0."),
                        ("Nami", "Escreva fala 3 de Nami: Missionary, climax, faixa 0."),
                    ],
                    # Nami - Missionary - climax - nivel 30
                    30: [
                        ("Nami", "Escreva fala 1 de Nami: Missionary, climax, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, climax, faixa 30."),
                        ("Nami", "Escreva fala 2 de Nami: Missionary, climax, faixa 30."),
                        ("Nami", "Escreva fala 3 de Nami: Missionary, climax, faixa 30."),
                    ],
                    # Nami - Missionary - climax - nivel 60
                    60: [
                        ("Nami", "Escreva fala 1 de Nami: Missionary, climax, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, climax, faixa 60."),
                        ("Nami", "Escreva fala 2 de Nami: Missionary, climax, faixa 60."),
                        ("Nami", "Escreva fala 3 de Nami: Missionary, climax, faixa 60."),
                    ],
                    # Nami - Missionary - climax - nivel 90
                    90: [
                        ("Nami", "Escreva fala 1 de Nami: Missionary, climax, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, climax, faixa 90."),
                        ("Nami", "Escreva fala 2 de Nami: Missionary, climax, faixa 90."),
                        ("Nami", "Escreva fala 3 de Nami: Missionary, climax, faixa 90."),
                    ],
                },
            },
            "doggystyle": {
                "inicio": {
                    # Nami - Doggystyle - inicio - nivel 0
                    0: [
                        ("Nami", "Escreva fala 1 de Nami: Doggystyle, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, inicio, faixa 0."),
                        ("Nami", "Escreva fala 2 de Nami: Doggystyle, inicio, faixa 0."),
                        ("Nami", "Escreva fala 3 de Nami: Doggystyle, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 2 de Alaric: Doggystyle, inicio, faixa 0."),
                        ("Nami", "Escreva fala 4 de Nami: Doggystyle, inicio, faixa 0."),
                        ("Nami", "Escreva fala 5 de Nami: Doggystyle, inicio, faixa 0."),
                    ],
                    # Nami - Doggystyle - inicio - nivel 30
                    30: [
                        ("Nami", "Escreva fala 1 de Nami: Doggystyle, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, inicio, faixa 30."),
                        ("Nami", "Escreva fala 2 de Nami: Doggystyle, inicio, faixa 30."),
                        ("Nami", "Escreva fala 3 de Nami: Doggystyle, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 2 de Alaric: Doggystyle, inicio, faixa 30."),
                        ("Nami", "Escreva fala 4 de Nami: Doggystyle, inicio, faixa 30."),
                        ("Nami", "Escreva fala 5 de Nami: Doggystyle, inicio, faixa 30."),
                    ],
                    # Nami - Doggystyle - inicio - nivel 60
                    60: [
                        ("Nami", "Escreva fala 1 de Nami: Doggystyle, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, inicio, faixa 60."),
                        ("Nami", "Escreva fala 2 de Nami: Doggystyle, inicio, faixa 60."),
                        ("Nami", "Escreva fala 3 de Nami: Doggystyle, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 2 de Alaric: Doggystyle, inicio, faixa 60."),
                        ("Nami", "Escreva fala 4 de Nami: Doggystyle, inicio, faixa 60."),
                        ("Nami", "Escreva fala 5 de Nami: Doggystyle, inicio, faixa 60."),
                    ],
                    # Nami - Doggystyle - inicio - nivel 90
                    90: [
                        ("Nami", "Escreva fala 1 de Nami: Doggystyle, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, inicio, faixa 90."),
                        ("Nami", "Escreva fala 2 de Nami: Doggystyle, inicio, faixa 90."),
                        ("Nami", "Escreva fala 3 de Nami: Doggystyle, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 2 de Alaric: Doggystyle, inicio, faixa 90."),
                        ("Nami", "Escreva fala 4 de Nami: Doggystyle, inicio, faixa 90."),
                        ("Nami", "Escreva fala 5 de Nami: Doggystyle, inicio, faixa 90."),
                    ],
                },
                "climax": {
                    # Nami - Doggystyle - climax - nivel 0
                    0: [
                        ("Nami", "Escreva fala 1 de Nami: Doggystyle, climax, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, climax, faixa 0."),
                        ("Nami", "Escreva fala 2 de Nami: Doggystyle, climax, faixa 0."),
                        ("Nami", "Escreva fala 3 de Nami: Doggystyle, climax, faixa 0."),
                    ],
                    # Nami - Doggystyle - climax - nivel 30
                    30: [
                        ("Nami", "Escreva fala 1 de Nami: Doggystyle, climax, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, climax, faixa 30."),
                        ("Nami", "Escreva fala 2 de Nami: Doggystyle, climax, faixa 30."),
                        ("Nami", "Escreva fala 3 de Nami: Doggystyle, climax, faixa 30."),
                    ],
                    # Nami - Doggystyle - climax - nivel 60
                    60: [
                        ("Nami", "Escreva fala 1 de Nami: Doggystyle, climax, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, climax, faixa 60."),
                        ("Nami", "Escreva fala 2 de Nami: Doggystyle, climax, faixa 60."),
                        ("Nami", "Escreva fala 3 de Nami: Doggystyle, climax, faixa 60."),
                    ],
                    # Nami - Doggystyle - climax - nivel 90
                    90: [
                        ("Nami", "Escreva fala 1 de Nami: Doggystyle, climax, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, climax, faixa 90."),
                        ("Nami", "Escreva fala 2 de Nami: Doggystyle, climax, faixa 90."),
                        ("Nami", "Escreva fala 3 de Nami: Doggystyle, climax, faixa 90."),
                    ],
                },
            },
            "boobjob": {
                "inicio": {
                    # Nami - Boob Job - inicio - nivel 0
                    0: [
                        ("Nami", "Escreva fala 1 de Nami: Boob Job, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, inicio, faixa 0."),
                        ("Nami", "Escreva fala 2 de Nami: Boob Job, inicio, faixa 0."),
                        ("Nami", "Escreva fala 3 de Nami: Boob Job, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 2 de Alaric: Boob Job, inicio, faixa 0."),
                        ("Nami", "Escreva fala 4 de Nami: Boob Job, inicio, faixa 0."),
                        ("Nami", "Escreva fala 5 de Nami: Boob Job, inicio, faixa 0."),
                    ],
                    # Nami - Boob Job - inicio - nivel 30
                    30: [
                        ("Nami", "Escreva fala 1 de Nami: Boob Job, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, inicio, faixa 30."),
                        ("Nami", "Escreva fala 2 de Nami: Boob Job, inicio, faixa 30."),
                        ("Nami", "Escreva fala 3 de Nami: Boob Job, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 2 de Alaric: Boob Job, inicio, faixa 30."),
                        ("Nami", "Escreva fala 4 de Nami: Boob Job, inicio, faixa 30."),
                        ("Nami", "Escreva fala 5 de Nami: Boob Job, inicio, faixa 30."),
                    ],
                    # Nami - Boob Job - inicio - nivel 60
                    60: [
                        ("Nami", "Escreva fala 1 de Nami: Boob Job, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, inicio, faixa 60."),
                        ("Nami", "Escreva fala 2 de Nami: Boob Job, inicio, faixa 60."),
                        ("Nami", "Escreva fala 3 de Nami: Boob Job, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 2 de Alaric: Boob Job, inicio, faixa 60."),
                        ("Nami", "Escreva fala 4 de Nami: Boob Job, inicio, faixa 60."),
                        ("Nami", "Escreva fala 5 de Nami: Boob Job, inicio, faixa 60."),
                    ],
                    # Nami - Boob Job - inicio - nivel 90
                    90: [
                        ("Nami", "Escreva fala 1 de Nami: Boob Job, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, inicio, faixa 90."),
                        ("Nami", "Escreva fala 2 de Nami: Boob Job, inicio, faixa 90."),
                        ("Nami", "Escreva fala 3 de Nami: Boob Job, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 2 de Alaric: Boob Job, inicio, faixa 90."),
                        ("Nami", "Escreva fala 4 de Nami: Boob Job, inicio, faixa 90."),
                        ("Nami", "Escreva fala 5 de Nami: Boob Job, inicio, faixa 90."),
                    ],
                },
                "climax": {
                    # Nami - Boob Job - climax - nivel 0
                    0: [
                        ("Nami", "Escreva fala 1 de Nami: Boob Job, climax, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, climax, faixa 0."),
                        ("Nami", "Escreva fala 2 de Nami: Boob Job, climax, faixa 0."),
                        ("Nami", "Escreva fala 3 de Nami: Boob Job, climax, faixa 0."),
                    ],
                    # Nami - Boob Job - climax - nivel 30
                    30: [
                        ("Nami", "Escreva fala 1 de Nami: Boob Job, climax, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, climax, faixa 30."),
                        ("Nami", "Escreva fala 2 de Nami: Boob Job, climax, faixa 30."),
                        ("Nami", "Escreva fala 3 de Nami: Boob Job, climax, faixa 30."),
                    ],
                    # Nami - Boob Job - climax - nivel 60
                    60: [
                        ("Nami", "Escreva fala 1 de Nami: Boob Job, climax, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, climax, faixa 60."),
                        ("Nami", "Escreva fala 2 de Nami: Boob Job, climax, faixa 60."),
                        ("Nami", "Escreva fala 3 de Nami: Boob Job, climax, faixa 60."),
                    ],
                    # Nami - Boob Job - climax - nivel 90
                    90: [
                        ("Nami", "Escreva fala 1 de Nami: Boob Job, climax, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, climax, faixa 90."),
                        ("Nami", "Escreva fala 2 de Nami: Boob Job, climax, faixa 90."),
                        ("Nami", "Escreva fala 3 de Nami: Boob Job, climax, faixa 90."),
                    ],
                },
            },
        },
        "robin": {
            "cowgirl": {
                "inicio": {
                    # Robin - Cowgirl - inicio - nivel 0
                    0: [
                        ("Robin", "Escreva fala 1 de Robin: Cowgirl, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, inicio, faixa 0."),
                        ("Robin", "Escreva fala 2 de Robin: Cowgirl, inicio, faixa 0."),
                        ("Robin", "Escreva fala 3 de Robin: Cowgirl, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 2 de Alaric: Cowgirl, inicio, faixa 0."),
                        ("Robin", "Escreva fala 4 de Robin: Cowgirl, inicio, faixa 0."),
                        ("Robin", "Escreva fala 5 de Robin: Cowgirl, inicio, faixa 0."),
                    ],
                    # Robin - Cowgirl - inicio - nivel 30
                    30: [
                        ("Robin", "Escreva fala 1 de Robin: Cowgirl, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, inicio, faixa 30."),
                        ("Robin", "Escreva fala 2 de Robin: Cowgirl, inicio, faixa 30."),
                        ("Robin", "Escreva fala 3 de Robin: Cowgirl, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 2 de Alaric: Cowgirl, inicio, faixa 30."),
                        ("Robin", "Escreva fala 4 de Robin: Cowgirl, inicio, faixa 30."),
                        ("Robin", "Escreva fala 5 de Robin: Cowgirl, inicio, faixa 30."),
                    ],
                    # Robin - Cowgirl - inicio - nivel 60
                    60: [
                        ("Robin", "Escreva fala 1 de Robin: Cowgirl, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, inicio, faixa 60."),
                        ("Robin", "Escreva fala 2 de Robin: Cowgirl, inicio, faixa 60."),
                        ("Robin", "Escreva fala 3 de Robin: Cowgirl, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 2 de Alaric: Cowgirl, inicio, faixa 60."),
                        ("Robin", "Escreva fala 4 de Robin: Cowgirl, inicio, faixa 60."),
                        ("Robin", "Escreva fala 5 de Robin: Cowgirl, inicio, faixa 60."),
                    ],
                    # Robin - Cowgirl - inicio - nivel 90
                    90: [
                        ("Robin", "Escreva fala 1 de Robin: Cowgirl, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, inicio, faixa 90."),
                        ("Robin", "Escreva fala 2 de Robin: Cowgirl, inicio, faixa 90."),
                        ("Robin", "Escreva fala 3 de Robin: Cowgirl, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 2 de Alaric: Cowgirl, inicio, faixa 90."),
                        ("Robin", "Escreva fala 4 de Robin: Cowgirl, inicio, faixa 90."),
                        ("Robin", "Escreva fala 5 de Robin: Cowgirl, inicio, faixa 90."),
                    ],
                },
                "climax": {
                    # Robin - Cowgirl - climax - nivel 0
                    0: [
                        ("Robin", "Escreva fala 1 de Robin: Cowgirl, climax, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, climax, faixa 0."),
                        ("Robin", "Escreva fala 2 de Robin: Cowgirl, climax, faixa 0."),
                        ("Robin", "Escreva fala 3 de Robin: Cowgirl, climax, faixa 0."),
                    ],
                    # Robin - Cowgirl - climax - nivel 30
                    30: [
                        ("Robin", "Escreva fala 1 de Robin: Cowgirl, climax, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, climax, faixa 30."),
                        ("Robin", "Escreva fala 2 de Robin: Cowgirl, climax, faixa 30."),
                        ("Robin", "Escreva fala 3 de Robin: Cowgirl, climax, faixa 30."),
                    ],
                    # Robin - Cowgirl - climax - nivel 60
                    60: [
                        ("Robin", "Escreva fala 1 de Robin: Cowgirl, climax, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, climax, faixa 60."),
                        ("Robin", "Escreva fala 2 de Robin: Cowgirl, climax, faixa 60."),
                        ("Robin", "Escreva fala 3 de Robin: Cowgirl, climax, faixa 60."),
                    ],
                    # Robin - Cowgirl - climax - nivel 90
                    90: [
                        ("Robin", "Escreva fala 1 de Robin: Cowgirl, climax, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Cowgirl, climax, faixa 90."),
                        ("Robin", "Escreva fala 2 de Robin: Cowgirl, climax, faixa 90."),
                        ("Robin", "Escreva fala 3 de Robin: Cowgirl, climax, faixa 90."),
                    ],
                },
            },
            "missionary": {
                "inicio": {
                    # Robin - Missionary - inicio - nivel 0
                    0: [
                        ("Robin", "Escreva fala 1 de Robin: Missionary, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, inicio, faixa 0."),
                        ("Robin", "Escreva fala 2 de Robin: Missionary, inicio, faixa 0."),
                        ("Robin", "Escreva fala 3 de Robin: Missionary, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 2 de Alaric: Missionary, inicio, faixa 0."),
                        ("Robin", "Escreva fala 4 de Robin: Missionary, inicio, faixa 0."),
                        ("Robin", "Escreva fala 5 de Robin: Missionary, inicio, faixa 0."),
                    ],
                    # Robin - Missionary - inicio - nivel 30
                    30: [
                        ("Robin", "Escreva fala 1 de Robin: Missionary, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, inicio, faixa 30."),
                        ("Robin", "Escreva fala 2 de Robin: Missionary, inicio, faixa 30."),
                        ("Robin", "Escreva fala 3 de Robin: Missionary, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 2 de Alaric: Missionary, inicio, faixa 30."),
                        ("Robin", "Escreva fala 4 de Robin: Missionary, inicio, faixa 30."),
                        ("Robin", "Escreva fala 5 de Robin: Missionary, inicio, faixa 30."),
                    ],
                    # Robin - Missionary - inicio - nivel 60
                    60: [
                        ("Robin", "Escreva fala 1 de Robin: Missionary, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, inicio, faixa 60."),
                        ("Robin", "Escreva fala 2 de Robin: Missionary, inicio, faixa 60."),
                        ("Robin", "Escreva fala 3 de Robin: Missionary, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 2 de Alaric: Missionary, inicio, faixa 60."),
                        ("Robin", "Escreva fala 4 de Robin: Missionary, inicio, faixa 60."),
                        ("Robin", "Escreva fala 5 de Robin: Missionary, inicio, faixa 60."),
                    ],
                    # Robin - Missionary - inicio - nivel 90
                    90: [
                        ("Robin", "Escreva fala 1 de Robin: Missionary, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, inicio, faixa 90."),
                        ("Robin", "Escreva fala 2 de Robin: Missionary, inicio, faixa 90."),
                        ("Robin", "Escreva fala 3 de Robin: Missionary, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 2 de Alaric: Missionary, inicio, faixa 90."),
                        ("Robin", "Escreva fala 4 de Robin: Missionary, inicio, faixa 90."),
                        ("Robin", "Escreva fala 5 de Robin: Missionary, inicio, faixa 90."),
                    ],
                },
                "climax": {
                    # Robin - Missionary - climax - nivel 0
                    0: [
                        ("Robin", "Escreva fala 1 de Robin: Missionary, climax, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, climax, faixa 0."),
                        ("Robin", "Escreva fala 2 de Robin: Missionary, climax, faixa 0."),
                        ("Robin", "Escreva fala 3 de Robin: Missionary, climax, faixa 0."),
                    ],
                    # Robin - Missionary - climax - nivel 30
                    30: [
                        ("Robin", "Escreva fala 1 de Robin: Missionary, climax, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, climax, faixa 30."),
                        ("Robin", "Escreva fala 2 de Robin: Missionary, climax, faixa 30."),
                        ("Robin", "Escreva fala 3 de Robin: Missionary, climax, faixa 30."),
                    ],
                    # Robin - Missionary - climax - nivel 60
                    60: [
                        ("Robin", "Escreva fala 1 de Robin: Missionary, climax, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, climax, faixa 60."),
                        ("Robin", "Escreva fala 2 de Robin: Missionary, climax, faixa 60."),
                        ("Robin", "Escreva fala 3 de Robin: Missionary, climax, faixa 60."),
                    ],
                    # Robin - Missionary - climax - nivel 90
                    90: [
                        ("Robin", "Escreva fala 1 de Robin: Missionary, climax, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Missionary, climax, faixa 90."),
                        ("Robin", "Escreva fala 2 de Robin: Missionary, climax, faixa 90."),
                        ("Robin", "Escreva fala 3 de Robin: Missionary, climax, faixa 90."),
                    ],
                },
            },
            "doggystyle": {
                "inicio": {
                    # Robin - Doggystyle - inicio - nivel 0
                    0: [
                        ("Robin", "Escreva fala 1 de Robin: Doggystyle, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, inicio, faixa 0."),
                        ("Robin", "Escreva fala 2 de Robin: Doggystyle, inicio, faixa 0."),
                        ("Robin", "Escreva fala 3 de Robin: Doggystyle, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 2 de Alaric: Doggystyle, inicio, faixa 0."),
                        ("Robin", "Escreva fala 4 de Robin: Doggystyle, inicio, faixa 0."),
                        ("Robin", "Escreva fala 5 de Robin: Doggystyle, inicio, faixa 0."),
                    ],
                    # Robin - Doggystyle - inicio - nivel 30
                    30: [
                        ("Robin", "Escreva fala 1 de Robin: Doggystyle, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, inicio, faixa 30."),
                        ("Robin", "Escreva fala 2 de Robin: Doggystyle, inicio, faixa 30."),
                        ("Robin", "Escreva fala 3 de Robin: Doggystyle, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 2 de Alaric: Doggystyle, inicio, faixa 30."),
                        ("Robin", "Escreva fala 4 de Robin: Doggystyle, inicio, faixa 30."),
                        ("Robin", "Escreva fala 5 de Robin: Doggystyle, inicio, faixa 30."),
                    ],
                    # Robin - Doggystyle - inicio - nivel 60
                    60: [
                        ("Robin", "Escreva fala 1 de Robin: Doggystyle, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, inicio, faixa 60."),
                        ("Robin", "Escreva fala 2 de Robin: Doggystyle, inicio, faixa 60."),
                        ("Robin", "Escreva fala 3 de Robin: Doggystyle, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 2 de Alaric: Doggystyle, inicio, faixa 60."),
                        ("Robin", "Escreva fala 4 de Robin: Doggystyle, inicio, faixa 60."),
                        ("Robin", "Escreva fala 5 de Robin: Doggystyle, inicio, faixa 60."),
                    ],
                    # Robin - Doggystyle - inicio - nivel 90
                    90: [
                        ("Robin", "Escreva fala 1 de Robin: Doggystyle, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, inicio, faixa 90."),
                        ("Robin", "Escreva fala 2 de Robin: Doggystyle, inicio, faixa 90."),
                        ("Robin", "Escreva fala 3 de Robin: Doggystyle, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 2 de Alaric: Doggystyle, inicio, faixa 90."),
                        ("Robin", "Escreva fala 4 de Robin: Doggystyle, inicio, faixa 90."),
                        ("Robin", "Escreva fala 5 de Robin: Doggystyle, inicio, faixa 90."),
                    ],
                },
                "climax": {
                    # Robin - Doggystyle - climax - nivel 0
                    0: [
                        ("Robin", "Escreva fala 1 de Robin: Doggystyle, climax, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, climax, faixa 0."),
                        ("Robin", "Escreva fala 2 de Robin: Doggystyle, climax, faixa 0."),
                        ("Robin", "Escreva fala 3 de Robin: Doggystyle, climax, faixa 0."),
                    ],
                    # Robin - Doggystyle - climax - nivel 30
                    30: [
                        ("Robin", "Escreva fala 1 de Robin: Doggystyle, climax, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, climax, faixa 30."),
                        ("Robin", "Escreva fala 2 de Robin: Doggystyle, climax, faixa 30."),
                        ("Robin", "Escreva fala 3 de Robin: Doggystyle, climax, faixa 30."),
                    ],
                    # Robin - Doggystyle - climax - nivel 60
                    60: [
                        ("Robin", "Escreva fala 1 de Robin: Doggystyle, climax, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, climax, faixa 60."),
                        ("Robin", "Escreva fala 2 de Robin: Doggystyle, climax, faixa 60."),
                        ("Robin", "Escreva fala 3 de Robin: Doggystyle, climax, faixa 60."),
                    ],
                    # Robin - Doggystyle - climax - nivel 90
                    90: [
                        ("Robin", "Escreva fala 1 de Robin: Doggystyle, climax, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Doggystyle, climax, faixa 90."),
                        ("Robin", "Escreva fala 2 de Robin: Doggystyle, climax, faixa 90."),
                        ("Robin", "Escreva fala 3 de Robin: Doggystyle, climax, faixa 90."),
                    ],
                },
            },
            "boobjob": {
                "inicio": {
                    # Robin - Boob Job - inicio - nivel 0
                    0: [
                        ("Robin", "Escreva fala 1 de Robin: Boob Job, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, inicio, faixa 0."),
                        ("Robin", "Escreva fala 2 de Robin: Boob Job, inicio, faixa 0."),
                        ("Robin", "Escreva fala 3 de Robin: Boob Job, inicio, faixa 0."),
                        ("Alaric", "Escreva fala 2 de Alaric: Boob Job, inicio, faixa 0."),
                        ("Robin", "Escreva fala 4 de Robin: Boob Job, inicio, faixa 0."),
                        ("Robin", "Escreva fala 5 de Robin: Boob Job, inicio, faixa 0."),
                    ],
                    # Robin - Boob Job - inicio - nivel 30
                    30: [
                        ("Robin", "Escreva fala 1 de Robin: Boob Job, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, inicio, faixa 30."),
                        ("Robin", "Escreva fala 2 de Robin: Boob Job, inicio, faixa 30."),
                        ("Robin", "Escreva fala 3 de Robin: Boob Job, inicio, faixa 30."),
                        ("Alaric", "Escreva fala 2 de Alaric: Boob Job, inicio, faixa 30."),
                        ("Robin", "Escreva fala 4 de Robin: Boob Job, inicio, faixa 30."),
                        ("Robin", "Escreva fala 5 de Robin: Boob Job, inicio, faixa 30."),
                    ],
                    # Robin - Boob Job - inicio - nivel 60
                    60: [
                        ("Robin", "Escreva fala 1 de Robin: Boob Job, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, inicio, faixa 60."),
                        ("Robin", "Escreva fala 2 de Robin: Boob Job, inicio, faixa 60."),
                        ("Robin", "Escreva fala 3 de Robin: Boob Job, inicio, faixa 60."),
                        ("Alaric", "Escreva fala 2 de Alaric: Boob Job, inicio, faixa 60."),
                        ("Robin", "Escreva fala 4 de Robin: Boob Job, inicio, faixa 60."),
                        ("Robin", "Escreva fala 5 de Robin: Boob Job, inicio, faixa 60."),
                    ],
                    # Robin - Boob Job - inicio - nivel 90
                    90: [
                        ("Robin", "Escreva fala 1 de Robin: Boob Job, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, inicio, faixa 90."),
                        ("Robin", "Escreva fala 2 de Robin: Boob Job, inicio, faixa 90."),
                        ("Robin", "Escreva fala 3 de Robin: Boob Job, inicio, faixa 90."),
                        ("Alaric", "Escreva fala 2 de Alaric: Boob Job, inicio, faixa 90."),
                        ("Robin", "Escreva fala 4 de Robin: Boob Job, inicio, faixa 90."),
                        ("Robin", "Escreva fala 5 de Robin: Boob Job, inicio, faixa 90."),
                    ],
                },
                "climax": {
                    # Robin - Boob Job - climax - nivel 0
                    0: [
                        ("Robin", "Escreva fala 1 de Robin: Boob Job, climax, faixa 0."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, climax, faixa 0."),
                        ("Robin", "Escreva fala 2 de Robin: Boob Job, climax, faixa 0."),
                        ("Robin", "Escreva fala 3 de Robin: Boob Job, climax, faixa 0."),
                    ],
                    # Robin - Boob Job - climax - nivel 30
                    30: [
                        ("Robin", "Escreva fala 1 de Robin: Boob Job, climax, faixa 30."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, climax, faixa 30."),
                        ("Robin", "Escreva fala 2 de Robin: Boob Job, climax, faixa 30."),
                        ("Robin", "Escreva fala 3 de Robin: Boob Job, climax, faixa 30."),
                    ],
                    # Robin - Boob Job - climax - nivel 60
                    60: [
                        ("Robin", "Escreva fala 1 de Robin: Boob Job, climax, faixa 60."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, climax, faixa 60."),
                        ("Robin", "Escreva fala 2 de Robin: Boob Job, climax, faixa 60."),
                        ("Robin", "Escreva fala 3 de Robin: Boob Job, climax, faixa 60."),
                    ],
                    # Robin - Boob Job - climax - nivel 90
                    90: [
                        ("Robin", "Escreva fala 1 de Robin: Boob Job, climax, faixa 90."),
                        ("Alaric", "Escreva fala 1 de Alaric: Boob Job, climax, faixa 90."),
                        ("Robin", "Escreva fala 2 de Robin: Boob Job, climax, faixa 90."),
                        ("Robin", "Escreva fala 3 de Robin: Boob Job, climax, faixa 90."),
                    ],
                },
            },
        },
    }


    def subsolo_etapa_cena_md(arquivo):
        """Identifica a etapa pelo nome do arquivo, inclusive em subpastas."""
        nome = arquivo.rsplit("/", 1)[-1].rsplit(".", 1)[0].lower()
        partes = nome.replace("-", "_").split("_")
        return "climax" if any(p in partes for p in ("climax", "final", "ending")) else "inicio"


    def subsolo_dialogos_cena_md(personagem_id, categoria, arquivo):
        """Devolve lista de pares (personagem, fala) da cena atual."""
        if not arquivo:
            return []
        etapa = subsolo_etapa_cena_md(arquivo)
        pessoa = subsolo_buscar_personagem_md(personagem_id)
        faixa = subsolo_faixa_obediencia_md(
            pessoa.get('obediencia', 0) if pessoa is not None else 0
        )
        roteiro = (
            DIALOGOS_CENAS_SUBSOLO_MD
            .get(personagem_id, {})
            .get(categoria, {})
            .get(etapa, {})
            .get(faixa, [])
        )
        nome = pessoa.get("nome", "Personagem") if pessoa else "Personagem"
        if isinstance(roteiro, str):
            falas = [(nome, roteiro)]
        elif not roteiro:
            # Fallback com as mesmas quantidades dos roteiros editaveis.
            if etapa == "climax":
                falas = [
                    (nome, __("Escreva aqui a primeira fala final.")),
                    ("Alaric", __("Escreva aqui a segunda fala final.")),
                    (nome, __("Escreva aqui a terceira fala final.")),
                    ("Alaric", __("Escreva aqui a quarta fala final.")),
                ]
            else:
                falas = [
                    (nome, __("Escreva aqui a primeira fala da cena.")),
                    ("Alaric", __("Escreva aqui a resposta de Alaric.")),
                    (nome, __("Escreva aqui a segunda fala da cena.")),
                    ("Alaric", __("Escreva aqui a segunda resposta de Alaric.")),
                    (nome, __("Escreva aqui a terceira fala da cena.")),
                    ("Alaric", __("Escreva aqui a terceira resposta de Alaric.")),
                    (nome, __("Escreva aqui a quarta fala da cena.")),
                ]
        else:
            falas = [(item[0], item[1]) for item in roteiro
                    if isinstance(item, (tuple, list)) and len(item) >= 2]

        # Traduz dialogos dinamicos quando English esta selecionado.
        # A localizacao e aplicada em tempo de jogo; nao altera o roteiro PT.
        falas = [(falante, __(texto)) for falante, texto in falas]
        return falas[:4] if etapa == "climax" else falas[:7]


    def subsolo_fala_cena_md(personagem_id, categoria, arquivo):
        """Compatibilidade para codigo antigo que espera uma fala unica."""
        falas = subsolo_dialogos_cena_md(personagem_id, categoria, arquivo)
        return falas[0][1] if falas else ""
