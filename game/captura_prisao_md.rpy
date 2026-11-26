# -*- coding: utf-8 -*-
# Captura de inimigas e administracao nao-sexual da prisao do subsolo.
# O mapa usa a arte ja existente: game/images/backgrounds/prisao_esc_resultado.webp.

default md_captura_vitorias_md = {}
default md_prisao_capturadas_md = []

init 4 python:
    MD_CAPTURAVEIS_MD = {
        "encontro_orc_f": "Orc Cacadora",
        "encontro_lagarto_f": "Lagarto Cacadora",
        "encontro_zumbi_f": "Zumbi Cacadora",
    }

    def md_captura_registrar_vitoria_md(combate):
        """Contabiliza uma vitoria por inimiga, uma unica vez por batalha."""
        if combate.get("captura_contada_md"):
            return
        combate["captura_contada_md"] = True
        identidades = []
        if combate.get("tipo") == "encontro":
            identidades.append(combate["missao"])
        elif combate.get("tipo") == "rank":
            identidades.extend(op["id"] for op in combate.get("oponentes_md", []))
        s = renpy.store
        for ident in identidades:
            if ident not in MD_CAPTURAVEIS_MD or ident in s.md_prisao_capturadas_md:
                continue
            renpy.retain_after_load()
            s.md_captura_vitorias_md[ident] = s.md_captura_vitorias_md.get(ident, 0) + 1
            if (s.md_captura_vitorias_md[ident] >= 3
                    and not combate.get("captura_pendente_md")):
                combate["captura_pendente_md"] = ident

    def md_prisao_capturar_md(ident):
        s = renpy.store
        if ident not in MD_CAPTURAVEIS_MD or s.md_captura_vitorias_md.get(ident, 0) < 3:
            return False
        renpy.retain_after_load()
        if ident not in s.md_prisao_capturadas_md:
            s.md_prisao_capturadas_md.append(ident)
        renpy.hide_screen("md_prisao_oferta_captura_md")
        renpy.notify("{} foi encaminhada para a prisao do Subsolo.".format(MD_CAPTURAVEIS_MD[ident]))
        renpy.restart_interaction()
        return True

    def md_prisao_libertar_md(ident):
        s = renpy.store
        if ident not in s.md_prisao_capturadas_md:
            return False
        renpy.retain_after_load()
        s.md_prisao_capturadas_md.remove(ident)
        renpy.hide_screen("md_prisao_pessoa_md")
        renpy.notify("{} foi libertada.".format(MD_CAPTURAVEIS_MD.get(ident, ident)))
        renpy.restart_interaction()
        return True


screen md_prisao_oferta_captura_md(inimigo_id):
    modal True
    zorder 320
    add Solid("#000000C9")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 860
        background Solid("#251018F5")
        padding (40, 30)
        vbox:
            spacing 20
            text __("CAPTURA DISPONIVEL") size 36 xalign 0.5 color "#F4D9A0"
            text __("Voce derrotou {} pelo menos tres vezes. Capturar e levar a prisao?").format(
                MD_CAPTURAVEIS_MD.get(inimigo_id, inimigo_id)
            ) size 26
            hbox:
                spacing 35
                xalign 0.5
                textbutton __("Capturar"):
                    text_size 29
                    action Function(md_prisao_capturar_md, inimigo_id)
                textbutton __("Deixar ir"):
                    text_size 29
                    action Hide("md_prisao_oferta_captura_md")
    key "K_ESCAPE" action Hide("md_prisao_oferta_captura_md")


screen md_prisao_md():
    modal True
    zorder 240
    add "images/backgrounds/prisao_esc_resultado.webp" xysize (1920, 1080)
    add Solid("#00000066")
    frame:
        xpos 80
        ypos 65
        xsize 850
        ysize 890
        background Solid("#211923E9")
        padding (30, 25)
        vbox:
            spacing 18
            text __("PRISAO DO SUBSOLO") size 38 color "#E9C477"
            text __("Capturadas: {}").format(len(md_prisao_capturadas_md)) size 25
            if not md_prisao_capturadas_md:
                text __("Nenhuma inimiga capturada.") size 26 color "#FFFFFF"
            else:
                for ident in md_prisao_capturadas_md:
                    $ figura = md_ctb_sprite_md(ident)
                    hbox:
                        spacing 18
                        if figura:
                            add Transform(figura, xysize=(100, 135), fit="contain")
                        textbutton __(MD_CAPTURAVEIS_MD.get(ident, ident)):
                            text_size 26
                            action Show("md_prisao_pessoa_md", inimigo_id=ident)
            textbutton __("Voltar ao Subsolo"):
                text_size 27
                action Hide("md_prisao_md")
    key "K_ESCAPE" action Hide("md_prisao_md")


screen md_prisao_pessoa_md(inimigo_id):
    modal True
    zorder 250
    default secao = "conversa"
    add Solid("#000000BD")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1060
        background Solid("#251018F6")
        padding (36, 28)
        vbox:
            spacing 18
            text __(MD_CAPTURAVEIS_MD.get(inimigo_id, inimigo_id)) size 36 color "#E9C477"
            hbox:
                spacing 22
                textbutton __("Conversar"):
                    text_size 24
                    action SetScreenVariable("secao", "conversa")
                textbutton __("Historico"):
                    text_size 24
                    action SetScreenVariable("secao", "historico")
                textbutton __("Libertar"):
                    text_size 24
                    action Function(md_prisao_libertar_md, inimigo_id)
            if secao == "historico":
                text __("Vitorias registradas contra esta inimiga: {}").format(
                    md_captura_vitorias_md.get(inimigo_id, 0)
                ) size 24
            else:
                text __("A prisioneira observa Alaric em silencio.") size 25
            textbutton __("Voltar"):
                text_size 26
                action Hide("md_prisao_pessoa_md")
    key "K_ESCAPE" action Hide("md_prisao_pessoa_md")
