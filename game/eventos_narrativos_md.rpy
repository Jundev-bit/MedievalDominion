# Eventos cinematográficos do menu Eventos.
# Cadastre a chave (npc, nível de coração) e as etapas em ordem.
# Cada etapa tem um arquivo e falas no formato (nome, texto PT, texto EN).
# A continuação é opcional e usa o primeiro par completo na ordem indicada.
define MD_EVENTOS_NARRATIVOS_MD = {
    ("silas", 1): {
        "etapas": (
            ("images/cenas/narrativas/armazem_silas_1.png", (
                ("Silas", "Separei os potes antes de fechar o armazém. Falta só acertar a última anotação.", "I sorted the jars before closing the storeroom. There's just one last entry to fix."),
                ("Alaric", "Pode deixar essa comigo. Você já fez bastante por hoje.", "Leave that one to me. You've done plenty for today."),
                ("Silas", "Obrigada. Quando terminarmos, gostaria que você ficasse mais um pouco.", "Thank you. I'd like you to stay a little longer when we're done."),
            )),
            ("images/cenas/narrativas/armazem_silas_2.png", (
                ("Alaric", "Posso te abraçar assim?", "May I hold you like this?"),
                ("Silas", "Pode. Eu estava esperando você chegar mais perto.", "You may. I was waiting for you to come closer."),
                ("Alaric", "Quer que a gente fique a sós e se beije?", "Would you like some time alone together, and a kiss?"),
                ("Silas", "Quero, sim. Feche a porta e venha comigo.", "I would. Close the door and come with me."),
            )),
        ),
        "cenas_continuacao": (0, 1),
        "nome_continuacao": "Silas",
        "roteiro_continuacao": {
            "inicio": (
                ("npc", "Pronto. Agora temos um momento só nosso.", "There. Now we have a moment to ourselves."),
                ("alaric", "Você prefere que eu fique aqui?", "Would you like me to stay here?"),
                ("npc", "Prefiro que chegue mais perto.", "I'd rather you came closer."),
                ("alaric", "Assim?", "Like this?"),
                ("npc", "Assim. Posso segurar a sua mão?", "Just like that. May I hold your hand?"),
                ("alaric", "Claro. Estou aqui com você.", "Of course. I'm right here with you."),
                ("npc", "Então venha me beijar, Alaric.", "Then come kiss me, Alaric."),
            ),
            "final": (
                ("npc", "Vou lembrar desta noite com carinho.", "I'll remember tonight fondly."),
                ("alaric", "Eu também, Silas.", "So will I, Silas."),
                ("npc", "Fique comigo mais um instante.", "Stay with me a little longer."),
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
