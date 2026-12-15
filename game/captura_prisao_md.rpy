# -*- coding: utf-8 -*-
# Voluntary alliances with independent adult humanoid characters.
# Legacy variables retained for loading old saves only.
default md_captura_vitorias_md = {}
default md_prisao_capturadas_md = []
default md_monstros_moradoras_md = []
default md_monstros_ofertas_md = []
default encontro_orc_f_coracoes = 0
default encontro_orc_f_afinidade = 0
default encontro_orc_f_confianca = 0
default encontro_orc_f_conhecida = False
default encontro_lagarto_f_coracoes = 0
default encontro_lagarto_f_afinidade = 0
default encontro_lagarto_f_confianca = 0
default encontro_lagarto_f_conhecida = False
default encontro_zumbi_f_coracoes = 0
default encontro_zumbi_f_afinidade = 0
default encontro_zumbi_f_confianca = 0
default encontro_zumbi_f_conhecida = False
default encontro_fantasma_f_coracoes = 0
default encontro_fantasma_f_afinidade = 0
default encontro_fantasma_f_confianca = 0
default encontro_fantasma_f_conhecida = False

init 4 python:
    MD_MONSTRA_VITORIAS_ALIANCA_MD = 3
    MD_MONSTRAS_MD = {
        "encontro_orc_f": ("Orc caçadora", "Orc Huntress", 1, "orc"),
        "encontro_lagarto_f": ("Mulher-lagarto", "Lizard Huntress", 2, "lagarto"),
        "encontro_zumbi_f": ("Morta-viva consciente", "Undead Huntress", 1, "zombie"),
        "encontro_fantasma_f": ("Fantasma consciente", "Spectral Maiden", 2, "fantasma"),
    }

    MD_MONSTRAS_FALAS_CENA_MD = {
        "encontro_lagarto_f": (
            ("Você venceu dessa vez... Mas não pense que está livre. Deixe-me te mostrar uma recompensa que só eu posso dar.",
             "You won this time... But don't think you're off the hook. Let me show you a reward only I can give."),
            ("Você é um homem de grandes qualidades. Não perca tempo falando, venha me possuir antes que minha paciência esfrie.",
             "You're a man of many virtues. Don't waste time talking. Come possess me before my patience cools."),
            ("Sua força me excita. Me pegue. Quero sentir você dentro de mim enquanto minhas escamas tremem.",
             "Your strength turns me on. Take me. I want to feel you inside me while my scales tremble."),
        ),
        "encontro_orc_f": (
            ("Você é um guerreiro excelente, feito para procriar. Não desperdice essa energia, use seu corpo no meu.",
             "You're an excellent warrior, made to breed. Don't waste that energy. Put your body to use on mine."),
            ("Grande guerreiro, sua força é inabalável. Me domine como um verdadeiro macho, me faça tremer.",
             "Great warrior, your strength is unshakable. Dominate me like a real man. Make me tremble."),
            ("Guerreiro, eu sou sua companheira, sua mãe futura. Engravidar de você é minha maior conquista. Me encha agora.",
             "Warrior, I'm your companion, and I'll be the mother of your child. Bearing your child would be my greatest achievement. Fill me now."),
        ),
        "encontro_zumbi_f": (
            ('Perdi... Para você. Como é possível? O que é esse "sexo"? Faça comigo... quero entender.',
             'I lost... To you. How is that possible? What is this "sex"? Do it with me... I want to understand.'),
            ("Perdi novamente. Minha mente está vazia, apenas o desejo resta. Vamos fazer o que você quer de novo?",
             "I lost again. My mind is empty. Only desire remains. Shall we do what you want again?"),
            ("Não consigo te derrotar. Meu coração lento bate por você. Quer brincar de novo? Sim... me use.",
             "I can't defeat you. My slow heart beats for you. Want to play again? Yes... use me."),
        ),
        "encontro_fantasma_f": (
            ("Você queima... É estranho sentir algo tão quente num corpo tão frágil. Deixe-me provar essa sua vitalidade.",
             "You burn... It's strange to feel something so warm in such a fragile body. Let me taste that vitality of yours."),
            ("Sua pele é um mistério para mim. Venha cá, quero envolver você em meu frio até que você não saiba mais onde acabo e você começa.",
             "Your skin is a mystery to me. Come here. I want to wrap you in my cold until you can no longer tell where I end and you begin."),
            ("Eu flutuo acima de tudo, exceto por você. Me possua antes que eu esqueça como é ter peso no mundo dos vivos.",
             "I float above everything, except you. Possess me before I forget what it feels like to have weight in the world of the living."),
        ),
    }
    MD_MONSTRAS_FALAS_CENA_PADRAO_MD = (
        ("Foi uma boa luta. Gostaria de ficar um pouco?", "That was a good fight. Would you like to stay a while?"),
        ("Foi bom reencontrar você. Quer ficar mais um pouco comigo?", "It was good to see you again. Would you like to stay with me a little longer?"),
        ("Você venceu outra vez, Alaric. Tenho algo para lhe mostrar, se quiser ver.", "You've won again, Alaric. I have something to show you, if you'd like to see it."),
    )

    MD_MONSTRAS_ARTES_QUARTO_MD = {}
    for arquivo in sorted(MD_NARRATIVA_ARQUIVOS, key=str.casefold):
        if not arquivo.lower().startswith("images/battle/monstros/") or not arquivo.lower().endswith((".png", ".webp")):
            continue
        nome = md_narrativa_ident(arquivo.rsplit("/", 1)[-1].rsplit(".", 1)[0])
        feminino = _md_narrativa_re.search(r"^(.+?)_(?:feminino|feminina|female)(?:_|$)", nome)
        if feminino and "4k" in nome.split("_"):
            MD_MONSTRAS_ARTES_QUARTO_MD.setdefault(feminino[1], arquivo)

    def md_monstra_nome_md(npc):
        pt, en = MD_MONSTRAS_MD[npc][:2]
        return reputacao_texto_md(pt, en)

    def md_monstra_quarto_md(npc):
        return "images/backgrounds/quarto_monstros_{}_resultado.webp".format(MD_MONSTRAS_MD[npc][2])

    def md_monstra_pasta_md(npc):
        dados = MD_MONSTRAS_MD.get(npc)
        return dados[3] if dados else npc

    def md_monstra_arte_quarto_md(npc):
        if npc not in MD_MONSTRAS_MD or npc not in md_monstros_moradoras_md:
            return None
        especie = npc.removeprefix("encontro_").removesuffix("_f")
        return MD_MONSTRAS_ARTES_QUARTO_MD.get(especie) or MD_MONSTRAS_ARTES_QUARTO_MD.get(md_monstra_pasta_md(npc))

    def md_monstra_ids_combate_md(c):
        if not c or c.get("resultado") != "vitoria":
            return ()
        ids = ([c["missao"]] if c.get("tipo") == "encontro" else
               [op["id"] for op in c.get("oponentes_md", ())] if c.get("tipo") == "rank" else ())
        return tuple(npc for npc in dict.fromkeys(ids) if npc in MD_MONSTRAS_MD)

    def md_monstra_migrar_md():
        s = renpy.store
        # Release old prisoners; joining the manor is a separate voluntary decision.
        if s.md_prisao_capturadas_md:
            renpy.retain_after_load()
            s.md_prisao_capturadas_md[:] = []
        c = s.md_combate_diario_md
        if c:
            c.pop("captura_pendente_md", None)
        md_monstra_normalizar_ofertas_md()

    def md_monstra_normalizar_ofertas_md():
        """Keep only genuine unresolved offers; accepted residents never reappear."""
        s = renpy.store
        validas = list(dict.fromkeys(npc for npc in s.md_monstros_ofertas_md
            if npc in MD_MONSTRAS_MD and npc not in s.md_monstros_moradoras_md
            and s.md_captura_vitorias_md.get(npc, 0) >= MD_MONSTRA_VITORIAS_ALIANCA_MD))
        if validas != s.md_monstros_ofertas_md:
            renpy.retain_after_load()
            s.md_monstros_ofertas_md = validas
        return bool(s.md_monstros_ofertas_md)

    def md_monstra_registrar_vitoria_md(c):
        if c.get("alianca_contada_md") or c.get("captura_contada_md"):
            return
        ids = md_monstra_ids_combate_md(c)
        if not ids:
            return
        c["alianca_contada_md"] = True
        cenas = []
        for npc in ids:
            renpy.retain_after_load()
            numero = md_captura_vitorias_md.get(npc, 0) + 1
            md_captura_vitorias_md[npc] = numero
            if npc not in md_monstros_moradoras_md:
                if numero <= MD_MONSTRA_VITORIAS_ALIANCA_MD and md_monstra_cena_numero_md(npc, numero):
                    cenas.append((npc, numero))
                if numero >= MD_MONSTRA_VITORIAS_ALIANCA_MD and npc not in md_monstros_ofertas_md:
                    md_monstros_ofertas_md.append(npc)
        if cenas:
            c["cenas_vitoria_md"] = cenas

    def md_monstra_cena_numero_md(npc, numero):
        return next((cena for cena in md_narrativa_catalogo(npc, tipo="monstros") if cena[0] == numero), None)

    def md_monstra_fala_cena_md(npc, numero):
        falas = MD_MONSTRAS_FALAS_CENA_MD.get(npc, MD_MONSTRAS_FALAS_CENA_PADRAO_MD)
        if 1 <= numero <= len(falas):
            return reputacao_texto_md(*falas[numero - 1])
        return ""

    def md_monstra_oferecer_md():
        if md_monstra_normalizar_ofertas_md() and not md_combate_diario_md:
            if not renpy.get_screen("md_monstra_alianca_md"):
                renpy.show_screen("md_monstra_alianca_md")
        else:
            renpy.hide_screen("md_monstra_alianca_md")

    def md_monstra_responder_md(npc, aceitar):
        s = renpy.store
        md_monstra_normalizar_ofertas_md()
        if not s.md_monstros_ofertas_md or s.md_monstros_ofertas_md[0] != npc:
            md_monstra_oferecer_md()
            renpy.restart_interaction()
            return
        renpy.retain_after_load()
        # Assign fresh rollback-aware store values rather than leaving a
        # previously displayed modal dependent on a mutated list.
        s.md_monstros_ofertas_md = [ident for ident in s.md_monstros_ofertas_md if ident != npc]
        if aceitar and npc not in s.md_monstros_moradoras_md and s.md_captura_vitorias_md.get(npc, 0) >= MD_MONSTRA_VITORIAS_ALIANCA_MD:
            s.md_monstros_moradoras_md = s.md_monstros_moradoras_md + [npc]
            setattr(s, npc + "_conhecida", True)
            renpy.notify(reputacao_texto_md("{} tornou-se uma moradora livre.", "{} became a free resident.").format(md_monstra_nome_md(npc)))
        renpy.hide_screen("md_monstra_alianca_md")
        md_monstra_oferecer_md()
        renpy.restart_interaction()

    def md_monstra_sair_md(npc):
        if npc not in md_monstros_moradoras_md or comodo_atual != "corredor_superior":
            return False
        renpy.retain_after_load()
        md_monstros_moradoras_md.remove(npc)
        if quarto_hospede_atual_md == npc:
            renpy.store.quarto_hospede_atual_md = "silas"
        renpy.hide_screen("md_confirmar_saida_morador_md")
        renpy.restart_interaction()
        return True

    def md_monstra_fala_md(npc, tipo="saudacao"):
        falas = {
            "encontro_orc_f": ("Gosto de desafios, mas também de uma conversa tranquila.", "I enjoy challenges, but also a quiet conversation."),
            "encontro_lagarto_f": ("Estou me acostumando à vida na mansão.", "I am getting used to life at the manor."),
            "encontro_zumbi_f": ("É bom ter um lugar onde posso viver em paz.", "It is good to have somewhere I can live in peace."),
            "encontro_fantasma_f": ("As noites aqui são belas e silenciosas.", "The nights here are beautiful and quiet."),
        }
        if tipo == "flertar":
            return reputacao_texto_md("Gostei do elogio, Alaric.", "I liked that compliment, Alaric.")
        if tipo == "presentear":
            return reputacao_texto_md("Obrigada por lembrar de mim.", "Thank you for thinking of me.")
        return reputacao_texto_md(*falas.get(npc, ("Olá, Alaric.", "Hello, Alaric.")))

    def md_monstra_social_md(npc, tipo, item_id=None):
        if npc not in md_monstros_moradoras_md or not md_morador_interacao_disponivel_md(npc, tipo):
            return
        if not renpy.get_screen("md_conversa_morador_md"):
            return
        s = renpy.store
        a, c, h = [getattr(s, npc + "_" + stat) for stat in ("afinidade", "confianca", "coracoes")]
        if tipo == "conversar":
            ganho, conf = md_bonus_conversa_salao_md(npc, 2), 1
        elif tipo == "flertar":
            if h == 0 and a < 30:
                renpy.notify(reputacao_texto_md("Requer 30 de afinidade.", "Requires 30 affinity."))
                return
            ganho, conf = 5, 0
        elif tipo == "presentear":
            premio = PRESENTES_SILAS.get(item_id)
            if not premio or not remover_item(item_id, 1):
                return
            ganho, conf = premio.get("afinidade", 0), premio.get("confianca", 0)
        else:
            return
        renpy.retain_after_load()
        setattr(s, npc + "_afinidade", min(100, a + ganho))
        setattr(s, npc + "_confianca", min(100, c + conf))
        romance_interacoes_diarias[(npc, tipo)] = dia_atual
        renpy.set_screen_variable("fala_monstra", md_monstra_fala_md(npc, tipo), screen="md_conversa_morador_md")
        renpy.restart_interaction()

    def md_monstra_encontro_disponivel_md(npc):
        return (npc in md_monstros_moradoras_md and md_morador_no_quarto_md(npc)
                and md_morador_stat_md(npc, "coracoes") >= 4
                and md_morador_stat_md(npc, "confianca") >= 80
                and romance_interacoes_diarias.get((npc, "encontro_privado"), -1) != dia_atual)

    def md_monstra_encontro_concluir_md(npc):
        if not md_monstra_encontro_disponivel_md(npc):
            return
        renpy.retain_after_load()
        romance_interacoes_diarias[(npc, "encontro_privado")] = dia_atual
        renpy.hide_screen("md_monstra_encontro_privado_md")
        renpy.notify(reputacao_texto_md("Vocês compartilharam um momento especial.", "You shared a special moment together."))
        renpy.restart_interaction()

    MD_EVENTOS_NPCS_MD += tuple(MD_MONSTRAS_MD)
    MD_EVENTOS_NOMES_MD.update({npc: dados[1] for npc, dados in MD_MONSTRAS_MD.items()})

screen md_monstra_alianca_md():
    modal bool(md_monstros_ofertas_md and not md_combate_diario_md)
    zorder 320
    if md_monstros_ofertas_md and not md_combate_diario_md:
        $ npc = md_monstros_ofertas_md[0]
        add Solid("#000000C9")
        frame:
            align (0.5, 0.5)
            xsize 900
            padding (35, 30)
            background Solid("#251018F5")
            vbox:
                spacing 20
                text md_monstra_nome_md(npc) size 36 color "#E9C477"
                text reputacao_texto_md("Proposta de aliança", "Alliance proposal") size 28
                text reputacao_texto_md("Reconheço sua força. Gostaria de deixar os conflitos para trás e viver na sua mansão por escolha própria, como sua aliada. Posso partir quando desejar.", "I recognize your strength. I would like to leave conflict behind and live at your manor by my own choice, as your ally. I may leave whenever I wish.") size 25 xmaximum 820
                text reputacao_texto_md("Aposento reservado | Alimentação: {} ouro/dia", "Reserved room | Food: {} gold/day").format(md_alimentacao_por_morador_md()) size 22
                textbutton reputacao_texto_md("Aceitar aliança", "Accept alliance"):
                    action Function(md_monstra_responder_md, npc, True)
                textbutton reputacao_texto_md("Recusar respeitosamente", "Respectfully decline"):
                    action Function(md_monstra_responder_md, npc, False)
        key "K_ESCAPE" action Function(md_monstra_responder_md, npc, False)
    else:
        timer 0.01 modal False action Hide("md_monstra_alianca_md")

screen md_monstra_encontro_privado_md(npc):
    modal True
    zorder 310
    default etapa = 0
    if md_monstra_encontro_disponivel_md(npc):
        add Solid("#120C12F5" if etapa == 0 else "#000000")
        frame:
            align (0.5, 0.5)
            xsize 900
            padding (40, 35)
            background Solid("#251018F5")
            vbox:
                spacing 24
                text md_monstra_nome_md(npc) size 36 color "#E9C477"
                if etapa == 0:
                    text reputacao_texto_md("Gostaria de compartilhar um momento a sós com você, Alaric. Você também quer?", "I would like to share a private moment with you, Alaric. Would you like that too?") size 28
                    textbutton reputacao_texto_md("Aceitar", "Accept"):
                        action [SetScreenVariable("etapa", 1), With(Fade(0.25, 0.15, 0.35))]
                    textbutton reputacao_texto_md("Agora não", "Not now"):
                        action Hide("md_monstra_encontro_privado_md")
                else:
                    text reputacao_texto_md("Algum tempo depois, vocês se despedem com carinho.", "Some time later, you say a fond goodbye.") size 28
                    textbutton reputacao_texto_md("Voltar", "Return"):
                        action [Function(md_monstra_encontro_concluir_md, npc), With(Fade(0.25, 0.15, 0.35))]
    else:
        timer 0.01 action Hide("md_monstra_encontro_privado_md")
    key "K_ESCAPE" action Hide("md_monstra_encontro_privado_md")

# Legacy screen names only, so restored old screen stacks can safely close.
screen md_prisao_oferta_captura_md(inimigo_id):
    timer 0.01 action Hide("md_prisao_oferta_captura_md")
screen md_prisao_md():
    timer 0.01 action Hide("md_prisao_md")
screen md_prisao_pessoa_md(inimigo_id):
    timer 0.01 action Hide("md_prisao_pessoa_md")
