# -*- coding: utf-8 -*-
# Vespera: independent adult resident and warden.
default vespera_conhecida = False
default vespera_coracoes = 0
default vespera_afinidade = 0
default vespera_confianca = 0
default md_vespera_apresentada_md = False

init 4 python:
    # Hotspot over Vespera baked into the 1920x1080 basement background.
    MD_VESPERA_POSICAO_MD = (470, 380, 320, 500)
    MD_VESPERA_CORREDOR_VAZIO_MD = "images/backgrounds/corredor/subsolo_resultado_vazio.png"
    MD_VESPERA_QUARTO_MD = "images/backgrounds/carcereira_room.png"
    MD_VESPERA_QUARTO_DORMINDO_MD = "images/backgrounds/carcereira_room_sleep.png"

    def md_vespera_retrato_quarto_md():
        largura, altura = 480, 396
        faixa_suave = 36
        inicio_faixa = altura - faixa_suave
        mascara = [(0, 0), Solid("#FFFFFF", xysize=(largura, inicio_faixa))]
        for linha in range(faixa_suave):
            opacidade = 255 * (faixa_suave - 1 - linha) // faixa_suave
            faixa = Solid((255, 255, 255, opacidade), xysize=(largura, 1))
            mascara.extend(((0, inicio_faixa + linha), faixa))
        return AlphaMask(
            Transform("images/npcs/vespera.png", crop=(68, 0, 800, 660), xysize=(largura, altura)),
            Composite((largura, altura), *mascara),
        )

    MD_VESPERA_RETRATO_QUARTO_MD = md_vespera_retrato_quarto_md()

    def md_vespera_turno_md():
        if not negocio_ativo_md("escravos"):
            return None
        if 7 <= hora_atual < 20:
            return "subsolo"
        if 20 <= hora_atual < 23:
            return "quarto"
        return "dormindo"

    def md_vespera_trabalhando_md():
        return md_vespera_turno_md() == "subsolo"

    def md_vespera_conversa_aberta_md():
        return (
            renpy.get_screen("md_vespera_intro_md") is not None
            or renpy.get_screen("md_conversa_morador_md") is not None
        )

    def md_vespera_dialogo_aberto_md():
        return (
            comodo_atual == "subsolo"
            and md_vespera_trabalhando_md()
            and renpy.loadable("images/npcs/vespera.png")
            and md_vespera_conversa_aberta_md()
        )

    def md_vespera_contexto_md():
        return (comodo_atual == "subsolo" and md_vespera_trabalhando_md()) or md_morador_no_quarto_md("vespera")

    def md_vespera_apresentacao_md():
        if md_vespera_contexto_md() and not md_vespera_apresentada_md and not renpy.get_screen("md_vespera_intro_md"):
            renpy.show_screen("md_vespera_intro_md")
            renpy.restart_interaction()

    def md_vespera_concluir_intro_md():
        if not md_vespera_contexto_md():
            return
        renpy.retain_after_load()
        renpy.store.md_vespera_apresentada_md = True
        renpy.store.vespera_conhecida = True
        renpy.hide_screen("md_vespera_intro_md")
        renpy.restart_interaction()

    def md_vespera_social_md(tipo, item_id=None):
        s = renpy.store
        if not md_vespera_contexto_md() or not renpy.get_screen("md_conversa_morador_md"):
            return
        chave = ("vespera", tipo)
        if romance_interacoes_diarias.get(chave, -1) == dia_atual:
            return
        if tipo == "conversar":
            ganho, confianca = md_bonus_conversa_salao_md("vespera", 2), 1
            fala = reputacao_texto_md("Vespera conversa sobre a rotina da mansão.", "Vespera talks about life at the manor.")
        elif tipo == "flertar":
            if s.vespera_coracoes == 0 and s.vespera_afinidade < 30:
                renpy.notify(reputacao_texto_md("Requer 30 de afinidade.", "Requires 30 affinity."))
                return
            ganho, confianca = 5, 0
            fala = reputacao_texto_md("Vespera sorri discretamente.", "Vespera smiles discreetly.")
        elif tipo == "presentear":
            premio = PRESENTES_SILAS.get(item_id)
            if not premio or not remover_item(item_id, 1):
                return
            ganho, confianca = premio.get("afinidade", 0), premio.get("confianca", 0)
            fala = reputacao_texto_md("Vespera agradece o presente.", "Vespera thanks you for the gift.")
        else:
            return
        renpy.retain_after_load()
        s.vespera_conhecida = True
        s.vespera_afinidade = min(100, s.vespera_afinidade + ganho)
        s.vespera_confianca = min(100, s.vespera_confianca + confianca)
        romance_interacoes_diarias[chave] = dia_atual
        renpy.notify(fala)
        renpy.restart_interaction()

    MD_EVENTOS_CORACOES_MD["vespera"] = [
        ["Uma nova amizade", [["Vespera", "É agradável ter alguém com quem conversar."], ["Alaric", "Sempre podemos conversar."]]],
        ["Depois do expediente", [["Vespera", "Gosto da tranquilidade da mansão ao anoitecer."], ["Alaric", "Você merece descansar."]]],
        ["Confiança", [["Vespera", "Aprendi a confiar em você, Alaric."], ["Alaric", "Fico feliz por nossa amizade."]]],
        ["Um convite", [["Vespera", "Gostaria de passar mais tempo juntos."], ["Alaric", "Eu também gostaria."]]],
        ["Um novo começo", [["Vespera", "Você se tornou muito importante para mim."], ["Alaric", "Você também é importante para mim."]]]
    ]

style md_vespera_painel_md is frame:
    ypos 669
    xysize (1170, 350)
    padding (34, 52, 34, 36)
    background Transform("images/menu_conversa/fundo_menu.png", xysize=(1170, 350))


screen md_vespera_intro_md():
    modal True
    zorder 250
    default etapa = 0
    $ falas = (
        reputacao_texto_md("Sou Vespera, a carcereira responsável pela segurança do subsolo. Bem-vindo, senhor Alaric.", "I am Vespera, the warden responsible for basement security. Welcome, Lord Alaric."),
        reputacao_texto_md("O corredor dá acesso aos quartos individuais e às demais instalações. Consulte o menu de quartos para ver os aposentos.", "The corridor leads to the individual rooms and other facilities. Use the rooms menu to see the quarters."),
        reputacao_texto_md("A sala de treinamento possui seu próprio menu e desafios. Consulte as instruções antes de iniciar uma atividade.", "The training room has its own menu and challenges. Read the instructions before starting an activity."),
        reputacao_texto_md("Fico de serviço aqui das 7h às 20h. Depois pode me procurar nos meus aposentos até as 23h.", "I'm on duty here from 7 AM to 8 PM. After that, you can find me in my quarters until 11 PM.")
    )
    if md_vespera_contexto_md():
        frame:
            xpos 650
            style "md_vespera_painel_md"
            vbox:
                spacing 18
                text "Vespera" size 36 color "#E9C477"
                text falas[etapa] size 27 xmaximum 1100
                if etapa < len(falas) - 1:
                    textbutton reputacao_texto_md("Continuar", "Continue"):
                        action SetScreenVariable("etapa", etapa + 1)
                else:
                    textbutton reputacao_texto_md("Concluir", "Finish"):
                        action Function(md_vespera_concluir_intro_md)
    else:
        timer 0.01 action Hide("md_vespera_intro_md")

screen md_vespera_hotspot_md():
    if comodo_atual == "subsolo" and md_vespera_trabalhando_md():
        if not md_vespera_apresentada_md:
            timer 0.1 action Function(md_vespera_apresentacao_md)
        else:
            $ vx, vy, vw, vh = MD_VESPERA_POSICAO_MD
            button:
                xpos vx
                ypos vy
                xysize (vw, vh)
                background None
                hover_background None
                action Show("md_conversa_morador_md", npc="vespera")
                tooltip reputacao_texto_md("Conversar com Vespera", "Talk to Vespera")
