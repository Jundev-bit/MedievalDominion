# -*- coding: utf-8 -*-
# Ferimentos de derrota, alimentos da taverna e servicos de cura.
# Nao altera os atributos-base; cada modificador e temporario e calculado.
default md_ferimento_gravidade_md = 0
default md_refeicao_ativa_md = ""
default md_refeicao_combates_restantes_md = 0
# Cada prato tem sua propria duracao, permitindo os quatro buffs juntos.
default md_refeicoes_ativas_md = {}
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

    def md_refeicoes_status_md():
        """Leitura sem alteracoes; inclui refeicao antiga de saves existentes."""
        s = renpy.store
        estados = {
            ident: int(turnos)
            for ident, turnos in s.md_refeicoes_ativas_md.items()
            if ident in MD_REFEICOES_BUFF_MD and int(turnos) > 0
        }
        antigo = s.md_refeicao_ativa_md
        turnos = int(s.md_refeicao_combates_restantes_md)
        if antigo in MD_REFEICOES_BUFF_MD and turnos > 0:
            estados[antigo] = max(estados.get(antigo, 0), turnos)
        return estados

    def md_refeicoes_migrar_md():
        """Converte o buff unico dos saves antigos antes de qualquer mudanca."""
        s = renpy.store
        if not s.md_refeicao_ativa_md and not s.md_refeicao_combates_restantes_md:
            return
        renpy.retain_after_load()
        antigo = s.md_refeicao_ativa_md
        turnos = int(s.md_refeicao_combates_restantes_md)
        if antigo in MD_REFEICOES_BUFF_MD and turnos > 0:
            s.md_refeicoes_ativas_md[antigo] = max(
                int(s.md_refeicoes_ativas_md.get(antigo, 0)), turnos
            )
        s.md_refeicao_ativa_md = ""
        s.md_refeicao_combates_restantes_md = 0

    def md_refeicao_buff_md(tipo):
        s = renpy.store
        ativos = md_refeicoes_status_md()
        # Nao somar dois pratos do mesmo atributo, mesmo se o catalogo
        # ganhar novas receitas de comida em versoes futuras.
        comida = max([
            dados["bonus"]
            for ident, dados in MD_REFEICOES_BUFF_MD.items()
            if dados["tipo"] == tipo and ativos.get(ident, 0) > 0
        ] or [0])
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
        anterior_hp_max = md_sobrevivencia_max_hp_md()
        anterior_mp_max = md_sobrevivencia_max_mana_md()
        ja_ativo = md_refeicoes_status_md().get(ident, 0) > 0
        if not gastar_ouro(dados["preco"], "Refeicao da taverna"):
            renpy.notify("Ouro insuficiente para comprar a refeicao.")
            return False

        renpy.retain_after_load()
        md_refeicoes_migrar_md()
        # Repetir um prato RENOVA seus 2 combates, nunca duplica o bonus.
        # Pratos diferentes mantem sua propria contagem de combates.
        s.md_refeicoes_ativas_md[ident] = 2

        # Aumentar HP/MP somente pela diferenca do limite maximo.
        # Repetir o mesmo prato ativo nao concede outros 15% de vida/mana.
        s.vida_alaric = min(
            md_sobrevivencia_max_hp_md(),
            s.vida_alaric + max(0, md_sobrevivencia_max_hp_md() - anterior_hp_max)
        )
        s.mana_alaric = min(
            md_sobrevivencia_max_mana_md(),
            s.mana_alaric + max(0, md_sobrevivencia_max_mana_md() - anterior_mp_max)
        )
        md_sobrevivencia_atualizar_vida_md()
        if ja_ativo:
            renpy.notify(__("{}: bonus de +{}% renovado por 2 combates (sem acumular).").format(
                dados["nome"], dados["bonus"]
            ))
        else:
            renpy.notify(__("{}: +{}% em {} por 2 combates.").format(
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
        ativos = md_refeicoes_status_md()
        for ident, dados in MD_REFEICOES_BUFF_MD.items():
            if ativos.get(ident, 0) > 0:
                partes.append("{}: +{}% {} ({} combates)".format(
                    dados["nome"], dados["bonus"], dados["tipo"], ativos[ident]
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
        md_refeicoes_migrar_md()
        if s.md_refeicoes_ativas_md:
            renpy.retain_after_load()
            s.md_refeicoes_ativas_md = {
                ident: int(turnos) - 1
                for ident, turnos in s.md_refeicoes_ativas_md.items()
                if ident in MD_REFEICOES_BUFF_MD and int(turnos) > 1
            }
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
        renpy.notify(__("Alaric voltou a mansao ferido (grau {}). Procure Sword Maiden na igreja.").format(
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
            text __("Cada prato dura 2 combates. Pratos diferentes acumulam; repetir o mesmo prato so renova sua duracao.") size 22
            for ident, dados in MD_REFEICOES_BUFF_MD.items():
                $ turnos_restantes = md_refeicoes_status_md().get(ident, 0)
                textbutton __("{} | +{}% {} | {} ouro{}").format(
                    __(dados["nome"]), dados["bonus"], __(dados["tipo"]), dados["preco"],
                    __(" | Ativo: {} combates").format(turnos_restantes) if turnos_restantes else ""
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
