# -*- coding: utf-8 -*-
# First-visit workshop tutorials. Per-save, read-only lessons.
default md_tutoriais_salas_vistos_md = []

init python:
    MD_TUTORIAL_SALAS_MD = {
        "alquimia": (
            ("Alaric, esta é a sala de alquimia. Aqui podemos preparar poções de vida, mana e outros efeitos.", "Alaric, this is the alchemy room. Here we can brew health, mana and other potions."),
            ("Clique no ícone do caldeirão, escolha uma receita e selecione os ingredientes. As ervas precisam estar no armazém, não apenas no seu inventário.", "Click the cauldron icon, choose a recipe and select its ingredients. Herbs must be in the warehouse, not just in your inventory."),
            ("Durante a fabricação, clique no círculo quando o anel exterior coincidir com ele. São 15 alvos e você precisa de pelo menos 60% de precisão.", "During crafting, click each circle as its outer ring meets it. There are 15 targets and you need at least 60% accuracy."),
            ("Os ingredientes são consumidos ao iniciar. Confira a receita antes de começar. Você pode consultar o manual no seu quarto sempre que precisar.", "Ingredients are consumed when you start. Check your recipe first. You can consult the manual in your room whenever you need it."),
        ),
        "ferreiro": (
            ("Alaric, esta é a forja da mansão. Aqui podemos fabricar armas e equipamentos para suas aventuras.", "Alaric, this is the manor smithy. Here we can craft weapons and equipment for your adventures."),
            ("Abra o painel da forja, escolha um projeto e confira os materiais no armazém. Novas receitas podem ser obtidas com Freya.", "Open the smithy panel, choose a project and check the warehouse materials. New recipes can be obtained from Freya."),
            ("Quando o marcador estiver dentro da área verde, pressione ESPAÇO para martelar. A barra acelera a cada acerto. O número de acertos necessários depende do projeto.", "When the marker is inside the green zone, press SPACE to strike. The bar speeds up with each hit. The required number of hits depends on the project."),
            ("Tenha cuidado com os erros: a fabricação pode falhar e consumir os materiais. Depois de concluir, abra o painel de status para equipar o item.", "Be careful with mistakes: crafting may fail and consume your materials. Once finished, open the status panel to equip the item."),
        ),
        "destilaria": (
            ("Alaric, a destilaria é uma das fontes de renda da família Valerius. Podemos produzir hidromel, cerveja, vinho e whisky.", "Alaric, the distillery is one of the Valerius family's sources of income. We can produce mead, beer, wine and whisky."),
            ("Abra o painel da destilaria e escolha a bebida. Se faltar algum ingrediente, use Comprar Ingredientes. As encomendas chegam ao armazém no dia seguinte.", "Open the distillery panel and choose a drink. If you need ingredients, use Buy Ingredients. Orders arrive at the warehouse the following day."),
            ("Na produção manual, segure e solte ESPAÇO para controlar a temperatura e mantê-la na área verde. Ao concluir a fabricação, você domina a receita.", "In manual production, hold and release SPACE to control the temperature and keep it in the green zone. Completing production masters the recipe."),
            ("Depois, defina metas automáticas e contrate trabalhadores no escritório. A capacidade depende da mão de obra e da moral, com limite de 25 trabalhadores.", "Then set automatic production targets and hire workers in the office. Capacity depends on staffing and morale, with a limit of 25 workers."),
            ("As bebidas são produzidas e vendidas na virada do dia, conforme os ingredientes disponíveis. Reserve ouro para pagar 100 moedas por trabalhador a cada semana.", "Drinks are produced and sold at the day change, according to available ingredients. Reserve 100 gold per worker each week for wages."),
        ),
    }

    def md_tutorial_sala_pendente_md(local):
        if not hud_desbloqueada or local not in MD_TUTORIAL_SALAS_MD or local in md_tutoriais_salas_vistos_md:
            return False
        negocio = negocio_do_comodo_md(local)
        return negocio is None or negocio_ativo_md(negocio)

    def md_tutorial_sala_pode_abrir_md(local):
        return (
            comodo_atual == local
            and md_tutorial_sala_pendente_md(local)
            and not md_combate_diario_md
            and not md_monstros_ofertas_md
            and not renpy.get_screen("md_tutorial_sala_md")
        )

    def md_tutorial_sala_abrir_md(local):
        if md_tutorial_sala_pode_abrir_md(local):
            renpy.show_screen("md_tutorial_sala_md", local=local)
            renpy.restart_interaction()

    def md_tutorial_sala_concluir_md(local):
        if local not in md_tutoriais_salas_vistos_md:
            md_tutoriais_salas_vistos_md.append(local)
            renpy.retain_after_load()
        renpy.hide_screen("md_tutorial_sala_md")
        renpy.restart_interaction()

screen md_tutorial_sala_md(local):
    modal True
    zorder 280
    default indice = 0
    if comodo_atual == local and md_tutorial_sala_pendente_md(local):
        $ falas = MD_TUTORIAL_SALAS_MD[local]
        $ atual = min(indice, len(falas) - 1)
        $ pt, en = falas[atual]
        frame:
            xpos 650
            ypos 700
            xsize 1170
            padding (28, 24)
            background Solid("#251018EE")
            vbox:
                spacing 18
                hbox:
                    spacing 30
                    text "Silas" size 36 color "#E9C477" bold True
                    text "{} / {}".format(atual + 1, len(falas)) size 23 color "#D9C7AD" yalign 0.5
                text reputacao_texto_md(pt, en) size 30 color "#F1E8D8" xmaximum 1114
                hbox:
                    spacing 35
                    if atual + 1 < len(falas):
                        textbutton reputacao_texto_md("Continuar", "Continue"):
                            action SetScreenVariable("indice", atual + 1)
                    else:
                        textbutton reputacao_texto_md("Concluir", "Finish"):
                            action Function(md_tutorial_sala_concluir_md, local)
                    textbutton reputacao_texto_md("Pular explicação", "Skip explanation"):
                        action Function(md_tutorial_sala_concluir_md, local)
    else:
        timer 0.01 modal False action Hide("md_tutorial_sala_md")
