# ==========================================
# MEDIEVAL DOMINION - CORRECAO DO LOAD
# ==========================================

screen md_retomar_interacao_pos_load_md():
    modal False
    # Hide reinicia a interacao quando o jogo ja esta aceitando eventos.
    timer 0.01 modal False action Hide("md_retomar_interacao_pos_load_md")


label after_load:

    # The current heart-event screen is distinct from the legacy panel.
    # Close child dialogs before their conversation parents are restored.
    # Completed events and NPC relationship values remain untouched.
    $ md_galeria_importar_eventos_md()
    # Fecha as telas antigas do evento da Silas ao migrar o save.
    $ renpy.hide_screen("md_evento_silas_continuacao_md", immediately=True)
    $ renpy.hide_screen("md_evento_silas_armazem_md", immediately=True)
    hide screen md_evento_narrativo_continuacao_md
    hide screen md_evento_narrativo_md
    hide screen md_evento_coracao_poses_md
    hide screen md_evento_coracao_cena_md
    hide screen md_eventos_coracoes_md
    hide screen painel_eventos_relacionamento_md
    hide screen painel_presentes_silas
    hide screen conversa_silas

    # Close restored protagonist UI from the saved screen stack.
    # Child modals first, then the parent. Keep all equipped items and stats.
    hide screen detalhe_habilidade_mc
    hide screen arvore_habilidades_alaric
    hide screen janela_equipamentos_mc
    hide screen status_alaric

    # FECHAR PAINEL DE REFORMAS
    hide screen painel_reformas_mansao
    hide screen painel_quartos_hospedes_md
    hide screen md_convite_morador_md
    hide screen md_confirmar_saida_morador_md
    hide screen md_taverna_confirmacao_md
    hide screen md_taverna_painel_md
    $ md_taverna_apresentacoes_md.clear()
    hide screen painel_chamar_npc_master
    hide screen md_vespera_intro_md
    hide screen md_conversa_morador_md
    $ md_visitante_master_md = None
    hide screen md_presentes_morador_md
    hide screen md_monstra_alianca_md
    hide screen md_ctb_combate_md
    hide screen md_prisao_oferta_captura_md
    hide screen md_prisao_md
    hide screen md_prisao_pessoa_md
    hide screen md_galeria_monstra_md
    hide screen md_monstra_encontro_privado_md
    $ md_monstra_migrar_md()
    $ md_morador_migrar_md()

    # FECHAR MENU DE MISSOES
    hide screen quest_log_mc
    hide screen md_missoes_npc_md
    hide screen md_missoes_diario_md
    hide screen md_missoes_combate_md
    $ md_lojas_migrar_missoes_md()
    $ md_missoes_virada_dia_md()

    # FECHAR MINIGAME E MENU DE ALQUIMIA
    hide screen qte_alquimia_md
    hide screen osu_alquimia_md
    hide screen painel_alquimia_md

    # FECHAR MENU DO ARMAZEM
    hide screen armazem_deposito

    # FECHAR SELECAO DE QUARTOS DO SUBSOLO (saves antigos incluidos)
    hide screen painel_quartos_subsolo_md
    hide screen painel_catalogo_subsolo_md
    hide screen md_leilao_detalhe_md
    hide screen md_artista_acordo_md
    hide screen md_artista_libertacao_md
    hide screen md_artistas_painel_md
    hide screen md_formacao_profissional_painel
    hide screen md_slave_status_md
    hide screen conversa_personagem_quarto_md
    hide screen painel_intimidade_quarto_md
    hide screen visualizador_cena_quarto_md

    # Adicionar Nami e Robin a saves antigos sem perder progresso.
    $ subsolo_sincronizar_personagens_md()

    # FECHAR MENU DA FORJA
    hide screen painel_blacksmith_md

    # FECHAR INVENTARIO PESSOAL
    hide screen inventario_hud

    # FECHAR MENU E MINIGAME DA DESTILARIA

    hide screen minigame_destilaria_md
    hide screen painel_destilaria_md
    hide screen painel_ingredientes_destilaria_md

    # FECHAR MINIGAME DA FORJA

    hide screen minigame_forja_md

    # FECHAR CONVERSAS E LOJAS RESTAURADAS PELO LOAD/AUTORELOAD
    # Abertura normal das telas por clique continua inalterada.
    hide screen md_loja_especializada_menu
    hide screen md_loja_especializada_presentes
    hide screen md_loja_especializada_comercio
    hide screen md_mira_loja_menu_global
    hide screen md_mira_loja_presentes_global
    hide screen md_mira_loja_comercio_global
    $ md_loja_conversa_ativa = False

    # Fechar conversas de Highbridge restauradas pelo Shift+R.
    hide screen md_highbridge_conversa
    hide screen md_highbridge_presentes
    hide screen md_highbridge_eventos
    hide screen md_highbridge_missoes

    # FECHAR RELATORIO FINANCEIRO

    hide screen painel_relatorio_financeiro_md
    hide screen md_tutorial_master_md
    hide screen md_tutorial_sala_md
    hide screen painel_reputacao_valerius_md
    $ reputacao_migrar_md()

    # FECHAR MODAL DO BANHEIRO

    hide screen painel_confirmar_banheiro_md
    hide screen painel_interacao_banheiro_md
    hide screen painel_cenas_banheiro_md
    hide screen visualizador_cena_banheiro_md

    # Kaela's dialogs are transient; her visit state is saved separately.
    hide screen md_kaela_cobranca_md
    hide screen md_kaela_conversa_md
    hide screen md_kaela_presentes_md
    $ md_kaela_normalizar_visita_md()

    # FECHAR ACOES E MENU DA DIVIDA

    hide screen md_painel_acoes_npc_md
    hide screen md_visualizador_acoes_npc_md
    hide screen painel_acoes_silas

    hide screen painel_divida_md

    # COMPATIBILIDADE COM SAVES ANTIGOS

    if getattr(renpy.store, "hud_desbloqueada", False):

        $ divida_inicializar_md()

    # FECHAR GERENCIAMENTO DE TRABALHADORES

    hide screen painel_trabalhadores_md
    $ trabalhadores_normalizar_md()
    if negocio_ativo_md("bebidas") and trabalhadores_proximo_pagamento_md is None:
        $ trabalhadores_iniciar_semana_md(dia_atual)

        # FECHAR TREINAMENTOS

    hide screen minigame_treinamento_md

    hide screen painel_treinamentos_md  

    hide screen painel_personagens_subsolo_md

    hide screen painel_personagens_subsolo_md

    hide screen minigame_forja_espada_md

    # Restore an actual ongoing battle or unresolved alliance only after
    # all stale modal screens have been closed.
    $ md_ctb_reconciliar_load_md()

    hide screen md_loja_fechada_aviso_md
    $ md_lojas_verificar_fechamento_md(ao_carregar=True)

    # Recria o cenario e os controles a partir do comodo salvo.
    if hud_desbloqueada and (
        renpy.get_screen("exploracao_salao")
        or renpy.get_screen("md_mansao_aguardar_exploracao_md")
        or renpy.get_screen("cenario_personagens_h_md", layer="master")
    ):
        hide screen exploracao_salao
        show screen cenario_personagens_h_md(comodo=comodo_atual) onlayer master
        show screen exploracao_salao
        hide screen md_retomar_interacao_pos_load_md
        show screen md_retomar_interacao_pos_load_md

    # Preserve migration/cleanup changes at the load point.
    $ renpy.block_rollback()

    return
