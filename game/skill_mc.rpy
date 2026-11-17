
# ==========================================
# MEDIEVAL DOMINION - ARVORE DE HABILIDADES
# ==========================================

default pontos_habilidade_mc = 0
default niveis_habilidades_mc = {}

init python:

    # ==========================================
    # CATALOGO DE HABILIDADES
    # ==========================================

    ARVORE_HABILIDADES_MC = {

        "Guerreiro": [
            ("corte_poderoso", "Corte Poderoso", "Aprimoramento dos golpes ofensivos."),
            ("proteção", "Proteção", "Treinamento defensivo com armaduras e escudos."),
            ("resistencia", "Resistência", "Treinamento de resistência física."),
        ],

        "Mago": [
            ("projetil_arcano", "Projétil Arcano", "Domínio de ataques com energia arcana."),
            ("magia_elemental", "Magia Elemental", "Domínio das forças elementais."),
            ("suporte_magico", "Suporte Mágico", "Aprimoramento das habilidades de suporte."),
        ],

        "Ladino": [
            ("golpe_furtivo", "Golpe Furtivo", "Treinamento de ataques precisos e furtivos."),
            ("furtividade", "Furtividade", "Aprimoramento das técnicas de ocultação."),
            ("agilidade", "Agilidade", "Treinamento de velocidade e esquiva."),
        ],
    }

    # ==========================================
    # VERIFICAR HABILIDADE
    # ==========================================

    def pode_desbloquear_habilidade_mc(classe, habilidade, nivel):

        if classe not in ARVORE_HABILIDADES_MC:
            return False

        ids_validos = [ramo[0] for ramo in ARVORE_HABILIDADES_MC[classe]]

        if habilidade not in ids_validos:
            return False

        atual = niveis_habilidades_mc.get(habilidade, 0)

        return (
            pontos_habilidade_mc >= 1
            and nivel == atual + 1
            and 1 <= nivel <= 5
        )

    # ==========================================
    # DESBLOQUEAR HABILIDADE
    # ==========================================

    def desbloquear_habilidade_mc(classe, habilidade, nivel):

        global pontos_habilidade_mc

        if not pode_desbloquear_habilidade_mc(classe, habilidade, nivel):
            return

        renpy.retain_after_load()

        pontos_habilidade_mc -= 1

        niveis_habilidades_mc[habilidade] = nivel

        renpy.restart_interaction()

    # ==========================================
    # RECEBER PONTOS DE HABILIDADE
    # ==========================================

    def ganhar_pontos_habilidade_mc(quantidade):

        global pontos_habilidade_mc

        if quantidade <= 0:
            return

        renpy.retain_after_load()

        pontos_habilidade_mc += quantidade

        renpy.restart_interaction()


# ==========================================
# ESTILO DOS BOTOES
# ==========================================

style md_habilidade_button:
    background Solid("#572131")
    hover_background Solid("#D4A65A")
    selected_background Solid("#8F632D")
    insensitive_background Solid("#301922")

style md_habilidade_button_text:
    size 23
    color "#F4D28A"
    hover_color "#290C17"
    selected_color "#FFFFFF"
    insensitive_color "#917881"
    xalign 0.5
    yalign 0.5
    text_align 0.5


# ==========================================
# TELA DA ARVORE DE HABILIDADES
# ==========================================

screen arvore_habilidades_alaric():

    modal True
    zorder 220

    # NENHUMA CLASSE SELECIONADA
    default classe_mc = None

    # ==========================================
    # INTERFACE PRINCIPAL
    # ==========================================

    fixed:

        xsize 1000
        ysize 980

        xalign 0.5
        yalign 0.5

        # IMAGEM DE FUNDO
        add "images/ui/menu/skill_tree.png":
            xysize (1000, 900)

        # ==========================================
        # CLASSE GUERREIRO
        # ==========================================

        button:

            xpos 20
            ypos 38

            xsize 355
            ysize 52

            background None
            hover_background Solid("#FFD70020")
            selected_background Solid("#FFD70030")

            selected classe_mc == "Guerreiro"

            action SetScreenVariable("classe_mc", "Guerreiro")

        # ==========================================
        # CLASSE MAGO
        # ==========================================

        button:

            xpos 20
            ypos 307

            xsize 355
            ysize 52

            background None
            hover_background Solid("#B291EA25")
            selected_background Solid("#B291EA35")

            selected classe_mc == "Mago"

            action SetScreenVariable("classe_mc", "Mago")

        # ==========================================
        # CLASSE LADINO
        # ==========================================

        button:

            xpos 20
            ypos 574

            xsize 355
            ysize 52

            background None
            hover_background Solid("#D17D9125")
            selected_background Solid("#D17D9135")

            selected classe_mc == "Ladino"

            action SetScreenVariable("classe_mc", "Ladino")

        # ==========================================
        # AREA INFERIOR
        # ==========================================

        add Solid("#290C17"):

            xpos 0
            ypos 900

            xsize 1000
            ysize 80

        # ==========================================
        # CLASSE SELECIONADA
        # ==========================================

        if classe_mc is None:

            text "Selecione uma classe":

                xpos 25
                ypos 910

                size 25
                color "#F4D28A"

        else:

            text "Classe selecionada: {}".format(classe_mc):

                xpos 25
                ypos 910

                size 25
                color "#F4D28A"

        # ==========================================
        # PONTOS DE HABILIDADE
        # ==========================================

        text "Pontos disponíveis: {}".format(pontos_habilidade_mc):

            xpos 25
            ypos 945

            size 22
            color "#E9C477"

        # ==========================================
        # BOTAO VOLTAR
        # ==========================================

        textbutton "← VOLTAR":

            xpos 740
            ypos 910

            xsize 240
            ysize 60

            style "md_habilidade_button"

            text_size 28
            text_bold True

            action Hide("arvore_habilidades_alaric")

    # FECHAR COM ESC
    key "K_ESCAPE" action Hide("arvore_habilidades_alaric")
