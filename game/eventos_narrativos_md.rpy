# Eventos cinematográficos do menu Eventos.
# Cadastre a chave (npc, nível de coração) e as etapas em ordem.
# Cada etapa tem um arquivo e falas no formato (nome, texto PT, texto EN).
# A continuação é opcional e usa o primeiro par completo na ordem indicada.
define MD_EVENTOS_NARRATIVOS_MD = {
    ("silas", 1): {
        "etapas": (
            ("images/cenas/narrativas/armazem_silas_1.png", (
                ("Silas", "Separei os potes antes de fechar o armazém. Falta só acertar a última anotação.", "I sorted the jars before closing the storeroom. Just one last entry to fix."),
                ("Alaric", "E eu aqui, sem saber onde olhar. Você fica bonita demais quando se concentra.", "And here I am not knowing where to look. You get far too pretty when you concentrate."),
                ("Silas", "Anotação é anotação, Alaric. Se eu perder o fio, refaço tudo amanhã.", "An entry is an entry, Alaric. If I lose my place, I redo the whole thing tomorrow."),
                ("Alaric", "Então eu fico quieto e olho. Mas depois você me diz se posso chegar mais perto.", "Then I'll stay quiet and watch. But afterwards you tell me if I may come closer."),
                ("Silas", "Pode ficar. Só não encosta em mim, senão eu erro o número.", "You may stay. Just don't touch me, or I'll get the number wrong."),
            )),
            ("images/cenas/narrativas/armazem_silas_1-1.png", (
                ("Alaric", "Posso te abraçar assim, por trás? Só para você parar de escrever um instante.", "May I hold you from behind like this? Just so you stop writing for a moment."),
                ("Silas", "Pode... só um instante. Ainda tenho três potes para conferir.", "You may... just one moment. I still have three jars to check."),
                ("Alaric", "Três potes. E se eu subir a mão pela sua cintura, quantos sobram?", "Three jars. And if I slide my hand up your waist, how many are left?"),
                ("Silas", "Um. Talvez nenhum, se você continuar.", "One. Maybe none, if you keep going."),
                ("Alaric", "Então deixa eu te mostrar o quanto. Ajoelha aqui, no vão entre as prateleiras.", "Then let me show you how much. Get on your knees here, in the gap between the shelves."),
                ("Silas", "No chão do armazém? Tem poeira.", "On the storeroom floor? It's dusty."),
                ("Alaric", "Eu ponho o meu casaco debaixo dos seus joelhos. E ficamos atrás das prateleiras, ninguém vê.", "I'll put my coat under your knees. And we stay behind the shelves, no one will see."),
                ("Silas", "Não tem porta pra fechar, é isso que me deixa nervosa.", "There's no door to shut, that's what makes me nervous."),
                ("Alaric", "Então a gente faz rápido e baixo. Mas você vai fazer, sim.", "Then we do it quick and quiet. But you're going to do it, yes."),
                ("Silas", "Silas", "Tudo bem... então vamos fazer isso logo, antes que eu mude de ideia.", "All right... then let's get this over with, before I change my mind."),
            )),
        ),
        "cenas_continuacao": (0, 1),
        "nome_continuacao": "Silas",
        "roteiro_continuacao": {
            "inicio": (
                ("npc", "Pronto. Agora temos um momento só nosso.", "There. Now we have a moment to ourselves."),
                ("alaric", "Isso, de joelhos. Me dá esse caderno... agora põe a mão em mim.", "That's it, on your knees. Give me that ledger... now put your hand on me."),
                ("npc", "Aqui no chão? Desculpa, minha mão tá tremendo.", "Here on the floor? Sorry, my hand is shaking."),
                ("alaric", "Tá perfeito. Só aperta um pouco mais... devagar.", "It's perfect. Just squeeze a little harder... slowly."),
                ("npc", "É a primeira vez que eu faço isso de joelho, no meio do armazém, sem porta nenhuma.", "It's the first time I've done this on my knees, in the middle of a storeroom, with no door at all."),
                ("alaric", "Nem parece. Olha pra mim. Continua... isso, desse jeito. Tô gostando muito.", "You don't seem it. Look at me. Keep going... yes, just like that. I'm enjoying this a lot."),
                ("npc", "Fala baixo, o guarda da noite faz ronda aqui perto.", "Keep your voice down, the night guard patrols near here."),
                ("alaric", "Deixa ele rondar. Você me olhando de baixo assim tá me deixando louco.", "Let him patrol. You looking up at me like that is driving me crazy."),
                ("npc", "Alaric... então segura no meu cabelo. E não para de falar comigo.", "Alaric... then hold my hair. And don't stop talking to me."),
            ),
            "final": (
                ("alaric", "Isso, isso... não para. Vou gozar, Silas.", "Yes, yes... don't stop. I'm going to come, Silas."),
                ("npc", "Pode. Eu seguro.", "Go ahead. I've got you."),
                ("alaric", "Ah... merda...", "Ah... fuck..."),
                ("npc", "Peguei. Um pouco foi na minha cara.", "Got it. Some of it landed on my face."),
                ("alaric", "Obrigado. Sério, obrigado... você ficou uma delícia assim, de joelho, com o meu gozo na cara.", "Thank you. Really, thank you... you looked delicious like that, on your knees, with my cum on your face."),
                ("npc", "Não limpa ainda. Ainda falta acertar a última anotação.", "Don't wipe it yet. Still one last entry to fix."),
            ),
        },
    },
}

# Roteiros opcionais da galeria Cenas, por (tipo, npc, número da cena).
# Cada fala usa ("npc" ou "alaric", texto PT, texto EN), com 7 falas no início e 3 no final.
define MD_NARRATIVA_DIALOGOS_MD = {}


init python:
    def md_evento_narrativo_dados_md(npc, nivel):
        evento = MD_EVENTOS_NARRATIVOS_MD.get((npc, nivel))
        if evento and evento["etapas"] and all(falas and renpy.loadable(arquivo) for arquivo, falas in evento["etapas"]):
            return evento
        return None

    def md_evento_narrativo_pode_abrir_md(npc, nivel):
        return (
            md_eventos_disponivel_md(npc, nivel)
            or (md_eventos_feito_md(npc, nivel) and not md_narrativa_cena_coracao_md(npc, nivel))
        )

    def md_evento_narrativo_transicao_final_md(npc, nivel, evento=None, tela="md_evento_narrativo_md"):
        evento = evento or {}
        cena = md_narrativa_cena_coracao_md(npc, nivel)
        numeros = evento.get("cenas_continuacao", ())
        if cena is None and numeros:
            catalogo = md_narrativa_catalogo(npc, tipo="npc", incluir_cena_zero=0 in numeros)
            pares = {par[0]: par for par in catalogo}
            cena = next((pares[numero] for numero in numeros if numero in pares), None)
        if cena:
            numero, inicio, final = cena
            nome = evento.get("nome_continuacao", MD_EVENTOS_NOMES_MD.get(npc, npc))
            return [
                Hide(tela),
                Show("md_cenas_narrativas_visualizador", md_eventos_fade_cena_md,
                     _tag="md_evento_narrativo_continuacao_md", numero=numero, inicio=inicio, final=final,
                     personagem_id=npc, tipo="npc", nome_personagem=nome,
                     evento_coracao=nivel)
            ]
        return Function(md_eventos_finalizar_cena_md, npc, nivel, tela=tela)


screen md_evento_narrativo_md(npc, nivel):
    modal True
    zorder 380
    default etapa = 0
    default indice = 0
    default ocultar = False
    $ fechar = Hide("md_evento_narrativo_md", md_eventos_fade_cena_md)
    $ evento = md_evento_narrativo_dados_md(npc, nivel)

    if not evento or not md_evento_narrativo_pode_abrir_md(npc, nivel):
        timer 0.01 action fechar
    else:
        $ arquivo, falas = evento["etapas"][etapa]
        $ nome, pt, en = falas[indice]

        add Transform(arquivo, xysize=(1920, 1080), fit="cover")

        if not ocultar:
            if indice + 1 < len(falas):
                $ avancar = SetScreenVariable("indice", indice + 1)
            elif etapa + 1 < len(evento["etapas"]):
                $ avancar = [SetScreenVariable("etapa", etapa + 1), SetScreenVariable("indice", 0), With(md_eventos_fade_cena_md)]
            else:
                $ avancar = md_evento_narrativo_transicao_final_md(npc, nivel, evento)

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
