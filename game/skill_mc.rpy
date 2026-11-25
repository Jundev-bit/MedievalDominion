
# ==========================================
# MEDIEVAL DOMINION - ARVORE DE HABILIDADES
# ==========================================

default nivel_alaric = 1
default pontos_habilidade_mc = 1
default niveis_habilidades_mc = {}

init python:

    LIMITE_PONTOS_HABILIDADE_MC = 10
    NIVEL_MAXIMO_ALARIC = 10

    # ==========================================
    # CATALOGO DE HABILIDADES
    # ID, NOME, NIVEL NECESSARIO, DESCRICAO
    # ==========================================

    ARVORE_HABILIDADES_MC = {

        "Guerreiro": [
            ("corte_poderoso", "Corte Poderoso", 2, "Executa um poderoso golpe físico contra o inimigo."),
            ("proteção", "Proteção", 3, "Aumenta a capacidade defensiva de Alaric."),
            ("resistencia", "Resistência", 4, "Aprimora a resistência física do personagem."),
            ("golpe_duplo", "Golpe Duplo", 5, "Executa dois ataques consecutivos."),
            ("grito_guerra", "Grito de Guerra", 6, "Fortalece temporariamente o poder de ataque."),
            ("contra_ataque", "Contra-ataque", 8, "Permite revidar um ataque inimigo."),
            ("quebra_armadura", "Quebra de Armadura", 10, "Reduz a defesa do inimigo."),
            ("furia", "Fúria", 10, "Libera um estado de fúria que fortalece os ataques físicos."),
        ],

        "Mago": [
            ("projetil_arcano", "Projétil Arcano", 2, "Dispara um projétil de energia mágica."),
            ("bola_fogo", "Bola de Fogo", 3, "Lança uma esfera de fogo contra o inimigo."),
            ("suporte_magico", "Cura Mágica", 4, "Utiliza energia mágica para recuperar Vida."),
            ("lanca_gelo", "Lança de Gelo", 5, "Dispara uma lança congelante."),
            ("barreira_arcana", "Barreira Arcana", 6, "Cria uma barreira de proteção mágica."),
            ("magia_elemental", "Domínio Elemental", 8, "Fortalece o poder das magias elementais."),
            ("corrente_eletrica", "Corrente Elétrica", 10, "Libera uma poderosa descarga elétrica."),
            ("meteoro", "Meteoro", 10, "Invoca um meteoro de grande poder destrutivo."),
        ],

        "Ladino": [
            ("golpe_furtivo", "Golpe Furtivo", 2, "Executa um ataque rápido e preciso."),
            ("furtividade", "Furtividade", 3, "Aprimora a capacidade de permanecer oculto."),
            ("agilidade", "Agilidade", 4, "Aumenta a velocidade de movimentação."),
            ("lamina_envenenada", "Lâmina Envenenada", 5, "Aplica veneno aos ataques."),
            ("esquiva_rapida", "Esquiva Rápida", 6, "Aprimora a capacidade de evitar ataques."),
            ("ataque_costas", "Ataque pelas Costas", 8, "Executa um ataque oportunista contra o inimigo."),
            ("corte_hemorragico", "Corte Hemorrágico", 10, "Provoca sangramento no inimigo."),
            ("danca_morte", "Dança da Morte", 10, "Executa uma sequência de ataques velozes e letais."),
        ],
    }

    # ==========================================
    # POSICAO DOS ICONES NA IMAGEM
    # ==========================================

    POSICOES_HABILIDADES_MC = {
        "Guerreiro": 148,
        "Mago": 407,
        "Ladino": 654,
    }


    # ==========================================
    # BUSCAR HABILIDADE
    # ==========================================

    def buscar_habilidade_mc(classe, habilidade):

        for dados in ARVORE_HABILIDADES_MC.get(classe, []):

            if dados[0] == habilidade:
                return dados

        return None


    # ==========================================
    # VERIFICAR HABILIDADE APRENDIDA
    # ==========================================

    def habilidade_aprendida_mc(habilidade):

        return niveis_habilidades_mc.get(habilidade, 0) > 0


    # ==========================================
    # CALCULAR PONTOS GASTOS
    # ==========================================

    def pontos_gastos_habilidades_mc():

        return sum(
            max(0, valor)
            for valor in niveis_habilidades_mc.values()
        )


    # ==========================================
    # CALCULAR PONTOS DISPONIVEIS
    # ==========================================

    def pontos_disponiveis_habilidades_mc():

        limite = min(
            LIMITE_PONTOS_HABILIDADE_MC,
            max(0, nivel_alaric)
        )

        return max(0, limite - pontos_gastos_habilidades_mc())


    # ==========================================
    # VERIFICAR DESBLOQUEIO
    # ==========================================

    def pode_desbloquear_habilidade_mc(classe, habilidade):

        dados = buscar_habilidade_mc(classe, habilidade)

        if dados is None:
            return False

        if habilidade_aprendida_mc(habilidade):
            return False

        if nivel_alaric < dados[2]:
            return False

        if pontos_disponiveis_habilidades_mc() < 1:
            return False

        return True


    # ==========================================
    # DESBLOQUEAR HABILIDADE
    # ==========================================

    def desbloquear_habilidade_mc(classe, habilidade):

        global pontos_habilidade_mc

        if not pode_desbloquear_habilidade_mc(classe, habilidade):
            return

        renpy.retain_after_load()

        niveis_habilidades_mc[habilidade] = 1

        pontos_habilidade_mc = pontos_disponiveis_habilidades_mc()

        renpy.restart_interaction()


    # ==========================================
    # RECEBER PONTOS AO SUBIR DE NIVEL
    # PREPARACAO PARA O COLISEU
    # ==========================================

    def registrar_nivel_habilidades_mc(novo_nivel):

        global nivel_alaric
        global pontos_habilidade_mc

        novo_nivel = min(novo_nivel, NIVEL_MAXIMO_ALARIC)

        if novo_nivel <= nivel_alaric:
            return

        renpy.retain_after_load()

        nivel_alaric = novo_nivel

        pontos_habilidade_mc = pontos_disponiveis_habilidades_mc()

        renpy.restart_interaction()


# ==========================================
# ESTILO DOS BOTOES
# ==========================================

style md_habilidade_button:

    background Solid("#572131")
    hover_background Solid("#D4A65A")
    insensitive_background Solid("#301922")


style md_habilidade_button_text:

    size 23
    color "#F4D28A"
    hover_color "#290C17"
    insensitive_color "#917881"

    xalign 0.5
    yalign 0.5
    text_align 0.5


# ==========================================
# TELA PRINCIPAL DA ARVORE DE HABILIDADES
# ==========================================

screen arvore_habilidades_alaric():

    modal True
    zorder 220

    fixed:

        xsize 1000
        ysize 980

        xalign 0.5
        yalign 0.5

        # IMAGEM PRINCIPAL

        add ("images/ui/menu/skill_tree_eng.png" if _preferences.language == "english" else "images/ui/menu/skill_tree.png"):
            xysize (1000, 900)

        # ==========================================
        # CRIAR OS 24 SLOTS CLICAVEIS
        # ==========================================

        for classe, habilidades in ARVORE_HABILIDADES_MC.items():

            for indice, dados in enumerate(habilidades):

                $ habilidade = dados[0]
                $ requisito = dados[2]

                # POSICAO DO SLOT

                $ slot_x = 223 + indice * 94
                $ slot_y = POSICOES_HABILIDADES_MC[classe]

                # VERIFICAR O ESTADO

                $ aprendida = habilidade_aprendida_mc(habilidade)
                $ disponivel = pode_desbloquear_habilidade_mc(classe, habilidade)

                # APRENDIDA - SEM CAMADA ESCURA

                if aprendida:

                    $ camada = "#00000000"
                    $ camada_hover = "#FFFFFF18"

                # DISPONIVEL PARA DESBLOQUEAR

                elif disponivel:

                    $ camada = "#00000044"
                    $ camada_hover = "#00000020"

                # BLOQUEADA

                else:

                    $ camada = "#000000BB"
                    $ camada_hover = "#00000099"

                # AREA CLICAVEL SOBRE O ICONE

                button:

                    xpos slot_x
                    ypos slot_y

                    xsize 78
                    ysize 80

                    padding (0, 0)

                    background Solid(camada)
                    hover_background Solid(camada_hover)

                    action Show(
                        "detalhe_habilidade_mc",
                        classe=classe,
                        habilidade=habilidade
                    )

                # NIVEL NECESSARIO

                text "Nv. {}".format(requisito):

                    xpos (slot_x + 39)
                    ypos (slot_y + 85)

                    xanchor 0.5

                    size 16

                    color ("#92D28C" if aprendida else "#E9C477")

        # ==========================================
        # PAINEL INFERIOR
        # ==========================================

        add Solid("#290C17"):

            xpos 0
            ypos 900

            xsize 1000
            ysize 80

        text __("Nível: {}").format(nivel_alaric):

            xpos 25
            ypos 908

            size 24
            color "#F4D28A"

        text ("XP: " + md_xp_progresso_texto_md()):
            xpos 310
            ypos 908
            size 22
            color "#F4D28A"

        text __("Pontos disponíveis: {}").format(pontos_disponiveis_habilidades_mc()):

            xpos 25
            ypos 942

            size 22
            color "#E9C477"

        text __("Pontos gastos: {}/10").format(pontos_gastos_habilidades_mc()):

            xpos 310
            ypos 930

            size 22
            color "#F4D28A"

        # ==========================================
        # BOTAO TEMPORARIO DE TESTE
        # ==========================================

        if config.developer:

            textbutton _("+1 NÍVEL"):

                xpos 550
                ypos 915

                xsize 165
                ysize 55

                style "md_habilidade_button"

                sensitive nivel_alaric < NIVEL_MAXIMO_ALARIC

                action Function(
                    registrar_nivel_habilidades_mc,
                    nivel_alaric + 1
                )

        # ==========================================
        # BOTAO VOLTAR
        # ==========================================

        textbutton _("← VOLTAR"):

            xpos 740
            ypos 910

            xsize 240
            ysize 60

            style "md_habilidade_button"

            text_size 28
            text_bold True

            action Hide("arvore_habilidades_alaric")

    key "K_ESCAPE" action Hide("arvore_habilidades_alaric")


# ==========================================
# JANELA DE DESCRICAO DA HABILIDADE
# ==========================================

screen detalhe_habilidade_mc(classe, habilidade):

    modal True
    zorder 230

    $ dados = buscar_habilidade_mc(classe, habilidade)

    $ aprendida = habilidade_aprendida_mc(habilidade)

    $ disponivel = pode_desbloquear_habilidade_mc(classe, habilidade)

    # ESCURECE A ARVORE AO FUNDO

    add Solid("#00000088")

    frame:

        xalign 0.5
        yalign 0.5

        xsize 760
        ysize 480

        background Solid("#290C17FA")

        padding (35, 30)

        vbox:

            spacing 18
            xfill True

            if dados:

                # CLASSE

                text __(classe):

                    size 25
                    color "#E9C477"
                    xalign 0.5

                # NOME DA HABILIDADE

                text __(dados[1]):

                    size 36
                    bold True
                    color "#F4D28A"
                    xalign 0.5

                # DESCRICAO

                text __(dados[3]):

                    size 26
                    color "#FFFFFF"

                    xmaximum 680

                # REQUISITOS

                text __("Nível necessário: {}").format(dados[2]):

                    size 24
                    color "#E9C477"

                text _("Custo: 1 ponto de habilidade"):

                    size 24
                    color "#E9C477"

                text __("Pontos disponíveis: {}").format(pontos_disponiveis_habilidades_mc()):

                    size 24
                    color "#F4D28A"

                # ==================================
                # ESTADO DA HABILIDADE
                # ==================================

                if aprendida:

                    text _("HABILIDADE APRENDIDA"):

                        size 25
                        bold True
                        color "#92D28C"
                        xalign 0.5

                elif nivel_alaric < dados[2]:

                    text _("Nível insuficiente."):

                        size 24
                        color "#DF7777"
                        xalign 0.5

                elif pontos_disponiveis_habilidades_mc() < 1:

                    text _("Pontos de habilidade insuficientes."):

                        size 23
                        color "#DF7777"
                        xalign 0.5

            # ==================================
            # BOTOES
            # ==================================

            hbox:

                spacing 20
                xalign 0.5

                # APARECE SOMENTE QUANDO DISPONIVEL

                if disponivel:

                    textbutton _("DESBLOQUEAR"):

                        xsize 300
                        ysize 60

                        style "md_habilidade_button"

                        text_bold True

                        action Function(
                            desbloquear_habilidade_mc,
                            classe,
                            habilidade
                        )

                textbutton _("← VOLTAR"):

                    xsize 220
                    ysize 60

                    style "md_habilidade_button"

                    action Hide("detalhe_habilidade_mc")

    key "K_ESCAPE" action Hide("detalhe_habilidade_mc")
