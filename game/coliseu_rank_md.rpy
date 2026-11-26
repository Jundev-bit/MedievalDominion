# -*- coding: utf-8 -*-
# Coliseu: 7 ranks, 5 combates obrigatorios por rank (35 lutas).
# Os encontros misturam gladiadores humanos e monstros; alguns sao 1v2.
default md_coliseu_vitorias_rank_md = {"F": 0, "E": 0, "D": 0, "C": 0, "B": 0, "A": 0, "S": 0}

init 4 python:
    MD_COLISEU_RANKS_MD = ("F", "E", "D", "C", "B", "A", "S")
    # Perfis reaproveitam monstros e sprites ja existentes.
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
    MD_COLISEU_ESCALACAO_MD = {
        "F": (("gladiador",), ("lagarto",), ("zumbi",), ("orc",), ("gladiador", "lagarto")),
        "E": (("orc_f",), ("zumbi_f",), ("gladiador", "orc"), ("lagarto_f",), ("fantasma",)),
        "D": (("gladiador", "zumbi"), ("orc",), ("lagarto", "lagarto_f"), ("fantasma",), ("orc", "zumbi_f")),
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
            for tipo in tipos:
                nome, fonte = MD_COLISEU_OPONENTES_MD[tipo]
                base = MD_COMBATES_INIMIGOS_MD[fonte]
                grupo.append({
                    "id": fonte,
                    "nome": nome,
                    "vida": max(1, base[0] + escala),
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
            "defendendo": False, "submenu": "", "anim_alaric": "idle",
            "anim_alaric_tempo": 0.0, "resultado": "lutando",
            "ataques_inimigo_md": 0, "sangramento_md": False,
            "acido_md": False, "medo_turnos_md": 0, "efeitos_md": {},
            "mensagem": "Rank {} - luta {}/5. Derrote todos os adversarios!".format(
                dados["rank"], dados["numero"]
            ),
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
                return " Voce conquistou o titulo maximo: RANK S!"
            return " Rank {} concluido! Proximo rank liberado.".format(rank)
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
                text __("Rank S concluido! Voce derrotou todos os 35 adversarios.") size 24 color "#92D28C"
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
