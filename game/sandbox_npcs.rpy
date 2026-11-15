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

        # Impede repetir a mesma interacao no mesmo dia.
        if romance_interacoes_diarias.get(chave, -1) == dia:
            return

        # Impede flertar com Silas antes de 30 de afinidade.
        if npc == "silas" and tipo == "flertar":

            afinidade_total = (
                renpy.store.silas_coracoes * 100
                + renpy.store.silas_afinidade
            )

            if afinidade_total < 30:
                renpy.notify("Você precisa de 30 de afinidade para flertar com Silas.")
                return

        # Recompensas da Silas.
        if npc == "silas":

            if tipo == "conversar":
                sandbox_silas_conversar()

            elif tipo == "flertar":
                sandbox_silas_flertar()

            elif tipo == "presentear":
                renpy.notify("Sistema de presentes em desenvolvimento.")
                
                return

        # Registra a interacao realizada.
        romance_interacoes_diarias[chave] = dia

        # Atualiza as telas.
        renpy.restart_interaction()


screen exploracao_salao():

    zorder 0
    modal False

    add imagem_cenario_mansao(comodo_atual) xysize (1920, 1080)

    # Verifica automaticamente as obras concluidas
    if obras_reforma:
        timer 0.5 action Function(concluir_reformas) repeat True
    
    # Navegacao entre os comodos
    use menu_navegacao_mansao

        # SETA PARA SUBIR A ESCADA DO HALL
    if comodo_atual == "salao":

        imagebutton:
            idle Transform(
                "images/ui/hud/seta_noroeste.png",
                xysize=(110, 110),
                fit="contain"
            )
            hover Transform(
                "images/ui/hud/seta_noroeste.png",
                xysize=(120, 120),
                fit="contain"
            )

            xpos 180
            ypos 450

            action Function(trocar_comodo_10min, "corredor_superior")
            tooltip "Subir a escada"

    # SETA PARA DESCER AO HALL
    if comodo_atual == "corredor_superior":

        imagebutton:
            idle Transform(
                "images/ui/hud/seta_sul.png",
                xysize=(140, 140),
                fit="contain"
            )

            hover Transform(
                "images/ui/hud/seta_sul.png",
                xysize=(155, 155),
                fit="contain"
            )

            xalign 0.5
            yalign 0.98

            action Function(trocar_comodo_10min, "salao")
            tooltip "Descer ao Hall"

    # ==========================================
    # SETA PARA ENTRAR NO SUBSOLO
    # ==========================================

    if comodo_atual == "salao":

        imagebutton:

            idle Transform(
                "images/ui/hud/seta_leste.png",
                xysize=(110, 110),
                fit="contain"
            )

            hover Transform(
                "images/ui/hud/seta_leste.png",
                xysize=(120, 120),
                fit="contain"
            )

            # Proximo a armadura do salao
            xpos 720
            ypos 570

            action Function(
                trocar_comodo_10min,
                "subsolo"
            )

            tooltip "Descer ao Subsolo"            

    # Silas é clicável no salão e desaparece ao começar a conversa.
    if comodo_atual == "salao" and not renpy.get_screen("conversa_silas"):
        imagebutton:
            # Silas mais próxima da câmera: ~20% maior, mantendo o centro e os pés.
            idle Transform("images/npcs/silas_normal.png", xysize=(400, 780), fit="contain")
            hover Transform("images/npcs/silas_normal.png", xysize=(400, 780), fit="contain")
            xpos 965
            ypos 400
            action [SetVariable("silas_conhecida", True), Show("conversa_silas")]
            tooltip "Conversar com Silas"

    # Navegação do salão: substitui o menu textual antigo.
    

screen conversa_silas(em_master=False):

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
                textbutton "Conversar":
                    action If(
                        romance_pode_interagir("silas", "conversar", dia_atual),
                        [
                            Function(
                                romance_registrar_interacao,
                                "silas", "conversar", dia_atual
                            ),
                            SetScreenVariable(
                                "fala",
                                "A mansão precisa de muitos reparos, senhor."
                            )
                        ],
                        Notify("Você já conversou com Silas hoje.")
                    )

                # FLERTAR
                textbutton "Flertar":
                    action If(
                        (silas_coracoes * 100 + silas_afinidade) < 30,
                        Notify("Você precisa de 30 de afinidade para flertar."),
                        If(
                            romance_pode_interagir("silas", "flertar", dia_atual),
                            [
                                Function(
                                    romance_registrar_interacao,
                                    "silas", "flertar", dia_atual
                                ),
                                SetScreenVariable(
                                    "fala",
                                    "Senhor Alaric... que comentário inesperado."
                                )
                            ],
                            Notify("Você já flertou com Silas hoje.")
                        )
                    )
                
                # PRESENTEAR
                textbutton "Presentear":
                    action If(
                        romance_pode_interagir(
                            "silas", "presentear", dia_atual
                        ),
                        Show("painel_presentes_silas"),
                        Notify("Você já presenteou Silas hoje.")
                    )

                # SAIR
                textbutton "Sair":
                    action Hide("conversa_silas")

            # ACOES DISPONIVEIS APENAS NO MASTER ROOM
            if em_master and comodo_atual == "master_room":

                textbutton "Ações":
                    text_size 28
                    text_color "#E9C477"

                    action Show("painel_acoes_silas")


    key "K_ESCAPE" action Hide("conversa_silas")
