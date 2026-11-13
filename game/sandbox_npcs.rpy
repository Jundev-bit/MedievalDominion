# ==========================================
# MEDIEVAL DOMINION - EXPLORAÇÃO SANDBOX
# ==========================================
# Este arquivo deve substituir a versão anterior de sandbox_npcs.rpy.
# Não altera game/hud.rpy nem a introdução do script.rpy.

# CONTROLE DIARIO DAS INTERACOES ROMANTICAS
default romance_interacoes_diarias = {}

init python:

    def romance_pode_interagir(npc, tipo, dia):
        chave = (npc, tipo)
        return romance_interacoes_diarias.get(chave, -1) != dia

    def romance_registrar_interacao(npc, tipo, dia):
        chave = (npc, tipo)
        romance_interacoes_diarias[chave] = dia
        renpy.restart_interaction()

screen exploracao_salao():

    zorder 0
    modal False

    add "images/backgrounds/salao_principal_nivel_1_abandonado.png" xysize (1920, 1080)

    # Silas é clicável no salão e desaparece ao começar a conversa.
    if not renpy.get_screen("conversa_silas"):
        imagebutton:
            idle Transform("images/npcs/silas_normal.png", xysize=(330, 650), fit="contain")
            hover Transform("images/npcs/silas_normal.png", xysize=(330, 650), fit="contain")
            xpos 1000
            ypos 330
            action [SetVariable("silas_conhecida", True), Show("conversa_silas")]
            tooltip "Conversar com Silas"

    # Navegação do salão: substitui o menu textual antigo.
    textbutton "Escritório":
        xpos 70
        ypos 860
        text_size 32
        action Return("escritorio")

    textbutton "Relatório financeiro":
        xpos 70
        ypos 935
        text_size 32
        action Return("financas")

    textbutton "Armazém":
        xpos 20
        ypos 690
        text_size 30
        action Show("armazem_deposito")    


screen conversa_silas():

    modal True
    zorder 100
    default fala = "Em que posso ajudá-lo, senhor Alaric?"

    add Solid("#00000088")

        # Silas ampliada durante a conversa
    add "images/npcs/silas_normal.png":
        zoom 1.0
        xalign 0.0
        yalign 0.0
        yoffset 30

    frame:
        xpos 650
        ypos 725
        xsize 1170
        ysize 320
        background Solid("#251018EE")
        padding (30, 20)

        vbox:
            spacing 12

            text "Silas Kaede":
                size 38
                color "#E9C477"

            text fala:
                size 26
                color "#FFFFFF"
                xmaximum 1100

            hbox:
                spacing 18

                                # CONVERSAR
                if romance_pode_interagir("silas", "conversar", dia_atual):

                    textbutton "Conversar":
                        action [
                            Function(romance_registrar_interacao, "silas", "conversar", dia_atual),
                            SetScreenVariable("fala", "A mansão precisa de muitos reparos, senhor.")
                        ]

                else:
                    textbutton "Conversar (já realizado)":
                        action NullAction()


                # FLERTAR
                if romance_pode_interagir("silas", "flertar", dia_atual):

                    textbutton "Flertar":
                        action [
                            Function(romance_registrar_interacao, "silas", "flertar", dia_atual),
                            SetScreenVariable("fala", "Senhor Alaric... que comentário inesperado.")
                        ]

                else:
                    textbutton "Flertar (já realizado)":
                        action NullAction()


                # PRESENTEAR
                if romance_pode_interagir("silas", "presentear", dia_atual):

                    textbutton "Presentear":
                        action [
                            Function(romance_registrar_interacao, "silas", "presentear", dia_atual),
                            SetScreenVariable("fala", "Ainda não temos presentes disponíveis.")
                        ]

                else:
                    textbutton "Presentear (já realizado)":
                        action NullAction()

                textbutton "Ajuda":
                    action SetScreenVariable("fala", "Nossa prioridade é organizar o negócio escolhido e recuperar a mansão.")

                textbutton "Sair":
                    action Hide("conversa_silas")

    key "K_ESCAPE" action Hide("conversa_silas")
