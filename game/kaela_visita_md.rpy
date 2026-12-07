# -*- coding: utf-8 -*-
# MEDIEVAL DOMINION - VISITA MENSAL DE KAELA
# A cobranca acontece no salao nos dias 30, 60, 90...,
# antes do fechamento da mensalidade pelo sistema de divida.
# Nenhuma logica de juros ou de saldo e duplicada aqui.

default md_kaela_visita_ciclo_md = 0
default md_kaela_bonus_ciclo_md = 0
default md_kaela_visita_estado_md = ""
default md_kaela_visita_fim_md = 0

init python:
    MD_KAELA_PAGAMENTO_AFINIDADE_MD = 5
    MD_KAELA_PAGAMENTO_CONFIANCA_MD = 5
    MD_KAELA_ANTECIPADO_AFINIDADE_MD = 5
    MD_KAELA_ANTECIPADO_CONFIANCA_MD = 5
    MD_KAELA_RECUSA_AFINIDADE_MD = -5
    MD_KAELA_RECUSA_CONFIANCA_MD = -5
    MD_KAELA_VISITA_DURACAO_MD = 60

    def md_kaela_ciclo_md():
        """Ciclo 1: dias 1-30; ciclo 2: dias 31-60, etc."""
        return max(1, (int(renpy.store.dia_atual) - 1) // 30 + 1)

    def md_kaela_instante_md():
        s = renpy.store
        return int(s.dia_atual) * 1440 + int(s.hora_atual) * 60 + int(s.minuto_atual)

    def md_kaela_relacao_md(afinidade, confianca):
        s = renpy.store
        renpy.retain_after_load()
        antes_a = int(s.kaela_afinidade)
        antes_c = int(s.kaela_confianca)
        s.kaela_afinidade = max(0, min(100, antes_a + int(afinidade)))
        s.kaela_confianca = max(0, min(100, antes_c + int(confianca)))
        s.kaela_conhecida = True
        return (s.kaela_afinidade - antes_a, s.kaela_confianca - antes_c)

    def md_kaela_pagamento_antecipado_md():
        """Executada somente depois de um pagamento realmente aceito."""
        s = renpy.store
        ciclo = md_kaela_ciclo_md()
        # Inclui pagamentos no dia 30 ANTES de Kaela aparecer no salao.
        if (int(s.dia_atual) > ciclo * 30
                or s.md_kaela_visita_ciclo_md == ciclo
                or s.md_kaela_bonus_ciclo_md == ciclo
                or divida_falta_pagar_md() > 0):
            return False

        renpy.retain_after_load()
        s.md_kaela_bonus_ciclo_md = ciclo
        ganho_a, ganho_c = md_kaela_relacao_md(
            MD_KAELA_ANTECIPADO_AFINIDADE_MD,
            MD_KAELA_ANTECIPADO_CONFIANCA_MD
        )
        renpy.notify(__("Kaela reconheceu o pagamento antecipado! Afinidade +{} | Confiança +{}.").format(ganho_a, ganho_c))
        return True

    def md_kaela_presente_md():
        s = renpy.store
        return (
            s.comodo_atual == "salao"
            and int(s.dia_atual) >= 30
            and int(s.dia_atual) % 30 == 0
            and s.md_kaela_visita_ciclo_md == md_kaela_ciclo_md()
            and s.md_kaela_visita_estado_md == "presente"
            and md_kaela_instante_md() < s.md_kaela_visita_fim_md
        )

    def md_kaela_cobranca_valida_md():
        s = renpy.store
        return (s.comodo_atual == "salao"
                and int(s.dia_atual) >= 30
                and int(s.dia_atual) % 30 == 0
                and s.md_kaela_visita_ciclo_md == md_kaela_ciclo_md()
                and s.md_kaela_visita_estado_md == "cobrando")

    def md_kaela_visivel_md():
        return md_kaela_cobranca_valida_md() or md_kaela_presente_md()

    def md_kaela_normalizar_visita_md():
        # Pure load cleanup: no new visits, payment, rewards or time changes.
        s = renpy.store
        if s.md_kaela_visita_estado_md in ("presente", "cobrando"):
            dia_valido = (int(s.dia_atual) >= 30
                          and int(s.dia_atual) % 30 == 0
                          and s.md_kaela_visita_ciclo_md == md_kaela_ciclo_md())
            expirou = (s.md_kaela_visita_estado_md == "presente"
                       and md_kaela_instante_md() >= s.md_kaela_visita_fim_md)
            if not dia_valido or expirou:
                renpy.retain_after_load()
                s.md_kaela_visita_estado_md = "encerrada"
                s.md_kaela_visita_fim_md = 0
        if not md_kaela_cobranca_valida_md():
            renpy.hide_screen("md_kaela_cobranca_md")
        if not md_kaela_presente_md():
            renpy.hide_screen("md_kaela_conversa_md")
            renpy.hide_screen("md_kaela_presentes_md")

    def md_kaela_verificar_visita_md():
        """Inicia a cobranca uma unica vez ao entrar no salao no dia 30."""
        s = renpy.store
        md_kaela_normalizar_visita_md()

        if s.comodo_atual != "salao" or int(s.dia_atual) < 30 or int(s.dia_atual) % 30 != 0:
            return

        ciclo = md_kaela_ciclo_md()
        if s.md_kaela_visita_ciclo_md == ciclo:
            if (s.md_kaela_visita_estado_md == "cobrando"
                    and not renpy.get_screen("md_kaela_cobranca_md")):
                renpy.show_screen("md_kaela_cobranca_md")
            return

        # Depois de quitada toda a divida, nao existem novos meses.
        # Se foi quitada antes desta visita, Kaela vem agradecer uma vez.
        if s.divida_saldo_md <= 0 and s.md_kaela_bonus_ciclo_md != ciclo:
            return

        renpy.retain_after_load()
        s.md_kaela_visita_ciclo_md = ciclo
        s.md_kaela_visita_estado_md = "cobrando"
        s.md_kaela_visita_fim_md = 0
        s.kaela_conhecida = True
        renpy.show_screen("md_kaela_cobranca_md")

    def md_kaela_encerrar_cobranca_md(pagou):
        s = renpy.store
        if (s.md_kaela_visita_estado_md != "cobrando"
                or s.md_kaela_visita_ciclo_md != md_kaela_ciclo_md()
                or s.comodo_atual != "salao"):
            return False

        if pagou:
            falta = divida_falta_pagar_md()
            if falta > 0 and not divida_pagar_md(falta):
                return False
            ganhos = md_kaela_relacao_md(
                MD_KAELA_PAGAMENTO_AFINIDADE_MD,
                MD_KAELA_PAGAMENTO_CONFIANCA_MD
            )
            renpy.retain_after_load()
            s.md_kaela_visita_estado_md = "presente"
            s.md_kaela_visita_fim_md = md_kaela_instante_md() + MD_KAELA_VISITA_DURACAO_MD
            renpy.hide_screen("md_kaela_cobranca_md")
            renpy.show_screen("md_kaela_conversa_md")
            renpy.notify(__("Kaela agradeceu! Afinidade +{} | Confiança +{}.").format(*ganhos))
        else:
            ganhos = md_kaela_relacao_md(
                MD_KAELA_RECUSA_AFINIDADE_MD,
                MD_KAELA_RECUSA_CONFIANCA_MD
            )
            renpy.retain_after_load()
            s.md_kaela_visita_estado_md = "recusada"
            s.md_kaela_visita_fim_md = 0
            renpy.hide_screen("md_kaela_cobranca_md")
            renpy.notify(__("Kaela foi embora. Afinidade {} | Confiança {}.").format(*ganhos))

        renpy.restart_interaction()
        return True

    def md_kaela_social_md(tipo, item_id=None):
        s = renpy.store
        if not md_kaela_presente_md():
            return False

        chave = ("kaela", tipo)
        if s.romance_interacoes_diarias.get(chave, -1) == s.dia_atual:
            mensagem = "Voce ja realizou esta interacao hoje."
        elif tipo == "flertar" and s.kaela_afinidade + 100 * s.kaela_coracoes < 30:
            mensagem = "Conquiste 30 de afinidade antes de flertar com Kaela."
        elif tipo == "presentear" and (
                item_id not in ("rosa", "chocolate", "buque_flores")
                or s.inventario_quantidades.get(item_id, 0) < 1):
            mensagem = "Voce nao possui esse presente."
        elif tipo == "presentear" and not remover_item(item_id, 1):
            mensagem = "Nao foi possivel entregar o presente."
        elif tipo not in ("conversar", "flertar", "presentear"):
            return False
        else:
            premio = {
                "conversar": (md_bonus_conversa_salao_md("kaela", 2), 1) if tipo == "conversar" else (2, 1),
                "flertar": (5, 2),
                "presentear": (
                    PRESENTES_SILAS[item_id]["afinidade"],
                    PRESENTES_SILAS[item_id]["confianca"]
                ) if item_id in PRESENTES_SILAS else (0, 0),
            }[tipo]
            ganhos = md_kaela_relacao_md(*premio)
            s.romance_interacoes_diarias[chave] = s.dia_atual
            falas = {
                "conversar": "Kaela fala sobre os deveres do Sindicato.",
                "flertar": "Kaela aceita o elogio com um sorriso discreto.",
                "presentear": "Kaela recebe o presente e agradece.",
            }
            mensagem = __("{} Afinidade +{} | Confiança +{}.").format(__(falas[tipo]), *ganhos)

        if renpy.get_screen("md_kaela_conversa_md"):
            renpy.set_screen_variable("fala", __(mensagem), screen="md_kaela_conversa_md")
        renpy.notify(__(mensagem))
        renpy.restart_interaction()
        return True


screen md_kaela_cobranca_md():
    modal True
    zorder 300
    if not md_kaela_cobranca_valida_md():
        timer 0.01 action Hide("md_kaela_cobranca_md")
    else:
        add Solid("#000000BB")
        if renpy.loadable("images/npcs/kaela_fullbody.png"):
            add Transform("images/npcs/kaela_fullbody.png", xysize=(540, 760), fit="contain") xpos 80 ypos 220

        frame:
            xpos 620
            ypos 580
            xsize 1190
            padding (34, 28)
            background Solid("#251018F2")
            vbox:
                spacing 18
                text "Kaela Thul" size 38 color "#E9C477"
                if divida_falta_pagar_md() > 0:
                    text __("Alaric, vim cobrar a taxa deste mes da divida Valerius. O vencimento esta proximo.") size 27
                    text __("Faltam {} moedas de ouro para cumprir a mensalidade.").format(formatar_ouro(divida_falta_pagar_md())) size 25 color "#F1E8D8"
                    hbox:
                        spacing 24
                        textbutton __("Pagar taxa"):
                            text_size 27
                            sensitive ouro >= divida_falta_pagar_md()
                            action Function(md_kaela_encerrar_cobranca_md, True)
                        textbutton __("Recusar pagamento"):
                            text_size 27
                            action Function(md_kaela_encerrar_cobranca_md, False)
                else:
                    text __("Alaric, vejo que voce ja pagou a mensalidade. O Sindicato reconhece sua pontualidade.") size 27
                    textbutton __("Confirmar pagamento"):
                        text_size 28
                        action Function(md_kaela_encerrar_cobranca_md, True)
        key "K_ESCAPE" action NullAction()
        key "game_menu" action NullAction()


screen md_kaela_conversa_md():
    modal True
    zorder 260
    default fala = "A mensalidade esta em ordem, Alaric. Posso ficar um pouco antes de partir."
    if not md_kaela_presente_md():
        timer 0.01 action Hide("md_kaela_conversa_md")
    else:
        add Solid("#0000008C")
        if renpy.loadable("images/npcs/kaela_fullbody.png"):
            add Transform("images/npcs/kaela_fullbody.png", xysize=(540, 760), fit="contain") xpos 80 ypos 220

        frame:
            xpos 620
            ypos 650
            xsize 1190
            padding (34, 24)
            background Frame("images/menu_conversa/fundo_menu.png", 85, 80)
            vbox:
                spacing 18
                text "Kaela Thul" size 37 color "#E9C477"
                text __(fala) size 26 color "#FFFFFF"
                text __("Afinidade: {} | Confiança: {}").format(kaela_afinidade, kaela_confianca) size 23 color "#E9C477"
                text __("Kaela permanece por mais {} minuto(s) no salao.").format(max(0, md_kaela_visita_fim_md - md_kaela_instante_md())) size 20 color "#D9C7AD"
                hbox:
                    spacing 14
                    imagebutton:
                        idle md_botao_conversa_arte_md("conversar", 170)
                        hover md_botao_conversa_arte_md("conversar", 170, 0.14)
                        insensitive md_botao_conversa_arte_md("conversar", 170, -0.30)
                        action Function(md_kaela_social_md, "conversar")
                    imagebutton:
                        idle md_botao_conversa_arte_md("flertar", 155)
                        hover md_botao_conversa_arte_md("flertar", 155, 0.14)
                        insensitive md_botao_conversa_arte_md("flertar", 155, -0.30)
                        action Function(md_kaela_social_md, "flertar")
                    imagebutton:
                        idle md_botao_conversa_arte_md("presentear", 180)
                        hover md_botao_conversa_arte_md("presentear", 180, 0.14)
                        insensitive md_botao_conversa_arte_md("presentear", 180, -0.30)
                        action [Hide("md_kaela_conversa_md"), Show("md_kaela_presentes_md")]
                    imagebutton:
                        idle md_botao_conversa_arte_md("eventos", 170)
                        hover md_botao_conversa_arte_md("eventos", 170, 0.14)
                        insensitive md_botao_conversa_arte_md("eventos", 170, -0.30)
                        action Show("md_eventos_coracoes_md", npc="kaela")
                    use md_botao_acoes_npc_md("kaela")
                    imagebutton:
                        idle md_botao_conversa_arte_md("sair", 180)
                        hover md_botao_conversa_arte_md("sair", 180, 0.14)
                        insensitive md_botao_conversa_arte_md("sair", 180, -0.30)
                        action Hide("md_kaela_conversa_md")
        key "K_ESCAPE" action Hide("md_kaela_conversa_md")


screen md_kaela_presentes_md():
    modal True
    zorder 270
    if not md_kaela_presente_md():
        timer 0.01 action Hide("md_kaela_presentes_md")
    else:
        add Solid("#000000BB")
        frame:
            xalign 0.5
            yalign 0.5
            xsize 800
            padding (34, 28)
            background Solid("#251018F3")
            vbox:
                spacing 18
                text __("Presentear Kaela") size 38 color "#E9C477"
                for item_id in ("rosa", "chocolate", "buque_flores"):
                    if item_id in ITENS_INVENTARIO:
                        textbutton __("{} (Possui: {})").format(__(ITENS_INVENTARIO[item_id]["nome"]), inventario_quantidades.get(item_id, 0)):
                            sensitive inventario_quantidades.get(item_id, 0) > 0
                            action [
                                Function(md_kaela_social_md, "presentear", item_id),
                                Hide("md_kaela_presentes_md"),
                                Show("md_kaela_conversa_md")
                            ]
                textbutton __("Voltar"):
                    action [Hide("md_kaela_presentes_md"), Show("md_kaela_conversa_md")]
        key "K_ESCAPE" action [Hide("md_kaela_presentes_md"), Show("md_kaela_conversa_md")]
