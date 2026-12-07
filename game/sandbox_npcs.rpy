# ==========================================
# MEDIEVAL DOMINION - EXPLORAÇÃO SANDBOX
# ==========================================
# Este arquivo deve substituir a versão anterior de sandbox_npcs.rpy.
# Não altera game/hud.rpy nem a introdução do script.rpy.

# CONTROLE DIARIO DAS INTERACOES ROMANTICAS
default romance_interacoes_diarias = {}

init python:

    def abrir_console_sandbox_md():

        if config.developer or config.console:

            console = renpy.store._console.console

            if console is not None:

                console.start()

                renpy.call_in_new_context("_console")

    def romance_pode_interagir(npc, tipo, dia):
        chave = (npc, tipo)
        return romance_interacoes_diarias.get(chave, -1) != dia

    
    def romance_registrar_interacao(npc, tipo, dia):

        chave = (npc, tipo)

        # Impede repetir a mesma interacao no mesmo dia.
        if romance_interacoes_diarias.get(chave, -1) == dia:
            return

        # Impede flertar com Silas antes de 30 de afinidade.
        if npc == "silas" and tipo == "flertar":

            afinidade_total = (
                renpy.store.silas_coracoes * 100
                + renpy.store.silas_afinidade
            )

            if afinidade_total < 30:
                renpy.notify("Você precisa de 30 de afinidade para flertar com Silas.")
                return

        # Recompensas da Silas.
        if npc == "silas":

            if tipo == "conversar":
                sandbox_silas_conversar()

            elif tipo == "flertar":
                sandbox_silas_flertar()

            elif tipo == "presentear":
                renpy.notify("Sistema de presentes em desenvolvimento.")
                
                return

        # Registra a interacao realizada.
        romance_interacoes_diarias[chave] = dia

        # Atualiza as telas.
        renpy.restart_interaction()


    def sincronizar_cenario_autoreload_md():
        """
        Corrige o cenario antigo ao salvar .rpy com o autoreload ligado.

        A exploracao fica na camada screens, mas o fundo e os sprites
        ficam na master para continuar visiveis ao pressionar H.
        O autoreload pode restaurar o parametro "comodo" antigo do
        screen na master (ex.: salao), mesmo com comodo_atual=subsolo.
        """
        atual = renpy.store.comodo_atual
        tela = renpy.get_screen("cenario_personagens_h_md", layer="master")
        anterior = None

        if tela is not None:
            try:
                anterior = renpy.get_screen_variable(
                    "comodo",
                    screen="cenario_personagens_h_md",
                    layer="master"
                )
            except (KeyError, NameError, AttributeError):
                anterior = None

        if tela is None or anterior != atual:
            renpy.show_screen(
                "cenario_personagens_h_md",
                _layer="master",
                comodo=atual
            )
            renpy.restart_interaction()


screen exploracao_salao():

    zorder 0
    modal False

    # Sincroniza o fundo apos autoreload sem sair do comodo atual.
    # A checagem so recria o screen quando o parametro estiver errado,
    # preservando a posicao das personagens e o funcionamento da tecla H.
    on "show" action [Function(sincronizar_cenario_autoreload_md), Function(md_missoes_migrar_carne_md)]
    if not (renpy.get_screen("minigame_forja_md") or renpy.get_screen("minigame_forja_espada_md")):
        timer 0.35 repeat True modal False action Function(sincronizar_cenario_autoreload_md)

    if md_tutorial_sala_pode_abrir_md(comodo_atual):
        timer 0.1 action Function(md_tutorial_sala_abrir_md, comodo_atual)

    if config.developer or config.console:

        key "console" action Function(abrir_console_sandbox_md)

    # Kaela inicia a cobranca automaticamente ao chegar ao salao no dia 30.
    if not (renpy.get_screen("minigame_forja_md") or renpy.get_screen("minigame_forja_espada_md")):
        timer 0.4 repeat True modal False action Function(md_kaela_verificar_visita_md)

    if md_kaela_presente_md():
        button:
            xpos 1330
            ypos 275
            xsize 400
            ysize 705
            background None
            hover_background None
            action Show("md_kaela_conversa_md")
            tooltip "Conversar com Kaela"

    # O cenario e desenhado em cenario_personagens_h_md (camada master).
    # Assim permanece visivel quando o jogador pressiona H.

    # Verifica automaticamente as obras concluidas
    if obras_reforma:
        timer 0.5 action Function(concluir_reformas) repeat True
    
    # Na conversa, o retrato fica em primeiro plano, sem os controles
    # de exploracao disputando espaco com ele.
    if not (renpy.get_screen("conversa_silas") or renpy.get_screen("md_conversa_morador_md") or renpy.get_screen("md_vespera_intro_md") or renpy.get_screen("md_tutorial_sala_md")):
        # Navegacao entre os comodos
        use menu_navegacao_mansao

        if comodo_atual == "banheiro" and md_bonus_reforma_percentual_md("banheiro", 5, 10) > 0 and not banheiro_ocupantes_md():
            textbutton reputacao_texto_md("Tomar banho (+{}% HP/MP)", "Take a bath (+{}% HP/MP)").format(md_bonus_reforma_percentual_md("banheiro", 5, 10)):
                xpos 35
                ypos 870
                xsize 420
                text_size 24
                sensitive md_banho_recuperacao_dia_md != dia_atual and (vida_alaric < md_sobrevivencia_max_hp_md() or mana_alaric < md_sobrevivencia_max_mana_md())
                action Function(md_banho_recuperacao_md)

        # Livro de registro no quadrado azul do Armazem.
        if comodo_atual == "armazem":

            if renpy.loadable("images/ui/hud/registro_armazem.png"):
                imagebutton:
                    idle Transform(
                        "images/ui/hud/registro_armazem.png",
                        xysize=(140, 115),
                        fit="contain"
                    )
                    hover Transform(
                        "images/ui/hud/registro_armazem.png",
                        xysize=(150, 125),
                        fit="contain"
                    )
                    xpos 100
                    ypos 160
                    action Show("armazem_deposito")
                    tooltip "Registro do Armazem"
            else:
                # Fallback antes do PNG ser copiado para o projeto.
                textbutton "Registro do Armazem":
                    xpos 100
                    ypos 190
                    action Show("armazem_deposito")

        # SETA NORTE NA PORTA PRINCIPAL: acesso ao mundo aberto.
        # Ajuste xpos/ypos se quiser mover a seta sobre a porta.
        if comodo_atual == "salao":

            imagebutton:
                idle Transform(
                    "images/ui/hud/seta_norte.png",
                    xysize=(115, 115),
                    fit="contain"
                )
                hover Transform(
                    "images/ui/hud/seta_norte.png",
                    xysize=(125, 125),
                    fit="contain"
                )
                xpos 1190
                ypos 580
                action Function(trocar_comodo_10min, "mapa_mundo")
                tooltip "Sair da Mansao - Highbridge"

        # Clique nos nomes do mapa; HUD segue a mesma de sempre.
        if comodo_atual == "mapa_mundo":
            use pontos_mapa_highbridge_md

        # Quatro ofertas semanais no palco do Mercado de Escravos.
        if comodo_atual == "mercado_escravos":
            use md_leilao_palco_md

        if comodo_atual == "floresta":
            use md_pontos_coleta_floresta
            use md_missoes_caca_floresta_md

        # No Coliseu, os desafios agora sao iniciados pela gladiadora
        # ja desenhada no cenario, evitando botoes soltos na arena.
        if comodo_atual == "coliseu":
            use md_highbridge_hotspots(comodo_atual)
        
        if comodo_atual == "mina":
            use md_pontos_coleta_mina

        # Recursos coletaveis com encontros aleatorios nos niveis profundos.
        if comodo_atual in (
            "floresta_fundo", "floresta_fundo_deep",
            "floresta_fundo_abyss", "mina_fundo",
            "mina_deeper_2", "mina_more_deeper_3", "mina_abyss_4"
        ):
            use md_pontos_coleta_profundidade_md(comodo_atual)

        if comodo_atual in ("floresta_fundo_abyss", "mina_abyss_4"):
            use md_organizacao_resgate_mapa_md(comodo_atual)

        # NAVEGACAO PROGRESSIVA: 4 AREAS DA FLORESTA E DA MINA
        # Avancar pode gerar encontros; voltar continua livre de ataques.
        if comodo_atual in (
            "floresta", "floresta_fundo", "floresta_fundo_deep",
            "floresta_fundo_abyss", "mina", "mina_fundo",
            "mina_deeper_2", "mina_more_deeper_3", "mina_abyss_4"
        ):
            use md_navegacao_profundidade_global(comodo_atual)

        # SETA PARA SUBIR A ESCADA DO HALL
        if comodo_atual == "salao":

            imagebutton:
                idle Transform(
                    "images/ui/hud/seta_noroeste.png",
                    xysize=(110, 110),
                    fit="contain"
                )
                hover Transform(
                    "images/ui/hud/seta_noroeste.png",
                    xysize=(120, 120),
                    fit="contain"
                )

                xpos 180
                ypos 450

                action Function(trocar_comodo_10min, "corredor_superior")
                tooltip "Subir a escada"

        # SETA PARA DESCER AO HALL
        if comodo_atual == "corredor_superior":

            imagebutton:
                idle Transform(
                    "images/ui/hud/seta_sul.png",
                    xysize=(140, 140),
                    fit="contain"
                )

                hover Transform(
                    "images/ui/hud/seta_sul.png",
                    xysize=(155, 155),
                    fit="contain"
                )

                xalign 0.5
                yalign 0.98

                action Function(trocar_comodo_10min, "salao")
                tooltip "Descer ao Hall"

        # ==========================================
        # SETA PARA ENTRAR NO SUBSOLO
        # ==========================================

        if comodo_atual == "salao":

            imagebutton:

                idle Transform(
                    "images/ui/hud/seta_leste.png",
                    xysize=(110, 110),
                    fit="contain"
                )

                hover Transform(
                    "images/ui/hud/seta_leste.png",
                    xysize=(120, 120),
                    fit="contain"
                )

                # Proximo a armadura do salao
                xpos 720
                ypos 570

                action Function(
                    trocar_comodo_10min,
                    "subsolo"
                )

                tooltip ("Subsolo bloqueado - comprar acesso" if not negocio_ativo_md("escravos") else "Descer ao Subsolo")

            if not negocio_ativo_md("escravos"):
                fixed:
                    xpos 755
                    ypos 560
                    xysize (65, 65)
                    use cadeado_negocio_md(58)

        # ACESSO AO SISTEMA DE ALQUIMIA
        if comodo_atual == "alquimia":

            use botao_alquimia_md

        # ACESSO AO SISTEMA DE FORJA
        if comodo_atual == "ferreiro":

            use botao_blacksmith_md  

        # ACESSO AO SISTEMA DA DESTILARIA

        if comodo_atual == "destilaria":

            use botao_destilaria_md

        # O treinamento e iniciado conversando com o personagem no quarto.

        # ACESSO AO RELATORIO FINANCEIRO

        if comodo_atual == "escritorio":

            use botao_relatorio_financeiro_md    
            
        if comodo_atual == "quarto_escravo":
            use personagem_no_quarto_md

        # NPC COMERCIANTE DA LOJA DE MERCADORIAS
        if comodo_atual in ("loja_mercadorias", "loja_mercadoria"):
            use md_mira_loja_personagem_global

        # NPCS COMERCIANTES DA PRACA
        if comodo_atual == "loja_pocoes":
            use md_loja_npc_especializada("lyra")
        if comodo_atual == "ferreiro_cidade":
            use md_loja_npc_especializada("freya")

        # NPCs de Highbridge desenhados nos cenarios; os hotspots
        # nao alteram a imagem de fundo nem duplicam o personagem.
        if comodo_atual in ("taverna", "casa_aristocrata", "guilda_assassinos", "igreja", "coliseu"):
            use md_highbridge_hotspots(comodo_atual)

        # EXIBIR NPCS CONFORME SUAS ROTINAS DIARIAS
        use npc_rotina_mansao_md
        use md_morador_quarto_hotspot_md
        use md_vespera_hotspot_md

        # Navegação do salão: substitui o menu textual antigo.


screen conversa_silas(em_master=False):
    modal True
    zorder 100
    default fala = md_eventos_fala_md("silas", "saudacao")
    default secao = ""

    add Solid("#00000088")

    add Transform(
        SILAS_VISUAL_CONVERSA_MD["imagem"],
        xysize=SILAS_VISUAL_CONVERSA_MD["tamanho"],
        fit="contain"
    ):
        xpos SILAS_VISUAL_CONVERSA_MD["xpos"]
        ypos SILAS_VISUAL_CONVERSA_MD["ypos"]

    frame:
        xpos 650
        ypos 675
        xsize 1170
        ysize 365
        background md_painel_conversa_abas_md()
        padding (30, 46, 30, 24)

        vbox:
            spacing 12

            text __("Silas Kaede - {}/5 corações").format(silas_coracoes):
                size 36
                color "#E9C477"

            text fala:
                size 25
                color "#FFFFFF"
                xmaximum 1090

            hbox:
                spacing 22

                imagebutton:
                    idle md_botao_conversa_arte_md("conversa", 240)
                    hover md_botao_conversa_arte_md("conversa", 240, 0.14)
                    insensitive md_botao_conversa_arte_md("conversa", 240, -0.30)
                    action SetScreenVariable("secao", "conversa")

                imagebutton:
                    idle md_botao_conversa_arte_md("missao", 240)
                    hover md_botao_conversa_arte_md("missao", 240, 0.14)
                    insensitive md_botao_conversa_arte_md("missao", 240, -0.30)
                    action Show("md_missoes_npc_md", npc="silas")

                imagebutton:
                    idle md_botao_conversa_arte_md("loja", 240)
                    hover md_botao_conversa_arte_md("loja", 240, 0.14)
                    insensitive md_botao_conversa_arte_md("loja", 240, -0.30)
                    action SetScreenVariable("secao", "loja")

                imagebutton:
                    idle md_botao_conversa_arte_md("sair", 180)
                    hover md_botao_conversa_arte_md("sair", 180, 0.14)
                    insensitive md_botao_conversa_arte_md("sair", 180, -0.30)
                    action Hide("conversa_silas")

            if secao == "conversa":
                frame:
                    xsize 1080
                    padding (16, 12)
                    background md_fundo_barra_conversa_md()

                    hbox:
                        spacing 24

                        imagebutton:
                            idle md_botao_conversa_arte_md("eventos", 170)
                            hover md_botao_conversa_arte_md("eventos", 170, 0.14)
                            insensitive md_botao_conversa_arte_md("eventos", 170, -0.30)
                            action Show("md_eventos_coracoes_md", npc="silas")

                        imagebutton:
                            idle md_botao_conversa_arte_md("conversar", 170)
                            hover md_botao_conversa_arte_md("conversar", 170, 0.14)
                            insensitive md_botao_conversa_arte_md("conversar", 170, -0.30)
                            action If(
                                romance_pode_interagir("silas", "conversar", dia_atual),
                                [
                                    Function(romance_registrar_interacao, "silas", "conversar", dia_atual),
                                    SetScreenVariable("fala", dialogo_relacionamento_silas_md())
                                ],
                                Notify("Você já conversou com Silas hoje.")
                            )

                        imagebutton:
                            idle md_botao_conversa_arte_md("flertar", 155)
                            hover md_botao_conversa_arte_md("flertar", 155, 0.14)
                            insensitive md_botao_conversa_arte_md("flertar", 155, -0.30)
                            action If(
                                (silas_coracoes * 100 + silas_afinidade) < 30,
                                Notify("Você precisa de 30 de afinidade para flertar."),
                                If(
                                    romance_pode_interagir("silas", "flertar", dia_atual),
                                    [
                                        Function(romance_registrar_interacao, "silas", "flertar", dia_atual),
                                        SetScreenVariable("fala", md_eventos_fala_md("silas", "flertar"))
                                    ],
                                    Notify("Você já flertou com Silas hoje.")
                                )
                            )

                        imagebutton:
                            idle md_botao_conversa_arte_md("presentear", 180)
                            hover md_botao_conversa_arte_md("presentear", 180, 0.14)
                            insensitive md_botao_conversa_arte_md("presentear", 180, -0.30)
                            action If(
                                romance_pode_interagir("silas", "presentear", dia_atual),
                                Show("painel_presentes_silas"),
                                Notify("Você já presenteou Silas hoje.")
                            )

            elif secao == "loja":
                frame:
                    xsize 1080
                    padding (16, 12)
                    background md_fundo_barra_conversa_md()

                    hbox:
                        spacing 35
                        textbutton __("Comprar"):
                            text_size 24
                            sensitive False
                            action NullAction()
                        textbutton __("Vender"):
                            text_size 24
                            sensitive False
                            action NullAction()
                        text __("Silas nao possui loja."):
                            size 21
                            color "#E9C477"

            # Silas keeps the existing Master Room restriction.
            if em_master and comodo_atual == "master_room" and secao == "conversa":
                use md_botao_acoes_npc_md("silas")

    key "K_ESCAPE" action Hide("conversa_silas")

# ============================================================
# SETAS DE EXPLORACAO - FLORESTA E MINA (4 NIVEIS)
# ============================================================
# Compatibilidade: saves antigos podem conter "mina_fundo".
# Este identificador utiliza as mesmas conexoes do nivel 2.
init python:
    MD_ROTAS_PROFUNDIDADE_FLORESTA = {
        "floresta": ("floresta_fundo", None),
        "floresta_fundo": ("floresta_fundo_deep", "floresta"),
        "floresta_fundo_deep": ("floresta_fundo_abyss", "floresta_fundo"),
        "floresta_fundo_abyss": (None, "floresta_fundo_deep"),
    }

    MD_ROTAS_PROFUNDIDADE_MINA = {
        "mina": ("mina_deeper_2", None),
        "mina_fundo": ("mina_more_deeper_3", "mina"),
        "mina_deeper_2": ("mina_more_deeper_3", "mina"),
        "mina_more_deeper_3": ("mina_abyss_4", "mina_deeper_2"),
        "mina_abyss_4": (None, "mina_more_deeper_3"),
    }


screen md_navegacao_profundidade_global(local):
    $ proximo, anterior = MD_ROTAS_PROFUNDIDADE_FLORESTA.get(local, (None, None))

    if proximo is not None:
        imagebutton:
            idle Transform(
                "images/ui/hud/seta_norte.png",
                xysize=(140, 140),
                fit="contain"
            )
            hover Transform(
                "images/ui/hud/seta_norte.png",
                xysize=(155, 155),
                fit="contain"
            )
            xalign (0.3 if local == "floresta" else 0.7)
            yalign 0.60
            action Function(md_avancar_exploracao_md, proximo)
            tooltip "Avancar para a proxima area"

    if anterior is not None:
        imagebutton:
            idle Transform(
                "images/ui/hud/seta_sul.png",
                xysize=(140, 140),
                fit="contain"
            )
            hover Transform(
                "images/ui/hud/seta_sul.png",
                xysize=(155, 155),
                fit="contain"
            )
            xalign 0.5
            yalign 0.93
            action Function(trocar_comodo_10min, anterior)
            tooltip "Voltar para a area anterior"

    $ proximo, anterior = MD_ROTAS_PROFUNDIDADE_MINA.get(local, (None, None))

    if proximo is not None:
        imagebutton:
            idle Transform(
                "images/ui/hud/seta_norte.png",
                xysize=(140, 140),
                fit="contain"
            )
            hover Transform(
                "images/ui/hud/seta_norte.png",
                xysize=(155, 155),
                fit="contain"
            )
            xalign (0.36 if local == "mina" else 0.4)
            yalign 0.63
            action Function(md_avancar_exploracao_md, proximo)
            tooltip "Avancar para a proxima area"

    if anterior is not None:
        imagebutton:
            idle Transform(
                "images/ui/hud/seta_sul.png",
                xysize=(140, 140),
                fit="contain"
            )
            hover Transform(
                "images/ui/hud/seta_sul.png",
                xysize=(155, 155),
                fit="contain"
            )
            xalign 0.5
            yalign 0.93
            action Function(trocar_comodo_10min, anterior)
            tooltip "Voltar para a area anterior"        
