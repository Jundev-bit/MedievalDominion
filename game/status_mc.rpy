# ==========================================
# MEDIEVAL DOMINION - ATRIBUTOS DE ALARIC
# ==========================================

# VIDA
default vida_alaric = 100
default vida_max_alaric = 100

# MANA
default mana_alaric = 50
default mana_max_alaric = 50

# COMBATE
default ataque_base_alaric = 10
default defesa_base_alaric = 5


# ==========================================
# TELA DE STATUS
# ==========================================

screen status_alaric():

    modal True
    zorder 200

    # Fundo escuro
    add ("#000000DD")

    # Interface centralizada
    fixed:
        xsize 1820
        ysize 832
        xalign 0.5
        yalign 0.5

        # IMAGEM PRINCIPAL
        add ("images/ui/menu/status_mc_eng.png" if _preferences.language == "english" else "images/ui/menu/status_mc.jpg") xysize (1820, 832)

        # ==========================================
        # SLOTS DE EQUIPAMENTOS
        # ==========================================

        # ELMO
        use slot_equipamento_mc("elmo", 421, 198, 125)

        # MAO ESQUERDA - ARMA DE UMA MAO OU ESCUDO
        use slot_equipamento_mc("mao_esquerda", 235, 485, 125)

        # MAO DIREITA - ARMA DE UMA MAO, ESCUDO OU ARMA DE DUAS MAOS
        use slot_equipamento_mc("mao_direita", 606, 485, 125)

        # PEITORAL
        use slot_equipamento_mc("peitoral", 420, 376, 130)

        # BOTAS
        use slot_equipamento_mc("botas", 425, 605, 125)


        # ======================================
        # DIREITA - ATRIBUTOS DINAMICOS
        # ======================================

        # VIDA
        text "{}/{}".format(min(vida_alaric, md_sobrevivencia_max_hp_md()), md_sobrevivencia_max_hp_md()):
            xpos 1480
            ypos 242
            xsize 240
            text_align 1.0
            size 29
            color "#FFFFFF"

        # MANA
        text "{}/{}".format(min(mana_alaric, md_sobrevivencia_max_mana_md()), md_sobrevivencia_max_mana_md()):
            xpos 1480
            ypos 340
            xsize 240
            text_align 1.0
            size 29
            color "#FFFFFF"

        # ==========================================
        # BARRA DINAMICA DE VIDA
        # ==========================================

        bar:
            value AnimatedValue(
                value=max(0, min(vida_alaric, md_sobrevivencia_max_hp_md())),
                range=md_sobrevivencia_max_hp_md(),
                delay=0.5
            )

            xpos 952
            ypos 302
            xsize 772
            ysize 16

            left_bar Solid("#C82E39")
            right_bar Solid("#00000000")

            left_gutter 0
            right_gutter 0

            thumb None
            thumb_shadow None

        # ==========================================
        # BARRA DINAMICA DE MANA
        # ==========================================

        bar:
            value AnimatedValue(
                value=max(0, min(mana_alaric, md_sobrevivencia_max_mana_md())),
                range=md_sobrevivencia_max_mana_md(),
                delay=0.5
            )

            xpos 952
            ypos 399
            xsize 772
            ysize 16

            left_bar Solid("#347ED8")
            right_bar Solid("#00000000")

            left_gutter 0
            right_gutter 0

            thumb None
            thumb_shadow None

        # ATAQUE
        text str(md_sobrevivencia_ataque_md()):
            xpos 1500
            ypos 448
            xsize 220
            text_align 1.0
            size 29
            color "#FFFFFF"

        # DEFESA
        text str(md_sobrevivencia_defesa_md()):
            xpos 1500
            ypos 522
            xsize 220
            text_align 1.0
            size 29
            color "#FFFFFF"

        # Modificadores ativos de combate e ferimentos, sem alterar a arte base.
        if md_sobrevivencia_buff_texto_md():
            text md_sobrevivencia_buff_texto_md():
                xpos 955
                ypos 690
                xsize 555
                size 18
                color "#F4D28A"

        # Progresso de XP no painel de atributos (sem alterar a arte base).
        text "LEVEL {}".format(nivel_alaric):
            xpos 960
            ypos 555
            size 24
            color "#F4D28A"
            bold True

        text ("XP: " + md_xp_progresso_texto_md()):
            xpos 1240
            ypos 555
            size 23
            color "#FFFFFF"

        if not md_xp_no_maximo_md():
            bar:
                value StaticValue(
                    max(0, int(xp_alaric)),
                    md_xp_necessario_md()
                )
                xpos 955
                ypos 588
                xsize 765
                ysize 10
                left_bar Solid("#E6B34C")
                right_bar Solid("#473039")
                thumb None

        # ======================================
        # BOTAO ARVORE DE HABILIDADES
        # ======================================

        button:
            xpos 944
            ypos 606
            xsize 786
            ysize 88

            background None
            hover_background Solid("#FFFFFF10")

            action Show("arvore_habilidades_alaric")

        # ======================================
        # BOTAO VOLTAR
        # ======================================

        button:
            xpos 1550
            ypos 720
            xsize 190
            ysize 60

            background None
            hover_background Solid("#FFFFFF10")

            action [Hide("detalhe_habilidade_mc"), Hide("arvore_habilidades_alaric"), Hide("janela_equipamentos_mc"), Hide("status_alaric")]

    # ESC fecha a tela
    key "K_ESCAPE" action [Hide("detalhe_habilidade_mc"), Hide("arvore_habilidades_alaric"), Hide("janela_equipamentos_mc"), Hide("status_alaric")]

# ==========================================
# SLOT DINAMICO DE EQUIPAMENTOS
# ==========================================

screen slot_equipamento_mc(tipo, x, y, tamanho):

    $ migracao_equipamentos = md_normalizar_equipamentos_mc()
    $ bloqueado = md_mao_bloqueada_mc(tipo)
    $ equipado = equipamentos_equipados.get("mao_direita" if bloqueado else tipo)
    $ dados = CATALOGO_EQUIPAMENTOS.get(equipado, {})
    $ icone_padrao = "images/ui/hud/slot_{}.png".format(tipo)
    $ nome_slot = NOMES_SLOTS.get(tipo, tipo)

    button:

        xpos x
        ypos y

        xsize tamanho
        ysize tamanho

        padding (0, 0)

        background None
        hover_background Solid("#FFFFFF12")

        action Show("janela_equipamentos_mc", tipo=tipo)

        fixed:

            xsize tamanho
            ysize tamanho

            # Uma arma de duas maos ocupa ambos os slots.
            if bloqueado:
                text __("2 MÃOS"):
                    size 19
                    bold True
                    color "#F4D28A"
                    xalign 0.5
                    yalign 0.5
            elif equipado:
                if dados.get("imagem") and renpy.loadable(dados["imagem"]):
                    add Transform(
                        dados["imagem"],
                        xysize=(100, 100),
                        fit="contain"
                    ):
                        xalign 0.5
                        yalign 0.5
                else:
                    text __(dados.get("nome", "Equipado")):
                        size 16
                        xalign 0.5
                        yalign 0.5
                        text_align 0.5
                        color "#F4D28A"
            else:
                if renpy.loadable(icone_padrao):
                    add Transform(
                        icone_padrao,
                        xysize=(78, 78),
                        fit="contain"
                    ):
                        xalign 0.5
                        yalign 0.5
                else:
                    text __(nome_slot):
                        size 18
                        color "#F4D28A"
                        xalign 0.5
                        yalign 0.5
