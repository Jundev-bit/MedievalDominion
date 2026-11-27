# -*- coding: utf-8 -*-
# Family reputation: cumulative XP, separate from Alaric's combat XP.
default reputacao_familias_md = {"Valerius": 1}
default reputacao_xp_familias_md = {}
default reputacao_historico_md = []
default reputacao_contratos_semana_md = {}
default reputacao_lote_nobre_dia_md = -1

init python:
    FAMILIAS_PERSONAGENS_MD = {"alaric": "Valerius"}
    REPUTACAO_LIMITES_MD = {1: 0, 2: 300, 3: 500}
    REPUTACAO_RECOMPENSAS_MD = {
        "organizacao": 60,
        "revenda": 70,
        "lote_nobre": 15,
        "coliseu": 10,
    }
    REPUTACAO_LOTE_NOBRE_MD = 10

    # Each organization offers one supply contract per seven-day game week.
    # Both guild representatives share a single completion key.
    REPUTACAO_CONTRATOS_MD = {
        "nocturna": ("guilda", "Guilda dos Assassinos", "Assassins Guild", "ferro", 5, 350),
        "scarlett": ("guilda", "Guilda dos Assassinos", "Assassins Guild", "ferro", 5, 350),
        "sword_maiden": ("igreja", "Igreja", "Church", "erva_verde", 10, 250),
        "rona": ("aristocracia", "Casa Aristocrata", "Aristocratic House", "cobre", 5, 300),
    }

    def reputacao_texto_md(pt, en):
        return en if _preferences.language == "english" else pt

    def reputacao_nome_familia_md(personagem_id="alaric"):
        return FAMILIAS_PERSONAGENS_MD.get(personagem_id, "Valerius")

    def reputacao_xp_familia_md(personagem_id="alaric"):
        familia = reputacao_nome_familia_md(personagem_id)
        s = renpy.store
        if familia in s.reputacao_xp_familias_md:
            return max(0, min(500, int(s.reputacao_xp_familias_md[familia])))
        # Migrate legacy levels without downgrading existing saves.
        legado = max(1, min(3, int(s.reputacao_familias_md.get(familia, 1))))
        return REPUTACAO_LIMITES_MD[legado]

    def reputacao_nivel_por_xp_md(xp):
        return 3 if xp >= 500 else (2 if xp >= 300 else 1)

    def reputacao_nivel_familia_md(personagem_id="alaric"):
        return reputacao_nivel_por_xp_md(reputacao_xp_familia_md(personagem_id))

    def reputacao_migrar_md(personagem_id="alaric"):
        familia = reputacao_nome_familia_md(personagem_id)
        s = renpy.store
        xp = reputacao_xp_familia_md(personagem_id)
        s.reputacao_xp_familias_md[familia] = xp
        s.reputacao_familias_md[familia] = reputacao_nivel_por_xp_md(xp)

    def reputacao_atende_reforma_md(nivel_reforma, personagem_id="alaric"):
        return reputacao_nivel_familia_md(personagem_id) >= int(nivel_reforma)

    def reputacao_proximo_limite_md(personagem_id="alaric"):
        nivel = reputacao_nivel_familia_md(personagem_id)
        return REPUTACAO_LIMITES_MD[min(3, nivel + 1)]

    def reputacao_progresso_texto_md():
        xp = reputacao_xp_familia_md()
        nivel = reputacao_nivel_familia_md()
        return "Valerius | Lv. {} | {} / {} XP".format(nivel, xp, reputacao_proximo_limite_md())

    def reputacao_fonte_nome_md(fonte):
        nomes = {
            "organizacao": ("Missão de organização", "Organization mission"),
            "revenda": ("Revenda", "Resale"),
            "lote_nobre": ("Encomenda de nobres", "Noble order"),
            "coliseu": ("Vitória no coliseu", "Coliseum victory"),
            "teste": ("Teste", "Test"),
        }
        pt, en = nomes.get(fonte, (fonte, fonte))
        return reputacao_texto_md(pt, en)

    def reputacao_ganhar_xp_md(fonte, quantidade=None, dia=None, personagem_id="alaric"):
        s = renpy.store
        familia = reputacao_nome_familia_md(personagem_id)
        quantidade = REPUTACAO_RECOMPENSAS_MD.get(fonte, 0) if quantidade is None else int(quantidade)
        antes = reputacao_xp_familia_md(personagem_id)
        depois = min(500, antes + max(0, quantidade))
        ganho = depois - antes
        if ganho <= 0:
            return 0
        renpy.retain_after_load()
        nivel = reputacao_nivel_por_xp_md(depois)
        s.reputacao_xp_familias_md[familia] = depois
        s.reputacao_familias_md[familia] = nivel
        s.reputacao_historico_md.append((s.dia_atual if dia is None else dia, fonte, ganho))
        if len(s.reputacao_historico_md) > 60:
            del s.reputacao_historico_md[:-60]
        msg = "+{} Reputation XP | Valerius: {}".format(ganho, depois) if _preferences.language == "english" else "+{} XP de reputação | Valerius: {}".format(ganho, depois)
        if nivel > reputacao_nivel_por_xp_md(antes):
            msg += reputacao_texto_md(" | Novo nível: ", " | New level: ") + str(nivel)
        renpy.notify(msg)
        return ganho

    # Legacy API for developer tests and any existing calls.
    def reputacao_definir_nivel_md(nivel, personagem_id="alaric"):
        familia = reputacao_nome_familia_md(personagem_id)
        nivel = max(1, min(3, int(nivel)))
        antes = reputacao_xp_familia_md(personagem_id)
        if nivel == reputacao_nivel_por_xp_md(antes):
            return False
        renpy.retain_after_load()
        renpy.store.reputacao_xp_familias_md[familia] = REPUTACAO_LIMITES_MD[nivel]
        renpy.store.reputacao_familias_md[familia] = nivel
        renpy.restart_interaction()
        return True

    def reputacao_adicionar_nivel_md(quantidade=1, personagem_id="alaric"):
        return reputacao_definir_nivel_md(reputacao_nivel_familia_md(personagem_id) + int(quantidade), personagem_id)

    def reputacao_semana_md():
        return max(0, (int(renpy.store.dia_atual) - 1) // 7)

    def reputacao_contrato_disponivel_md(npc):
        dados = REPUTACAO_CONTRATOS_MD.get(npc)
        return bool(dados and renpy.store.reputacao_contratos_semana_md.get(dados[0], -1) != reputacao_semana_md())

    def reputacao_entregar_contrato_md(npc):
        s = renpy.store
        dados = REPUTACAO_CONTRATOS_MD.get(npc)
        if not dados or not reputacao_contrato_disponivel_md(npc):
            return False
        if s.comodo_atual != MD_HIGHBRIDGE_NPCS[npc]["local"] or not renpy.get_screen("md_missoes_npc_md"):
            return False
        chave, pt, en, item, qtd, ouro_premio = dados
        if not remover_item(item, qtd):
            return False
        renpy.retain_after_load()
        s.reputacao_contratos_semana_md[chave] = reputacao_semana_md()
        ganhar_ouro(ouro_premio, reputacao_texto_md(pt, en))
        reputacao_ganhar_xp_md("organizacao")
        renpy.restart_interaction()
        return True

    def reputacao_nobre_disponivel_md():
        return negocio_ativo_md("bebidas") and renpy.store.reputacao_lote_nobre_dia_md != renpy.store.dia_atual

    def reputacao_vender_lote_nobre_md(bebida_id):
        s = renpy.store
        receita = RECEITAS_DESTILARIA_MD.get(bebida_id)
        qtd = REPUTACAO_LOTE_NOBRE_MD
        if not receita or not reputacao_nobre_disponivel_md():
            return False
        if s.comodo_atual != "casa_aristocrata" or not renpy.get_screen("md_missoes_npc_md"):
            return False
        estoque = s.destilaria_estoque_md.get(bebida_id, 0)
        if estoque < qtd:
            return False
        renpy.retain_after_load()
        s.destilaria_estoque_md[bebida_id] = estoque - qtd
        s.reputacao_lote_nobre_dia_md = s.dia_atual
        ganhar_ouro(qtd * receita["preco"], reputacao_texto_md("Encomenda de nobres", "Noble order"))
        reputacao_ganhar_xp_md("lote_nobre")
        renpy.restart_interaction()
        return True


screen md_botao_reputacao_md():
    button:
        xpos 35
        ypos 713
        xysize (420, 75)
        background None
        padding (0, 0)
        action Show("painel_reputacao_valerius_md")
        fixed:
            xysize (420, 75)
            add Transform("images/ui/hud/painel_viagem.png", xysize=(420, 75))
            text reputacao_texto_md("Reputação Valerius", "Valerius Reputation"):
                align (0.5, 0.5)
                size 28
                bold True
                color "#F4D9A0"


screen painel_reputacao_valerius_md():
    modal True
    zorder 290
    $ xp = reputacao_xp_familia_md()
    $ nivel = reputacao_nivel_familia_md()
    $ meta = reputacao_proximo_limite_md()
    add Solid("#000000C0")
    frame:
        align (0.5, 0.5)
        xysize (1350, 840)
        padding (35, 28)
        background Solid("#251018")
        vbox:
            spacing 15
            text reputacao_texto_md("FAMÍLIA VALERIUS", "VALERIUS FAMILY"):
                xalign 0.5
                size 42
                bold True
                color "#E9C477"
            text reputacao_progresso_texto_md():
                xalign 0.5
                size 32
                color "#F4D9A0"
            bar:
                xysize (1250, 30)
                value StaticValue(xp, meta)
                left_bar Solid("#B8944E")
                right_bar Solid("#50303A")
            text (reputacao_texto_md("Nível máximo atingido", "Maximum level reached") if nivel == 3 else reputacao_texto_md("Faltam {} XP para o próximo nível", "{} XP to the next level").format(meta - xp)):
                xalign 0.5
                size 24
            text "Lv. 1: 0 XP     |     Lv. 2: 300 XP     |     Lv. 3: 500 XP":
                xalign 0.5
                size 25
                color "#E9C477"
            hbox:
                spacing 24
                frame:
                    xysize (600, 470)
                    padding (20, 16)
                    background Solid("#391C26")
                    vbox:
                        spacing 13
                        text reputacao_texto_md("FONTES DE REPUTAÇÃO", "REPUTATION SOURCES"):
                            size 27
                            color "#E9C477"
                        for fonte in ("organizacao", "lote_nobre", "coliseu"):
                            text "{}: +{} XP".format(reputacao_fonte_nome_md(fonte), REPUTACAO_RECOMPENSAS_MD[fonte]):
                                size 24
                                color "#F4E8D8"
                        text reputacao_texto_md("Revendas: integração futura", "Resales: future integration"):
                            size 23
                            color "#D9C7AD"
                        text reputacao_texto_md("Contratos: igreja, guilda e casa aristocrata. Lotes: fale com Rona. O XP de reputação é separado do XP de combate.", "Contracts: church, guild and aristocratic house. Orders: talk to Rona. Reputation XP is separate from combat XP."):
                            xmaximum 550
                            size 22
                            color "#D9C7AD"
                frame:
                    xysize (620, 470)
                    padding (20, 16)
                    background Solid("#391C26")
                    vbox:
                        spacing 12
                        text reputacao_texto_md("HISTÓRICO", "HISTORY"):
                            size 27
                            color "#E9C477"
                        viewport:
                            xysize (570, 370)
                            mousewheel True
                            draggable True
                            scrollbars "vertical"
                            vbox:
                                spacing 12
                                if not reputacao_historico_md:
                                    text reputacao_texto_md("Nenhum ganho registrado.", "No gains recorded."):
                                        size 23
                                for dia, fonte, ganho in reversed(reputacao_historico_md):
                                    text "{} {} | {} | +{} XP".format(reputacao_texto_md("Dia", "Day"), dia, reputacao_fonte_nome_md(fonte), ganho):
                                        size 22
                                        color "#F4E8D8"
            textbutton reputacao_texto_md("Voltar", "Back"):
                xalign 0.5
                text_size 26
                action Hide("painel_reputacao_valerius_md")
    key "K_ESCAPE" action Hide("painel_reputacao_valerius_md")
    key "game_menu" action Hide("painel_reputacao_valerius_md")


screen md_reputacao_contratos_npc_md(npc):
    if npc in REPUTACAO_CONTRATOS_MD:
        $ dados = REPUTACAO_CONTRATOS_MD[npc]
        $ disponivel = reputacao_contrato_disponivel_md(npc)
        $ qtd_atual = inventario_quantidades.get(dados[3], 0)
        frame:
            xsize 930
            padding (20, 16)
            background Solid("#3B2933")
            vbox:
                spacing 10
                text reputacao_texto_md("CONTRATO SEMANAL", "WEEKLY CONTRACT"):
                    size 27
                    bold True
                    color "#E9C477"
                text "{} | {} / {} {} | +{} gold | +{} XP".format(reputacao_texto_md(dados[1], dados[2]), qtd_atual, dados[4], __(ITENS_INVENTARIO[dados[3]]["nome"]), dados[5], REPUTACAO_RECOMPENSAS_MD["organizacao"]):
                    size 22
                    color "#F4E8D8"
                if disponivel:
                    textbutton reputacao_texto_md("Entregar materiais", "Deliver supplies"):
                        text_size 23
                        sensitive qtd_atual >= dados[4]
                        action Function(reputacao_entregar_contrato_md, npc)
                else:
                    text reputacao_texto_md("Concluído nesta semana.", "Completed this week."):
                        size 23
                        color "#92D28C"

    if npc == "rona":
        frame:
            xsize 930
            padding (20, 16)
            background Solid("#3B2933")
            vbox:
                spacing 10
                text reputacao_texto_md("ENCOMENDAS DE NOBRES", "NOBLE ORDERS"):
                    size 27
                    bold True
                    color "#E9C477"
                text reputacao_texto_md("Venda 10 bebidas de uma receita do estoque comercial antes do fechamento diário. Um lote por dia.", "Sell 10 drinks of one recipe from commercial stock before the daily closing. One lot per day."):
                    size 22
                    xmaximum 880
                if not negocio_ativo_md("bebidas"):
                    text reputacao_texto_md("Desbloqueie a destilaria.", "Unlock the distillery."):
                        size 23
                elif not reputacao_nobre_disponivel_md():
                    text reputacao_texto_md("Encomenda de hoje concluída.", "Today's order completed."):
                        size 23
                        color "#92D28C"
                else:
                    for bebida_id, receita in RECEITAS_DESTILARIA_MD.items():
                        $ estoque = destilaria_estoque_md.get(bebida_id, 0)
                        textbutton "{} | {}/10 | {} gold | +{} XP".format(__(receita["nome"]), estoque, REPUTACAO_LOTE_NOBRE_MD * receita["preco"], REPUTACAO_RECOMPENSAS_MD["lote_nobre"]):
                            text_size 22
                            sensitive estoque >= REPUTACAO_LOTE_NOBRE_MD
                            action Function(reputacao_vender_lote_nobre_md, bebida_id)
