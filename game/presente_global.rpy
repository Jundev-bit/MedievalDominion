
# ==========================================
# MEDIEVAL DOMINION - PRESENTES DA SILAS
# ==========================================

# Define os premios antes dos sistemas de NPCs/lojas que reutilizam esta tabela.
init -1 python:

    # RECOMPENSAS DE CADA PRESENTE
    PRESENTES_SILAS = {
        "rosa": {
            "afinidade": 2,
            "confianca": 1
        },
        "chocolate": {
            "afinidade": 4,
            "confianca": 2
        },
        "buque_flores": {
            "afinidade": 6,
            "confianca": 3
        }
    }


    def entregar_presente_silas(item_id):

        # Verifica se o item é um presente válido.
        if item_id not in PRESENTES_SILAS:
            return

        dia = renpy.store.dia_atual

        # Apenas um presente por dia.
        if not romance_pode_interagir(
            "silas", "presentear", dia
        ):
            renpy.notify(
                "Você já presenteou Silas hoje."
            )
            return

        # Verifica o inventário pessoal.
        quantidade = (
            renpy.store.inventario_quantidades.get(
                item_id, 0
            )
        )

        if quantidade < 1:
            renpy.notify(
                "Você não possui esse presente."
            )
            return

        # Evita gastar presentes sem recompensa.
        if (
            renpy.store.silas_coracoes >= 5
            and renpy.store.silas_confianca >= 100
        ):
            renpy.notify(
                "Silas já alcançou o nível máximo de relacionamento."
            )
            return

        presente = PRESENTES_SILAS[item_id]

        # Remove uma unidade do inventário.
        if not remover_item(item_id, 1):
            renpy.notify(
                "Não foi possível entregar o presente."
            )
            return

        # Ganho de afinidade usando o sistema existente.
        pontos, novos_coracoes = ganhar_afinidade_silas(
            presente["afinidade"]
        )

        # Ganho de confiança com limite de 100.
        ganho_confianca = min(
            presente["confianca"],
            max(0, 100 - renpy.store.silas_confianca)
        )

        renpy.store.silas_confianca += ganho_confianca

        # Registra a entrega no controle diário.
        renpy.store.romance_interacoes_diarias[
            ("silas", "presentear")
        ] = dia

        # Fecha o menu de presentes.
        renpy.hide_screen("painel_presentes_silas")

        nome = ITENS_INVENTARIO[item_id]["nome"]

        mensagem = (
            "Silas recebeu {}! Afinidade +{} | Confiança +{}"
        ).format(nome, pontos, ganho_confianca)

        if novos_coracoes > 0:
            mensagem += " | +{} coração!".format(
                novos_coracoes
            )

        renpy.notify(mensagem)
        renpy.restart_interaction()


# ==========================================
# TELA DE SELEÇÃO DE PRESENTES
# ==========================================

screen painel_presentes_silas():

    modal True
    zorder 210

    add Solid("#000000BB")

    frame:
        xalign 0.5
        yalign 0.5

        xsize 900

        background Solid("#251018F5")
        padding (40, 35)

        vbox:
            spacing 25

            text "PRESENTEAR SILAS":
                size 38
                bold True
                color "#E9C477"
                xalign 0.5

            text __("Escolha um presente do seu inventário:"):
                size 25
                color "#FFFFFF"
                xalign 0.5

            for item_id in ("rosa", "chocolate", "buque_flores"):

                $ presente = PRESENTES_SILAS[item_id]
                $ nome = ITENS_INVENTARIO[item_id]["nome"]
                $ quantidade = inventario_quantidades.get(item_id, 0)

                hbox:
                    spacing 20

                    textbutton "{} (x{})".format(
                        nome, quantidade
                    ):
                        xsize 370
                        text_size 27
                        text_color "#E9C477"

                        action Function(
                            entregar_presente_silas,
                            item_id
                        )

                    text __("+{} Afinidade | +{} Confiança").format(
                        presente["afinidade"],
                        presente["confianca"]
                    ):
                        size 23
                        color "#FFFFFF"
                        yalign 0.5

            text "Limite: 1 presente por dia":
                size 22
                color "#D9C7AD"
                xalign 0.5

            textbutton __("Voltar"):
                xalign 0.5
                text_size 28
                action Hide("painel_presentes_silas")

    key "K_ESCAPE" action Hide("painel_presentes_silas")
