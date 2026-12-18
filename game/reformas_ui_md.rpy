# -*- coding: utf-8 -*-
# Presentation only: the renovation state and all prices remain in reformas_mansao.
init python:
    import time as md_reforma_ui_clock

    MD_REFORMA_NOMES_UI_MD = {
        "salao": ("Salão Principal", "Main Hall"),
        "escritorio": ("Escritório", "Office"),
        "armazem": ("Armazém", "Warehouse"),
        "cozinha": ("Cozinha", "Kitchen"),
        "master_room": ("Master Room", "Master Room"),
        "hospedes": ("Quarto de Hóspedes", "Guest Room"),
        "alquimia": ("Alquimia", "Alchemy"),
        "ferreiro": ("Forja", "Forge"),
        "corredor_superior": ("Corredor Superior", "Upper Corridor"),
        "banheiro": ("Banheiro", "Bathroom"),
        "destilaria": ("Destilaria", "Distillery"),
        "sala_refeicao": ("Sala de Refeição", "Dining Room"),
        "quarto_escravo": ("Quartos do Subsolo", "Basement Rooms"),
    }

    def md_reformas_nome_ui_md(comodo):
        return reputacao_texto_md(*MD_REFORMA_NOMES_UI_MD[comodo])

    def md_reformas_lote_dica_ui_md(alvo, resumo):
        if resumo["pode"]:
            return reputacao_texto_md("{} locais por {} ouro", "{} rooms for {} gold").format(len(resumo["locais"]), formatar_ouro(resumo["custo"]))
        if obras_reforma:
            return reputacao_texto_md("Aguarde as obras atuais.", "Wait for current renovations.")
        if alvo == 3 and any(reforma_local_disponivel_md(c) and nivel_atual_reforma(c) < 2 for c, n in LOCAIS_REFORMA):
            return reputacao_texto_md("Conclua o nível 2 de todos os locais.", "Complete level 2 in all rooms first.")
        if not resumo["locais"]:
            return reputacao_texto_md("Nenhuma reforma restante neste nível.", "No remaining renovations at this level.")
        if not reputacao_atende_reforma_md(alvo):
            return reputacao_texto_md("Reputação familiar nível {} necessária.", "Family reputation level {} required.").format(alvo)
        return reputacao_texto_md("Ouro insuficiente.", "Insufficient gold.")

    def md_reformas_linhas_ui_md(comodo):
        nivel = nivel_atual_reforma(comodo)
        obra = obras_reforma.get(comodo)
        proximo = min(3, nivel + 1)
        atual = md_bonus_reforma_texto_md(comodo, nivel)
        if nivel == 1:
            bases = {"salao": ("+2 afinidade por conversa na mansão (total)", "+2 affinity per manor conversation (total)"),
                     "armazem": ("250 unidades por material", "250 units per material"),
                    "master_room": ("Sono recupera 50% de HP e mana", "Sleep restores 50% HP and mana"),
                    "hospedes": ("1 vaga de morador", "1 resident slot")}
            if comodo in bases:
                atual = reputacao_texto_md(*bases[comodo])
        futuro = md_bonus_reforma_texto_md(comodo, proximo) if nivel < 3 else reputacao_texto_md("Nível máximo alcançado", "Maximum level reached")
        custo = md_reforma_custo_md(proximo, comodo) if nivel < 3 else 0
        rep = reputacao_nivel_familia_md()
        if obra:
            estado = reputacao_texto_md("Obra em andamento — nível {}", "Renovation in progress — level {}").format(obra["nivel"])
            prazo = reputacao_texto_md("Conclusão: {}", "Completion: {}").format(prazo_obra_formatado(comodo))
            custo_txt = reputacao_texto_md("Obra já paga", "Renovation already paid")
            cor = "#E9C477"
        elif nivel >= 3:
            estado = reputacao_texto_md("Ambiente completamente restaurado.", "Room fully restored.")
            prazo = reputacao_texto_md("Duração: —", "Duration: —")
            custo_txt = reputacao_texto_md("Sem custo adicional", "No further cost")
            cor = "#92D28C"
        else:
            prazo = reputacao_texto_md("Duração: {} dia(s)", "Duration: {} day(s)").format(DIAS_REFORMA[proximo])
            custo_txt = reputacao_texto_md("Custo: {} ouro", "Cost: {} gold").format(formatar_ouro(custo))
            if not reforma_local_disponivel_md(comodo):
                estado = reputacao_texto_md("Bloqueada: desbloqueie o Subsolo.", "Locked: unlock the Basement.")
                cor = "#FF9D8B"
            elif not reputacao_atende_reforma_md(proximo):
                estado = reputacao_texto_md("Bloqueada: aumente a reputação familiar.", "Locked: increase family reputation.")
                cor = "#FF9D8B"
            elif ouro < custo:
                estado = reputacao_texto_md("Bloqueada: ouro insuficiente.", "Locked: insufficient gold.")
                cor = "#FF9D8B"
            else:
                estado = reputacao_texto_md("Reforma disponível.", "Renovation available.")
                cor = "#92D28C"
        rep_txt = reputacao_texto_md("Reputação Valerius: nível {} | Exigido: {}", "Valerius reputation: level {} | Required: {}").format(rep, proximo if nivel < 3 else "—")
        return [
            (reputacao_texto_md("Benefício atual: {}", "Current benefit: {}").format(atual), "#92D28C"),
            (reputacao_texto_md("Próximo benefício: {}", "Next benefit: {}").format(futuro), "#FFE29B"),
            (reputacao_texto_md("Saldo: {} | {}", "Balance: {} | {}").format(formatar_ouro(ouro), custo_txt), "#F4D9A0"),
            (rep_txt, "#92D28C" if rep >= proximo or nivel >= 3 else "#FF9D8B"),
            (estado, cor),
            (prazo, "#FFF0D3"),
        ]

    class MDReformasPreviaMD(renpy.Displayable):
        """Crossfade only the preview, leaving all buttons and text intact."""
        def __init__(self, **kwargs):
            renpy.Displayable.__init__(self, **kwargs)
            self.comodo = "salao"
            self.caminho = None
            self.atual = None
            self.anterior = None
            self.inicio = 0.0

        def selecionar(self, comodo):
            self.comodo = comodo
            renpy.redraw(self, 0)

        def per_interact(self):
            renpy.redraw(self, 0)

        def visit(self):
            return [d for d in (self.atual, self.anterior) if d is not None]

        def render(self, width, height, st, at):
            w, h = 794, 307
            caminho = imagem_cenario_mansao(self.comodo)
            agora = md_reforma_ui_clock.monotonic()
            if caminho != self.caminho:
                self.anterior = self.atual
                self.caminho = caminho
                if caminho and renpy.loadable(caminho):
                    self.atual = Transform(caminho, xysize=(w, h), fit="contain")
                else:
                    self.atual = Transform(Solid("#32131C"), xysize=(w, h))
                self.inicio = agora
            desenho = renpy.Render(w, h)
            base = renpy.render(Solid("#19090D"), w, h, st, at)
            desenho.blit(base, (0, 0))
            t = min(1.0, max(0.0, (agora - self.inicio) / 0.28))
            # Smoothstep keeps the fade soft at both ends.
            alpha = t * t * (3.0 - 2.0 * t)
            if self.anterior is not None and t < 1.0:
                anterior = renpy.render(self.anterior, w, h, st, at)
                aw, ah = anterior.get_size()
                desenho.blit(anterior, ((w - aw) // 2, (h - ah) // 2))
            if self.atual is not None:
                camada = renpy.render(Transform(self.atual, alpha=alpha if self.anterior is not None else 1.0), w, h, st, at)
                cw, ch = camada.get_size()
                desenho.blit(camada, ((w - cw) // 2, (h - ch) // 2))
            if t < 1.0 and self.anterior is not None:
                renpy.redraw(self, 0.016)
            else:
                self.anterior = None
            return desenho
