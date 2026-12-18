
# ==========================================
# MEDIEVAL DOMINION - RELATORIO FINANCEIRO
# ==========================================


# ==========================================
# BOTAO SOBRE A MESA DO ESCRITORIO
# ==========================================

screen botao_relatorio_financeiro_md():

    imagebutton:
        idle Transform("images/ui/hud/livro_relatorio.png", zoom=0.1)

        xpos 1150
        ypos 620

        xanchor 0.5
        yanchor 0.5

        action Show("painel_relatorio_financeiro_md")

        tooltip reputacao_texto_md("Consultar finanças da mansão", "View mansion finances")


# ==========================================
# MENU DO RELATORIO FINANCEIRO
# ==========================================

screen painel_relatorio_financeiro_md(aba_inicial="financas"):
    modal True
    zorder 230
    default aba = aba_inicial
    default dia_relatorio = dia_atual
    add Solid("#000000BB")

    frame:
        align (0.5, 0.5)
        xysize (1500, 960)
        padding (40, 24)
        background Solid("#251018F5")

        fixed:
            xysize (1420, 912)

            text reputacao_texto_md("RELATÓRIO FINANCEIRO", "FINANCIAL REPORT"):
                xpos 710
                ypos 0
                xanchor 0.5
                size 40
                bold True
                color "#E9C477"

            text reputacao_texto_md("Mansão Valerius", "Valerius Mansion"):
                xpos 710
                ypos 48
                xanchor 0.5
                size 23
                color "#D9C7AD"

            hbox:
                xpos 0
                ypos 85
                spacing 14
                for ident, pt, en in (("financas", "Finanças", "Finances"), ("divida", "Dívida", "Debt"), ("reputacao", "Reputação Valerius", "Valerius Reputation")):
                    textbutton reputacao_texto_md(pt, en):
                        xysize (464, 55)
                        background Solid("#624337" if aba == ident else "#391C26")
                        text_xalign 0.5
                        text_yalign 0.5
                        text_size 27
                        text_bold True
                        text_color ("#FFF0C9" if aba == ident else "#E9C477")
                        action SetScreenVariable("aba", ident)

            add Solid("#89633E") xpos 0 ypos 150 xysize (1420, 2)

            if aba == "financas":
                fixed:
                    xpos 0
                    ypos 166
                    xysize (1420, 680)
                    use md_financas_conteudo_resumo_md(dia_relatorio)
            elif aba == "divida":
                viewport:
                    id "md_financas_divida_view"
                    xpos 30
                    ypos 166
                    xysize (1360, 680)
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    use md_financas_conteudo_divida_md
            elif aba == "reputacao":
                viewport:
                    id "md_financas_reputacao_view"
                    xpos 30
                    ypos 166
                    xysize (1360, 680)
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    use md_financas_conteudo_reputacao_md

            add Solid("#89633E") xpos 0 ypos 860 xysize (1420, 2)
            textbutton reputacao_texto_md("Voltar", "Back"):
                xpos 710
                ypos 886
                xanchor 0.5
                yanchor 0.5
                text_size 28
                text_color "#E9C477"
                action Hide("painel_relatorio_financeiro_md")

    key "K_ESCAPE" action Hide("painel_relatorio_financeiro_md")
    key "game_menu" action Hide("painel_relatorio_financeiro_md")


init python:
    def md_financas_origem_texto_md(origem):
        # Localize both historical and new education expense labels.
        prefixo = "Professional lesson: "
        if isinstance(origem, str) and origem.startswith(prefixo):
            tipo, separador, nome = origem[len(prefixo):].partition(" | ")
            nomes = {"Maid": "Serviço doméstico", "Elegance": "Elegância", "Etiquette": "Etiqueta", "Dance": "Dança", "Singer": "Canto"}
            titulo = reputacao_texto_md("Aula: " + nomes.get(tipo, tipo), "Lesson: " + tipo)
            return titulo + (" | " + nome if separador else "")
        prefixo_artista = "Artist contract: "
        if isinstance(origem, str) and origem.startswith(prefixo_artista):
            tipo, separador, nome = origem[len(prefixo_artista):].partition(" | ")
            atividade = reputacao_texto_md("Dança", "Dance") if tipo == "Dance" else reputacao_texto_md("Canto", "Singer")
            return reputacao_texto_md("Contrato de artista: ", "Artist contract: ") + atividade + (" | " + nome if separador else "")
        prefixo_alimentacao = "Household Upkeep: "
        if isinstance(origem, str) and origem.startswith(prefixo_alimentacao):
            nome = origem[len(prefixo_alimentacao):]
            return reputacao_texto_md("Alimentação: ", "Meals: ") + nome
        if isinstance(origem, str):
            for prefixo in ("Receita de Lyra: ", "Receita de Freya: ", "Missao diaria - ", "Cadastro do Subsolo: ", "Reforma: "):
                if origem.startswith(prefixo):
                    return __(prefixo) + __(origem[len(prefixo):])
            prefixo_venda = "Venda de material para "
            if origem.startswith(prefixo_venda):
                return __("Venda de material para {}").format(__(origem[len(prefixo_venda):]))
            prefixo_reforma = "Reforma geral da Mansao - nivel "
            if origem.startswith(prefixo_reforma):
                return __("Reforma geral da Mansao - nivel {}").format(origem[len(prefixo_reforma):])
        return __(origem)


screen md_financas_conteudo_resumo_md(dia_relatorio):
    $ ganhos, gastos, resultado = resumo_financeiro_md(dia_relatorio)
    $ movimentos = historico_financeiro_md.get(dia_relatorio, ())
    vbox:
        xfill True
        spacing 14

        hbox:
            xalign 0.5
            spacing 35
            textbutton "<":
                text_size 30
                sensitive dia_relatorio > 1
                action SetScreenVariable("dia_relatorio", max(1, dia_relatorio - 1))
            text calendario_data_texto_md(dia_relatorio):
                yalign 0.5
                size 30
                color "#F4D9A0"
            textbutton ">":
                text_size 30
                sensitive dia_relatorio < dia_atual
                action SetScreenVariable("dia_relatorio", min(dia_atual, dia_relatorio + 1))
            textbutton reputacao_texto_md("Hoje", "Today"):
                text_size 25
                action SetScreenVariable("dia_relatorio", dia_atual)

        text reputacao_texto_md("Saldo atual: {} ouro", "Current balance: {} gold").format(formatar_ouro(ouro)):
            xalign 0.5
            size 34
            bold True
            color "#E9C477"

        hbox:
            xalign 0.5
            spacing 20
            for pt, en, valor, cor in (("GANHOS DO DIA", "DAILY INCOME", ganhos, "#69D68B"), ("GASTOS DO DIA", "DAILY EXPENSES", -gastos, "#FF6666"), ("RESULTADO DO DIA", "DAILY RESULT", resultado, "#69D68B" if resultado >= 0 else "#FF6666")):
                frame:
                    xysize (450, 116)
                    background Solid("#391C26")
                    padding (20, 12)
                    vbox:
                        xalign 0.5
                        spacing 7
                        text reputacao_texto_md(pt, en):
                            xalign 0.5
                            size 24
                            color "#F4D9A0"
                        text reputacao_texto_md("{} ouro", "{} gold").format(("+" if valor > 0 else "-" if valor < 0 else "") + formatar_ouro(abs(valor))):
                            xalign 0.5
                            size 34
                            color cor

        hbox:
            spacing 30
            vbox:
                xsize 880
                spacing 12
                text reputacao_texto_md("MOVIMENTAÇÕES FINANCEIRAS", "FINANCIAL TRANSACTIONS"):
                    size 27
                    color "#E9C477"
                viewport:
                    xysize (870, 348)
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vbox:
                        spacing 8
                        if movimentos:
                            for origem, valor in reversed(movimentos):
                                frame:
                                    xysize (840, 58)
                                    padding (15, 8)
                                    background Solid("#391C26")
                                    fixed:
                                        text md_financas_origem_texto_md(origem):
                                            xpos 0
                                            yalign 0.5
                                            xmaximum 570
                                            size 23
                                            color "#F4D9A0"
                                        text ("+" if valor > 0 else "-" if valor < 0 else "") + formatar_ouro(abs(valor)):
                                            xalign 1.0
                                            yalign 0.5
                                            size 25
                                            color ("#69D68B" if valor >= 0 else "#FF6666")
                        else:
                            text reputacao_texto_md("Nenhuma movimentação registrada neste dia.", "No transactions recorded for this day."):
                                size 24
                                color "#D9C7AD"

            vbox:
                xsize 480
                spacing 15
                text reputacao_texto_md("Alimentação: {} ouro/dia", "Household upkeep: {} gold/day").format(formatar_ouro(mansao_custo_alimentacao_md())):
                    size 23
                    color "#F4D9A0"
                text reputacao_texto_md("{} pessoas | {} ouro por pessoa", "{} people | {} gold per person").format(len(md_moradores_ids_md()) + len(subsolo_personagens_disponiveis_md()), formatar_ouro(md_alimentacao_por_morador_md())):
                    size 21
                    color "#D9C7AD"
                text reputacao_texto_md("Aulas pagas: consulte o dia da contratação.", "Paid lessons: see the booking date."):
                    size 20
                    color "#D9C7AD"
                if negocio_ativo_md("bebidas"):
                    text reputacao_texto_md("TRABALHADORES", "WORKERS"):
                        size 27
                        color "#E9C477"
                    frame:
                        xysize (480, 245)
                        padding (25, 20)
                        background Solid("#391C26")
                        vbox:
                            spacing 17
                            text reputacao_texto_md("Moral dos trabalhadores", "Worker morale"):
                                size 26
                                color "#F4D9A0"
                            text "{}% - {}".format(md_trabalhadores_moral_efetiva_md(), __(trabalhadores_estado_moral_md())):
                                size 29
                                color ("#69D68B" if md_trabalhadores_moral_efetiva_md() >= 70 else "#E9C477" if md_trabalhadores_moral_efetiva_md() >= 40 else "#FF6666")
                            bar:
                                value StaticValue(md_trabalhadores_moral_efetiva_md(), 100)
                                xysize (400, 20)
                                left_bar Solid("#36965A")
                                right_bar Solid("#50303A")
                            text reputacao_texto_md("Trabalhadores: {}/25 | Semanal: {}", "Workers: {}/25 | Weekly: {}").format(trabalhadores_total_md, formatar_ouro(trabalhadores_salario_semanal_md())):
                                size 23
                                color "#D9C7AD"
