# -*- coding: utf-8 -*-
# Medieval Dominion - NPCs de Highbridge: Laura, Rona, Sasha e Thokash.
# Imagens opcionais em game/images/npcs/ (preferir PNG transparente).
# Este arquivo nao altera as comerciantes nem as telas da mansao.

default md_highbridge_afinidade = {"laura": 0, "rona": 0, "sasha": 0, "thokash": 0, "valeria": 0, "scarlett": 0, "nocturna": 0, "eris": 0, "sword_maiden": 0}
# Confianca independente por NPC (presentes seguem o mesmo sistema da Silas).
default md_highbridge_confianca = {"laura": 0, "rona": 0, "sasha": 0, "thokash": 0, "valeria": 0, "scarlett": 0, "nocturna": 0, "eris": 0, "sword_maiden": 0}
default md_highbridge_coracoes = {"laura": 0, "rona": 0, "sasha": 0, "thokash": 0, "valeria": 0, "scarlett": 0, "nocturna": 0, "eris": 0, "sword_maiden": 0}
default md_highbridge_conhecidas = {"laura": False, "rona": False, "sasha": False, "thokash": False, "valeria": False, "scarlett": False, "nocturna": False, "eris": False, "sword_maiden": False}
default md_highbridge_interacoes = {}
default md_highbridge_missoes_concluidas = {"laura": [], "rona": []}

init python:
    # Hitboxes em coordenadas 1920x1080. As tres mulheres ja estao
    # desenhadas no cenario da taverna; nao inserir sprites em pe.
    # x/y/w/h determinam SOMENTE a area invisivel de clique.
    MD_HIGHBRIDGE_NPCS = {
        "laura": {"nome": "Laura", "local": "taverna", "x": 1550, "y": 350, "w": 240, "h": 300,
                "fala": "Bem-vindo a taverna! Precisa de alguma coisa?"},
        "sasha": {"nome": "Sasha", "local": "taverna", "x": 355, "y": 510, "w": 510, "h": 535,
                "fala": "Esta mesa ja tem dona... mas pode sentar."},
        "thokash": {"nome": "Thokash", "local": "taverna", "x": 1235, "y": 425, "w": 295, "h": 455,
                    "fala": "Um humano corajoso! Gosto disso."},
        "rona": {"nome": "Rona",
                "local": "casa_aristocrata", "x": 1040, "y": 290, "w": 460, "h": 720,
                "fala": "Organizacao e a base de uma boa casa aristocratica."},

        # Novos NPCs ja desenhados nos cenarios: apenas clique invisivel.
        # Posicoes 1920x1080: (x, y, largura, altura)
        # Guilda dos Assassinos: duas mulheres nas cadeiras centrais.
        "nocturna": {"nome": "Nocturna", "local": "guilda_assassinos",
                    "x": 620, "y": 330, "w": 330, "h": 580,
                    "fala": "Movimentos silenciosos sao os mais perigosos."},
        "scarlett": {"nome": "Scarlett", "local": "guilda_assassinos",
                    "x": 1000, "y": 330, "w": 350, "h": 580,
                    "fala": "Na guilda, cada palavra tem seu preco."},

        # Igreja: mulher loira do lado direito.
        "sword_maiden": {"nome": "Sword Maiden", "local": "igreja",
                "x": 1080, "y": 230, "w": 430, "h": 745,
                "retrato": "images/npcs/sword_maiden.jpg",
                "fala": "Que a luz ilumine seu caminho em Highbridge."},

        # Coliseu: mulher que organiza as lutas e conecta as missoes.
        "valeria": {"nome": "Gladiadora", "local": "coliseu",
                        "x": 1290, "y": 280, "w": 440, "h": 690,
                        "retrato": "images/npcs/Valeria.jpg",
                        "fala": "Quer entrar na arena? Posso organizar seu combate."},
    }
    MD_HIGHBRIDGE_MISSOES = {
        "laura": [
            {"id": "ervas_taverna", "nome": "Ingredientes para a cozinha", "item": "erva_verde", "quantidade": 3, "ouro": 120, "afinidade": 15},
            {"id": "ervas_bebidas", "nome": "Ervas para as bebidas", "item": "erva_vermelha", "quantidade": 2, "ouro": 150, "afinidade": 20},
        ],
    }

    def md_highbridge_preparar_npc_md(npc):
        """Migra saves antigos e garante o estado do NPC clicado."""
        if npc not in MD_HIGHBRIDGE_NPCS:
            return False
        s = renpy.store
        renpy.retain_after_load()
        s.md_highbridge_afinidade.setdefault(npc, 0)
        s.md_highbridge_confianca.setdefault(npc, 0)
        s.md_highbridge_coracoes.setdefault(npc, 0)
        s.md_highbridge_conhecidas[npc] = True
        return True

    def md_highbridge_retrato(npc):
        # Usa primeiro o retrato cadastrado no NPC, quando houver.
        imagem = MD_HIGHBRIDGE_NPCS[npc].get("retrato")
        if imagem and renpy.loadable(imagem):
            return imagem
        # Sem falha se a imagem ainda nao tiver sido copiada para o projeto.
        candidatos = (
            "images/npcs/{}_normal.png".format(npc),
            "images/npcs/{}.png".format(npc.capitalize()),
            "images/npcs/{}.jfif".format(npc.capitalize()),
            "images/npcs/{}.jpg".format(npc.capitalize()),
            "images/npcs/{}_normal.jpg".format(npc),
            "images/npcs/{}_normal.jfif".format(npc),
        )
        for arquivo in candidatos:
            if renpy.loadable(arquivo):
                return arquivo
        return None

    def md_highbridge_afinidade_adicionar(npc, pontos):
        s = renpy.store
        if npc not in MD_HIGHBRIDGE_NPCS or s.md_highbridge_coracoes[npc] >= 5:
            return 0
        antes = s.md_highbridge_afinidade[npc]
        s.md_highbridge_afinidade[npc] = min(100, antes + max(0, pontos))
        return s.md_highbridge_afinidade[npc] - antes

    def md_highbridge_social(npc, tipo, item_id=None):
        s = renpy.store
        if npc not in MD_HIGHBRIDGE_NPCS:
            return
        if md_morador_em_casa_md(npc) and not md_morador_no_quarto_md(npc):
            return
        s.md_highbridge_confianca.setdefault(npc, 0)
        chave = (npc, tipo)
        if s.md_highbridge_interacoes.get(chave) == s.dia_atual:
            fala = "Voce ja realizou esta interacao hoje."
        elif tipo == "flertar" and s.md_highbridge_afinidade[npc] < 30 and s.md_highbridge_coracoes[npc] == 0:
            fala = "Conquiste pelo menos 30 de afinidade antes de flertar."
        elif tipo == "presentear" and (item_id not in ("rosa", "chocolate", "buque_flores") or s.inventario_quantidades.get(item_id, 0) < 1):
            fala = "Voce nao possui esse presente."
        elif (tipo == "presentear" and s.md_highbridge_coracoes.get(npc, 0) >= 5
                and s.md_highbridge_confianca.get(npc, 0) >= 100):
            fala = "Relacionamento no nivel maximo."
        elif tipo == "presentear" and not remover_item(item_id, 1):
            fala = "Nao foi possivel entregar o presente."
        elif tipo not in ("conversar", "flertar", "presentear"):
            fala = "Interacao desconhecida."
        else:
            # Mesmos premios da Silas: rosa 2/1, chocolate 4/2, buque 6/3.
            premio = PRESENTES_SILAS.get(item_id, {}) if tipo == "presentear" else {}
            ganhos = {"conversar": md_bonus_conversa_salao_md(npc, 2) if md_morador_no_quarto_md(npc) else 2, "flertar": 5, "presentear": premio.get("afinidade", 0)}
            renpy.retain_after_load()
            ganho = md_highbridge_afinidade_adicionar(npc, ganhos[tipo])
            ganho_confianca = 0
            if tipo == "presentear":
                anterior_confianca = s.md_highbridge_confianca[npc]
                s.md_highbridge_confianca[npc] = min(100, anterior_confianca + premio.get("confianca", 0))
                ganho_confianca = s.md_highbridge_confianca[npc] - anterior_confianca
            if tipo == "conversar" and md_morador_no_quarto_md(npc):
                anterior_confianca = s.md_highbridge_confianca[npc]
                s.md_highbridge_confianca[npc] = min(100, anterior_confianca + 1)
                ganho_confianca = s.md_highbridge_confianca[npc] - anterior_confianca
            s.md_highbridge_conhecidas[npc] = True
            s.md_highbridge_interacoes[chave] = s.dia_atual
            falas = {
                "laura": {"conversar": "Laura comenta os negocios da taverna.", "flertar": "Laura sorri para voce.", "presentear": "Laura agradece o presente."},
                "rona": {"conversar": "Rona fala de suas responsabilidades.", "flertar": "Rona demonstra interesse.", "presentear": "Rona recebe seu presente com elegancia."},
                "sasha": {"conversar": "Sasha conta historias de suas viagens.", "flertar": "Sasha retribui seu sorriso.", "presentear": "Sasha adora a surpresa."},
                "thokash": {"conversar": "Thokash conta uma historia de batalha.", "flertar": "Thokash ri e aceita sua ousadia.", "presentear": "Thokash agradece com entusiasmo."},
                "valeria": {"conversar": "A gladiadora fala de suas vitorias.", "flertar": "A gladiadora aceita o elogio.", "presentear": "A gladiadora aprecia o presente."},
                "scarlett": {"conversar": "Scarlett fala de seus contratos.", "flertar": "Scarlett sorri discretamente.", "presentear": "Scarlett observa o presente com curiosidade."},
                "nocturna": {"conversar": "Nocturna fala sobre segredo e paciencia.", "flertar": "Nocturna deixa escapar um sorriso.", "presentear": "Nocturna agradece em voz baixa."},
                "eris": {"conversar": "Eris fala sobre a igreja e os fiéis.", "flertar": "Eris cora levemente.", "presentear": "Eris agradece sua generosidade."},
                "sword_maiden": {"conversar": "Sword Maiden fala sobre a igreja e seus fieis.", "flertar": "Sword Maiden sorri discretamente.", "presentear": "Sword Maiden agradece o presente."},
            }
            if tipo == "presentear":
                fala_base = md_eventos_fala_md(npc, tipo) or falas[npc][tipo]
                fala = __("{} Afinidade +{} | Confiança +{}.").format(__(fala_base), ganho, ganho_confianca)
            else:
                fala_base = md_eventos_fala_md(npc, tipo) or falas[npc][tipo]
                fala = __("{} (+{} afinidade)").format(__(fala_base), ganho)
                if tipo == "conversar" and md_morador_no_quarto_md(npc):
                    fala += reputacao_texto_md(" | Confiança +{}", " | Trust +{}").format(ganho_confianca)
            if (npc not in MD_NPCS_EVENTOS_ACOES_EM_BREVE_MD
                    and s.md_highbridge_afinidade[npc] >= 100 and s.md_highbridge_coracoes[npc] < 5):
                fala += __(" Um evento de coracao esta disponivel em Eventos!")
        if renpy.get_screen("md_highbridge_conversa"):
            renpy.set_screen_variable("fala", fala, screen="md_highbridge_conversa")
        renpy.notify(__(fala))
        renpy.restart_interaction()

    def md_highbridge_avancar_coracao(npc):
        s = renpy.store
        if s.md_highbridge_afinidade[npc] < 100 or s.md_highbridge_coracoes[npc] >= 5:
            renpy.notify(__("Atinga 100 de afinidade para liberar o proximo coracao."))
            return
        s.md_highbridge_afinidade[npc] = 0
        s.md_highbridge_coracoes[npc] += 1
        renpy.notify(__("{}: coracao {}/5 desbloqueado!").format(__(MD_HIGHBRIDGE_NPCS[npc]["nome"]), s.md_highbridge_coracoes[npc]))
        renpy.restart_interaction()

    def md_highbridge_entregar_missao(npc, indice):
        s = renpy.store
        if npc not in MD_HIGHBRIDGE_MISSOES:
            return
        missoes = MD_HIGHBRIDGE_MISSOES[npc]
        if indice < 0 or indice >= len(missoes):
            return
        missao = missoes[indice]
        if missao["id"] in s.md_highbridge_missoes_concluidas[npc]:
            renpy.notify(__("Missao ja concluida."))
            return
        chave = "highbridge_" + npc + "_" + missao["id"]
        if not s.md_quest_entregas_ativas_md.get(chave):
            renpy.notify(reputacao_texto_md("Aceite a missão primeiro.", "Accept the quest first."))
            return
        item_id = missao["item"]
        qtd = missao["quantidade"]
        if s.inventario_quantidades.get(item_id, 0) < qtd:
            renpy.notify(__("Materiais insuficientes para concluir esta missao."))
            return
        if not remover_item(item_id, qtd):
            renpy.notify(__("Nao foi possivel entregar os materiais."))
            return
        s.md_highbridge_missoes_concluidas[npc].append(missao["id"])
        s.md_quest_entregas_ativas_md.pop(chave, None)
        ganhar_ouro(missao["ouro"], __("Missao de {}").format(__(MD_HIGHBRIDGE_NPCS[npc]["nome"])))
        ganho = md_highbridge_afinidade_adicionar(npc, missao["afinidade"])
        if npc == "rona":
            reputacao_ganhar_xp_md("organizacao")
        renpy.notify(__("Missao concluida! +{} ouro e +{} afinidade.").format(missao["ouro"], ganho))
        renpy.restart_interaction()


# Hotspots invisiveis sobre personagens ja desenhadas no fundo.
# O clique funciona mesmo sem uma imagem de retrato separada.
screen md_highbridge_hotspots(local):
    for npc, dados in MD_HIGHBRIDGE_NPCS.items():
        if dados["local"] == local and not md_morador_em_casa_md(npc):
            button:
                xpos dados["x"]
                ypos dados["y"]
                xsize dados["w"]
                ysize dados["h"]
                background None
                hover_background None
                action [Function(md_highbridge_preparar_npc_md, npc), Show("md_highbridge_conversa", npc=npc)]
                tooltip __("Conversar com {}").format(__(dados["nome"]))


screen md_highbridge_conversa(npc):
    modal True
    zorder 220
    default fala = md_eventos_fala_md(npc, "saudacao") or MD_HIGHBRIDGE_NPCS[npc]["fala"]
    default secao = ""

    add Solid("#00000088")

    $ imagem = md_highbridge_retrato(npc)
    if imagem:
        # Restaurada a escala e a posicao originais do retrato.
        add Transform(imagem, xysize=(620, 900), fit="contain"):
            xpos -180
            ypos 250
            zoom 2.0

    use md_botao_convite_morador_md(npc)

    frame:
        xpos 650
        ypos 675
        xsize 1170
        ysize 365
        background md_painel_conversa_abas_md()
        padding (30, 46, 30, 24)

        vbox:
            spacing 12

            text __("{} - {}/5 coracoes").format(__(MD_HIGHBRIDGE_NPCS[npc]["nome"]), md_highbridge_coracoes[npc]):
                size 36
                color "#E9C477"

            text __(fala):
                size 25
                color "#FFFFFF"
                xmaximum 1090

            # Somente quatro entradas principais.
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
                    if npc == "valeria":
                        action Show("md_coliseu_atendente_missoes_md")
                    else:
                        action Show("md_missoes_npc_md", npc=npc)

                imagebutton:
                    idle md_botao_conversa_arte_md("loja", 240)
                    hover md_botao_conversa_arte_md("loja", 240, 0.14)
                    insensitive md_botao_conversa_arte_md("loja", 240, -0.30)
                    action SetScreenVariable("secao", "loja")

                imagebutton:
                    idle md_botao_conversa_arte_md("sair", 180)
                    hover md_botao_conversa_arte_md("sair", 180, 0.14)
                    insensitive md_botao_conversa_arte_md("sair", 180, -0.30)
                    action Hide("md_highbridge_conversa")

            if npc == "valeria":
                textbutton __("Rank"):
                    xsize 250
                    text_size 25
                    action [Hide("md_highbridge_conversa"), Show("md_coliseu_rank_md")]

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
                            action Show("md_eventos_coracoes_md", npc=npc)

                        imagebutton:
                            idle md_botao_conversa_arte_md("conversar", 170)
                            hover md_botao_conversa_arte_md("conversar", 170, 0.14)
                            insensitive md_botao_conversa_arte_md("conversar", 170, -0.30)
                            action Function(md_highbridge_social, npc, "conversar")

                        imagebutton:
                            idle md_botao_conversa_arte_md("flertar", 155)
                            hover md_botao_conversa_arte_md("flertar", 155, 0.14)
                            insensitive md_botao_conversa_arte_md("flertar", 155, -0.30)
                            action Function(md_highbridge_social, npc, "flertar")

                        imagebutton:
                            idle md_botao_conversa_arte_md("presentear", 180)
                            hover md_botao_conversa_arte_md("presentear", 180, 0.14)
                            insensitive md_botao_conversa_arte_md("presentear", 180, -0.30)
                            action [Hide("md_highbridge_conversa"), Show("md_highbridge_presentes", npc=npc)]

                        use md_botao_acoes_npc_md(npc)

            elif secao == "loja":
                frame:
                    xsize 1080
                    padding (16, 12)
                    background md_fundo_barra_conversa_md()

                    if npc == "laura":
                        textbutton __("Comprar refeicoes"):
                            text_size 27
                            action [Hide("md_highbridge_conversa"), Show("md_taverna_refeicoes_md")]
                    elif npc == "sword_maiden":
                        textbutton __("Servicos de cura"):
                            text_size 27
                            action [Hide("md_highbridge_conversa"), Show("md_sword_maiden_cura_md")]
                    else:
                        text __("Loja indisponivel para este personagem."):
                            size 21
                            color "#E9C477"

    key "K_ESCAPE" action Hide("md_highbridge_conversa")

screen md_highbridge_presentes(npc):
    modal True
    zorder 220
    add Solid("#000000BB")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 760
        background Solid("#251018F5")
        padding (35, 30)
        vbox:
            spacing 18
            text __("Presentear {}").format(__(MD_HIGHBRIDGE_NPCS[npc]["nome"])) size 36 color "#E9C477"
            for item_id in ("rosa", "chocolate", "buque_flores"):
                if item_id in ITENS_INVENTARIO:
                    textbutton __("{} (Possui: {})").format(__(ITENS_INVENTARIO[item_id]["nome"]), inventario_quantidades.get(item_id, 0)):
                        sensitive inventario_quantidades.get(item_id, 0) > 0
                        action [Function(md_highbridge_social, npc, "presentear", item_id), Hide("md_highbridge_presentes"), Show("md_highbridge_conversa", npc=npc)]
            textbutton __("Voltar"):
                action [Hide("md_highbridge_presentes"), Show("md_highbridge_conversa", npc=npc)]
    key "K_ESCAPE" action [Hide("md_highbridge_presentes"), Show("md_highbridge_conversa", npc=npc)]


screen md_highbridge_eventos(npc):
    modal True
    zorder 220
    add Solid("#000000BB")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 850
        background Solid("#251018F5")
        padding (35, 30)
        vbox:
            spacing 18
            text __("Eventos - {}").format(__(MD_HIGHBRIDGE_NPCS[npc]["nome"])) size 36 color "#E9C477"
            text __("Coracoes: {}/5 | Afinidade: {}/100").format(md_highbridge_coracoes[npc], md_highbridge_afinidade[npc]) size 25 color "#FFFFFF"
            text __("Confiança: {}/100").format(md_highbridge_confianca.get(npc, 0)) size 23 color "#FFFFFF"
            if md_highbridge_coracoes[npc] >= 5:
                text __("Relacionamento no nivel maximo.") size 25
            elif md_highbridge_afinidade[npc] >= 100:
                textbutton __("Concluir evento do proximo coracao"):
                    action Function(md_highbridge_avancar_coracao, npc)
            else:
                text __("Aumente a afinidade para desbloquear o proximo evento.") size 24
            textbutton __("Voltar"):
                action [Hide("md_highbridge_eventos"), Show("md_highbridge_conversa", npc=npc)]
    key "K_ESCAPE" action [Hide("md_highbridge_eventos"), Show("md_highbridge_conversa", npc=npc)]


screen md_highbridge_missoes(npc):
    modal True
    zorder 220
    add Solid("#000000BB")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1010
        background Solid("#251018F5")
        padding (35, 30)
        vbox:
            spacing 18
            text __("Missoes - {}").format(__(MD_HIGHBRIDGE_NPCS[npc]["nome"])) size 36 color "#E9C477"
            for indice, missao in enumerate(MD_HIGHBRIDGE_MISSOES[npc]):
                $ concluida = missao["id"] in md_highbridge_missoes_concluidas[npc]
                $ qtd_atual = inventario_quantidades.get(missao["item"], 0)
                text __("{} - {} / {} {} - {} ouro, +{} afinidade{}").format(__(missao["nome"]), qtd_atual, missao["quantidade"], __(ITENS_INVENTARIO[missao["item"]]["nome"]), missao["ouro"], missao["afinidade"], __(" (Concluida)") if concluida else ""):
                    size 23
                    color "#FFFFFF"
                if not concluida:
                    $ chave = "highbridge_" + npc + "_" + missao["id"]
                    if md_quest_entregas_ativas_md.get(chave):
                        textbutton reputacao_texto_md("Entregar materiais", "Deliver materials"):
                            sensitive qtd_atual >= missao["quantidade"]
                            action Function(md_highbridge_entregar_missao, npc, indice)
                    else:
                        textbutton reputacao_texto_md("Aceitar missão", "Accept quest"):
                            action Function(md_quest_aceitar_entrega_md, chave)
            textbutton __("Voltar"):
                action [Hide("md_highbridge_missoes"), Show("md_highbridge_conversa", npc=npc)]
    key "K_ESCAPE" action [Hide("md_highbridge_missoes"), Show("md_highbridge_conversa", npc=npc)]


# A gladiadora do Coliseu substitui a lista solta sobre o cenario.
# Somente batalhas das missoes aceitas na taverna podem iniciar.
screen md_coliseu_atendente_missoes_md():
    modal True
    zorder 252
    add Solid("#000000BB")

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1120, 880)
        padding (44, 94, 44, 27)
        background Transform(md_arte_menu_idioma_md("images/ui/menu/quest_npc"), xysize=(1120, 880))

        frame:
            xfill True
            ysize 678
            background Solid("#251318")
            padding (22, 20)

            vbox:
                spacing 20

                text __("DESAFIOS DO COLISEU"):
                    size 36
                    color "#E9C477"
                    xalign 0.5

                text __("Aceite uma missao com Sasha ou Thokash na taverna e volte para lutar."):
                    size 24
                    color "#FFFFFF"
                    xmaximum 960

                for missao_id in ("sasha_coliseu", "thokash_coliseu"):
                    $ estado = md_missoes_estado_md(missao_id)
                    $ nome = MD_MISSOES_DIARIAS_CATALOGO_MD[missao_id]["nome"]

                    frame:
                        xsize 964
                        background Solid("#402B36")
                        padding (20, 12)

                        vbox:
                            spacing 10

                            text __(nome):
                                size 27
                                color "#E9C477"

                            if estado == "andamento":
                                textbutton __("Iniciar combate"):
                                    text_size 24
                                    action [
                                        Hide("md_coliseu_atendente_missoes_md"),
                                        Hide("md_highbridge_conversa"),
                                        Function(md_missoes_iniciar_combate_md, missao_id)
                                    ]
                            elif estado == "pronta":
                                text __("Vitoria registrada! Volte a taverna para entregar."):
                                    size 22
                                    color "#92D28C"
                            elif estado == "concluida":
                                text __("Missao concluida hoje."):
                                    size 22
                                    color "#92D28C"
                            else:
                                text __("Fale primeiro com a orc na taverna."):
                                    size 22
                                    color "#FFFFFF"

        button:
            xalign 0.5
            yalign 1.0
            xysize (264, 46)
            background None
            hover_background Solid("#FFDD772A")
            tooltip reputacao_texto_md("Voltar", "Back")
            action Hide("md_coliseu_atendente_missoes_md")

    key "K_ESCAPE" action Hide("md_coliseu_atendente_missoes_md")
