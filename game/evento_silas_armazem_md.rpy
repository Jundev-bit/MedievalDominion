# O primeiro coração da Silas usa a cena 0, ou a cena 1 se a zero estiver incompleta.
define MD_EVENTO_SILAS_IMAGENS_MD = (
    "images/cenas/narrativas/armazem_silas_1.png",
    "images/cenas/narrativas/armazem_silas_2.png",
)

define MD_EVENTO_SILAS_ARMAZEM_MD = (
    (
        ("Silas", "Separei os potes antes de fechar o armazém. Falta só acertar a última anotação.", "I sorted the jars before closing the storeroom. There's just one last entry to fix."),
        ("Alaric", "Pode deixar essa comigo. Você já fez bastante por hoje.", "Leave that one to me. You've done plenty for today."),
        ("Silas", "Obrigada. Quando terminarmos, gostaria que você ficasse mais um pouco.", "Thank you. I'd like you to stay a little longer when we're done."),
    ),
    (
        ("Alaric", "Posso te abraçar assim?", "May I hold you like this?"),
        ("Silas", "Pode. Eu estava esperando você chegar mais perto.", "You may. I was waiting for you to come closer."),
        ("Alaric", "Quer que a gente fique a sós e se beije?", "Would you like some time alone together, and a kiss?"),
        ("Silas", "Quero, sim. Feche a porta e venha comigo.", "I would. Close the door and come with me."),
    ),
)

define MD_EVENTO_SILAS_CONTINUACAO_MD = {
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
}

init python:
    def md_evento_silas_armazem_disponivel_md():
        return md_eventos_disponivel_md("silas", 1) or md_eventos_feito_md("silas", 1)


screen md_evento_silas_armazem_md():
    modal True
    zorder 380
    default etapa = 0
    default indice = 0
    default ocultar = False
    $ fechar = Hide("md_evento_silas_armazem_md", md_eventos_fade_cena_md)

    if not md_evento_silas_armazem_disponivel_md():
        timer 0.01 action fechar
    else:
        $ falas = MD_EVENTO_SILAS_ARMAZEM_MD[etapa]
        $ nome, pt, en = falas[indice]

        add Transform(MD_EVENTO_SILAS_IMAGENS_MD[etapa], xysize=(1920, 1080), fit="cover")

        if not ocultar:
            if indice + 1 < len(falas):
                $ avancar = SetScreenVariable("indice", indice + 1)
            elif etapa == 0:
                $ avancar = [SetScreenVariable("etapa", 1), SetScreenVariable("indice", 0), With(md_eventos_fade_cena_md)]
            else:
                $ cenas = md_narrativa_catalogo("silas", tipo="npc", incluir_cena_zero=True)
                $ cena = next((par for par in cenas if par[0] in (0, 1)), None)
                if cena:
                    $ numero, inicio, final = cena
                    $ avancar = [
                        Hide("md_evento_silas_armazem_md"),
                        Show("md_cenas_narrativas_visualizador", md_eventos_fade_cena_md,
                             _tag="md_evento_silas_continuacao_md", numero=numero, inicio=inicio, final=final,
                             personagem_id="silas", tipo="npc", nome_personagem="Silas", evento_silas=True)
                    ]
                else:
                    $ avancar = Function(md_eventos_finalizar_cena_md, "silas", 1, tela="md_evento_silas_armazem_md")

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
