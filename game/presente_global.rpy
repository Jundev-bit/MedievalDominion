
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
            __("Silas recebeu {}! Afinidade +{} | Confiança +{}")
        ).format(__(nome), pontos, ganho_confianca)

        if novos_coracoes > 0:
            mensagem += __(" | +{} coração!").format(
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
    use md_menu_presentes_arte_md(entregar_presente_silas, (), Hide("painel_presentes_silas"), disponivel=romance_pode_interagir("silas", "presentear", dia_atual))


screen md_menu_presentes_arte_md(entregar, argumentos, voltar, fechar_depois=False, disponivel=True):
    add Solid("#000000BB")

    fixed:
        xysize (1536, 1024)
        at md_painel_arte_central_md(0.91)

        add md_arte_menu_idioma_md("images/ui/menu/menu_gift")

        for indice, item_id in enumerate(("rosa", "chocolate", "buque_flores")):
            $ y = 356 + indice * 116
            $ quantidade = inventario_quantidades.get(item_id, 0)
            $ rotulo = __(ITENS_INVENTARIO[item_id]["nome"])
            $ acao = Function(entregar, *(argumentos + (item_id,)))
            $ acao = [acao, voltar] if fechar_depois else acao
            use md_painel_arte_botao_md((117, y, 1302, 95), acao, "{} (×{})".format(rotulo, quantidade), disponivel and quantidade > 0)

            text "×{}".format(quantidade):
                xcenter 675
                ycenter y + 47
                size 34
                color ("#FFF1BE" if quantidade > 0 else "#C1A99C")
                outlines [(2, "#21090E", 0, 0)]

        use md_painel_arte_botao_md((578, 830, 383, 88), voltar, reputacao_texto_md("Voltar", "Back"))

    key "K_ESCAPE" action voltar
    key "game_menu" action voltar
