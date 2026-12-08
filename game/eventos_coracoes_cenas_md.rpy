# -*- coding: utf-8 -*-
# Cenas de coração e mídia opcional por personagem e nível.
define md_eventos_fade_cena_md = Fade(0.30, 0.06, 0.36)
define md_eventos_fade_poses_md = Fade(0.50, 0.10, 0.60)
default md_eventos_coracoes_poses_vistos_md = {}

init 3 python:
    MD_EVENTOS_CENAS_ADICIONAIS_MD = {
        "kaela": (
            (("Além da cobrança", "Beyond the payment"),
             ("Hoje eu trouxe os recibos, mas confesso que esperava encontrar você.", "I brought the receipts today, but I admit I hoped to see you."),
             ("Vamos deixar as contas fechadas por um instante. Gostaria de saber como foi sua viagem.", "Let's close the books for a moment. I'd like to hear about your journey.")),
            (("Uma tarde sem pressa", "An unhurried afternoon"),
             ("Saio sempre antes de o chá esfriar. Hoje posso ficar mais um pouco.", "I always leave before the tea cools. Today I can stay a little longer."),
             ("Então vou servir outra xícara. Pode ficar o tempo que quiser.", "Then I'll pour another cup. Stay as long as you like.")),
            (("Um acordo pessoal", "A personal understanding"),
             ("Passei muito tempo medindo promessas em moedas. Com você, quero tentar outra coisa.", "I've spent too long measuring promises in coin. With you, I'd like to try something else."),
             ("Podemos começar com uma promessa simples. Diga-me quando quiser voltar.", "We can start with a simple promise. Tell me when you want to come back.")),
            (("Antes da partida", "Before departure"),
             ("Posso me despedir de você de outro jeito hoje?", "May I say goodbye to you differently today?"),
             ("Pode, se for o que você quer. Eu gostaria.", "You may, if you want to. I'd like that.")),
            (("A visita que escolhi", "The visit I chose"),
             ("Da próxima vez não venho pela mensalidade. Venho por nós.", "Next time I won't come for the payment. I'll come for us."),
             ("Vou esperar por você. E, quando chegar, teremos o dia inteiro.", "I'll be waiting. And when you arrive, we'll have the whole day.")),
        ),
        "rona": (
            (("Uma hora emprestada", "An hour of our own"),
             ("Planejei todos os compromissos da tarde. Deixei esta hora livre de propósito.", "I planned every appointment this afternoon. I left this hour free on purpose."),
             ("Se quiser dividir esse tempo comigo, guardo os papéis até amanhã.", "If you'd like to share it with me, I'll put the papers away until tomorrow.")),
            (("À mesa sem protocolo", "A table without protocol"),
             ("Na casa aristocrática, todo convite tem um motivo. O meu é só conversar com você.", "At the noble house, every invitation has a purpose. Mine is just to talk to you."),
             ("É um ótimo motivo. Conte-me algo que você raramente pode dizer lá.", "That's a fine reason. Tell me something you rarely get to say there.")),
            (("O que vale guardar", "What is worth keeping"),
             ("Guardei seu bilhete entre documentos importantes. Fez meu dia melhor.", "I kept your note among the important papers. It made my day better."),
             ("Fico feliz. Quer que eu escreva outro, ou prefere que eu diga pessoalmente?", "I'm glad. Shall I write another, or would you rather hear it in person?")),
            (("Um convite sincero", "An honest invitation"),
             ("Quero convidá-lo para uma noite a dois. Você gostaria?", "I'd like to invite you to spend an evening together. Would you like that?"),
             ("Gostaria, Rona. Escolha um lugar onde possamos estar à vontade.", "I'd like that, Rona. Choose somewhere we can both feel at ease.")),
            (("Sem formalidades", "Without ceremony"),
             ("Quando estou com você, não preciso ensaiar o que vou dizer.", "With you, I don't have to rehearse what I say."),
             ("Ainda bem. Quero conhecer tudo o que você escolher me contar.", "I'm glad. I want to hear whatever you choose to share.")),
        ),
        "nocturna": (
            (("Uma pausa no silêncio", "A pause in the silence"),
             ("Você percebeu que eu estava ali e, mesmo assim, esperou que eu falasse.", "You noticed I was there, and you still waited for me to speak."),
             ("Achei que você falaria quando quisesse. Não havia pressa.", "I thought you'd speak when you wanted to. There was no hurry.")),
            (("Sem vigília", "Off watch"),
             ("Hoje vim sem tarefa alguma. Queria descobrir como é ficar em silêncio com você.", "I came with no assignment today. I wanted to know what silence feels like with you."),
             ("A cadeira é sua. Podemos conversar quando der vontade.", "The chair is yours. We can talk whenever we feel like it.")),
            (("Um segredo simples", "A simple secret"),
             ("Meu segredo é pequeno. Passei o dia esperando por este momento.", "My secret is small. I've spent the day waiting for this moment."),
             ("Acho que guardamos o mesmo segredo.", "I think we've been keeping the same secret.")),
            (("Perto da luz", "Close to the light"),
             ("Posso sentar mais perto? Hoje não quero ficar do outro lado da mesa.", "May I sit closer? Tonight I don't want to stay across the table."),
             ("Pode. Eu também queria você mais perto.", "You may. I wanted you closer, too.")),
            (("O caminho de volta", "The way back"),
             ("Aprendi a partir sem deixar rastro. Com você, quero aprender a voltar.", "I learned to leave without a trace. With you, I want to learn to return."),
             ("Sempre que quiser voltar, podemos escolher juntos o próximo passo.", "Whenever you want to return, we can choose the next step together.")),
        ),
        "scarlett": (
            (("Entre dois contratos", "Between contracts"),
             ("Vim sem um contrato desta vez. Posso pedir só um pouco da sua companhia?", "I came without a contract this time. May I ask for a little of your company?"),
             ("Pode. E, pela primeira vez hoje, não vou perguntar qual é a missão.", "You may. And for the first time today, I won't ask what the mission is.")),
            (("Uma escolha minha", "My own choice"),
             ("Na guilda, todos perguntam o que eu aceitaria fazer. Você perguntou o que eu quero.", "At the guild, everyone asks what I'd agree to do. You asked what I want."),
             ("A resposta importa para mim. Mesmo que mude amanhã.", "The answer matters to me. Even if it changes tomorrow.")),
            (("Depois do trabalho", "After the work is done"),
             ("Terminei cedo para poder vê-lo. É mais fácil admitir isso do que eu imaginava.", "I finished early so I could see you. It's easier to admit than I expected."),
             ("Que bom que veio. Eu também tive vontade de vê-la.", "I'm glad you came. I wanted to see you, too.")),
            (("Uma aposta honesta", "An honest wager"),
             ("Minha pergunta é direta. Você gostaria que eu o beijasse?", "I'll ask plainly. Would you like me to kiss you?"),
             ("Gostaria, Scarlett. Se você ainda quiser.", "I would, Scarlett. If you still want to.")),
            (("Longe da guilda", "Away from the guild"),
             ("Quero um lugar onde possamos ser só nós dois por uma noite.", "I want somewhere we can just be ourselves for one evening."),
             ("Vamos escolher juntos. O importante é que os dois queiram estar lá.", "Let's choose together. What matters is that we both want to be there.")),
        ),
        "sword_maiden": (
            (("Uma vela acesa", "A lighted candle"),
             ("Depois que todos partem, costumo deixar uma vela acesa. Hoje pensei em você.", "After everyone leaves, I usually leave a candle burning. Today I thought of you."),
             ("Obrigado por me contar. Posso ficar até a chama baixar?", "Thank you for telling me. May I stay until the flame burns low?")),
            (("Um lugar tranquilo", "A quiet place"),
             ("Aqui posso ouvir outra coisa além dos pedidos de ajuda. Conte-me como você está.", "Here I can hear something besides requests for help. Tell me how you are."),
             ("Estou melhor agora. E gostaria de ouvir como você está também.", "I'm better now. And I'd like to hear how you are, too.")),
            (("Apoio", "Support"),
             ("De vez em quando, quero poder me apoiar em alguém sem precisar explicar tudo.", "Sometimes I want to lean on someone without having to explain everything."),
             ("Pode se apoiar em mim. E pode falar quando quiser.", "You can lean on me. And you can talk whenever you want.")),
            (("Um gesto de carinho", "A gesture of affection"),
             ("Eu gostaria de abraçá-lo. Você se sentiria à vontade?", "I'd like to hold you. Would you be comfortable with that?"),
             ("Sim. Eu também gostaria de abraçá-la.", "Yes. I'd like to hold you, too.")),
            (("O que sentimos", "What we feel"),
             ("O que sinto por você cresceu devagar. Hoje quero dizer que escolhi estar aqui.", "What I feel for you grew slowly. Today I want to say I chose to be here."),
             ("Eu também escolhi. Vamos continuar no ritmo que fizer sentido para nós dois.", "I chose this, too. Let's go at a pace that feels right for both of us.")),
        ),
    }

    def md_eventos_roteiro_cena_md(npc):
        if npc in MD_MONSTRAS_MD:
            return md_monstra_eventos_md(npc)
        if npc in MD_EVENTOS_CENAS_ADICIONAIS_MD:
            nome = MD_EVENTOS_NOMES_MD[npc]
            return [
                (reputacao_texto_md(*titulo), [(nome, reputacao_texto_md(*fala)),
                                              ("Alaric", reputacao_texto_md(*resposta))])
                for titulo, fala, resposta in MD_EVENTOS_CENAS_ADICIONAIS_MD[npc]
            ]
        return MD_EVENTOS_CORACOES_MD.get(npc, ())

    def md_eventos_pasta_cena_md(npc, nivel):
        return "images/eventos_coracao/{}/coracao_{:02d}/".format(npc, nivel)

    def md_eventos_cenario_cena_md(pasta, nivel):
        cenario = pasta + "cenario.webp"
        if renpy.loadable(cenario):
            return cenario
        locais = ("escritorio", "sala_refeicao", "salao", "sala_refeicao", "escritorio")
        local = locais[nivel - 1]
        if local == comodo_atual:
            local = "salao" if local != "salao" else "sala_refeicao"
        return imagem_cenario_mansao(local)

    def md_eventos_retrato_cena_md(npc):
        if npc in MD_HIGHBRIDGE_NPCS:
            return md_highbridge_retrato(npc)
        return md_morador_sprite_md(npc)

    def md_eventos_finalizar_cena_md(npc, nivel, video=None, tela="md_evento_coracao_cena_md"):
        # Replays usam a mesma cena sem conceder progresso pela segunda vez.
        if video and renpy.loadable(video):
            renpy.invoke_in_new_context(renpy.movie_cutscene, video, stop_music=False)
        md_eventos_concluir_md(npc, nivel)
        renpy.hide_screen(tela)
        renpy.transition(md_eventos_fade_cena_md)

    def md_eventos_poses_etapas_md(npc, nivel):
        roteiro = MD_EVENTOS_CORACOES_POSES_MD.get((npc, nivel))
        if roteiro is None:
            return ()
        abertura, partes = roteiro
        etapas = [(arquivo, falas) for arquivo, falas in abertura if renpy.loadable(arquivo)]
        for parte, falas_inicio, falas_final in partes:
            par = md_narrativa_cena_coracao_md(npc, nivel, parte)
            if par is None:
                return ()
            etapas.extend(((par[1], falas_inicio), (par[2], falas_final)))
        return tuple(etapas)

    def md_eventos_poses_vistas_md(npc, nivel):
        return bool(renpy.store.md_eventos_coracoes_poses_vistos_md.get(md_eventos_id_md(npc, nivel)))

    def md_eventos_poses_pode_abrir_md(npc, nivel):
        if md_eventos_poses_vistas_md(npc, nivel):
            return False
        return md_eventos_disponivel_md(npc, nivel) or (
            md_eventos_feito_md(npc, nivel) and md_eventos_conhecida_md(npc)
            and md_eventos_coracoes_atual_md(npc) >= nivel
        )

    def md_eventos_poses_avancar_md(etapa, indice, nova_midia=False):
        tela = "md_evento_coracao_poses_md"
        renpy.set_screen_variable("etapa", etapa, screen=tela)
        renpy.set_screen_variable("indice", indice, screen=tela)
        if nova_midia:
            renpy.transition(md_eventos_fade_poses_md)
        renpy.restart_interaction()

    def md_eventos_poses_finalizar_md(npc, nivel):
        if not md_eventos_poses_pode_abrir_md(npc, nivel):
            return
        renpy.retain_after_load()
        renpy.store.md_eventos_coracoes_poses_vistos_md[md_eventos_id_md(npc, nivel)] = True
        md_eventos_finalizar_cena_md(npc, nivel, tela="md_evento_coracao_poses_md")


screen md_evento_coracao_poses_md(npc, nivel):
    modal True
    zorder 380
    default etapa = 0
    default indice = 0
    default ocultar = False
    $ etapas = md_eventos_poses_etapas_md(npc, nivel)
    $ fechar = Hide("md_evento_coracao_poses_md", md_eventos_fade_poses_md)

    if not etapas or not md_eventos_poses_pode_abrir_md(npc, nivel):
        timer 0.01 action fechar
    else:
        $ arquivo, falas = etapas[etapa]
        $ nome, pt, en = falas[indice]

        add Solid("#000000")
        add Transform(md_narrativa_midia(arquivo), xysize=(1920, 1080), fit="contain"):
            align (0.5, 0.5)

        if not ocultar:
            if indice + 1 < len(falas):
                $ avancar = Function(md_eventos_poses_avancar_md, etapa, indice + 1)
            elif etapa + 1 < len(etapas):
                $ avancar = Function(md_eventos_poses_avancar_md, etapa + 1, 0, nova_midia=True)
            else:
                $ avancar = Function(md_eventos_poses_finalizar_md, npc, nivel)

            frame:
                xpos 120
                ypos 820
                xsize 1680
                padding (30, 22)
                background Solid("#25101890")
                vbox:
                    spacing 12
                    text nome size 34 color "#E9C477"
                    text reputacao_texto_md(pt, en) size 28 color "#FFFFFF" xmaximum 1600

            button:
                xysize (1920, 1080)
                background None
                hover_background None
                action avancar

            key "dismiss" action avancar

        key "K_h" action ToggleScreenVariable("ocultar")

    key "K_ESCAPE" action fechar
    key "game_menu" action fechar


screen md_evento_coracao_cena_md(npc, nivel):
    modal True
    zorder 380
    default indice = 0

    $ titulo, falas = md_eventos_roteiro_cena_md(npc)[nivel - 1]
    $ pasta = md_eventos_pasta_cena_md(npc, nivel)
    $ video = pasta + "final.webm"
    $ imagem_final = pasta + "final.webp"
    $ fechar_cena = Hide("md_evento_coracao_cena_md", md_eventos_fade_cena_md)
    $ exclusiva = md_narrativa_cena_coracao_md(npc, nivel)
    $ pode_abrir = not exclusiva or md_evento_narrativo_pode_abrir_md(npc, nivel)

    add Solid("#000")
    if not pode_abrir:
        timer 0.01 action fechar_cena
    elif indice < len(falas):
        add Transform(md_eventos_cenario_cena_md(pasta, nivel), xysize=(1920, 1080), fit="cover")
        $ retrato = md_eventos_retrato_cena_md(npc)
        if retrato and renpy.loadable(retrato):
            add Transform(retrato, xysize=(640, 735), fit="contain"):
                xalign 0.76
                yalign 0.53

        add Solid("#080609") xysize (1920, 76)
        text __(titulo):
            xalign 0.5
            ypos 22
            size 28
            color "#E9C477"

        $ nome, fala = falas[indice]
        if indice + 1 < len(falas):
            $ avancar = SetScreenVariable("indice", indice + 1)
        elif exclusiva:
            $ avancar = md_evento_narrativo_transicao_final_md(npc, nivel, tela="md_evento_coracao_cena_md")
        elif renpy.loadable(video):
            $ avancar = Function(md_eventos_finalizar_cena_md, npc, nivel, video)
        elif renpy.loadable(imagem_final):
            $ avancar = [SetScreenVariable("indice", indice + 1), With(md_eventos_fade_cena_md)]
        else:
            $ avancar = Function(md_eventos_finalizar_cena_md, npc, nivel)

        frame:
            xfill True
            yalign 1.0
            padding (240, 26)
            background Solid("#0E0A10F2")
            vbox:
                spacing 10
                text __(nome) size 31 color "#E9C477"
                text __(fala) size 28 color "#FFFFFF" xmaximum 1440
                textbutton __("Continuar"):
                    xalign 1.0
                    text_size 25
                    action avancar
    else:
        if renpy.loadable(imagem_final):
            add Transform(imagem_final, xysize=(1920, 1080), fit="cover")
        $ avancar = Function(md_eventos_finalizar_cena_md, npc, nivel)
        textbutton reputacao_texto_md("Concluir cena", "Finish scene"):
            xalign 0.95
            yalign 0.94
            text_size 26
            background Solid("#0E0A10F2")
            padding (22, 12)
            action avancar

    if pode_abrir:
        key "dismiss" action avancar
    key "K_ESCAPE" action fechar_cena
    key "game_menu" action fechar_cena
