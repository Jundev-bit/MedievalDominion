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


    def subsolo_conversar_quarto_md(personagem_id):
        personagem = subsolo_buscar_personagem_md(personagem_id)
        if personagem is None:
            renpy.notify("Personagem indisponivel.")
            return

        if personagem.get("ultimo_dialogo_dia_md", -1) == renpy.store.dia_atual:
            renpy.notify("Voce ja conversou com este personagem hoje.")
            return

        renpy.retain_after_load()
        personagem["ultimo_dialogo_dia_md"] = renpy.store.dia_atual
        renpy.notify("{}: Hoje esta tudo tranquilo por aqui.".format(personagem["nome"]))


    def subsolo_treinar_do_quarto_md(personagem_id):
        personagem = subsolo_buscar_personagem_md(personagem_id)
        if personagem is None:
            renpy.notify("Personagem indisponivel.")
            return
        renpy.store.personagem_treinamento_id_md = personagem_id
        renpy.store.origem_treino_subsolo_md = "quarto"
        renpy.hide_screen("conversa_personagem_quarto_md")
        renpy.show_screen("painel_treinamentos_md")
        renpy.restart_interaction()


    def subsolo_retornar_treino_md():
        renpy.hide_screen("painel_treinamentos_md")
        renpy.hide_screen("minigame_treinamento_md")
        if renpy.store.origem_treino_subsolo_md == "quarto":
            renpy.show_screen("conversa_personagem_quarto_md")
        else:
            renpy.show_screen("painel_personagens_subsolo_md")
        renpy.restart_interaction()


screen personagem_no_quarto_md():
    # Personagem aparece sobre o mapa do quarto e e clicavel.
    if comodo_atual == "quarto_escravo":
        $ pessoa = subsolo_buscar_personagem_md(quarto_escravo_selecionado_md)
        if pessoa is not None:
            $ imagem = subsolo_imagem_quarto_md(pessoa)
            if imagem:
                imagebutton:
                    idle Transform(imagem, xysize=(570, 820), fit="contain")
                    hover Transform(imagem, xysize=(590, 840), fit="contain")
                    xpos 675
                    ypos 160
                    action Show("conversa_personagem_quarto_md")
                    tooltip "Conversar com {}".format(pessoa.get("nome", "Personagem"))
            else:
                textbutton "Conversar com {}".format(pessoa.get("nome", "Personagem")):
                    xpos 815
                    ypos 600
                    action Show("conversa_personagem_quarto_md")


screen conversa_personagem_quarto_md():
    modal True
    zorder 260
    $ pessoa = subsolo_buscar_personagem_md(quarto_escravo_selecionado_md)
    add Solid("#0000008C")
    frame:
        xalign 0.5
        yalign 0.80
        xsize 1040
        background Solid("#251018F4")
        padding (35, 28)
        vbox:
            spacing 18
            if pessoa is not None:
                text pessoa.get("nome", "Personagem"):
                    xalign 0.5
                    size 38
                    bold True
                    color "#E9C477"
                text "Obediencia: {}/100".format(pessoa.get("obediencia", 0)):
                    xalign 0.5
                    size 25
                hbox:
                    xalign 0.5
                    spacing 22
                    textbutton "Conversar":
                        text_size 27
                        action Function(subsolo_conversar_quarto_md, pessoa["id"])
                    textbutton "Treinar":
                        text_size 27
                        action Function(subsolo_treinar_do_quarto_md, pessoa["id"])
                    textbutton "Sexo":
                        text_size 27
                        action Show("painel_intimidade_quarto_md")
                    textbutton "Sair":
                        text_size 27
                        action Hide("conversa_personagem_quarto_md")
            else:
                textbutton "Sair":
                    action Hide("conversa_personagem_quarto_md")
    key "K_ESCAPE" action Hide("conversa_personagem_quarto_md")


screen painel_intimidade_quarto_md():
    # Nao vincula intimidade a obediencia ou coercoes.
    modal True
    zorder 280
    add Solid("#000000B9")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 780
        padding (40, 34)
        background Solid("#281C29FA")
        vbox:
            spacing 22
            text "INTIMIDADE":
                xalign 0.5
                size 41
                color "#E9C477"
            text "Interacoes intimas so ficam disponiveis com consentimento livre. A obediencia nao desbloqueia cenas.":
                xalign 0.5
                xmaximum 690
                text_align 0.5
                size 25
            textbutton "Voltar":
                xalign 0.5
                text_size 28
                action Hide("painel_intimidade_quarto_md")
    key "K_ESCAPE" action Hide("painel_intimidade_quarto_md")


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
