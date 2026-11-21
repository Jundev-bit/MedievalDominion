# -*- coding: utf-8 -*-
# ==============================================================
# MEDIEVAL DOMINION - SELECAO DOS QUARTOS DO SUBSOLO
# ==============================================================
# As personagens listadas vem de personagens_subsolo_md.
# Fotos opcionais em game/images/slave/, nomeadas pelo ID do
# personagem (ex.: teste_01.png), ou pela chave "imagem" do cadastro.
# ==============================================================

# Qual personagem o jogador escolheu ao entrar no quarto.
default quarto_escravo_selecionado_md = None

init python:

    def subsolo_imagem_quarto_md(personagem):
        """Procura retratos em images/slaves, com fallback entre nomes."""
        nome = personagem.get("imagem", "")
        ident = str(personagem.get("id", ""))
        candidatos = []

        if nome:
            if nome.startswith("images/"):
                candidatos.append(nome)
            elif nome.startswith("slaves/") or nome.startswith("slave/"):
                candidatos.append("images/" + nome)
            else:
                candidatos.append("images/slaves/" + nome)

        # A Nami foi renomeada de download.jfif para Nami.jfif.
        if ident == "nami":
            candidatos.extend((
                "images/slaves/Nami.jfif",
                "images/slaves/download.jfif",
            ))

        for extensao in (".png", ".jpg", ".jpeg", ".webp", ".jfif"):
            candidatos.append("images/slaves/" + ident + extensao)
            candidatos.append("images/slaves/" + ident.capitalize() + extensao)

        for caminho in candidatos:
            if renpy.loadable(caminho):
                return caminho
        return None


    def subsolo_abrir_quartos_md():
        subsolo_sincronizar_personagens_md()
        renpy.show_screen("painel_quartos_subsolo_md")
        renpy.restart_interaction()


    def subsolo_entrar_quarto_md(personagem_id):
        """Fecha a lista e entra no quarto associado ao personagem."""
        personagem = subsolo_buscar_personagem_md(personagem_id)
        if personagem is None:
            renpy.notify("Personagem indisponivel.")
            return

        if renpy.store.comodo_atual != "subsolo":
            renpy.hide_screen("painel_quartos_subsolo_md")
            return

        renpy.retain_after_load()
        renpy.store.quarto_escravo_selecionado_md = personagem_id
        renpy.hide_screen("painel_quartos_subsolo_md")
        trocar_comodo_10min("quarto_escravo")


screen painel_quartos_subsolo_md():

    modal True
    zorder 220

    add Solid("#000000C9")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1120
        background Solid("#251018F7")
        padding (40, 32)

        vbox:
            spacing 20

            text "QUARTOS DO SUBSOLO":
                xalign 0.5
                size 43
                bold True
                color "#E9C477"

            text "Selecione um personagem para visitar seu quarto.":
                xalign 0.5
                size 26
                color "#F1E8D8"

            if not personagens_subsolo_md:
                text "Nenhum personagem disponivel.":
                    xalign 0.5
                    size 29
                    color "#FFFFFF"

            else:
                viewport:
                    xsize 1015
                    ysize 620
                    mousewheel True
                    draggable True
                    scrollbars "vertical"

                    vbox:
                        spacing 15

                        for personagem in personagens_subsolo_md:
                            $ imagem = subsolo_imagem_quarto_md(personagem)
                            $ obediencia = personagem.get("obediencia", 0)
                            $ disponivel_treino = subsolo_pode_treinar_md(personagem)

                            frame:
                                xsize 980
                                background Solid("#3B2933")
                                padding (15, 15)

                                hbox:
                                    spacing 24

                                    if imagem:
                                        add Transform(
                                            imagem,
                                            xysize=(165, 205),
                                            fit="contain"
                                        )
                                    else:
                                        frame:
                                            xsize 165
                                            ysize 205
                                            background Solid("#59414B")
                                            text "Sem retrato":
                                                xalign 0.5
                                                yalign 0.5
                                                size 22
                                                color "#E9C477"

                                    vbox:
                                        spacing 13

                                        text personagem.get("nome", "Sem nome"):
                                            size 33
                                            bold True
                                            color "#FFFFFF"

                                        text "Obediencia: {}/100".format(obediencia):
                                            size 26
                                            color "#E9C477"

                                        text ("Treinamento disponivel hoje"
                                              if disponivel_treino else
                                              "Treinamento realizado hoje"):
                                            size 22
                                            color "#D6C7BB"

                                        textbutton "Entrar no quarto":
                                            text_size 27
                                            action Function(
                                                subsolo_entrar_quarto_md,
                                                personagem["id"]
                                            )

            textbutton "Voltar ao Subsolo":
                xalign 0.5
                text_size 27
                action Hide("painel_quartos_subsolo_md")

    key "K_ESCAPE" action Hide("painel_quartos_subsolo_md")
