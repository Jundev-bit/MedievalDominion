# ==========================================
# MEDIEVAL DOMINION - APOSENTOS DAS MORADORAS
# ==========================================

default quarto_hospede_atual_md = "silas"

init python:

    # NPCS QUE POSSUEM QUARTOS NA MANSAO
    MORADORAS_QUARTOS_MD = (
        "silas",
    )


    def entrar_quarto_hospede_md(npc_id):

        if npc_id not in MORADORAS_QUARTOS_MD:
            return

        if npc_id not in NPCS_ROTINA_MD:
            return

        renpy.retain_after_load()

        renpy.store.quarto_hospede_atual_md = npc_id

        trocar_comodo_10min("hospedes")


# ==========================================
# JANELA DE SELECAO DOS APOSENTOS
# ==========================================

screen painel_quartos_hospedes_md():

    modal True
    zorder 200

    add Solid("#000000BB")

    frame:

        xalign 0.5
        yalign 0.5

        xsize 800

        background Solid("#251018F5")

        padding (45, 35)

        vbox:

            spacing 25

            text "APOSENTOS DAS MORADORAS":
                size 36
                bold True
                color "#F4D9A0"
                xalign 0.5

            text __("Qual quarto deseja visitar?"):
                size 26
                xalign 0.5

            text reputacao_texto_md("Moradores: {}/{} | Vagas livres: {}", "Residents: {}/{} | Free slots: {}").format(len(set(MORADORAS_QUARTOS_MD)), md_hospedes_capacidade_md(), md_hospedes_vagas_md()):
                size 24
                color "#E9C477"
                xalign 0.5

            for npc_id in MORADORAS_QUARTOS_MD:

                if npc_id in NPCS_ROTINA_MD:

                    textbutton NPCS_ROTINA_MD[npc_id]["nome"]:

                        xalign 0.5

                        text_size 32
                        text_color "#E9C477"

                        action [
                            Hide("painel_quartos_hospedes_md"),
                            Function(
                                entrar_quarto_hospede_md,
                                npc_id
                            )
                        ]

            textbutton __("Voltar"):

                xalign 0.5
                text_size 28

                action Hide("painel_quartos_hospedes_md")

    key "K_ESCAPE" action Hide("painel_quartos_hospedes_md")