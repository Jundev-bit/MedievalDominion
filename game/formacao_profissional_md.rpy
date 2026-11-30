# -*- coding: utf-8 -*-
# Nonsexual professional lessons and tavern performances.
# Independent of legacy dungeon training and intimate scene systems.
default md_formacao_ultimo_dia_md = 0

init python:
    MD_FORMACAO_CATALOGO_MD = {
        "dance": {"pt": "Dança", "en": "Dance", "preco": 100, "ganho": 10},
        "singer": {"pt": "Canto", "en": "Singer", "preco": 100, "ganho": 10},
        "maid": {"pt": "Serviço doméstico", "en": "Maid", "preco": 80, "ganho": 10},
        "elegancia": {"pt": "Elegância", "en": "Elegance", "preco": 150, "ganho": 10},
    }
    MD_FORMACAO_MIN_TAVERNA_MD = 20

    def md_formacao_nome_md(chave):
        dados = MD_FORMACAO_CATALOGO_MD[chave]
        return reputacao_texto_md(dados["pt"], dados["en"])

    def md_formacao_inicial_md(pessoa, chave):
        # Stable per-character aptitudes; never reroll on load.
        # Explicit values may be configured in this dictionary.
        personalizados = {
            "nami": {"dance": 25, "singer": 10, "maid": 15, "elegancia": 20},
            "robin": {"dance": 10, "singer": 20, "maid": 15, "elegancia": 25},
        }
        ident = str(pessoa.get("id", ""))
        if ident in personalizados:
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
        if not gastar_ouro(dados["preco"], "Professional lesson: " + dados["en"]):
            return False
        md_formacao_migrar_md(pessoa)
        pessoa["md_aula_profissional"] = {"habilidade": chave, "fim": dia_atual + 1}
        renpy.hide_screen("md_formacao_profissional_painel")
        renpy.hide_screen("conversa_personagem_quarto_md")
        renpy.notify(reputacao_texto_md("{} foi para a aula na casa aristocrata. Retorno amanhã.", "{} went to a lesson at the aristocratic house. Returns tomorrow.").format(pessoa["nome"]))
        renpy.restart_interaction()
        return True

    def md_formacao_renda_md(pessoa, chave):
        if chave not in ("dance", "singer"):
            return 0
        habilidade = md_formacao_valor_md(pessoa, chave)
        if habilidade < MD_FORMACAO_MIN_TAVERNA_MD:
            return 0
        return 20 + habilidade * 2 + md_formacao_popularidade_md(pessoa) // 2

    def md_formacao_atividade_md(ident, chave):
        pessoa = subsolo_buscar_personagem_md(ident)
        if not md_formacao_contexto_md(pessoa):
            return False
        if chave is not None and (chave not in ("dance", "singer") or md_formacao_renda_md(pessoa, chave) <= 0):
            return False
        renpy.retain_after_load()
        md_formacao_migrar_md(pessoa)
        pessoa["md_atividade_profissional"] = chave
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
                if not negocio_ativo_md("escravos"):
                    continue
                chave = pessoa["md_atividade_profissional"]
                renda = md_formacao_renda_md(pessoa, chave)
                if renda > 0:
                    ganhar_ouro(renda, "Tavern performance: " + pessoa["nome"], dia=dia)
                    pessoa["md_popularidade_taverna"] = min(100, md_formacao_popularidade_md(pessoa) + 1 + md_formacao_valor_md(pessoa, chave) // 25)
            s.md_formacao_ultimo_dia_md = dia

screen md_formacao_profissional_painel(ident):
    modal True
    zorder 285
    $ pessoa = subsolo_buscar_personagem_md(ident)
    if md_formacao_contexto_md(pessoa):
        add Solid("#000000BB")
        frame:
            align (0.5, 0.5)
            xsize 1330
            padding (35, 28)
            background Solid("#251018F5")
            vbox:
                spacing 18
                text reputacao_texto_md("FORMAÇÃO PROFISSIONAL - {}", "PROFESSIONAL TRAINING - {}").format(pessoa["nome"]) size 36 color "#E9C477" xalign 0.5
                text reputacao_texto_md("Aulas na casa aristocrata: duração de um dia. Uma aula por vez.", "Lessons at the aristocratic house: one day. One lesson at a time.") size 23
                text reputacao_texto_md("Ouro: {} | Popularidade na taverna: {}/100", "Gold: {} | Tavern popularity: {}/100").format(formatar_ouro(ouro), md_formacao_popularidade_md(pessoa)) size 25 color "#F4D9A0"
                for chave, dados in MD_FORMACAO_CATALOGO_MD.items():
                    $ valor = md_formacao_valor_md(pessoa, chave)
                    frame:
                        xfill True
                        padding (16, 12)
                        background Solid("#432630DE")
                        hbox:
                            spacing 20
                            text md_formacao_nome_md(chave) size 25 xsize 260 yalign 0.5 color "#E9C477"
                            bar value StaticValue(valor, 100) xysize (280, 24) yalign 0.5
                            text "{}/100".format(valor) size 24 xsize 130 yalign 0.5
                            textbutton (reputacao_texto_md("Máximo", "Max") if valor >= 100 else reputacao_texto_md("Aula +{} | {} ouro", "Lesson +{} | {} gold").format(min(100 - valor, dados["ganho"]), dados["preco"])):
                                text_size 24
                                sensitive md_formacao_pode_aula_md(pessoa, chave)
                                action Function(md_formacao_encomendar_md, ident, chave)
                $ atividade = pessoa.get("md_atividade_profissional")
                text reputacao_texto_md("APRESENTAÇÕES NA TAVERNA", "TAVERN PERFORMANCES") size 28 color "#E9C477"
                text reputacao_texto_md("Requisito: 20 de dança ou canto. Renda diária e popularidade aumentam com a habilidade.", "Requires 20 dance or singing skill. Daily earnings and popularity increase with skill.") size 22
                hbox:
                    spacing 25
                    for chave in ("dance", "singer"):
                        textbutton "{} | {}g / {}".format(md_formacao_nome_md(chave), md_formacao_renda_md(pessoa, chave), reputacao_texto_md("dia", "day")):
                            text_size 24
                            text_color ("#92D28C" if atividade == chave else "#E9C477")
                            sensitive md_formacao_renda_md(pessoa, chave) > 0
                            action Function(md_formacao_atividade_md, ident, chave)
                    textbutton reputacao_texto_md("Pausar apresentações", "Pause performances"):
                        text_size 24
                        sensitive atividade is not None
                        action Function(md_formacao_atividade_md, ident, None)
                text reputacao_texto_md("Atividade atual: {}", "Current activity: {}").format(md_formacao_nome_md(atividade) if atividade in ("dance", "singer") else reputacao_texto_md("Nenhuma", "None")) size 22 color "#D9C7AD"
                textbutton reputacao_texto_md("Voltar", "Back"):
                    xalign 0.5
                    action Hide("md_formacao_profissional_painel")
    else:
        timer 0.01 action Hide("md_formacao_profissional_painel")
    key "K_ESCAPE" action Hide("md_formacao_profissional_painel")
