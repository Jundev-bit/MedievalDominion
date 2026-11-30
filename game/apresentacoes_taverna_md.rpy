# -*- coding: utf-8 -*-
# Voluntary, individually agreed one-day performances by free tavern NPCs.
default md_taverna_artistas_md = {}
default md_taverna_apresentacoes_md = {}

init python:
    MD_TAVERNA_ARTISTAS_INICIAIS_MD = {
        "laura": {"dance": 20, "singer": 30},
        "sasha": {"dance": 30, "singer": 15},
        "thokash": {"dance": 15, "singer": 25},
    }
    MD_TAVERNA_GANHO_HABILIDADE_MD = 5
    MD_TAVERNA_PARTE_MANSAO_MD = 50

    def md_taverna_agora_md():
        return dia_atual * 1440 + hora_atual * 60 + minuto_atual

    def md_taverna_habilidade_md(npc, tipo):
        inicial = MD_TAVERNA_ARTISTAS_INICIAIS_MD.get(npc, {}).get(tipo, 0)
        return max(0, min(100, int(md_taverna_artistas_md.get(npc, {}).get(tipo, inicial))))

    def md_taverna_popularidade_md(npc):
        return max(0, min(100, int(md_taverna_artistas_md.get(npc, {}).get("popularidade", 0))))

    def md_taverna_disponivel_md(npc):
        return npc in MD_TAVERNA_ARTISTAS_INICIAIS_MD and npc in md_moradores_recrutados_md

    def md_taverna_ocupado_md(npc):
        return npc in md_taverna_apresentacoes_md

    def md_taverna_aceita_md(npc):
        return (md_taverna_disponivel_md(npc)
                and md_morador_no_quarto_md(npc)
                and not md_taverna_ocupado_md(npc)
                and md_morador_stat_md(npc, "confianca") >= 60)

    def md_taverna_nome_tipo_md(tipo):
        return reputacao_texto_md("Dança", "Dance") if tipo == "dance" else reputacao_texto_md("Canto", "Singer")

    def md_taverna_total_md(npc, tipo):
        return 20 + 2 * md_taverna_habilidade_md(npc, tipo) + md_taverna_popularidade_md(npc) // 2

    def md_taverna_confirmar_md(npc, tipo):
        if tipo not in ("dance", "singer") or not md_taverna_aceita_md(npc):
            return False
        total = md_taverna_total_md(npc, tipo)
        renpy.retain_after_load()
        md_taverna_apresentacoes_md[npc] = {
            "tipo": tipo, "fim": md_taverna_agora_md() + 1440,
            "total": total, "parte": total * MD_TAVERNA_PARTE_MANSAO_MD // 100,
        }
        renpy.hide_screen("md_taverna_confirmacao_md")
        renpy.hide_screen("md_taverna_painel_md")
        renpy.hide_screen("md_conversa_morador_md")
        renpy.notify(reputacao_texto_md("{} aceitou a apresentação. Retorno em 24 horas.", "{} accepted the performance. Returns in 24 hours.").format(md_morador_nome_md(npc)))
        renpy.restart_interaction()
        return True

    def md_taverna_processar_md():
        agora = md_taverna_agora_md()
        for npc, evento in list(md_taverna_apresentacoes_md.items()):
            if npc not in MD_TAVERNA_ARTISTAS_INICIAIS_MD or npc not in md_moradores_recrutados_md:
                renpy.retain_after_load()
                md_taverna_apresentacoes_md.pop(npc, None)
                continue
            if int(evento["fim"]) > agora:
                continue
            tipo = evento["tipo"]
            renpy.retain_after_load()
            dados = md_taverna_artistas_md.setdefault(npc, {})
            antes = md_taverna_habilidade_md(npc, tipo)
            dados[tipo] = min(100, antes + MD_TAVERNA_GANHO_HABILIDADE_MD)
            dados["popularidade"] = min(100, md_taverna_popularidade_md(npc) + 1 + antes // 25)
            dados["receita_artista"] = int(dados.get("receita_artista", 0)) + evento["total"] - evento["parte"]
            dados["ultimo_total"] = evento["total"]
            dados["ultimo_repasse"] = evento["parte"]
            md_taverna_apresentacoes_md.pop(npc, None)
            ganhar_ouro(evento["parte"], "Tavern performance: " + md_morador_nome_md(npc), dia=evento["fim"] // 1440)

    def md_taverna_cancelar_md(npc):
        if md_taverna_ocupado_md(npc):
            renpy.retain_after_load()
            md_taverna_apresentacoes_md.pop(npc, None)

    def md_taverna_retorno_texto_md(npc):
        evento = md_taverna_apresentacoes_md.get(npc)
        if not evento:
            return ""
        dia, minutos = divmod(evento["fim"], 1440)
        h, m = divmod(minutos, 60)
        return "{} — {:02d}:{:02d}".format(calendario_data_texto_md(dia), h, m)

screen md_taverna_painel_md(npc):
    modal True
    zorder 280
    if md_taverna_disponivel_md(npc) and md_morador_no_quarto_md(npc):
        add Solid("#000000BB")
        frame:
            align (0.5, 0.5)
            xsize 1180
            padding (35, 28)
            background Solid("#251018F5")
            vbox:
                spacing 18
                text reputacao_texto_md("APRESENTAÇÕES NA TAVERNA — {}", "TAVERN PERFORMANCES — {}").format(md_morador_nome_md(npc)) size 34 color "#E9C477"
                text reputacao_texto_md("Popularidade: {}/100", "Popularity: {}/100").format(md_taverna_popularidade_md(npc)) size 25
                text reputacao_texto_md("Apresentação voluntária de 24 horas, sem taxa. A artista recebe metade; a mansão recebe metade pela organização.", "Voluntary 24-hour performance, no fee. The artist keeps half; the manor receives half for organizing.") size 23 xmaximum 1080
                for tipo in ("dance", "singer"):
                    $ valor = md_taverna_habilidade_md(npc, tipo)
                    $ total = md_taverna_total_md(npc, tipo)
                    $ parte = total * MD_TAVERNA_PARTE_MANSAO_MD // 100
                    frame:
                        xfill True
                        background Solid("#432630")
                        padding (18, 14)
                        vbox:
                            spacing 8
                            hbox:
                                spacing 20
                                text md_taverna_nome_tipo_md(tipo) size 27 color "#E9C477" xsize 180
                                bar value StaticValue(valor, 100) xysize (300, 24) yalign 0.5
                                text "{}/100".format(valor) size 24
                            text reputacao_texto_md("Renda total: {}g | Artista: {}g | Mansão: {}g", "Total: {}g | Artist: {}g | Manor: {}g").format(total, total-parte, parte) size 24
                            textbutton reputacao_texto_md("Convidar para apresentação", "Invite to perform"):
                                sensitive md_taverna_aceita_md(npc)
                                action Show("md_taverna_confirmacao_md", npc=npc, tipo=tipo)
                if not md_taverna_aceita_md(npc):
                    text reputacao_texto_md("A personagem não está disponível ou ainda não possui confiança suficiente (60).", "The character is unavailable or does not have sufficient trust (60).") size 22 color "#FF9D8B"
                if "ultimo_repasse" in md_taverna_artistas_md.get(npc, {}):
                    text reputacao_texto_md("Último repasse: {} ouro", "Last manor share: {} gold").format(md_taverna_artistas_md[npc]["ultimo_repasse"]) size 22 color "#92D28C"
                textbutton reputacao_texto_md("Voltar", "Back"):
                    xalign 0.5
                    action Hide("md_taverna_painel_md")
    else:
        timer 0.01 action Hide("md_taverna_painel_md")
    key "K_ESCAPE" action Hide("md_taverna_painel_md")

screen md_taverna_confirmacao_md(npc, tipo):
    modal True
    zorder 290
    add Solid("#000000BB")
    frame:
        align (0.5, 0.5)
        xsize 950
        padding (35, 28)
        background Solid("#251018F5")
        vbox:
            spacing 16
            text md_morador_nome_md(npc) size 34 color "#E9C477"
            if md_taverna_aceita_md(npc):
                text reputacao_texto_md("Aceito participar da apresentação de {} e dividir a renda conforme combinado. Volto amanhã.", "I agree to the {} performance and to split the earnings as agreed. I'll return tomorrow.").format(md_taverna_nome_tipo_md(tipo)) size 27
                textbutton reputacao_texto_md("Confirmar acordo", "Confirm agreement"):
                    action Function(md_taverna_confirmar_md, npc, tipo)
            else:
                text reputacao_texto_md("Não posso participar agora.", "I cannot participate right now.") size 26
            textbutton reputacao_texto_md("Cancelar", "Cancel"):
                action Hide("md_taverna_confirmacao_md")
    key "K_ESCAPE" action Hide("md_taverna_confirmacao_md")
