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

        if npc_id not in md_moradores_ids_md():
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

            spacing 12

            text "APOSENTOS DAS MORADORAS":
                size 36
                bold True
                color "#F4D9A0"
                xalign 0.5

            text __("Qual quarto deseja visitar?"):
                size 26
                xalign 0.5

            text reputacao_texto_md("Moradores: {}/{} | Vagas livres: {}", "Residents: {}/{} | Free slots: {}").format(len(md_moradores_ids_md()), md_hospedes_capacidade_md(), md_hospedes_vagas_md()):
                size 24
                color "#E9C477"
                xalign 0.5

            viewport:
                xsize 700
                ysize 480
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 10
                    for npc_id in md_moradores_ids_md():
                        hbox:
                            spacing 12
                            textbutton md_morador_nome_md(npc_id):
                                xsize 450
                                text_size 26
                                text_color "#E9C477"
                                action [Hide("painel_quartos_hospedes_md"), Function(entrar_quarto_hospede_md, npc_id)]
                            if npc_id not in ("silas", "vespera"):
                                textbutton reputacao_texto_md("Encerrar", "End stay"):
                                    text_size 20
                                    sensitive comodo_atual == "corredor_superior"
                                    action Show("md_confirmar_saida_morador_md", npc=npc_id)

            text reputacao_texto_md("Convide NPCs da taverna, coliseu e mercados com 3 corações e 60 de confiança.", "Invite tavern, coliseum and market NPCs with 3 hearts and 60 trust."):
                size 20
                xmaximum 700
                color "#E9C477"

            textbutton __("Voltar"):

                xalign 0.5
                text_size 28

                action Hide("painel_quartos_hospedes_md")

    key "K_ESCAPE" action Hide("painel_quartos_hospedes_md")