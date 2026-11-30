# -*- coding: utf-8 -*-
# Shared NPC scene gallery. Only curated adult, consensual material belongs
# in this dedicated directory; never imports prison/subsoil assets.
# game/images/cenas/npcs/<npc_id>/<category>/<image>.

init 5 python:

    MD_ACOES_NPCS_LOCAIS_MD = {
        "silas": "Silas Kaede",
        "kaela": "Kaela Thul",
        "mira": "Mira",
        "freya": "Freya",
        "lyra": "Lyra",
    }

    # Opt-in for existing free, romanceable NPCs. Future Highbridge entries
    # can opt in through their own "acoes_npc_md": True metadata field.
    MD_ACOES_HIGHBRIDGE_IDS_MD = (
        "laura", "sasha", "thokash", "rona", "nocturna",
        "scarlett", "sword_maiden", "valeria",
    )

    MD_ACOES_EXTENSOES_MD = (".png", ".jpg", ".jpeg", ".webp", ".jfif", ".webm")
    MD_ACOES_PASTA_MD = "images/cenas/npcs/"

    # Prepare stable movie displayables during init, without starting playback.
    MD_ACOES_FILMES_MD = {
        arquivo: Movie(play=arquivo, loop=True)
        for arquivo in renpy.list_files()
        if arquivo.startswith(MD_ACOES_PASTA_MD)
        and arquivo.lower().endswith(".webm")
        and len(arquivo[len(MD_ACOES_PASTA_MD):].split("/")) in (2, 3)
    }

    def md_acoes_texto_md(pt, en):
        return en if _preferences.language == "english" else pt

    def md_acoes_npc_elegivel_md(npc):
        if npc in MD_ACOES_NPCS_LOCAIS_MD:
            return True
        dados = MD_HIGHBRIDGE_NPCS.get(npc)
        return bool(dados and dados.get("acoes_npc_md", npc in MD_ACOES_HIGHBRIDGE_IDS_MD))

    def md_acoes_nome_md(npc):
        if npc in MD_ACOES_NPCS_LOCAIS_MD:
            return MD_ACOES_NPCS_LOCAIS_MD[npc]
        return MD_HIGHBRIDGE_NPCS.get(npc, {}).get("nome", npc)

    def md_acoes_coracoes_md(npc):
        s = renpy.store
        if npc in MD_HIGHBRIDGE_NPCS:
            return max(0, min(5, int(s.md_highbridge_coracoes.get(npc, 0))))
        return max(0, min(5, int(getattr(s, npc + "_coracoes", 0))))

    def md_acoes_contexto_md(npc):
        if not md_acoes_npc_elegivel_md(npc):
            return False
        s = renpy.store
        if md_morador_no_quarto_md(npc) and renpy.get_screen("md_conversa_morador_md"):
            return True
        if npc == "silas":
            return s.comodo_atual == "master_room" and bool(renpy.get_screen("conversa_silas"))
        if npc == "kaela":
            return md_kaela_presente_md() and bool(renpy.get_screen("md_kaela_conversa_md"))
        if npc == "mira":
            return s.comodo_atual == "loja_mercadorias" and bool(renpy.get_screen("md_mira_loja_menu_global"))
        if npc in ("freya", "lyra"):
            local = "ferreiro_cidade" if npc == "freya" else "loja_pocoes"
            return s.comodo_atual == local and bool(renpy.get_screen("md_loja_especializada_menu"))
        return s.comodo_atual == MD_HIGHBRIDGE_NPCS[npc]["local"] and bool(renpy.get_screen("md_highbridge_conversa"))

    def md_acoes_requisito_md(categoria):
        # Existing progression: first category at three hearts, private at four.
        return 4 if categoria.lower() in ("private", "privado") else 3

    def md_acoes_catalogo_md(npc):
        if not md_acoes_npc_elegivel_md(npc):
            return {}
        prefixo = MD_ACOES_PASTA_MD + npc.lower() + "/"
        catalogo = {}
        for arquivo in sorted(renpy.list_files(), key=lambda p: (p.casefold(), p)):
            if not arquivo.startswith(prefixo) or not arquivo.lower().endswith(MD_ACOES_EXTENSOES_MD):
                continue
            partes = arquivo[len(prefixo):].split("/")
            if len(partes) == 1:
                categoria = "gallery"
            elif len(partes) == 2:
                categoria = partes[0]
            else:
                continue
            if not categoria or not renpy.loadable(arquivo):
                continue
            catalogo.setdefault(categoria, []).append(arquivo)
        return catalogo

    def md_acoes_categoria_nome_md(categoria):
        if categoria == "gallery":
            return md_acoes_texto_md("Galeria", "Gallery")
        if categoria.lower() in ("private", "privado"):
            return md_acoes_texto_md("Privado", "Private")
        return categoria.replace("_", " ").replace("-", " ").title()

    def md_acoes_pode_abrir_md(npc, categoria):
        return (md_acoes_contexto_md(npc)
                and md_acoes_coracoes_md(npc) >= md_acoes_requisito_md(categoria))

    def md_acoes_abrir_md(npc):
        if not md_acoes_contexto_md(npc):
            return
        renpy.show_screen("md_painel_acoes_npc_md", npc=npc)
        renpy.restart_interaction()


screen md_botao_acoes_npc_md(npc):
    if md_acoes_npc_elegivel_md(npc):
        textbutton md_acoes_texto_md("Ações", "Actions"):
            text_size 24
            action Function(md_acoes_abrir_md, npc)


screen md_painel_acoes_npc_md(npc):
    modal True
    zorder 300
    $ catalogo = md_acoes_catalogo_md(npc)
    $ coracoes = md_acoes_coracoes_md(npc)
    if not md_acoes_contexto_md(npc):
        timer 0.01 action Hide("md_painel_acoes_npc_md")
    else:
        add Solid("#000000BB")
        frame:
            align (0.5, 0.5)
            xsize 960
            padding (40, 35)
            background Solid("#251018F5")
            vbox:
                spacing 20
                text "{} - {}".format(md_acoes_texto_md("AÇÕES", "ACTIONS"), md_acoes_nome_md(npc)):
                    xalign 0.5
                    size 40
                    color "#E9C477"
                text md_acoes_texto_md("Corações: {}/5", "Hearts: {}/5").format(coracoes):
                    xalign 0.5
                    size 26
                if not catalogo:
                    text md_acoes_texto_md("Nenhuma cena cadastrada.", "No scenes available."):
                        xalign 0.5
                        size 25
                else:
                    viewport:
                        xsize 880
                        ysize 430
                        mousewheel True
                        draggable True
                        scrollbars "vertical"
                        vbox:
                            spacing 12
                            for categoria in sorted(catalogo):
                                $ requisito = md_acoes_requisito_md(categoria)
                                textbutton "{} | {} | {}".format(md_acoes_categoria_nome_md(categoria), len(catalogo[categoria]), md_acoes_texto_md("{} corações", "{} hearts").format(requisito)):
                                    xfill True
                                    text_size 26
                                    text_color "#E9C477"
                                    sensitive md_acoes_pode_abrir_md(npc, categoria)
                                    action Show("md_visualizador_acoes_npc_md", npc=npc, categoria=categoria, arquivos=tuple(catalogo[categoria]))
                textbutton md_acoes_texto_md("Voltar", "Back"):
                    xalign 0.5
                    text_size 28
                    action Hide("md_painel_acoes_npc_md")
    key "K_ESCAPE" action Hide("md_painel_acoes_npc_md")
    key "game_menu" action Hide("md_painel_acoes_npc_md")


screen md_visualizador_acoes_npc_md(npc, categoria, arquivos):
    modal True
    zorder 310
    default indice = 0
    if not arquivos or not md_acoes_pode_abrir_md(npc, categoria):
        timer 0.01 action Hide("md_visualizador_acoes_npc_md")
    else:
        add Solid("#120C12")
        $ posicao = max(0, min(indice, len(arquivos) - 1))
        $ arquivo = arquivos[posicao]
        if renpy.loadable(arquivo) and arquivo.startswith(MD_ACOES_PASTA_MD + npc.lower() + "/"):
            if arquivo in MD_ACOES_FILMES_MD:
                add Transform(MD_ACOES_FILMES_MD[arquivo], xysize=(1920, 960), fit="contain"):
                    xalign 0.5
                    ypos 0
            elif not arquivo.lower().endswith(".webm"):
                add Transform(arquivo, xysize=(1920, 960), fit="contain"):
                    xalign 0.5
                    ypos 0
            else:
                text md_acoes_texto_md("Vídeo indisponível.", "Video unavailable."):
                    align (0.5, 0.5)
                    size 32
        else:
            text md_acoes_texto_md("Imagem indisponível.", "Image unavailable."):
                align (0.5, 0.5)
                size 32
        frame:
            xpos 0
            ypos 960
            xsize 1920
            ysize 120
            background Solid("#251018F5")
            hbox:
                align (0.5, 0.5)
                spacing 45
                textbutton md_acoes_texto_md("Anterior", "Previous"):
                    sensitive posicao > 0
                    action SetScreenVariable("indice", posicao - 1)
                text "{} / {}".format(posicao + 1, len(arquivos)):
                    yalign 0.5
                    size 27
                textbutton md_acoes_texto_md("Próxima", "Next"):
                    sensitive posicao + 1 < len(arquivos)
                    action SetScreenVariable("indice", posicao + 1)
                textbutton md_acoes_texto_md("Voltar", "Back"):
                    action Hide("md_visualizador_acoes_npc_md")
    key "K_ESCAPE" action Hide("md_visualizador_acoes_npc_md")
    key "game_menu" action Hide("md_visualizador_acoes_npc_md")
