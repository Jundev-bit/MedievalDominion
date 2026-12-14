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
                "fala": "Bem-vindo a taverna! Precisa de alguma coisa?",
                "loja": ("Comprar refeicoes", "md_taverna_refeicoes_md")},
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
                "fala": "Que a luz ilumine seu caminho em Highbridge.",
                "loja": ("Servicos de cura", "md_sword_maiden_cura_md")},

        # Coliseu: mulher que organiza as lutas e conecta as missoes.
        "valeria": {"nome": "Gladiadora", "local": "coliseu",
                        "x": 1290, "y": 280, "w": 440, "h": 690,
                        "retrato": "images/npcs/Valeria.jpg",
                        "fala": "Quer entrar na arena? Posso organizar seu combate."},
        "vivian": {"nome": "Vivian", "local": "mercado_escravos",
                   "x": 1485, "y": 284, "w": 270, "h": 744,
                   "retrato": "images/npcs/Vivian.png",
                   "retrato_no_cenario": True, "painel_x": 290,
                   "falas": {
                       "saudacao": ("Bem-vindo. Veio falar sobre um contrato?", "Welcome. Are you here about a contract?"),
                       "conversar": ("Vivian fecha o livro de registros para ouvir você.", "Vivian closes her ledger to listen to you."),
                       "flertar": ("Vivian ergue os olhos do livro e sorri.", "Vivian looks up from her ledger and smiles."),
                       "presentear": ("Vivian agradece e guarda o presente na gaveta.", "Vivian thanks you and puts the gift in her drawer."),
                   }},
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
            return
        s = renpy.store
        renpy.retain_after_load()
        s.md_highbridge_afinidade.setdefault(npc, 0)
        s.md_highbridge_confianca.setdefault(npc, 0)
        s.md_highbridge_coracoes.setdefault(npc, 0)
        s.md_highbridge_conhecidas[npc] = True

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

    def md_highbridge_fala_md(npc, tipo):
        fala = MD_HIGHBRIDGE_NPCS[npc].get("falas", {}).get(tipo)
        return reputacao_texto_md(*fala) if fala else md_eventos_fala_md(npc, tipo)

    def md_highbridge_afinidade_adicionar(npc, pontos):
        s = renpy.store
        if npc not in MD_HIGHBRIDGE_NPCS or md_eventos_coracoes_atual_md(npc) >= 5:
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
        elif (tipo == "presentear" and md_eventos_coracoes_atual_md(npc) >= 5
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
            fala_base = md_highbridge_fala_md(npc, tipo) or __(falas[npc][tipo])
            if tipo == "presentear":
                fala = __("{} Afinidade +{} | Confiança +{}.").format(fala_base, ganho, ganho_confianca)
            else:
                fala = __("{} (+{} afinidade)").format(fala_base, ganho)
                if tipo == "conversar" and md_morador_no_quarto_md(npc):
                    fala += reputacao_texto_md(" | Confiança +{}", " | Trust +{}").format(ganho_confianca)
            proximo = md_eventos_coracoes_atual_md(npc) + 1
            if md_eventos_disponivel_md(npc, proximo):
                fala += __(" Um evento de coracao esta disponivel em Eventos!")
        if renpy.get_screen("md_highbridge_conversa"):
            renpy.set_screen_variable("fala", fala, screen="md_highbridge_conversa")
        renpy.notify(__(fala))
        renpy.restart_interaction()

    def md_highbridge_avancar_coracao(npc):
        s = renpy.store
        atual = md_eventos_coracoes_atual_md(npc)
        limite = md_eventos_limite_coracoes_md(npc)
        if atual >= limite:
            return
        if s.md_highbridge_afinidade[npc] < 100:
            renpy.notify(__("Atinga 100 de afinidade para liberar o proximo coracao."))
            return
        s.md_highbridge_afinidade[npc] = 0
        s.md_highbridge_coracoes[npc] = atual + 1
        renpy.notify(reputacao_texto_md("{} chegou a {}/{} corações!", "{} reached {}/{} hearts!").format(
            __(MD_HIGHBRIDGE_NPCS[npc]["nome"]), atual + 1, limite
        ))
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
                action [
                    Function(md_highbridge_preparar_npc_md, npc),
                    Show("md_highbridge_conversa", transition=MD_CONVERSA_TRANSICAO_MD, npc=npc),
                ]
                tooltip __("Conversar com {}").format(__(dados["nome"]))


screen md_highbridge_conversa(npc):
    modal True
    zorder 220
    default fala = md_highbridge_fala_md(npc, "saudacao") or MD_HIGHBRIDGE_NPCS[npc]["fala"]
    default secao = ""
    $ dados = MD_HIGHBRIDGE_NPCS[npc]
    $ loja = dados.get("loja")

    if not dados.get("retrato_no_cenario"):
        add Solid("#00000088")

        $ imagem = md_highbridge_retrato(npc)
        if imagem:
            add Transform(imagem, xysize=(620, 900), fit="contain"):
                xpos -180
                ypos 250
                zoom 2.0

    use md_botao_convite_morador_md(npc)

    frame:
        xpos dados.get("painel_x", 650)
        ypos 675
        xsize 1170
        ysize 365
        background md_painel_conversa_abas_md()
        padding (30, 46, 30, 24)

        vbox:
            spacing 12

            text reputacao_texto_md("{} - {}/{} corações", "{} - {}/{} hearts").format(
                __(MD_HIGHBRIDGE_NPCS[npc]["nome"]), md_eventos_coracoes_atual_md(npc), md_eventos_limite_coracoes_md(npc) or 5
            ):
                size 36
                color "#E9C477"

            text __(fala):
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
                    if npc == "valeria":
                        action Show("md_coliseu_atendente_missoes_md")
                    else:
                        action Show("md_missoes_npc_md", npc=npc)

                if loja:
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

            elif secao == "loja" and loja:
                frame:
                    xsize 1080
                    padding (16, 12)
                    background md_fundo_barra_conversa_md()

                    $ rotulo, tela_loja = loja
                    textbutton __(rotulo):
                        text_size 27
                        action [Hide("md_highbridge_conversa"), Show(tela_loja)]

    key "K_ESCAPE" action Hide("md_highbridge_conversa")

screen md_highbridge_presentes(npc):
    modal True
    zorder 220
    $ voltar = [Hide("md_highbridge_presentes"), Show("md_highbridge_conversa", npc=npc)]
    use md_menu_presentes_arte_md(md_highbridge_social, (npc, "presentear"), voltar, fechar_depois=True, disponivel=md_highbridge_interacoes.get((npc, "presentear"), -1) != dia_atual)


screen md_highbridge_eventos(npc):
    modal True
    zorder 220
    $ coracoes = md_eventos_coracoes_atual_md(npc)
    $ limite = md_eventos_limite_coracoes_md(npc)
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
            text reputacao_texto_md("Corações: {}/{} | Afinidade: {}/100", "Hearts: {}/{} | Affinity: {}/100").format(coracoes, limite, md_highbridge_afinidade[npc]) size 25 color "#FFFFFF"
            text __("Confiança: {}/100").format(md_highbridge_confianca.get(npc, 0)) size 23 color "#FFFFFF"
            if coracoes >= limite:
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
    default pagina = 0
    use md_painel_missoes_npc_md("valeria", "md_coliseu_atendente_missoes_md", pagina)
