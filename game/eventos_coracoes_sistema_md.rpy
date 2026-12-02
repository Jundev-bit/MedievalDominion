# -*- coding: utf-8 -*-
# Eventos de coracao por personagem: 8 NPCs, 5 cenas cada.
# Mantem os eventos concluidos no dicionario legado dos saves.
init 3 python:
    MD_EVENTOS_NPCS_MD = ("silas", "sasha", "thokash", "laura", "valeria", "freya", "lyra", "mira", "vespera")
    MD_EVENTOS_NOMES_MD = {
        "silas": "Silas Kaede", "sasha": "Sasha", "thokash": "Thokash",
        "laura": "Laura", "valeria": "Valeria", "freya": "Freya",
        "lyra": "Lyra", "mira": "Mira", "vespera": "Vespera",
    }

    def md_eventos_coracoes_atual_md(npc):
        s = renpy.store
        if npc in ("laura", "sasha", "thokash", "valeria"):
            return max(0, min(5, int(s.md_highbridge_coracoes.get(npc, 0))))
        return max(0, min(5, int(getattr(s, npc + "_coracoes", 0))))

    def md_eventos_afinidade_md(npc):
        s = renpy.store
        if npc in ("laura", "sasha", "thokash", "valeria"):
            return int(s.md_highbridge_afinidade.get(npc, 0))
        return int(getattr(s, npc + "_afinidade", 0))

    def md_eventos_conhecida_md(npc):
        s = renpy.store
        if npc in ("laura", "sasha", "thokash", "valeria"):
            return bool(s.md_highbridge_conhecidas.get(npc, False))
        return bool(getattr(s, npc + "_conhecida", False))

    def md_eventos_fala_md(npc, tipo="saudacao"):
        indice = md_eventos_coracoes_atual_md(npc)
        tabelas = {
            "saudacao": MD_EVENTOS_SAUDACOES_MD,
            "conversar": MD_EVENTOS_CONVERSAS_MD,
            "flertar": MD_EVENTOS_FLERTES_MD,
        }
        falas = tabelas.get(tipo, {}).get(npc)
        if not falas:
            return ""
        return falas[min(indice, len(falas) - 1)]

    def md_eventos_id_md(npc, nivel):
        return "{}_evento_{}".format(npc, nivel)

    def md_eventos_feito_md(npc, nivel):
        return bool(renpy.store.eventos_relacionamento_concluidos_md.get(
            md_eventos_id_md(npc, nivel), False
        ))

    def md_eventos_disponivel_md(npc, nivel):
        if npc in MD_MONSTRAS_MD and (npc not in md_monstros_moradoras_md or not md_morador_no_quarto_md(npc)):
            return False
        if npc not in MD_EVENTOS_NPCS_MD or not 1 <= nivel <= 5:
            return False
        if not md_eventos_conhecida_md(npc) or md_eventos_feito_md(npc, nivel):
            return False
        atual = md_eventos_coracoes_atual_md(npc)
        if nivel <= atual:
            # Saves antigos: eventos ainda nao vistos podem ser assistidos.
            return True
        if npc == "silas":
            # A quest original de Silas continua responsavel por dar coracoes.
            return False
        return nivel == atual + 1 and md_eventos_afinidade_md(npc) >= 100

    def md_eventos_concluir_md(npc, nivel):
        """Verifica novamente o requisito para evitar progresso duplicado."""
        if not md_eventos_disponivel_md(npc, nivel):
            return False
        s = renpy.store
        renpy.retain_after_load()
        atual = md_eventos_coracoes_atual_md(npc)
        if nivel == atual + 1 and npc != "silas":
            if npc in ("laura", "sasha", "thokash", "valeria"):
                s.md_highbridge_coracoes[npc] = min(5, atual + 1)
                s.md_highbridge_afinidade[npc] = 0
            else:
                setattr(s, npc + "_coracoes", min(5, atual + 1))
                setattr(s, npc + "_afinidade", 0)
        s.eventos_relacionamento_concluidos_md[md_eventos_id_md(npc, nivel)] = True
        if npc in ("laura", "sasha", "thokash", "valeria"):
            s.md_highbridge_confianca[npc] = min(100, s.md_highbridge_confianca.get(npc, 0) + 5)
        else:
            atributo = npc + "_confianca"
            setattr(s, atributo, min(100, int(getattr(s, atributo, 0)) + 5))
        # Atualiza a saudacao da conversa que permaneceu aberta atras
        # do evento, sem precisar trocar de local ou fechar o menu.
        tela = ("conversa_silas" if npc == "silas" else
                "md_highbridge_conversa" if npc in ("laura", "sasha", "thokash", "valeria") else
                "md_mira_loja_menu_global" if npc == "mira" else
                "md_loja_especializada_menu")
        if npc != "vespera" and npc not in MD_MONSTRAS_MD and renpy.get_screen(tela):
            renpy.set_screen_variable(
                "fala", md_eventos_fala_md(npc, "saudacao"), screen=tela
            )
        renpy.notify("Evento de {} concluido: coracao {}! +5 confianca.".format(
            MD_EVENTOS_NOMES_MD[npc], nivel
        ))
        renpy.restart_interaction()
        return True


screen md_eventos_coracoes_md(npc):
    modal True
    zorder 290
    default nivel_aberto = 0
    default fala_indice = 0

    $ roteiros = md_monstra_eventos_md(npc) if npc in MD_MONSTRAS_MD else MD_EVENTOS_CORACOES_MD.get(npc, [])
    $ coracoes = md_eventos_coracoes_atual_md(npc)
    $ afinidade = md_eventos_afinidade_md(npc)
    add Solid("#000000D0")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1120
        ysize 880
        padding (36, 30)
        background Solid("#251018F7")
        vbox:
            spacing 18
            text __("EVENTOS DE CORACAO - {}").format(MD_EVENTOS_NOMES_MD.get(npc, npc)):
                size 36
                xalign 0.5
                color "#E9C477"
            text __("Coracoes: {}/5 | Afinidade: {}/100").format(coracoes, afinidade):
                size 24
                color "#F4D9A0"
            if nivel_aberto == 0:
                text __("Escolha um evento para acompanhar a historia deste personagem."):
                    size 23
                    color "#F1E8D8"
                for indice, entrada in enumerate(roteiros):
                    $ nivel = indice + 1
                    $ liberado = md_eventos_disponivel_md(npc, nivel)
                    $ concluido = md_eventos_feito_md(npc, nivel)
                    frame:
                        xsize 1030
                        background Solid("#432630DE")
                        padding (13, 9)
                        hbox:
                            spacing 12
                            text "♥ {}".format(nivel):
                                size 26
                                color "#E9C477"
                                xsize 74
                            vbox:
                                xsize 680
                                text __(entrada[0]) size 24 color "#FFFFFF"
                                text (
                                    __("Concluido") if concluido else
                                    __("Disponivel") if liberado else
                                    __("Complete a quest de Silas para obter {} coracao(oes)").format(nivel) if npc == "silas" else
                                    __("Requer {} coracao(oes) ou 100 afinidade no proximo nivel").format(nivel)
                                ):
                                    size 18
                                    color ("#92D28C" if concluido else "#F1D296")
                            textbutton __("Iniciar"):
                                text_size 22
                                sensitive liberado
                                action [SetScreenVariable("nivel_aberto", nivel),
                                        SetScreenVariable("fala_indice", 0)]
            else:
                $ entrada = roteiros[nivel_aberto - 1]
                $ falas = entrada[1]
                text __("CORACAO {} - {}").format(nivel_aberto, __(entrada[0])):
                    size 28
                    color "#E9C477"
                frame:
                    xsize 1030
                    ysize 430
                    background Solid("#37252EF2")
                    padding (26, 30)
                    vbox:
                        spacing 24
                        text __("Dialogo {}/{}").format(min(fala_indice + 1, len(falas)), len(falas)):
                            size 20
                            color "#E9C477"
                        if fala_indice < len(falas):
                            $ pessoa_fala, fala_texto = falas[fala_indice]
                            text __(pessoa_fala) size 28 color "#F1D296"
                            text __(fala_texto):
                                size 28
                                color "#FFFFFF"
                                xmaximum 940
                        else:
                            text __("Fim do evento. Conclua para registrar o progresso."):
                                size 27
                                color "#92D28C"
                if fala_indice < len(falas):
                    textbutton __("Continuar"):
                        text_size 27
                        xalign 0.5
                        action SetScreenVariable("fala_indice", fala_indice + 1)
                else:
                    textbutton __("Concluir evento"):
                        text_size 27
                        xalign 0.5
                        sensitive md_eventos_disponivel_md(npc, nivel_aberto)
                        action [Function(md_eventos_concluir_md, npc, nivel_aberto),
                                SetScreenVariable("nivel_aberto", 0),
                                SetScreenVariable("fala_indice", 0)]
            textbutton __("Voltar"):
                xalign 0.5
                text_size 24
                action If(nivel_aberto, [
                    SetScreenVariable("nivel_aberto", 0),
                    SetScreenVariable("fala_indice", 0)
                ], Hide("md_eventos_coracoes_md"))
    key "K_ESCAPE" action If(nivel_aberto, [
        SetScreenVariable("nivel_aberto", 0),
        SetScreenVariable("fala_indice", 0)
    ], Hide("md_eventos_coracoes_md"))
