# -*- coding: utf-8 -*-
# Medieval Dominion - habilidades ativas das tres arvores e efeitos CTB.
# Usa niveis_habilidades_mc: nenhuma habilidade e concedida automaticamente.

init 2 python:

    # Custo individual e descricao mostrada no submenu do combate.
    MD_CTB_SKILLS_MD = {
        "corte_poderoso": (12, "Golpe fisico de alto dano"),
        "proteção": (10, "Defesa reforcada por 3 ataques inimigos"),
        "resistencia": (10, "Reduz dano recebido por 3 ataques"),
        "golpe_duplo": (14, "Dois golpes consecutivos"),
        "grito_guerra": (12, "Aumenta o dano dos proximos 3 golpes"),
        "contra_ataque": (12, "Revida o proximo ataque inimigo"),
        "quebra_armadura": (16, "Expõe o inimigo por 3 golpes"),
        "furia": (22, "Fortalece os proximos 3 golpes"),
        "projetil_arcano": (8, "Projetil de dano magico"),
        "bola_fogo": (14, "Dano de fogo e queimadura por 3 turnos"),
        "suporte_magico": (14, "Recupera vida e cura o sangramento/acido"),
        "lanca_gelo": (12, "Dano magico e lentidao do inimigo"),
        "barreira_arcana": (15, "Escudo magico por 2 ataques inimigos"),
        "magia_elemental": (10, "Amplifica magias durante 3 acoes"),
        "corrente_eletrica": (17, "Dano magico e retardo da barra inimiga"),
        "meteoro": (28, "Magia de dano muito alto"),
        "golpe_furtivo": (10, "Golpe preciso de dano elevado"),
        "furtividade": (8, "Aumenta esquiva por 2 ataques inimigos"),
        "agilidade": (9, "Acelera a barra CTB por 3 turnos"),
        "lamina_envenenada": (12, "Golpe que aplica veneno por 3 turnos"),
        "esquiva_rapida": (10, "Alta chance de esquiva por 2 ataques"),
        "ataque_costas": (15, "Golpe oportunista de dano elevado"),
        "corte_hemorragico": (17, "Corte que provoca sangramento no inimigo"),
        "danca_morte": (25, "Sequencia de tres golpes rapidos"),
    }

    MD_CTB_GOLPES_FISICOS_MD = {
        "corte_poderoso": 1.75, "golpe_furtivo": 1.55, "ataque_costas": 1.90,
        "lamina_envenenada": 1.05, "corte_hemorragico": 1.30, "quebra_armadura": 1.15,
    }
    MD_CTB_GOLPES_MAGICOS_MD = {
        "projetil_arcano": 1.3, "bola_fogo": 1.65, "lanca_gelo": 1.45,
        "corrente_eletrica": 1.65, "meteoro": 3.0,
    }
    MD_CTB_BUFFS_MD = {
        "proteção": ("protecao", 3, "Protecao por 3 ataques inimigos."),
        "resistencia": ("resistencia", 3, "Resistencia por 3 ataques inimigos."),
        "grito_guerra": ("grito_guerra", 3, "Ataque fortalecido por 3 golpes."),
        "contra_ataque": ("contra_ataque", 1, "Preparado para contra-atacar."),
        "furia": ("furia", 3, "Furia por 3 golpes."),
        "barreira_arcana": ("barreira", 2, "Barreira por 2 ataques inimigos."),
        "magia_elemental": ("dominio", 3, "Magia ampliada por 3 acoes magicas."),
        "furtividade": ("furtividade", 2, "Furtividade por 2 ataques inimigos."),
        "agilidade": ("agilidade", 3, "Agilidade por 3 turnos."),
        "esquiva_rapida": ("esquiva_rapida", 2, "Esquiva por 2 ataques inimigos."),
    }
    MD_CTB_DANO_QUEIMADURA_MD = 0.06
    MD_CTB_DURACAO_QUEIMADURA_MD = 3
    MD_CTB_CURA_MAGICA_MD = 0.30

    def md_ctb_skills_disponiveis_md():
        """Lista somente as skills desbloqueadas nas arvores originais."""
        resultado = []
        for classe, habilidades in ARVORE_HABILIDADES_MC.items():
            for ident, nome, nivel, descricao in habilidades:
                if ident in MD_CTB_SKILLS_MD and habilidade_aprendida_mc(ident):
                    custo, efeito = MD_CTB_SKILLS_MD[ident]
                    resultado.append((ident, nome, classe, custo, efeito))
        return resultado

    def md_ctb_dano_arma_md():
        return max(5, int(md_sobrevivencia_ataque_md()))

    def md_ctb_efeitos_md(combate):
        return combate.setdefault("efeitos_md", {})

    def md_ctb_defesa_jogador_md(combate):
        """O debuff acido reduz em 25% a defesa total, inclusive equipamentos."""
        defesa = max(0, int(md_sobrevivencia_defesa_md()))
        if combate.get("acido_md", False):
            defesa = int(defesa * 0.75)
        efeitos = md_ctb_efeitos_md(combate)
        if efeitos.get("protecao", 0) > 0:
            defesa = int(defesa * 1.5)
        return defesa

    def md_ctb_velocidade_jogador_md(combate, velocidade):
        if combate.get("medo_turnos_md", 0) > 0:
            velocidade *= 0.5
        if md_ctb_efeitos_md(combate).get("agilidade", 0) > 0:
            velocidade *= 1.5
        return velocidade

    def md_ctb_dano_inimigo_skill_md(combate, dano, magia=False):
        """Aplica buffs aprendidos, defesa reduzida e bonus de dano."""
        dano = max(0, int(dano))
        efeitos = md_ctb_efeitos_md(combate)
        if magia and habilidade_aprendida_mc("magia_elemental"):
            dano = int(dano * 1.25)
        if magia and efeitos.get("dominio", 0) > 0:
            dano = int(dano * 1.4)
            efeitos["dominio"] -= 1
        if efeitos.get("grito_guerra", 0) > 0 and not magia:
            dano = int(dano * 1.25)
            efeitos["grito_guerra"] -= 1
        if efeitos.get("furia", 0) > 0 and not magia:
            dano = int(dano * 1.5)
            efeitos["furia"] -= 1
        if efeitos.get("quebra_armadura", 0) > 0:
            dano = int(dano * 1.25)
            efeitos["quebra_armadura"] -= 1
        antes = combate["inimigo"]
        dano = md_coliseu_dano_recebido_md(combate, max(1, dano))
        combate["inimigo"] = max(0, antes - dano)
        return antes - combate["inimigo"]

    def md_ctb_turno_encerrar_md(combate, ofensivo=False):
        """Consome um turno apenas apos acao valida do jogador."""
        if combate.get("medo_turnos_md", 0) > 0:
            combate["medo_turnos_md"] -= 1

        # Sangramento e queimadura descontam vida após uma ação válida.
        efeitos = md_ctb_efeitos_md(combate)
        queimadura = efeitos.get("queimadura_alaric", 0)
        perda = 0
        if combate.get("sangramento_md"):
            sangramento = max(1, (int(combate["jogador_max"]) + 9) // 10)
            perda += sangramento
            combate["mensagem"] += " | Sangramento: -{} HP.".format(sangramento)
        if queimadura:
            dano = max(1, int(combate["jogador_max"] * MD_CTB_DANO_QUEIMADURA_MD + 0.999))
            perda += dano
            efeitos["queimadura_alaric"] -= 1
            combate["mensagem"] += reputacao_texto_md(" | Queimadura: -{} HP.", " | Burn: -{} HP.").format(dano)
        if perda:
            s = renpy.store
            combate["jogador"] = max(0, combate["jogador"] - perda)
            s.vida_alaric = combate["jogador"]
            if combate["jogador"] <= 0:
                combate["resultado"] = "derrota"
                combate["fase"] = "fim"
                s.vida_alaric = 1
                combate["mensagem"] += reputacao_texto_md(" Alaric foi derrotado.", " Alaric was defeated.")
                if ofensivo or queimadura:
                    md_ctb_mostrar_dano_md(combate, MD_CTB_DANO_JOGADOR_VISIVEL_MD)
                renpy.restart_interaction()
                return

        # Efeitos nos monstros ocorrem ao terminar cada turno de Alaric.
        detalhes = []
        for chave, proporcao, nome in (
            ("veneno", 0.06, "Veneno"),
            ("queimadura", MD_CTB_DANO_QUEIMADURA_MD, "Queimadura"),
            ("hemorragia", 0.10, "Hemorragia"),
        ):
            if efeitos.get(chave, 0) > 0 and combate["inimigo"] > 0:
                dano = max(1, int(combate["inimigo_max"] * proporcao + 0.999))
                combate["inimigo"] = max(0, combate["inimigo"] - dano)
                efeitos[chave] -= 1
                detalhes.append("{}: -{} HP".format(nome, dano))
        if detalhes:
            combate["mensagem"] += " | " + "; ".join(detalhes)

        if ofensivo or detalhes or queimadura:
            md_ctb_mostrar_dano_md(combate, MD_CTB_DANO_JOGADOR_VISIVEL_MD)

        combate["ctb_jogador"] = 0.0
        combate["fase"] = "carregando"
        combate["submenu"] = ""
        if md_coliseu_alvo_validar_md(combate):
            md_ctb_concluir_vitoria_md()
        renpy.restart_interaction()

    def md_ctb_skill_usar_md(ident):
        """Executa uma das 24 habilidades; mana e turno so gastos se valida."""
        s = renpy.store
        c = s.md_combate_diario_md
        if (not c or c.get("resultado") != "lutando" or c.get("fase") != "jogador"
                or ident not in MD_CTB_SKILLS_MD or not habilidade_aprendida_mc(ident)):
            return False
        custo, descricao = MD_CTB_SKILLS_MD[ident]
        if c["mana"] < custo:
            renpy.notify("Mana insuficiente para esta habilidade.")
            return False

        # Cura com vida cheia ainda pode remover sangramento ou acido.
        if (ident == "suporte_magico" and c["jogador"] >= c["jogador_max"]
                and not c.get("sangramento_md") and not c.get("acido_md")):
            renpy.notify("Vida cheia e nenhum efeito negativo para curar.")
            return False

        renpy.retain_after_load()
        c["mana"] -= custo
        s.mana_alaric = c["mana"]
        efeitos = md_ctb_efeitos_md(c)
        base = md_ctb_dano_arma_md()
        ofensivo = False
        mensagem = ""

        if ident in MD_CTB_GOLPES_FISICOS_MD:
            escala = MD_CTB_GOLPES_FISICOS_MD[ident]
            dano = md_ctb_dano_inimigo_skill_md(c, int((base + renpy.random.randint(3, 12)) * escala))
            mensagem = __("Golpe especial: {} de dano.").format(dano)
            ofensivo = True
            if ident == "lamina_envenenada":
                efeitos["veneno"] = 3
                mensagem += __(" Veneno por 3 turnos.")
            elif ident == "corte_hemorragico":
                efeitos["hemorragia"] = 3
                mensagem += __(" Hemorragia por 3 turnos.")
            elif ident == "quebra_armadura":
                efeitos["quebra_armadura"] = 3
                mensagem += __(" Defesa do inimigo reduzida por 3 golpes.")

        elif ident in ("golpe_duplo", "danca_morte"):
            quantidade = 2 if ident == "golpe_duplo" else 3
            danos = []
            for indice in range(quantidade):
                if c["inimigo"] <= 0:
                    break
                dano = md_ctb_dano_inimigo_skill_md(c, renpy.random.randint(base // 2 + 3, base + 9))
                danos.append(dano)
            mensagem = __("{} golpes: {} de dano.").format(len(danos), sum(danos))
            ofensivo = True

        elif ident in MD_CTB_GOLPES_MAGICOS_MD:
            fator = MD_CTB_GOLPES_MAGICOS_MD[ident]
            dano = md_ctb_dano_inimigo_skill_md(
                c, int((base + renpy.random.randint(5, 12)) * fator), magia=True
            )
            mensagem = __("Magia: {} de dano.").format(dano)
            ofensivo = True
            if ident == "bola_fogo":
                efeitos["queimadura"] = MD_CTB_DURACAO_QUEIMADURA_MD
                mensagem += __(" Queimadura por 3 turnos.")
            elif ident == "lanca_gelo":
                efeitos["gelo"] = 2
                mensagem += __(" Inimigo mais lento por 2 turnos.")
            elif ident == "corrente_eletrica":
                c["ctb_inimigo"] = max(0.0, c["ctb_inimigo"] - 50.0)
                mensagem += __(" CTB inimigo -50%.")

        elif ident == "suporte_magico":
            anterior = c["jogador"]
            c["jogador"] = min(c["jogador_max"], anterior + max(1, int(c["jogador_max"] * MD_CTB_CURA_MAGICA_MD)))
            s.vida_alaric = c["jogador"]
            c["sangramento_md"] = False
            c["acido_md"] = False
            mensagem = __("Cura Magica: +{} vida; sangramento e acido removidos.").format(c["jogador"] - anterior)

        else:
            chave, duracao, mensagem = MD_CTB_BUFFS_MD[ident]
            efeitos[chave] = duracao

        c["mensagem"] = __(mensagem) + " (-{} MP)".format(custo)
        md_ctb_turno_encerrar_md(c, ofensivo=ofensivo)
        return True

    def md_ctb_turno_inimigo_extra_md(combate):
        """Escolhe o especial depois de N ataques comuns, sem RNG de frequencia."""
        ident = combate.get("inimigo_especial_id_md") or combate["missao"]
        if ident.startswith("encontro_zumbi"):
            classe, intervalo = "mordida", 2
        elif ident.startswith("encontro_lagarto"):
            classe, intervalo = "acido", 2
        elif ident.startswith("encontro_fantasma"):
            classe, intervalo = "fear", 3
        elif ident.startswith("encontro_orc"):
            classe, intervalo = "pancada", 3
        else:
            return None

        contadores = combate.setdefault("contadores_especiais_md", {})
        contador = int(contadores.get(ident, 0))
        if contador >= intervalo:
            contadores[ident] = 0
            return classe
        contadores[ident] = contador + 1
        return None

    def md_ctb_efeitos_inimigo_acao_md(combate):
        """Calcula esquiva, protecao e defesa, decrementando buffs por ataque."""
        efeitos = md_ctb_efeitos_md(combate)
        chance = 10 if habilidade_aprendida_mc("furtividade") else 0
        if efeitos.get("furtividade", 0) > 0:
            chance = max(chance, 35)
            efeitos["furtividade"] -= 1
        if efeitos.get("esquiva_rapida", 0) > 0:
            chance = max(chance, 50)
            efeitos["esquiva_rapida"] -= 1
        desvio = renpy.random.randint(1, 100) <= chance
        reducao = 0.9 if habilidade_aprendida_mc("resistencia") else 1.0
        if efeitos.get("resistencia", 0) > 0:
            reducao *= 0.75
            efeitos["resistencia"] -= 1
        if efeitos.get("barreira", 0) > 0:
            reducao *= 0.5
            efeitos["barreira"] -= 1
        if efeitos.get("protecao", 0) > 0:
            efeitos["protecao"] -= 1
        return desvio, reducao

    def md_ctb_status_jogador_md(combate):
        efeitos = md_ctb_efeitos_md(combate)
        infos = []
        if combate.get("sangramento_md"):
            infos.append(__("SANGRAMENTO -10% HP/turno"))
        if combate.get("acido_md"):
            infos.append(__("ACIDO -25% defesa"))
        if combate.get("medo_turnos_md", 0) > 0:
            infos.append(__("FEAR: CTB lento ({} turnos)").format(combate["medo_turnos_md"]))
        if efeitos.get("queimadura_alaric", 0) > 0:
            infos.append(reputacao_texto_md("Queimadura ({})", "Burn ({})").format(efeitos["queimadura_alaric"]))
        for chave, titulo in (("protecao", "Protecao"), ("resistencia", "Resistencia"),
                             ("barreira", "Barreira"), ("esquiva_rapida", "Esquiva"),
                             ("agilidade", "Agilidade")):
            if efeitos.get(chave, 0) > 0:
                infos.append("{} ({})".format(__(titulo), efeitos[chave]))
        return " | ".join(infos)
