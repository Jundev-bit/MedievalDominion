
# ==========================================
# MEDIEVAL DOMINION - ACOES DA MANSAO
# ==========================================

init python:

    # TROCAR DE COMODO - GASTA 10 MINUTOS
    def trocar_comodo_10min(destino, banheiro_confirmado=False):

        if renpy.store.comodo_atual == destino:
            return

        # Impede entrada em negocios nao comprados, inclusive por atalhos.
        negocio_id = negocio_do_comodo_md(destino)
        if negocio_id is not None and not negocio_ativo_md(negocio_id):
            solicitar_desbloqueio_negocio_md(negocio_id)
            return

        # VERIFICAR ACESSO AO BANHEIRO

        if destino == "banheiro" and not banheiro_confirmado:

            solicitar_entrada_banheiro_md()

            return
            return

        # Preserva o comodo e o horario ao salvar e carregar.
        renpy.retain_after_load()

        if renpy.store.comodo_atual == "master_room":
            renpy.store.md_visitante_master_md = None
        renpy.store.comodo_atual = destino

        avancar_tempo(10)

        # Atualiza as reformas concluidas.
        concluir_reformas()

        # A camada master precisa receber o novo comodo explicitamente.
        # Caso contrario, ela mantem o cenario anterior mesmo quando
        # as barras de navegacao ja mostram o novo local.
        if renpy.get_screen("cenario_personagens_h_md", layer="master"):
            renpy.show_screen("cenario_personagens_h_md", _layer="master", comodo=destino)

        renpy.restart_interaction()


    # DORMIR ATE AS 08:00 DO DIA SEGUINTE
    def dormir_master_room():

        if renpy.store.comodo_atual != "master_room":
            return

        minutos_atuais = (
            renpy.store.hora_atual * 60
            + renpy.store.minuto_atual
        )

        minutos_dormindo = (
            1440 - minutos_atuais + 480
        )

        avancar_tempo(minutos_dormindo)

        # Sleep restores a percentage of effective maximum HP/MP.
        # Injuries still require church treatment.
        md_recuperar_percentual_md(md_descanso_percentual_md())
        concluir_reformas()

        renpy.notify(
            "Voce descansou. Um novo dia comecou!"
        )

        renpy.restart_interaction()


# ==========================================
# BARRAS DE ACOES DO MASTER ROOM
# ==========================================

screen barra_acao_master(nome, tela, posicao):

    button:
        xpos 35
        ypos (805 + posicao * 60 if comodo_atual == "subsolo" else
              800 + posicao * 65)

        xsize 420
        ysize (60 if comodo_atual == "subsolo" else 90)

        background None

        action (Function(solicitar_desbloqueio_negocio_md, "bebidas") if tela == "painel_trabalhadores_md" and not negocio_ativo_md("bebidas") else Show(tela))

        fixed:
            xsize 420
            ysize (60 if comodo_atual == "subsolo" else 90)

            add Transform(
                "images/ui/hud/painel_viagem.png",
                xysize=(420, 60 if comodo_atual == "subsolo" else 90)
            )

            text __(nome):
                xalign 0.5
                yalign 0.5
                xsize 360
                text_align 0.5
                size 30
                bold True
                color "#F4D9A0"
                outlines [(2, "#29130F", 0, 0)]

            if tela == "painel_trabalhadores_md" and not negocio_ativo_md("bebidas"):
                fixed:
                    xpos 365
                    ypos 21
                    xysize (48, 48)

                    use cadeado_negocio_md(48)


# ==========================================
# MENU DE DESCANSO
# ==========================================

screen painel_dormir_master():

    modal True
    zorder 200

    add Solid("#000000BB")

    frame:
        xalign 0.5
        yalign 0.5

        xsize 750

        background Solid("#251018F5")

        padding (45, 35)

        vbox:
            spacing 25

            text "DESCANSAR":
                size 42
                bold True
                color "#F4D9A0"
                xalign 0.5

            text "Deseja descansar ate a manha seguinte?":
                size 27
                color "#FFFFFF"
                xalign 0.5

            textbutton "Dormir ate as 08:00":
                xalign 0.5
                text_size 30

                action [
                    Hide("painel_dormir_master"),
                    Function(dormir_master_room)
                ]

            textbutton "Cancelar":
                xalign 0.5
                text_size 28
                action Hide("painel_dormir_master")

    key "K_ESCAPE" action Hide("painel_dormir_master")


# ==========================================
# MENU PARA CHAMAR NPC
# ==========================================

screen painel_chamar_npc_master():
    modal True
    zorder 200
    add Solid("#000000BB")

    if comodo_atual != "master_room":
        timer 0.01 action Hide("painel_chamar_npc_master")
    else:
        frame:
            align (0.5, 0.5)
            xsize 900
            background Solid("#251018F5")
            padding (40, 30)
            vbox:
                spacing 18
                text reputacao_texto_md("CHAMAR MORADOR", "INVITE RESIDENT"):
                    size 38
                    bold True
                    color "#F4D9A0"
                    xalign 0.5
                text reputacao_texto_md("Quem deseja convidar aos seus aposentos?", "Who would you like to invite to your room?"):
                    size 25
                    xalign 0.5
                viewport:
                    xsize 820
                    ysize 480
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vbox:
                        spacing 12
                        for npc in md_moradores_ids_md():
                            $ disponivel = npc == "silas" or md_morador_em_casa_md(npc)
                            frame:
                                xfill True
                                padding (16, 10)
                                background Solid("#3B2933")
                                vbox:
                                    spacing 4
                                    textbutton reputacao_texto_md("Convidar {}", "Invite {}").format(md_morador_nome_md(npc)):
                                        text_size 28
                                        sensitive disponivel
                                        action Function(md_morador_chamar_master_md, npc)
                                    if not disponivel:
                                        text (reputacao_texto_md("No subsolo — retorna às 19:10.", "In the basement — returns at 19:10.") if npc == "vespera" else reputacao_texto_md("Na cidade — retorna às 19:10.", "In town — returns at 19:10.")) size 21 color "#D8BFA0"
                                    else:
                                        text reputacao_texto_md("Disponível", "Available") size 21 color "#92D28C"
                textbutton reputacao_texto_md("Cancelar", "Cancel"):
                    xalign 0.5
                    text_size 28
                    action Hide("painel_chamar_npc_master")
    key "K_ESCAPE" action Hide("painel_chamar_npc_master")
    key "game_menu" action Hide("painel_chamar_npc_master")
