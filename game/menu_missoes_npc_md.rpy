# -*- coding: utf-8 -*-

define MD_MISSOES_NPC_TAMANHO_MD = (1120, 880)
define MD_MISSOES_NPC_LINHAS_Y_MD = (194, 319, 442, 563)

init 8 python:
    MD_MISSOES_NPC_RESUMOS_DIARIOS_MD = {
        "silas_pacote": ("Pegue o pacote com Mira e entregue a Silas.", "Pick up the package from Mira and deliver it to Silas."),
        "laura_lobo": ("Cace lobos na floresta.", "Hunt wolves in the forest."),
        "laura_javali": ("Cace javalis na floresta.", "Hunt boars in the forest."),
        "laura_urso": ("Cace ursos na floresta.", "Hunt bears in the forest."),
        "sasha_coliseu": ("Vença a luta no Coliseu.", "Win the fight at the Coliseum."),
        "thokash_coliseu": ("Vença a luta no Coliseu.", "Win the fight at the Coliseum."),
    }

    def md_missao_npc_linha_md(ident, aceitar=None, entregar=None, rotulo_entrega=None, resumo=None):
        dados = md_quest_dados_diario_md(ident)
        titulo = __(dados["nome"])
        if resumo is None:
            resumo = __(dados["objetivo"])
        estado = quest_estado_mc(ident)
        if estado in ("nao_iniciada", "disponivel") and aceitar is not None:
            return titulo, resumo, reputacao_texto_md("Aceitar missão", "Accept quest"), aceitar
        if estado == "pronta_entrega" and entregar is not None:
            return titulo, resumo, rotulo_entrega or reputacao_texto_md("Entregar missão", "Turn in quest"), entregar
        return titulo, resumo, __(quest_nome_estado_mc(ident)), None

    def md_missoes_npc_linhas_md(npc):
        linhas = []
        if md_mira_destino_ativo_md(npc):
            linhas.append((reputacao_texto_md("Encomenda da Mira", "Package from Mira"), "",
                reputacao_texto_md("Entregar pacote", "Deliver package"), Function(md_loja_entregar_missao_md, "mira_entrega")))

        if npc == "valeria":
            for ident in ("sasha_coliseu", "thokash_coliseu"):
                estado = md_missoes_estado_md(ident)
                titulo = __(MD_MISSOES_DIARIAS_CATALOGO_MD[ident]["nome"])
                resumo = {
                    "disponivel": reputacao_texto_md("Aceite a missão na taverna.", "Accept the quest at the tavern."),
                    "andamento": reputacao_texto_md("Vença o combate no Coliseu.", "Win the fight at the Coliseum."),
                    "pronta": reputacao_texto_md("Volte à taverna para entregar a missão.", "Return to the tavern to turn in the quest."),
                    "concluida": reputacao_texto_md("Missão concluída hoje.", "Quest completed today."),
                }[estado]
                acao = [Hide("md_coliseu_atendente_missoes_md"), Hide("md_highbridge_conversa"), Function(md_missoes_iniciar_combate_md, ident)] if estado == "andamento" else None
                linhas.append((titulo, resumo, reputacao_texto_md("Iniciar combate", "Start fight") if acao else "", acao))
            return linhas

        for ident in md_loja_missoes_do_npc_md(npc):
            linhas.append(md_missao_npc_linha_md(ident, Function(md_loja_aceitar_missao_md, ident),
                Function(md_loja_entregar_missao_md, ident), reputacao_texto_md("Vender lote", "Sell batch")))

        if npc == "nocturna":
            linhas.append((reputacao_texto_md("Contratos contra humanos", "Contracts against humans"),
                reputacao_texto_md("Disponíveis em uma versão futura.", "Available in a future version."), "", None))
        elif npc == "vivian":
            linhas.append(md_missao_npc_linha_md(MD_VIVIAN_MISSAO_MD, Function(md_vivian_aceitar_md), Function(md_vivian_entregar_md)))
        elif npc == "scarlett":
            dado = md_org_missao_atual_md("guilda")
            resumo_comum = reputacao_texto_md("Derrote 3 monstros da variante indicada.", "Defeat 3 monsters of the specified variant.")
            resumo_chefe = reputacao_texto_md("Enfrente o chefe no último mapa da mina.", "Face the boss on the final mine map.")
            if not dado:
                aceitar = reputacao_texto_md("Aceitar missão", "Accept quest")
                linhas.extend((
                    (reputacao_texto_md("Caçada de monstros comuns", "Common Monster Hunt"), resumo_comum, aceitar, Function(md_org_aceitar_md, "guilda")),
                    (md_organizacao_inimigo_nome_md(MD_ORG_CHEFE_MD), resumo_chefe, aceitar, Function(md_org_aceitar_md, "guilda", chefe=True)),
                ))
            else:
                alvo = dado.get("alvo")
                resumo = resumo_comum
                if alvo == MD_ORG_CHEFE_MD:
                    resumo = resumo_chefe
                elif alvo:
                    resumo = reputacao_texto_md("Derrote 3 × {}.", "Defeat 3 × {}.").format(md_organizacao_inimigo_nome_md(alvo))
                linhas.append(md_missao_npc_linha_md("org_guilda", entregar=Function(md_org_entregar_md, "guilda"), resumo=resumo))
        elif npc == "sword_maiden":
            dado = md_org_missao_atual_md("igreja")
            resumo = reputacao_texto_md("Resgate o NPC antes da meia-noite.", "Rescue the NPC before midnight.")
            if dado.get("local"):
                resumo = reputacao_texto_md("Resgate o NPC. Local: {}.", "Rescue the NPC. Location: {}.").format(md_org_local_nome_md(dado["local"]))
            linhas.append(md_missao_npc_linha_md("org_igreja", Function(md_org_aceitar_md, "igreja"), Function(md_org_entregar_md, "igreja"), resumo=resumo))
        elif npc == "rona":
            for item in MD_ORG_MINERIOS_MD:
                ident = "nobre_minerio_" + item
                resumo = reputacao_texto_md("Entregue 1 × {} a Rona.", "Deliver 1 × {} to Rona.").format(md_organizacao_minerio_nome_md(item))
                linhas.append(md_missao_npc_linha_md(ident, Function(md_quest_aceitar_entrega_md, ident), Function(md_org_vender_minerio_md, item), resumo=resumo))

            bebidas_ativas = md_quest_bebida_ativa_md()
            if negocio_ativo_md("bebidas") and (bebidas_ativas or reputacao_nobre_disponivel_md()):
                for bebida, receita in RECEITAS_DESTILARIA_MD.items():
                    ident = "nobre_bebida_" + bebida
                    if not bebidas_ativas or renpy.store.md_quest_entregas_ativas_md.get(ident):
                        resumo = reputacao_texto_md("Entregue {} × {} a Rona.", "Deliver {} × {} to Rona.").format(REPUTACAO_LOTE_NOBRE_MD, __(receita["nome"]))
                        linhas.append(md_missao_npc_linha_md(ident, Function(md_quest_aceitar_entrega_md, ident), Function(reputacao_vender_lote_nobre_md, bebida), resumo=resumo))
            else:
                resumo = reputacao_texto_md("Desbloqueie a destilaria.", "Unlock the distillery.") if not negocio_ativo_md("bebidas") else reputacao_texto_md("Encomenda de hoje concluída.", "Today's order completed.")
                linhas.append((reputacao_texto_md("Encomendas de nobres", "Noble Orders"), resumo, "", None))

        for ident in MD_MISSOES_POR_NPC_MD.get(npc, ()):
            resumo = MD_MISSOES_NPC_RESUMOS_DIARIOS_MD.get(ident)
            linhas.append(md_missao_npc_linha_md(ident, Function(md_missoes_aceitar_md, ident), Function(md_missoes_entregar_md, ident), resumo=reputacao_texto_md(*resumo) if resumo else None))
        for indice, missao in enumerate(MD_HIGHBRIDGE_MISSOES.get(npc, ())):
            ident = "highbridge_" + npc + "_" + missao["id"]
            linhas.append(md_missao_npc_linha_md(ident, Function(md_quest_aceitar_entrega_md, ident), Function(md_highbridge_entregar_missao, npc, indice)))

        if npc == "silas":
            ident = quest_coracao_silas_id_mc()
            if ident is not None and (quest_estado_mc(ident) in ("disponivel", "em_andamento", "pronta_entrega") or quest_requisito_coracao_silas_mc(ident)):
                linhas.append(md_missao_npc_linha_md(ident, Function(quest_iniciar_mc, ident), Function(quest_entregar_mc, ident)))

        return linhas or [(reputacao_texto_md("Nenhuma missão disponível.", "No quests available."), "", "", None)]


screen md_painel_missoes_npc_md(npc, tela, pagina):
    $ linhas = md_missoes_npc_linhas_md(npc)
    $ por_pagina = len(MD_MISSOES_NPC_LINHAS_Y_MD)
    $ paginas = (len(linhas) + por_pagina - 1) // por_pagina
    $ pagina_atual = min(pagina, paginas - 1)
    $ primeira_linha = pagina_atual * por_pagina

    add Solid("#000000BB")

    fixed:
        align (0.5, 0.5)
        xysize MD_MISSOES_NPC_TAMANHO_MD

        add Transform(md_arte_menu_idioma_md("images/ui/menu/quest_npc"), xysize=MD_MISSOES_NPC_TAMANHO_MD)

        text "{}/{}".format(quest_total_ativas_mc(), LIMITE_QUESTS_MC):
            pos (709, 141)
            anchor (0.5, 0.5)
            size 20
            bold True
            color "#F4D9A0"

        for indice, (titulo, resumo, rotulo, acao) in enumerate(linhas[primeira_linha:primeira_linha + por_pagina]):
            fixed:
                pos (74, MD_MISSOES_NPC_LINHAS_Y_MD[indice])
                xysize (972, 108)

                vbox:
                    xpos 32
                    yalign 0.5
                    spacing 4
                    xmaximum (660 if rotulo else 904)
                    text titulo size 27 bold True color "#F4D9A0"
                    if resumo:
                        text resumo size 22 color "#F4E8D8"

                if acao is not None:
                    textbutton rotulo:
                        xpos 728
                        yalign 0.5
                        xysize (208, 46)
                        style "md_quest_button"
                        background None
                        hover_background Solid("#4F3422")
                        text_hover_color "#FFF1BE"
                        text_size 21
                        action acao
                elif rotulo:
                    text rotulo:
                        xalign 1.0
                        xoffset -36
                        yalign 0.5
                        size 20
                        color "#E9C477"

        if paginas > 1:
            $ proxima_pagina = Function(renpy.set_screen_variable, "pagina", (pagina_atual + 1) % paginas, screen=tela)
            button:
                area (536, 687, 48, 50)
                background None
                hover_background Solid("#FFDD772A")
                tooltip reputacao_texto_md("Próxima página", "Next page")
                action proxima_pagina

            text "{}/{}".format(pagina_atual + 1, paginas):
                pos (600, 712)
                yanchor 0.5
                size 20
                color "#F4D9A0"

            key "mousedown_5" action proxima_pagina
            key "mousedown_4" action Function(renpy.set_screen_variable, "pagina", (pagina_atual - 1) % paginas, screen=tela)

        button:
            xalign 0.5
            ypos 781
            xysize (272, 60)
            background None
            hover_background Solid("#FFDD772A")
            tooltip reputacao_texto_md("Voltar", "Back")
            action Hide(tela)

    key "K_ESCAPE" action Hide(tela)
