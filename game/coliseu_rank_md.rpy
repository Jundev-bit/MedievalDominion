# -*- coding: utf-8 -*-
# Coliseu: 7 ranks, 5 combates obrigatorios por rank (35 lutas).
# Os encontros misturam gladiadores humanos e monstros; alguns sao 1v2.
default md_coliseu_vitorias_rank_md = {"F": 0, "E": 0, "D": 0, "C": 0, "B": 0, "A": 0, "S": 0}

init 4 python:
    MD_COLISEU_RANKS_MD = ("F", "E", "D", "C", "B", "A", "S")
    # Perfis usados pelos ranks C a S e pelos combates de saves anteriores.
    MD_COLISEU_OPONENTES_MD = {
        "gladiador": ("Gladiador", "sasha_coliseu"),
        "orc": ("Orc Guerreiro", "encontro_orc_m"),
        "orc_f": ("Orc Cacadora", "encontro_orc_f"),
        "lagarto": ("Lagarto Guerreiro", "encontro_lagarto_m"),
        "lagarto_f": ("Lagarto Cacadora", "encontro_lagarto_f"),
        "zumbi": ("Zumbi Guerreiro", "encontro_zumbi_m"),
        "zumbi_f": ("Zumbi Cacadora", "encontro_zumbi_f"),
        "fantasma": ("Fantasma", "encontro_fantasma_f"),
    }
    # Nome em português, nome em inglês, classe, perfil de dano e arquivo em battle/arena.
    MD_COLISEU_GLADIADORES_MD = {
        "arena_f_anao": ("Gladiador Anão", "Dwarf Gladiator", "Guerreiro", "sasha_coliseu", "rankF_Gladiador_Ana.png"),
        "arena_f_elfo": ("Gladiador Elfo", "Elf Gladiator", "Mago", "sasha_coliseu", "rankF_Gladiador_Elfo.png"),
        "arena_f_leonino": ("Gladiador Leonino", "Lionfolk Gladiator", "Guerreiro", "sasha_coliseu", "rankF_Gladiador_Leonino.png"),
        "arena_f_reptiliana": ("Gladiadora Reptiliana", "Reptilian Gladiator", "Ladino", "encontro_lagarto_f", "rankF_Gladiadora_Reptiliana.png"),
        "arena_f_orc": ("Gladiadora Orc", "Orc Gladiator", "Guerreiro", "encontro_orc_f", "rankF_Orc_Gladiadora.png"),
        "arena_e_humano": ("Campeão Humano", "Human Champion", "Guerreiro", "thokash_coliseu", "rankE_01_humano_espada_ataque.png"),
        "arena_e_anao": ("Anão do Martelo", "Dwarf Hammer Fighter", "Guerreiro", "sasha_coliseu", "rankE_02_anao_martelo_ataque.png"),
        "arena_e_draconiano": ("Draconiano da Alabarda", "Draconian Halberdier", "Guerreiro", "encontro_lagarto_m", "rankE_03_draconiano_alabarda_ataque_4k.png"),
        "arena_e_elfa": ("Elfa Arqueira", "Elf Archer", "Ladino", "sasha_coliseu", "rankE_03_elfa_arco_ataque.png"),
        "arena_e_draconica": ("Dracônica da Lança", "Draconic Spear Fighter", "Mago", "encontro_lagarto_f", "rankE_04_draconica_lanca_ataque.png"),
        "arena_d_elfa": ("Elfa Negra Arqueira", "Dark Elf Archer", "Ladino", "sasha_coliseu", "rankD_01_elfa_negra_arco_ataque_4k.png"),
        "arena_d_minotauro": ("Minotauro", "Minotaur", "Guerreiro", "thokash_coliseu", "rankD_02_minotauro_martelo_ataque_4k.png"),
        "arena_d_oni": ("Oni", "Oni", "Mago", "encontro_orc_m", "rankD_04_oni_mangual_ataque_4k.png"),
        "arena_d_humana": ("Guerreira Humana", "Human Warrior", "Guerreiro", "sasha_coliseu", "rankD_05_guerreira_humana_espada_ataque_4k.png"),
        "arena_d_orc": ("Orc do Machado", "Orc Axe Fighter", "Guerreiro", "encontro_orc_m", "rankD_05_orc_machado_ataque.png"),
    }
    for gladiador_id, perfil_gladiador in MD_COLISEU_GLADIADORES_MD.items():
        MD_CTB_SPRITES_MD[gladiador_id] = MD_CTB_PASTA_ARENA_MD + perfil_gladiador[-1]

    MD_COLISEU_HP_INICIAL_MD = {"F": 200, "E": 400, "D": 600}
    MD_COLISEU_NIVEIS_HABILIDADES_MD = {"F": (1, 2), "E": (2, 3), "D": (3, 4)}
    MD_COLISEU_HABILIDADES_MD = {
        "corte_poderoso", "proteção", "resistencia",
        "projetil_arcano", "bola_fogo", "suporte_magico",
        "golpe_furtivo", "furtividade", "agilidade",
    }
    MD_COLISEU_ESCALACAO_MD = {
        "F": (
            ("arena_f_anao",), ("arena_f_elfo",), ("arena_f_reptiliana",),
            ("arena_f_orc",), ("arena_f_leonino", "arena_f_reptiliana"),
        ),
        "E": (
            ("arena_e_anao",), ("arena_e_elfa",), ("arena_e_draconiano", "arena_e_anao"),
            ("arena_e_draconica",), ("arena_e_humano",),
        ),
        "D": (
            ("arena_d_elfa",), ("arena_d_orc",), ("arena_d_humana",),
            ("arena_d_elfa", "arena_d_orc"), ("arena_d_minotauro", "arena_d_oni"),
        ),
        "C": (("zumbi", "zumbi_f"), ("gladiador",), ("orc_f", "lagarto"), ("fantasma", "zumbi"), ("orc", "orc_f")),
        "B": (("gladiador", "orc"), ("fantasma", "lagarto_f"), ("orc", "zumbi"), ("gladiador", "lagarto_f"), ("orc_f", "zumbi_f")),
        "A": (("fantasma", "orc"), ("gladiador", "orc_f"), ("lagarto", "zumbi"), ("fantasma", "zumbi_f"), ("orc", "orc_f")),
        "S": (("gladiador", "fantasma"), ("orc", "zumbi_f"), ("lagarto", "fantasma"), ("orc", "orc_f"), ("gladiador", "orc")),
    }

    MD_COLISEU_CATALOGOS_MD = {}
    for indice_rank, rank in enumerate(MD_COLISEU_RANKS_MD):
        for numero, tipos in enumerate(MD_COLISEU_ESCALACAO_MD[rank], 1):
            ident = "coliseu_rank_{}_{}".format(rank.lower(), numero)
            escala = indice_rank * 18 + numero * 4
            grupo = []
            for posicao, tipo in enumerate(tipos):
                gladiador = MD_COLISEU_GLADIADORES_MD.get(tipo)
                if gladiador:
                    nome, nome_en, classe, fonte, arquivo = gladiador
                    oponente_id = tipo
                    # Cada desafio acrescenta 25 HP. A dupla tem um adversário
                    # de apoio com 25 HP a menos, dentro da faixa do rank.
                    vida = MD_COLISEU_HP_INICIAL_MD[rank] + 25 * max(0, numero - 1 - posicao)
                else:
                    nome, fonte = MD_COLISEU_OPONENTES_MD[tipo]
                    nome_en = None
                    oponente_id = fonte
                    vida = MD_COMBATES_INIMIGOS_MD[fonte][0] + escala
                base = MD_COMBATES_INIMIGOS_MD[fonte]
                grupo.append({
                    "id": oponente_id,
                    "nome": nome,
                    "nome_en": nome_en,
                    "vida": max(1, vida),
                    "dano_min": max(1, base[1] + indice_rank * 2),
                    "dano_max": max(2, base[2] + indice_rank * 2 + 1),
                })
            MD_COLISEU_CATALOGOS_MD[ident] = {
                "rank": rank, "numero": numero, "grupo": grupo
            }
            primeiro = grupo[0]
            MD_COMBATES_INIMIGOS_MD[ident] = (
                primeiro["vida"], primeiro["dano_min"], primeiro["dano_max"],
                "Rank {} - Desafio {}".format(rank, numero)
            )
            sprite_fonte = MD_CTB_SPRITES_MD.get(primeiro["id"])
            if sprite_fonte:
                MD_CTB_SPRITES_MD[ident] = sprite_fonte
            MD_XP_COLISEU_MISSOES_MD[ident] = (
                "novato" if indice_rank < 2 else "bronze" if indice_rank < 4
                else "prata" if indice_rank < 6 else "campeao"
            )

    def md_coliseu_oponente_nome_md(oponente):
        nome_en = oponente.get("nome_en")
        return reputacao_texto_md(oponente["nome"], nome_en) if nome_en else __(oponente["nome"])

    def md_coliseu_habilidades_oponente_md(combate, oponente):
        if combate.get("tipo") != "rank" or not oponente:
            return ()
        niveis = MD_COLISEU_NIVEIS_HABILIDADES_MD.get(combate.get("rank"))
        perfil = MD_COLISEU_GLADIADORES_MD.get(oponente["id"])
        if not niveis or not perfil:
            return ()
        _, _, classe, _, _ = perfil
        minimo, maximo = niveis
        return tuple((ident, nome) for ident, nome, nivel, _ in ARVORE_HABILIDADES_MC[classe]
                     if minimo <= nivel <= maximo and ident in MD_COLISEU_HABILIDADES_MD)

    def md_coliseu_escolher_habilidade_md(combate, oponente):
        habilidades = md_coliseu_habilidades_oponente_md(combate, oponente)
        if not habilidades:
            return None
        efeitos = oponente.setdefault("efeitos_classe_md", {})
        if efeitos.get("agilidade", 0) > 0:
            efeitos["agilidade"] -= 1
        # Cada gladiador conta os próprios turnos, mesmo em duplas.
        turno = oponente.get("turnos_classe_md", 0) + 1
        oponente["turnos_classe_md"] = turno
        if turno % 3 != 2:
            return None
        inicio = oponente.get("proxima_habilidade_md", 0)
        for tentativa in range(len(habilidades)):
            indice = (inicio + tentativa) % len(habilidades)
            ident, nome = habilidades[indice]
            if ident == "suporte_magico":
                cura = int(oponente["vida_max"] * MD_CTB_CURA_MAGICA_MD)
                if oponente.get("cura_classe_usada_md") or oponente["vida"] > oponente["vida_max"] - cura:
                    continue
            elif ident in MD_CTB_BUFFS_MD and efeitos.get(MD_CTB_BUFFS_MD[ident][0], 0) > 0:
                continue
            oponente["proxima_habilidade_md"] = indice + 1
            return ident, nome
        return None

    def md_coliseu_habilidade_suporte_md(combate, oponente, ident):
        if ident == "suporte_magico":
            cura = min(oponente["vida_max"] - oponente["vida"],
                       max(1, int(oponente["vida_max"] * MD_CTB_CURA_MAGICA_MD)))
            oponente["vida"] += cura
            oponente["cura_classe_usada_md"] = True
            if combate["oponentes_md"][combate.get("alvo_md", 0)] is oponente:
                combate["inimigo"] = oponente["vida"]
            return reputacao_texto_md(" Recuperou {} HP.", " Recovered {} HP.").format(cura)
        chave, duracao, _ = MD_CTB_BUFFS_MD[ident]
        oponente["efeitos_classe_md"][chave] = duracao
        return ""

    def md_coliseu_dano_recebido_md(combate, dano):
        grupo = combate.get("oponentes_md", [])
        if combate.get("tipo") != "rank" or not grupo:
            return dano
        efeitos = grupo[combate.get("alvo_md", 0)].get("efeitos_classe_md", {})
        if efeitos.get("furtividade", 0) > 0:
            efeitos["furtividade"] -= 1
            if renpy.random.randint(1, 100) <= 35:
                return 0
        for chave in ("protecao", "resistencia"):
            if efeitos.get(chave, 0) > 0:
                efeitos[chave] -= 1
                dano = max(1, int(dano * 0.75))
        return dano

    def md_coliseu_rank_atual_md():
        s = renpy.store
        for rank in MD_COLISEU_RANKS_MD:
            if s.md_coliseu_vitorias_rank_md.get(rank, 0) < 5:
                return rank
        return "S"

    def md_coliseu_rank_concluido_md():
        return all(renpy.store.md_coliseu_vitorias_rank_md.get(rank, 0) >= 5
                   for rank in MD_COLISEU_RANKS_MD)

    def md_coliseu_rank_disponivel_md(ident):
        desafio = MD_COLISEU_CATALOGOS_MD.get(ident)
        if not desafio or md_coliseu_rank_concluido_md():
            return False
        rank = md_coliseu_rank_atual_md()
        return (desafio["rank"] == rank and
                desafio["numero"] == renpy.store.md_coliseu_vitorias_rank_md.get(rank, 0) + 1)

    def md_coliseu_rank_iniciar_md(ident):
        s = renpy.store
        if (s.comodo_atual != "coliseu" or not md_coliseu_rank_disponivel_md(ident)
                or int(s.vida_alaric) <= 0):
            renpy.notify("Desafio indisponivel ou Alaric precisa recuperar vida.")
            return False
        if s.md_combate_diario_md and s.md_combate_diario_md.get("resultado") == "lutando":
            renpy.notify("Ja existe um combate em andamento.")
            return False
        dados = MD_COLISEU_CATALOGOS_MD[ident]
        grupo = [dict(op, vida_max=op["vida"]) for op in dados["grupo"]]
        renpy.retain_after_load()
        s.md_combate_diario_md = {
            "missao": ident, "tipo": "rank", "rank": dados["rank"],
            "oponentes_md": grupo, "alvo_md": 0, "vez_inimigo_md": 0,
            "jogador": max(1, min(int(s.vida_alaric), md_sobrevivencia_max_hp_md())),
            "jogador_max": md_sobrevivencia_max_hp_md(),
            "mana": max(0, min(int(s.mana_alaric), md_sobrevivencia_max_mana_md())),
            "mana_max": md_sobrevivencia_max_mana_md(),
            "inimigo": grupo[0]["vida"], "inimigo_max": grupo[0]["vida_max"],
            "ctb_jogador": 0.0, "ctb_inimigo": 0.0, "fase": "carregando",
            "defendendo": False, "submenu": "", "resultado": "lutando",
            "ataques_inimigo_md": 0, "sangramento_md": False,
            "acido_md": False, "medo_turnos_md": 0, "efeitos_md": {},
            "mensagem": reputacao_texto_md(
                "Rank {} - luta {}/5. Derrote todos os adversários!",
                "Rank {} - fight {}/5. Defeat all opponents!",
            ).format(dados["rank"], dados["numero"]),
        }
        renpy.hide_screen("md_coliseu_rank_md")
        renpy.hide_screen("md_highbridge_conversa")
        renpy.show_screen("md_ctb_combate_md")
        renpy.restart_interaction()
        return True

    def md_coliseu_rank_registrar_vitoria_md(combate):
        dados = MD_COLISEU_CATALOGOS_MD.get(combate.get("missao"))
        if not dados or combate.get("rank_vitoria_registrada_md"):
            return ""
        combate["rank_vitoria_registrada_md"] = True
        rank = dados["rank"]
        atual = renpy.store.md_coliseu_vitorias_rank_md.get(rank, 0)
        if md_coliseu_rank_atual_md() != rank or atual != dados["numero"] - 1:
            return ""
        renpy.retain_after_load()
        renpy.store.md_coliseu_vitorias_rank_md[rank] = min(5, atual + 1)
        if renpy.store.md_coliseu_vitorias_rank_md[rank] >= 5:
            if md_coliseu_rank_concluido_md():
                return __(" Voce conquistou o titulo maximo: RANK S!")
            return __(" Rank {} concluido! Proximo rank liberado.").format(rank)
        return " Rank {}: {}/5 vitorias.".format(rank, atual + 1)

    def md_coliseu_alvo_mudar_md(indice):
        c = renpy.store.md_combate_diario_md
        if not c or c.get("resultado") != "lutando" or c.get("fase") != "jogador":
            return
        grupo = c.get("oponentes_md", [])
        if 0 <= indice < len(grupo) and grupo[indice]["vida"] > 0:
            md_coliseu_alvo_salvar_md(c)
            c["alvo_md"] = indice
            c["inimigo"] = grupo[indice]["vida"]
            c["inimigo_max"] = grupo[indice]["vida_max"]
            renpy.restart_interaction()

    def md_coliseu_alvo_salvar_md(c):
        grupo = c.get("oponentes_md", [])
        if grupo:
            indice = c.get("alvo_md", 0)
            if 0 <= indice < len(grupo):
                grupo[indice]["vida"] = c["inimigo"]

    def md_coliseu_alvo_validar_md(c):
        grupo = c.get("oponentes_md", [])
        if not grupo:
            return c["inimigo"] <= 0
        md_coliseu_alvo_salvar_md(c)
        vivos = [i for i, op in enumerate(grupo) if op["vida"] > 0]
        if not vivos:
            return True
        if c.get("alvo_md", 0) not in vivos:
            c["alvo_md"] = vivos[0]
        atual = grupo[c["alvo_md"]]
        c["inimigo"] = atual["vida"]
        c["inimigo_max"] = atual["vida_max"]
        return False


screen md_coliseu_rank_md():
    modal True
    zorder 255
    add Solid("#000000C8")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1090
        ysize 900
        background Solid("#251018F4")
        padding (30, 24)
        vbox:
            spacing 16
            text __("RANKING DO COLISEU") size 38 color "#E9C477" xalign 0.5
            if md_coliseu_rank_concluido_md():
                text reputacao_texto_md("Rank S concluído! Você venceu os 35 desafios.", "Rank S completed! You won all 35 challenges.") size 24 color "#92D28C"
            else:
                $ rank_atual = md_coliseu_rank_atual_md()
                text __("Rank atual: {} | Vitorias: {}/5").format(rank_atual, md_coliseu_vitorias_rank_md.get(rank_atual, 0)) size 28 color "#E9C477"
            viewport:
                xsize 1020
                ysize 680
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 12
                    for rank in MD_COLISEU_RANKS_MD:
                        text __("RANK {} - {} de 5 vitorias").format(rank, md_coliseu_vitorias_rank_md.get(rank, 0)):
                            size 27
                            color "#E9C477"
                        hbox:
                            spacing 12
                            for numero in range(1, 6):
                                $ desafio_id = "coliseu_rank_{}_{}".format(rank.lower(), numero)
                                $ desafio = MD_COLISEU_CATALOGOS_MD[desafio_id]
                                $ concluida = md_coliseu_vitorias_rank_md.get(rank, 0) >= numero
                                textbutton "{} ({})".format(numero, "1v{}".format(len(desafio["grupo"]))):
                                    text_size 21
                                    xsize 176
                                    sensitive md_coliseu_rank_disponivel_md(desafio_id)
                                    action Function(md_coliseu_rank_iniciar_md, desafio_id)
                                if concluida:
                                    text "✓" size 20 color "#92D28C"
            textbutton __("Voltar"):
                xalign 0.5
                text_size 28
                action Hide("md_coliseu_rank_md")
    key "K_ESCAPE" action Hide("md_coliseu_rank_md")
