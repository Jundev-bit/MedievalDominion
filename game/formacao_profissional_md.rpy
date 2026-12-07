# -*- coding: utf-8 -*-
# Nonsexual education: dance, singing, domestic skills, elegance and etiquette.
# Independent of legacy dungeon training and intimate scene systems.
default md_formacao_ultimo_dia_md = 0

init python:
    MD_FORMACAO_CATALOGO_MD = {
        "dance": {"pt": "Dança", "en": "Dance", "preco": 0, "ganho": 5, "local": "taverna"},
        "singer": {"pt": "Canto", "en": "Singer", "preco": 0, "ganho": 5, "local": "taverna"},
        "maid": {"pt": "Serviço doméstico", "en": "Maid", "preco": 80, "ganho": 10, "local": "casa_aristocrata"},
        "elegancia": {"pt": "Elegância", "en": "Elegance", "preco": 150, "ganho": 10, "local": "casa_aristocrata"},
        "etiqueta": {"pt": "Etiqueta", "en": "Etiquette", "preco": 150, "ganho": 10, "local": "casa_aristocrata"},
    }


    def md_formacao_nome_md(chave):
        dados = MD_FORMACAO_CATALOGO_MD[chave]
        return reputacao_texto_md(dados["pt"], dados["en"])

    def md_formacao_local_md(chave):
        dados = MD_FORMACAO_CATALOGO_MD.get(chave, {})
        if dados.get("local") == "taverna":
            return reputacao_texto_md("Taverna", "Tavern")
        return reputacao_texto_md("Casa aristocrata", "Aristocratic house")

    def md_formacao_inicial_md(pessoa, chave):
        # Stable per-character aptitudes; never reroll on load.
        # Explicit values may be configured in this dictionary.
        personalizados = {
            "nami": {"dance": 25, "singer": 10, "maid": 15, "elegancia": 20, "etiqueta": 10},
            "robin": {"dance": 10, "singer": 20, "maid": 15, "elegancia": 25, "etiqueta": 20},
        }
        ident = str(pessoa.get("id", ""))
        if chave in personalizados.get(ident, {}):
            return personalizados[ident][chave]
        numero = sum((i + 1) * ord(c) for i, c in enumerate(ident + ":" + chave))
        return 5 + numero % 21

    def md_formacao_valor_md(pessoa, chave):
        valor = pessoa.get("habilidades", {}).get(chave, md_formacao_inicial_md(pessoa, chave))
        return max(0, min(100, int(valor)))

    def md_formacao_migrar_md(pessoa):
        habilidades = pessoa.setdefault("habilidades", {})
        for chave in MD_FORMACAO_CATALOGO_MD:
            habilidades.setdefault(chave, md_formacao_inicial_md(pessoa, chave))
        pessoa.setdefault("md_aula_profissional", None)
        pessoa.setdefault("md_atividade_profissional", None)
        pessoa.setdefault("md_popularidade_taverna", 0)

    def md_formacao_popularidade_md(pessoa):
        return max(0, min(100, int(pessoa.get("md_popularidade_taverna", 0))))

    def md_formacao_em_aula_md(pessoa):
        return bool(pessoa and pessoa.get("md_aula_profissional"))

    def md_formacao_contexto_md(pessoa):
        return (subsolo_personagem_adquirido_md(pessoa)
                and negocio_ativo_md("escravos")
                and comodo_atual == "quarto_escravo"
                and quarto_escravo_selecionado_md == pessoa["id"]
                and not md_formacao_em_aula_md(pessoa))

    def md_formacao_pode_aula_md(pessoa, chave):
        return (md_formacao_contexto_md(pessoa)
                and chave in MD_FORMACAO_CATALOGO_MD
                and md_formacao_valor_md(pessoa, chave) < 100
                and ouro >= MD_FORMACAO_CATALOGO_MD[chave]["preco"])

    def md_formacao_encomendar_md(ident, chave):
        pessoa = subsolo_buscar_personagem_md(ident)
        if not md_formacao_pode_aula_md(pessoa, chave):
            return False
        dados = MD_FORMACAO_CATALOGO_MD[chave]
        renpy.retain_after_load()
        if dados["preco"] > 0 and not gastar_ouro(dados["preco"], "Professional lesson: {} | {}".format(dados["en"], pessoa["nome"]), dia=dia_atual):
            return False
        if dados["preco"] > 0:
            renpy.notify(reputacao_texto_md("Aula registrada no relatório financeiro: {} ouro.", "Lesson recorded in the financial report: {} gold.").format(formatar_ouro(dados["preco"])))
        md_formacao_migrar_md(pessoa)
        pessoa["md_aula_profissional"] = {"habilidade": chave, "fim": dia_atual + 1}
        renpy.hide_screen("md_formacao_profissional_painel")
        renpy.hide_screen("conversa_personagem_quarto_md")
        renpy.notify(reputacao_texto_md("{} está em uma aula de {}. Local: {}. Retorno amanhã.", "{} is attending a {} lesson. Location: {}. Returns tomorrow.").format(pessoa["nome"], md_formacao_nome_md(chave), md_formacao_local_md(chave)))
        renpy.restart_interaction()
        return True

    def md_formacao_processar_dias_md(dia_anterior, novo_dia):
        s = renpy.store
        inicio = max(int(dia_anterior) + 1, s.md_formacao_ultimo_dia_md + 1)
        for dia in range(inicio, int(novo_dia) + 1):
            renpy.retain_after_load()
            for pessoa in subsolo_personagens_disponiveis_md():
                md_formacao_migrar_md(pessoa)
                aula = pessoa["md_aula_profissional"]
                if aula:
                    if int(aula["fim"]) <= dia:
                        chave = aula["habilidade"]
                        if chave in MD_FORMACAO_CATALOGO_MD:
                            antes = md_formacao_valor_md(pessoa, chave)
                            novo = min(100, antes + MD_FORMACAO_CATALOGO_MD[chave]["ganho"])
                            pessoa["habilidades"][chave] = novo
                            renpy.notify(reputacao_texto_md("{} concluiu a aula: {} +{}.", "{} completed a lesson: {} +{}.").format(pessoa["nome"], md_formacao_nome_md(chave), novo - antes))
                        pessoa["md_aula_profissional"] = None
                    # A class occupies the entire production interval.
                    continue
                pessoa["md_atividade_profissional"] = None
            s.md_formacao_ultimo_dia_md = dia

screen md_formacao_profissional_painel(ident):
    modal True
    zorder 285

    $ pessoa = subsolo_buscar_personagem_md(ident)
    $ fechar = Hide("md_formacao_profissional_painel")
    if md_formacao_contexto_md(pessoa):
        # The artwork with the _eng suffix contains the Portuguese lettering.
        $ arte = reputacao_texto_md("images/ui/menu/panel_trainer_esc_eng.png", "images/ui/menu/panel_trainer_esc.png")
        add Solid("#000000BB")
        fixed:
            xysize (1122, 1300)
            at md_painel_arte_central_md(0.76)

            add Transform(arte, crop=(0, 0, 1122, 1300))

            add Solid("#2E0910"):
                pos (103, 170)
                xysize (887, 58)
            text reputacao_texto_md("FORMAÇÃO PROFISSIONAL – {}", "PROFESSIONAL TRAINING – {}").format(pessoa["nome"]):
                style "md_painel_arte_text"
                substitute False
                pos (547, 199)
                anchor (0.5, 0.5)
                xmaximum 870
                text_align 0.5
                size 34
                bold True

            text formatar_ouro(ouro):
                style "md_painel_arte_text"
                pos (579, 374)
                yanchor 0.5
                size 35
                xmaximum 184

            # Keep the five illustrated rows aligned with the lesson catalog.
            for chave, linha_y in zip(MD_FORMACAO_CATALOGO_MD, (473, 589, 706, 820, 934)):
                $ dados = MD_FORMACAO_CATALOGO_MD[chave]
                $ valor = md_formacao_valor_md(pessoa, chave)
                $ custo = reputacao_texto_md("Gratuito", "Free") if dados["preco"] == 0 else reputacao_texto_md("{} ouro", "{} gold").format(dados["preco"])
                $ rotulo = reputacao_texto_md("Máximo", "Max") if valor >= 100 else reputacao_texto_md("Aula +{} | {}", "Lesson +{} | {}").format(min(100 - valor, dados["ganho"]), custo)

                text "{}/100".format(valor):
                    style "md_painel_arte_text"
                    pos (598, linha_y + 17)
                    anchor (0.5, 0.5)
                    size 25
                bar:
                    value StaticValue(valor, 100)
                    pos (521, linha_y + 37)
                    xysize (154, 12)
                    left_bar Solid("#D9A538")
                    right_bar Solid("#4B242A")
                    thumb None

                use md_painel_arte_botao_md((709, linha_y, 350, 63), Function(md_formacao_encomendar_md, ident, chave), md_formacao_nome_md(chave) + " — " + rotulo, md_formacao_pode_aula_md(pessoa, chave), rotulo)

            use md_painel_arte_botao_md((1008, 151, 90, 92), fechar, reputacao_texto_md("Fechar", "Close"))
            use md_painel_arte_botao_md((141, 1101, 457, 83), Show("md_artista_libertacao_md", ident=ident), reputacao_texto_md("Libertar personagem", "Release Character"))
            use md_painel_arte_botao_md((626, 1101, 363, 83), fechar, reputacao_texto_md("Voltar", "Back"))
    else:
        timer 0.01 action fechar

    key "K_ESCAPE" action fechar
    key "game_menu" action fechar
