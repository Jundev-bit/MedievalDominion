# -*- coding: utf-8 -*-
# Ferimentos de derrota, alimentos da taverna e servicos de cura.
# Nao altera os atributos-base; cada modificador e temporario e calculado.
default md_ferimento_gravidade_md = 0
default md_refeicao_ativa_md = ""
default md_refeicao_combates_restantes_md = 0
default md_pocao_temporaria_tipo_md = ""
default md_pocao_temporaria_restantes_md = 0

init 4 python:
    MD_REFEICOES_BUFF_MD = {
        "ensopado_guerreiro": {
            "nome": "Ensopado do Guerreiro", "tipo": "ataque", "bonus": 10,
            "preco": 80,
        },
        "peixe_assado": {
            "nome": "Peixe Assado", "tipo": "defesa", "bonus": 10,
            "preco": 80,
        },
        "banquete_forte": {
            "nome": "Banquete Revigorante", "tipo": "vida", "bonus": 15,
            "preco": 110,
        },
        "sopa_arcana": {
            "nome": "Sopa Arcana", "tipo": "mana", "bonus": 15,
            "preco": 110,
        },
    }
    MD_FERIMENTOS_CUSTOS_MD = {0: 0, 1: 100, 2: 250, 3: 450}

    def md_refeicao_buff_md(tipo):
        s = renpy.store
        dados = MD_REFEICOES_BUFF_MD.get(s.md_refeicao_ativa_md, {})
        comida = dados.get("bonus", 0) if s.md_refeicao_combates_restantes_md > 0 and dados.get("tipo") == tipo else 0
        temporario = (15 if s.md_pocao_temporaria_restantes_md > 0
                      and s.md_pocao_temporaria_tipo_md == tipo else 0)
        return comida + temporario

    def md_sobrevivencia_max_hp_md():
        s = renpy.store
        base = max(1, int(s.vida_max_alaric))
        ferida = max(0, min(3, int(s.md_ferimento_gravidade_md)))
        buff = md_refeicao_buff_md("vida")
        return max(1, base * (100 - ferida * 10) // 100 * (100 + buff) // 100)

    def md_sobrevivencia_max_mana_md():
        s = renpy.store
        return max(1, int(s.mana_max_alaric) * (100 + md_refeicao_buff_md("mana")) // 100)

    def md_sobrevivencia_ataque_md():
        s = renpy.store
        base = max(1, int(calcular_ataque_total_alaric()))
        ferida = max(0, min(3, int(s.md_ferimento_gravidade_md)))
        return max(1, base * (100 - ferida * 10) // 100 * (100 + md_refeicao_buff_md("ataque")) // 100)

    def md_sobrevivencia_defesa_md():
        return max(0, int(calcular_defesa_total_alaric()) *
                   (100 + md_refeicao_buff_md("defesa")) // 100)

    def md_sobrevivencia_atualizar_vida_md(curar=False):
        s = renpy.store
        renpy.retain_after_load()
        if curar:
            s.vida_alaric = md_sobrevivencia_max_hp_md()
            s.mana_alaric = md_sobrevivencia_max_mana_md()
        else:
            s.vida_alaric = min(s.vida_alaric, md_sobrevivencia_max_hp_md())
            s.mana_alaric = min(s.mana_alaric, md_sobrevivencia_max_mana_md())

    def md_refeicao_comprar_md(ident):
        s = renpy.store
        if s.comodo_atual != "taverna" or ident not in MD_REFEICOES_BUFF_MD:
            return False
        dados = MD_REFEICOES_BUFF_MD[ident]
        if not gastar_ouro(dados["preco"], "Refeicao da taverna"):
            renpy.notify("Ouro insuficiente para comprar a refeicao.")
            return False
        renpy.retain_after_load()
        s.md_refeicao_ativa_md = ident
        s.md_refeicao_combates_restantes_md = 2
        if dados["tipo"] == "vida":
            s.vida_alaric = min(md_sobrevivencia_max_hp_md(), s.vida_alaric + max(1, s.vida_max_alaric * 15 // 100))
        elif dados["tipo"] == "mana":
            s.mana_alaric = min(md_sobrevivencia_max_mana_md(), s.mana_alaric + max(1, s.mana_max_alaric * 15 // 100))
        # Trocar pratos nunca deixa a vida ou a mana acima dos novos limites.
        md_sobrevivencia_atualizar_vida_md()
        renpy.notify("{}: +{}% em {} por 2 combates.".format(
            dados["nome"], dados["bonus"], dados["tipo"]
        ))
        renpy.restart_interaction()
        return True

    def md_sobrevivencia_buff_texto_md():
        s = renpy.store
        partes = []
        if s.md_ferimento_gravidade_md:
            partes.append("FERIMENTO {}: -{}% HP/ATQ".format(
                s.md_ferimento_gravidade_md, s.md_ferimento_gravidade_md * 10
            ))
        if s.md_refeicao_combates_restantes_md > 0:
            dados = MD_REFEICOES_BUFF_MD.get(s.md_refeicao_ativa_md, {})
            if dados:
                partes.append("{}: +{}% {} ({} combates)".format(
                    dados["nome"], dados["bonus"], dados["tipo"],
                    s.md_refeicao_combates_restantes_md
                ))
        if s.md_pocao_temporaria_restantes_md > 0:
            partes.append("Pocao temporaria +15% {} ({} combates)".format(
                s.md_pocao_temporaria_tipo_md, s.md_pocao_temporaria_restantes_md
            ))
        return " | ".join(partes)

    def md_pocao_temporaria_ativar_md(tipo, combate):
        s = renpy.store
        if tipo not in ("vida", "mana"):
            return
        renpy.retain_after_load()
        antes_hp = int(combate["jogador_max"])
        antes_mp = int(combate["mana_max"])
        s.md_pocao_temporaria_tipo_md = tipo
        s.md_pocao_temporaria_restantes_md = 2
        combate["jogador_max"] = md_sobrevivencia_max_hp_md()
        combate["mana_max"] = md_sobrevivencia_max_mana_md()
        combate["jogador"] = min(combate["jogador_max"], combate["jogador"] + max(0, combate["jogador_max"] - antes_hp))
        combate["mana"] = min(combate["mana_max"], combate["mana"] + max(0, combate["mana_max"] - antes_mp))
        s.vida_alaric = combate["jogador"]
        s.mana_alaric = combate["mana"]

    def md_sobrevivencia_encerrar_combate_md(combate):
        if combate.get("buff_combate_contado_md"):
            return
        combate["buff_combate_contado_md"] = True
        s = renpy.store
        if s.md_refeicao_combates_restantes_md > 0:
            renpy.retain_after_load()
            s.md_refeicao_combates_restantes_md -= 1
            if s.md_refeicao_combates_restantes_md <= 0:
                s.md_refeicao_ativa_md = ""
        if s.md_pocao_temporaria_restantes_md > 0:
            renpy.retain_after_load()
            s.md_pocao_temporaria_restantes_md -= 1
            if s.md_pocao_temporaria_restantes_md <= 0:
                s.md_pocao_temporaria_tipo_md = ""
        md_sobrevivencia_atualizar_vida_md()

    def md_ferimentos_derrota_md(combate):
        """Derrota: Alaric acorda ferido na mansao, sem game over."""
        s = renpy.store
        if combate.get("derrota_tratada_md"):
            return
        combate["derrota_tratada_md"] = True
        renpy.retain_after_load()
        s.md_ferimento_gravidade_md = min(3, int(s.md_ferimento_gravidade_md) + 1)
        s.comodo_atual = "salao"
        s.vida_alaric = max(1, md_sobrevivencia_max_hp_md() // 4)
        s.mana_alaric = min(s.mana_alaric, md_sobrevivencia_max_mana_md())
        if renpy.get_screen("cenario_personagens_h_md", layer="master"):
            renpy.show_screen("cenario_personagens_h_md", _layer="master", comodo="salao")
        renpy.notify("Alaric voltou a mansao ferido (grau {}). Procure Sword Maiden na igreja.".format(
            s.md_ferimento_gravidade_md
        ))

    def md_sword_maiden_curar_md():
        s = renpy.store
        if s.comodo_atual != "igreja":
            return False
        grau = max(0, min(3, int(s.md_ferimento_gravidade_md)))
        if grau == 0:
            renpy.notify("Alaric nao possui ferimentos graves.")
            return False
        preco = MD_FERIMENTOS_CUSTOS_MD[grau]
        if not gastar_ouro(preco, "Tratamento de Sword Maiden"):
            renpy.notify("Ouro insuficiente para o tratamento.")
            return False
        renpy.retain_after_load()
        s.md_ferimento_gravidade_md = 0
        md_sobrevivencia_atualizar_vida_md(curar=True)
        renpy.notify("Sword Maiden curou todas as feridas de Alaric.")
        renpy.restart_interaction()
        return True


screen md_taverna_refeicoes_md():
    modal True
    zorder 250
    add Solid("#000000B8")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 920
        background Solid("#251018F5")
        padding (34, 28)
        vbox:
            spacing 15
            text __("REFEICOES DA TAVERNA") size 36 color "#E9C477"
            text __("O efeito de uma refeicao dura 2 combates. Comprar outra substitui a anterior.") size 23
            for ident, dados in MD_REFEICOES_BUFF_MD.items():
                textbutton "{} | +{}% {} | {} ouro".format(
                    __(dados["nome"]), dados["bonus"], __(dados["tipo"]), dados["preco"]
                ):
                    text_size 23
                    sensitive ouro >= dados["preco"]
                    action Function(md_refeicao_comprar_md, ident)
            textbutton __("Voltar"):
                text_size 26
                action [Hide("md_taverna_refeicoes_md"), Show("md_highbridge_conversa", npc="laura")]
    key "K_ESCAPE" action [Hide("md_taverna_refeicoes_md"), Show("md_highbridge_conversa", npc="laura")]


screen md_sword_maiden_cura_md():
    modal True
    zorder 250
    add Solid("#000000BB")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 950
        background Solid("#251018F7")
        padding (36, 30)
        vbox:
            spacing 20
            text __("SERVICOS DE CURA - SWORD MAIDEN") size 35 color "#E9C477"
            text __("Gravidade do ferimento: {} / 3").format(md_ferimento_gravidade_md) size 27
            text __("Tratamento completo: {} ouro").format(
                MD_FERIMENTOS_CUSTOS_MD.get(md_ferimento_gravidade_md, 0)
            ) size 26
            textbutton __("Curar ferimentos"):
                text_size 28
                sensitive md_ferimento_gravidade_md > 0 and ouro >= MD_FERIMENTOS_CUSTOS_MD.get(md_ferimento_gravidade_md, 0)
                action Function(md_sword_maiden_curar_md)
            textbutton __("Voltar"):
                action [Hide("md_sword_maiden_cura_md"), Show("md_highbridge_conversa", npc="sword_maiden")]
    key "K_ESCAPE" action [Hide("md_sword_maiden_cura_md"), Show("md_highbridge_conversa", npc="sword_maiden")]
