# -*- coding: utf-8 -*-
# Voluntary residence for Highbridge NPCs. Existing jobs and relationships stay intact.
default md_moradores_recrutados_md = []
default md_visitante_master_md = None

init python:
    MD_MORADORES_CORACOES_MD = 3
    MD_MORADORES_CONFIANCA_MD = 60

    MD_MORADORES_MERCADO_MD = {
        "mira": ("loja_mercadorias", "loja_mercadoria"),
        "lyra": ("loja_pocoes",),
        "freya": ("ferreiro_cidade",),
    }
    MD_MORADORES_RETRATOS_MD = {
        "laura": "images/npcs/Laura.png",
        "sasha": "images/npcs/Sasha.png",
        "thokash": "images/npcs/Thokash.png",
        "valeria": "images/npcs/Valeria.png",
        "mira": "images/npcs/mira_normal.png",
        "lyra": "images/npcs/lyra_normal.png",
        "freya": "images/npcs/freya_normal.png",
        "vespera": "images/npcs/vespera.png",
    }
    MD_MORADOR_POSICAO_MD = (1090, 300, 440, 750)

    def md_morador_elegivel_md(npc):
        return npc in MD_MORADORES_MERCADO_MD or MD_HIGHBRIDGE_NPCS.get(npc, {}).get("local") in ("taverna", "coliseu")

    def md_moradores_ids_md():
        fixos = tuple(MORADORAS_QUARTOS_MD) + (("vespera",) if negocio_ativo_md("escravos") else ())
        return tuple(dict.fromkeys(fixos + tuple(npc for npc in md_moradores_recrutados_md if md_morador_elegivel_md(npc)) + tuple(md_monstros_moradoras_md)))

    def md_morador_nome_md(npc):
        if npc in MD_MONSTRAS_MD:
            return md_monstra_nome_md(npc)
        if npc == "silas":
            return "Silas Kaede"
        if npc == "vespera":
            return "Vespera"
        if npc in MD_MORADORES_MERCADO_MD:
            return npc.capitalize()
        return __(MD_HIGHBRIDGE_NPCS.get(npc, {}).get("nome", npc))

    def md_morador_stat_md(npc, stat):
        s = renpy.store
        if npc in MD_HIGHBRIDGE_NPCS:
            tabela = {"coracoes": s.md_highbridge_coracoes, "afinidade": s.md_highbridge_afinidade, "confianca": s.md_highbridge_confianca, "conhecida": s.md_highbridge_conhecidas}[stat]
            return tabela.get(npc, 0)
        return getattr(s, npc + "_" + stat, 0)

    def md_morador_em_casa_md(npc):
        if npc in MD_MONSTRAS_MD:
            return npc in md_monstros_moradoras_md
        if npc == "vespera":
            # Her reserved guest room remains accessible, but she is on duty downstairs.
            return False
        return md_morador_elegivel_md(npc) and npc in md_moradores_recrutados_md and (hora_atual * 60 + minuto_atual >= 1150 or hora_atual * 60 + minuto_atual < 480)

    def md_morador_disponivel_master_md(npc):
        if npc == "vespera":
            return negocio_ativo_md("escravos")
        return npc == "silas" or md_morador_em_casa_md(npc)

    def md_morador_visitante_master_md():
        npc = md_visitante_master_md
        if comodo_atual == "master_room" and npc and md_morador_disponivel_master_md(npc):
            return npc
        return None

    def md_morador_no_quarto_md(npc):
        return ((comodo_atual == "hospedes" and quarto_hospede_atual_md == npc and md_morador_em_casa_md(npc))
                or (npc is not None and md_morador_visitante_master_md() == npc))

    def md_morador_chamar_master_md(npc):
        if comodo_atual != "master_room" or npc not in md_moradores_ids_md():
            return False
        if npc == "silas":
            renpy.store.md_visitante_master_md = None
            renpy.hide_screen("painel_chamar_npc_master")
            renpy.show_screen("conversa_silas", em_master=True)
        else:
            if not md_morador_disponivel_master_md(npc):
                renpy.notify(reputacao_texto_md("O morador está na cidade.", "The resident is in town."))
                return False
            renpy.store.md_visitante_master_md = npc
            renpy.hide_screen("painel_chamar_npc_master")
            renpy.show_screen("md_conversa_morador_md", npc=npc, em_master=True)
        renpy.restart_interaction()
        return True

    def md_morador_encerrar_visita_md(npc):
        if md_visitante_master_md == npc:
            renpy.store.md_visitante_master_md = None


    def md_morador_sprite_md(npc):
        if npc in MD_MONSTRAS_MD:
            return md_ctb_sprite_md(npc)
        # Prefer dedicated transparent art, then existing portrait.
        for caminho in ("images/npcs/{}/quarto.png".format(npc), "images/npcs/{}_fullbody.png".format(npc), "images/npcs/{}_normal.png".format(npc)):
            if renpy.loadable(caminho):
                return caminho
        retrato = MD_MORADORES_RETRATOS_MD.get(npc)
        return retrato if retrato and renpy.loadable(retrato) else None

    def md_morador_migrar_md():
        s = renpy.store
        validos = list(dict.fromkeys(npc for npc in s.md_moradores_recrutados_md if md_morador_elegivel_md(npc)))
        if validos != s.md_moradores_recrutados_md:
            renpy.retain_after_load()
            s.md_moradores_recrutados_md[:] = validos
        if s.quarto_hospede_atual_md not in md_moradores_ids_md():
            s.quarto_hospede_atual_md = "silas"

    def md_morador_convite_motivo_md(npc):
        if not md_morador_elegivel_md(npc):
            return reputacao_texto_md("Personagem indisponível.", "Character unavailable.")
        if npc in md_moradores_ids_md():
            return reputacao_texto_md("Já mora na mansão.", "Already lives at the manor.")
        if not md_morador_stat_md(npc, "conhecida"):
            return reputacao_texto_md("Conheça o personagem primeiro.", "Meet the character first.")
        if md_hospedes_vagas_md() <= 0:
            return reputacao_texto_md("Sem vagas. Reforme o quarto de hóspedes.", "No free slots. Renovate the guest rooms.")
        if md_morador_stat_md(npc, "coracoes") < MD_MORADORES_CORACOES_MD or md_morador_stat_md(npc, "confianca") < MD_MORADORES_CONFIANCA_MD:
            return reputacao_texto_md("Exige 3 corações e 60 de confiança.", "Requires 3 hearts and 60 trust.")
        return ""

    def md_morador_convite_contexto_md(npc):
        if npc in MD_MORADORES_MERCADO_MD:
            tela = "md_mira_loja_menu_global" if npc == "mira" else "md_loja_especializada_menu"
            return comodo_atual in MD_MORADORES_MERCADO_MD[npc] and bool(renpy.get_screen(tela))
        return npc in MD_HIGHBRIDGE_NPCS and comodo_atual == MD_HIGHBRIDGE_NPCS[npc]["local"] and bool(renpy.get_screen("md_highbridge_conversa"))

    def md_morador_convidar_md(npc):
        motivo = md_morador_convite_motivo_md(npc)
        if motivo:
            renpy.notify(motivo)
            return False
        if not md_morador_convite_contexto_md(npc):
            return False
        renpy.retain_after_load()
        md_moradores_recrutados_md.append(npc)
        renpy.hide_screen("md_convite_morador_md")
        renpy.notify(reputacao_texto_md("{} aceitou morar na mansão!", "{} accepted your invitation to live at the manor!").format(md_morador_nome_md(npc)))
        renpy.restart_interaction()
        return True

    def md_morador_perder_afinidade_md(npc):
        s = renpy.store
        total = max(0, min(500, 100 * md_morador_stat_md(npc, "coracoes") + md_morador_stat_md(npc, "afinidade")) - 10)
        c, a = divmod(total, 100)
        if npc in MD_HIGHBRIDGE_NPCS:
            s.md_highbridge_coracoes[npc], s.md_highbridge_afinidade[npc] = c, a
        elif npc in ("silas", "vespera") or npc in MD_MORADORES_MERCADO_MD or npc in MD_MONSTRAS_MD:
            setattr(s, npc + "_coracoes", c)
            setattr(s, npc + "_afinidade", a)

    def md_morador_interacao_disponivel_md(npc, tipo):
        if not (md_vespera_contexto_md() if npc == "vespera" else md_morador_no_quarto_md(npc)):
            return False
        tabela = md_highbridge_interacoes if npc in MD_HIGHBRIDGE_NPCS else romance_interacoes_diarias
        return tabela.get((npc, tipo), -1) != dia_atual

    def md_morador_social_md(npc, tipo, item_id=None):
        if not md_morador_interacao_disponivel_md(npc, tipo):
            return
        if npc in MD_MONSTRAS_MD:
            md_monstra_social_md(npc, tipo, item_id)
        elif npc == "vespera":
            md_vespera_social_md(tipo, item_id)
        elif npc in MD_HIGHBRIDGE_NPCS:
            md_highbridge_social(npc, tipo, item_id)
        elif npc == "mira":
            mira_interacao_loja_md(tipo, item_id)
        elif npc in MD_MORADORES_MERCADO_MD:
            md_loja_social_interagir(npc, tipo, item_id)

    def md_morador_sair_md(npc):
        if npc in MD_MONSTRAS_MD:
            return md_monstra_sair_md(npc)
        if npc not in md_moradores_recrutados_md or comodo_atual != "corredor_superior":
            return False
        renpy.retain_after_load()
        md_moradores_recrutados_md.remove(npc)
        if renpy.store.quarto_hospede_atual_md == npc:
            renpy.store.quarto_hospede_atual_md = "silas"
        renpy.hide_screen("md_confirmar_saida_morador_md")
        renpy.notify(reputacao_texto_md("{} voltou a morar na cidade.", "{} moved back to town.").format(md_morador_nome_md(npc)))
        renpy.restart_interaction()
        return True

screen md_convite_morador_md(npc):
    modal True
    zorder 290
    add Solid("#000000BB")
    frame:
        align (0.5, 0.5)
        xsize 920
        padding (40, 35)
        background Solid("#251018F5")
        vbox:
            spacing 20
            text reputacao_texto_md("CONVIDAR PARA MORAR", "INVITE TO LIVE AT THE MANOR") size 36 color "#E9C477"
            text md_morador_nome_md(npc) size 30 color "#FFF0D0"
            text reputacao_texto_md("Corações: {}/5 | Confiança: {}/100", "Hearts: {}/5 | Trust: {}/100").format(md_morador_stat_md(npc, "coracoes"), md_morador_stat_md(npc, "confianca")) size 25
            text reputacao_texto_md("Vagas livres: {} | Alimentação adicional: {} ouro/dia", "Free slots: {} | Additional food: {} gold/day").format(md_hospedes_vagas_md(), md_alimentacao_por_morador_md()) size 23
            text reputacao_texto_md("O convite é voluntário. O personagem mantém suas atividades na cidade e retorna aos aposentos às 19:10.", "The invitation is voluntary. The character keeps their activities in town and returns to their room at 19:10.") size 23 xmaximum 820
            $ motivo = md_morador_convite_motivo_md(npc)
            if motivo:
                text motivo size 23 color "#FF9D8B"
            else:
                text reputacao_texto_md("Aceito seu convite. Gostaria de ter um quarto na mansão.", "I accept your invitation. I would like a room at the manor.") size 24 color "#92D28C"
            textbutton reputacao_texto_md("Confirmar convite", "Confirm invitation"):
                sensitive not motivo
                action Function(md_morador_convidar_md, npc)
            textbutton reputacao_texto_md("Voltar", "Back"):
                action Hide("md_convite_morador_md")
    key "K_ESCAPE" action Hide("md_convite_morador_md")

screen md_confirmar_saida_morador_md(npc):
    modal True
    zorder 290
    add Solid("#000000BB")
    frame:
        align (0.5, 0.5)
        xsize 840
        padding (35, 30)
        background Solid("#251018F5")
        vbox:
            spacing 20
            text reputacao_texto_md("ENCERRAR HOSPEDAGEM", "END RESIDENCY") size 34 color "#E9C477"
            text reputacao_texto_md("{} pode voltar a morar na cidade. A relação será preservada. Deseja confirmar?", "{} can move back to town. Your relationship will be preserved. Confirm?").format(md_morador_nome_md(npc)) size 25
            textbutton reputacao_texto_md("Confirmar", "Confirm"):
                action Function(md_morador_sair_md, npc)
            textbutton reputacao_texto_md("Cancelar", "Cancel"):
                action Hide("md_confirmar_saida_morador_md")
    key "K_ESCAPE" action Hide("md_confirmar_saida_morador_md")

screen md_botao_convite_morador_md(npc):
    if md_morador_elegivel_md(npc):
        if npc not in md_moradores_ids_md():
            textbutton reputacao_texto_md("Convidar para morar", "Invite to live at the manor"):
                xpos 1370
                ypos 613
                xsize 450
                text_size 25
                background Solid("#48202B")
                hover_background Solid("#713344")
                action Show("md_convite_morador_md", npc=npc)
        else:
            text reputacao_texto_md("Morador da mansão", "Manor resident"):
                xpos 1370
                ypos 630
                size 24
                color "#92D28C"

screen md_conversa_morador_md(npc, em_master=False):
    default fala_monstra = md_monstra_fala_md(npc) if npc in MD_MONSTRAS_MD else ""
    modal True
    zorder 240
    $ monstra = npc in MD_MONSTRAS_MD
    $ largura_sair = 186 if monstra else 180
    if em_master:
        on "hide" action Function(md_morador_encerrar_visita_md, npc)
        on "replaced" action Function(md_morador_encerrar_visita_md, npc)
    if (md_vespera_contexto_md() if npc == "vespera" else md_morador_no_quarto_md(npc)):
        # Keep the resident sprite on the master layer at its original brightness.
        frame:
            xpos 650
            if npc == "vespera" and comodo_atual == "subsolo":
                style "md_vespera_painel_md"
            else:
                ypos 690
                xsize 1170
                padding ((45, 42, 45, 84) if monstra else (30, 24))
                background Frame("images/menu_conversa/fundo_menu.png", 85, 80)
            vbox:
                spacing 18
                text md_morador_nome_md(npc):
                    size 36
                    color "#E9C477"
                    xoffset (19 if monstra else 0)
                if monstra:
                    text fala_monstra size 26 xoffset 19 xmaximum 1042
                elif npc == "vespera":
                    text reputacao_texto_md("Em que posso ajudar, Alaric?", "How can I help, Alaric?") size 26
                elif em_master:
                    text reputacao_texto_md("Obrigada pelo convite. Podemos conversar um pouco.", "Thank you for inviting me. We can talk for a while.") size 26
                else:
                    text reputacao_texto_md("É bom voltar para casa.", "It is good to be home.") size 26
                if not monstra:
                    text reputacao_texto_md("Corações: {}/5 | Afinidade: {}/100 | Confiança: {}/100", "Hearts: {}/5 | Affinity: {}/100 | Trust: {}/100").format(md_morador_stat_md(npc, "coracoes"), md_morador_stat_md(npc, "afinidade"), md_morador_stat_md(npc, "confianca")) size 23
                frame:
                    background (md_fundo_barra_conversa_md() if monstra else None)
                    padding (0, 0)
                    if monstra:
                        xysize (1080, 76)

                    hbox:
                        align ((0.5, 0.5) if monstra else (0.0, 0.0))
                        spacing (18 if monstra else 14)
                        if monstra:
                            imagebutton:
                                idle md_botao_quarto_arte_md("cena", "SCENE")
                                hover md_botao_quarto_arte_md("cena", "SCENE", 0.14)
                                alt reputacao_texto_md("Cena", "Scene")
                                action Show("md_cenas_narrativas_menu", personagem_id=npc, nome_personagem=md_monstra_nome_md(npc), tipo="monstros")
                        else:
                            imagebutton:
                                idle md_botao_conversa_arte_md("conversar", 170)
                                hover md_botao_conversa_arte_md("conversar", 170, 0.14)
                                insensitive md_botao_conversa_arte_md("conversar", 170, -0.30)
                                sensitive md_morador_interacao_disponivel_md(npc, "conversar")
                                action Function(md_morador_social_md, npc, "conversar")
                            imagebutton:
                                idle md_botao_conversa_arte_md("flertar", 155)
                                hover md_botao_conversa_arte_md("flertar", 155, 0.14)
                                insensitive md_botao_conversa_arte_md("flertar", 155, -0.30)
                                sensitive md_morador_interacao_disponivel_md(npc, "flertar")
                                action Function(md_morador_social_md, npc, "flertar")
                            imagebutton:
                                idle md_botao_conversa_arte_md("presentear", 180)
                                hover md_botao_conversa_arte_md("presentear", 180, 0.14)
                                insensitive md_botao_conversa_arte_md("presentear", 180, -0.30)
                                sensitive md_morador_interacao_disponivel_md(npc, "presentear")
                                action Show("md_presentes_morador_md", npc=npc)
                            if npc == "vespera":
                                imagebutton:
                                    idle md_botao_conversa_arte_md("eventos", 170)
                                    hover md_botao_conversa_arte_md("eventos", 170, 0.14)
                                    insensitive md_botao_conversa_arte_md("eventos", 170, -0.30)
                                    action Show("md_eventos_coracoes_md", npc=npc)
                            use md_botao_acoes_npc_md(npc)
                        imagebutton:
                            idle md_botao_conversa_arte_md("sair", largura_sair)
                            hover md_botao_conversa_arte_md("sair", largura_sair, 0.14)
                            insensitive md_botao_conversa_arte_md("sair", largura_sair, -0.30)
                            action [Hide("md_conversa_morador_md"), Function(md_morador_encerrar_visita_md, npc)]
    else:
        timer 0.01 action [Hide("md_conversa_morador_md"), Function(md_morador_encerrar_visita_md, npc)]
    key "K_ESCAPE" action [Hide("md_conversa_morador_md"), Function(md_morador_encerrar_visita_md, npc)]

screen md_presentes_morador_md(npc):
    modal True
    zorder 270
    if (md_vespera_contexto_md() if npc == "vespera" else md_morador_no_quarto_md(npc)):
        add Solid("#000000BB")
        frame:
            align (0.5, 0.5)
            xsize 760
            padding (35, 30)
            background Solid("#251018F5")
            vbox:
                spacing 18
                text reputacao_texto_md("Presentear {}", "Give a gift to {}").format(md_morador_nome_md(npc)) size 32 color "#E9C477"
                for item_id in ("rosa", "chocolate", "buque_flores"):
                    if item_id in ITENS_INVENTARIO:
                        textbutton "{} ({})".format(__(ITENS_INVENTARIO[item_id]["nome"]), inventario_quantidades.get(item_id, 0)):
                            sensitive inventario_quantidades.get(item_id, 0) > 0 and md_morador_interacao_disponivel_md(npc, "presentear")
                            action [Function(md_morador_social_md, npc, "presentear", item_id), Hide("md_presentes_morador_md")]
                textbutton reputacao_texto_md("Voltar", "Back"):
                    action Hide("md_presentes_morador_md")
    else:
        timer 0.01 action Hide("md_presentes_morador_md")
    key "K_ESCAPE" action Hide("md_presentes_morador_md")

screen md_morador_quarto_hotspot_md():
    if comodo_atual == "hospedes" and quarto_hospede_atual_md in md_moradores_ids_md() and quarto_hospede_atual_md != "silas":
        $ npc = quarto_hospede_atual_md
        if md_morador_no_quarto_md(npc):
            $ sx, sy, sw, sh = MD_MORADOR_POSICAO_MD
            if md_morador_sprite_md(npc):
                button:
                    xpos sx
                    ypos sy
                    xysize (sw, sh)
                    background None
                    hover_background None
                    action Show("md_conversa_morador_md", npc=npc)
                    tooltip reputacao_texto_md("Conversar com {}", "Talk to {}").format(md_morador_nome_md(npc))
            else:
                textbutton reputacao_texto_md("Conversar com {}", "Talk to {}").format(md_morador_nome_md(npc)):
                    xpos 1090
                    ypos 710
                    xsize 440
                    text_size 28
                    background Solid("#48202B")
                    hover_background Solid("#713344")
                    action Show("md_conversa_morador_md", npc=npc)
        else:
            text (reputacao_texto_md("Vespera está de serviço no subsolo.", "Vespera is on duty in the basement.") if npc == "vespera" else reputacao_texto_md("{} está na cidade. Retorna às 19:10.", "{} is in town. Returns at 19:10.").format(md_morador_nome_md(npc))):
                xalign 0.5
                ypos 710
                size 26
                color "#F4D9A0"
                outlines [(2, "#220A12", 0, 0)]
