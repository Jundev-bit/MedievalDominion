# -*- coding: utf-8 -*-
# MEDIEVAL DOMINION - CENAS NARRATIVAS NUMERADAS
# Galeria de acontecimentos narrativos (sem conteudo sexual).
# Cada personagem tem seu proprio catalogo; nenhuma lista fixa de slots.
# Recursos:
#   images/cenas/npc/<id>/cena_1_inicio.png
#   images/cenas/npc/<id>/cena_1_final.webp
#   images/cenas/npc/silas/bcena_1_inicio.png e bcena_1_final.png (banheiro)
#   images/cenas/escravos/<id>/cena_2_inicio.webm
#   images/cenas/escravos/<id>/cena_2_final.webp
#   images/cenas/monstros/<id>/cena_1_inicio.webp
#   images/cenas/monstros/<id>/cena_1_final.webp
# Caminhos anteriores permanecem aceitos para compatibilidade.
# Catalogo global para cenas narrativas nao sexuais de todos os personagens.
# NPCs podem ter variantes <id>/local/ e <id>/mansao/ com o mesmo numero.
# Somente cenas com inicio e final completos aparecem no menu.
# "climax" tambem e aceito como nome do desfecho narrativo.

init python:
    import re as _md_narrativa_re

    MD_NARRATIVA_EXTENSOES = (".webm", ".png", ".webp", ".jpg", ".jpeg", ".jfif")
    # Um catalogo, tres grupos de personagens. As raizes legadas
    # continuam disponiveis para os pares narrativos ja instalados.
    MD_NARRATIVA_RAIZES = {
        "npc": "images/cenas/npc/",
        "escravos": "images/cenas/escravos/",
        "monstros": "images/cenas/monstros/",
    }
    MD_NARRATIVA_LEGADO = (
        "images/cenas/narrativas/",
        "images/cenas_narrativas/",
        "videos/cenas_narrativas/",
    )
    MD_NARRATIVA_PREFIXOS = tuple(MD_NARRATIVA_RAIZES.values()) + MD_NARRATIVA_LEGADO

    def md_narrativa_tipo(fase=None, tipo=None):
        return tipo if tipo in MD_NARRATIVA_RAIZES else ("npc" if fase is not None else "escravos")

    def md_narrativa_ident(valor):
        return _md_narrativa_re.sub(r"[^a-z0-9]+", "_", str(valor or "").lower()).strip("_")

    def md_narrativa_catalogar(ident, arquivos, fase=None, tipo=None, incluir_cena_zero=False):
        """Retorna [(numero, inicio, final)] em ordem numerica.
        Cenas gerais valem em qualquer local; pares completos da fase atual
        tem prioridade sobre pares gerais do mesmo numero.
        A cena zero fica reservada para chamadas explicitas de eventos.
        """
        ident = md_narrativa_ident(ident)
        if not ident or fase not in (None, "local", "mansao", "banheiro"):
            return []
        tipo = md_narrativa_tipo(fase, tipo)
        no_banheiro = fase == "banheiro"
        if no_banheiro and tipo != "npc":
            return []
        ids = {ident}
        if tipo == "monstros":
            ids.add(md_monstra_pasta_md(ident))
        prefixos = (MD_NARRATIVA_RAIZES[tipo],)
        if not no_banheiro:
            prefixos += MD_NARRATIVA_LEGADO
        prefixo_cena = "bcena" if no_banheiro else r"(?:cena|scene)"
        padrao_cena = _md_narrativa_re.compile(prefixo_cena + r"_(\d+)_(inicio|start|final|end|climax)(\.[a-z0-9]+)$")
        dados = {}
        for caminho in sorted(arquivos, key=lambda p: (p.lower(), p)):
            for ordem_prefixo, prefixo in enumerate(prefixos):
                if not caminho.lower().startswith(prefixo):
                    continue
                partes = caminho[len(prefixo):].split("/")
                if len(partes) not in (2, 3) or md_narrativa_ident(partes[0]) not in ids:
                    break
                if len(partes) == 3:
                    if fase is None or partes[1].lower() != fase:
                        break
                    especificidade = 1
                else:
                    especificidade = 0
                arquivo = partes[-1].lower()
                m = padrao_cena.fullmatch(arquivo)
                if not m:
                    break
                numero, etapa, extensao = m.groups()
                numero = int(numero)
                if (numero == 0 and not incluir_cena_zero) or extensao not in MD_NARRATIVA_EXTENSOES:
                    break
                etapa = "inicio" if etapa in ("inicio", "start") else "final"
                prioridade = MD_NARRATIVA_EXTENSOES.index(extensao)
                grupo = dados.setdefault((especificidade, -ordem_prefixo, md_narrativa_ident(partes[0]), numero), {})
                atual = grupo.get(etapa)
                if atual is None or prioridade < atual[0]:
                    grupo[etapa] = (prioridade, caminho)
                break
        completos = {}
        for (especificidade, ordem_raiz, pasta_id, numero), etapas in sorted(dados.items()):
            if "inicio" in etapas and "final" in etapas:
                completos[numero] = (numero, etapas["inicio"][1], etapas["final"][1])
        return [completos[numero] for numero in sorted(completos)]

    def md_narrativa_video_final_md(arquivo):
        nome = (arquivo or "").rsplit("/", 1)[-1].lower()
        return nome == "final.webm" or nome.endswith(("_final.webm", "_end.webm", "_climax.webm"))

    # Cache de videos; nao recria Movie a cada atualizacao da tela.
    MD_NARRATIVA_ARQUIVOS = tuple(renpy.list_files())
    MD_NARRATIVA_FILMES = {
        arquivo: Movie(play=arquivo,
                       loop=not md_narrativa_video_final_md(arquivo),
                       keep_last_frame=md_narrativa_video_final_md(arquivo))
        for arquivo in MD_NARRATIVA_ARQUIVOS
        if arquivo.lower().startswith(MD_NARRATIVA_PREFIXOS + ("images/eventos_coracao/",))
        and arquivo.lower().endswith(".webm")
    }

    def md_narrativa_catalogo(ident, fase=None, tipo=None, incluir_cena_zero=False):
        return md_narrativa_catalogar(ident, MD_NARRATIVA_ARQUIVOS, fase, tipo, incluir_cena_zero=incluir_cena_zero)

    def md_narrativa_contexto(ident, fase, tipo=None):
        tipo = md_narrativa_tipo(fase, tipo)
        if tipo == "monstros":
            return md_galeria_monstra_disponivel_md(ident)
        if tipo == "npc":
            return md_acoes_contexto_md(ident) and fase == md_acoes_fase_md(ident)
        return True

    def md_narrativa_pode_abrir(ident, fase, numero, tipo=None):
        if not md_narrativa_contexto(ident, fase, tipo):
            return False
        tipo = md_narrativa_tipo(fase, tipo)
        if tipo == "npc":
            return md_acoes_pode_abrir_md(ident, "gallery", numero, fase)
        return True

    def md_narrativa_midia(arquivo):
        return MD_NARRATIVA_FILMES.get(arquivo, arquivo)

    def md_narrativa_verificar_video_final_md(filme, iniciou, marcar_inicio, marcar_final):
        tocando = renpy.music.is_playing(channel=filme.channel)
        if tocando and not iniciou:
            marcar_inicio()
        elif iniciou and not tocando:
            marcar_final()

    MD_NARRATIVA_DIALOGOS_PADRAO_MD = {
        "inicio": (
            ("npc", "Tenho uma história sobre estas terras.", "I have a story about these lands."),
            ("alaric", "Estou ouvindo.", "I'm listening."),
            ("npc", "Há muito para descobrir além das muralhas.", "There is much to discover beyond the walls."),
            ("alaric", "Cada jornada revela algo novo.", "Every journey reveals something new."),
            ("npc", "Algumas histórias merecem ser lembradas.", "Some stories deserve to be remembered."),
            ("alaric", "Podemos registrar o que aprendemos.", "We can write down what we've learned."),
            ("npc", "Vamos ver como termina essa história.", "Let's see how this story ends."),
        ),
        "final": (
            ("npc", "E assim termina esta lembrança.", "And so this memory ends."),
            ("alaric", "Não vou esquecer essa história.", "I won't forget this story."),
            ("npc", "Ainda há muitas histórias por descobrir.", "There are still many stories to discover."),
        ),
    }

    def md_narrativa_dialogos_md(ident, numero, etapa, tipo=None, fase=None, nome_personagem=None, roteiro=None):
        tipo = md_narrativa_tipo(fase, tipo)
        ident = md_narrativa_ident(ident)
        if roteiro is None:
            grupo = "banheiro" if fase == "banheiro" else tipo
            roteiro = MD_NARRATIVA_DIALOGOS_MD.get((grupo, ident, numero), {})
            if not roteiro and tipo == "monstros":
                roteiro = MD_NARRATIVA_DIALOGOS_MD.get((tipo, md_monstra_pasta_md(ident), numero), {})
        falas = roteiro.get(etapa, ())
        if (not isinstance(falas, (list, tuple)) or not falas
                or any(not isinstance(fala, (list, tuple)) or len(fala) != 3 for fala in falas)):
            falas = MD_NARRATIVA_DIALOGOS_PADRAO_MD[etapa]
        nome = nome_personagem or ident.replace("_", " ").title() or reputacao_texto_md("Personagem", "Character")
        return tuple(
            ("Alaric" if quem == "alaric" else nome if quem == "npc" else quem,
             reputacao_texto_md(pt, en))
            for quem, pt, en in falas
        )


screen md_cenas_narrativas_menu(personagem_id, nome_personagem, fase=None, tipo=None):
    modal True
    zorder 320
    default pagina = 0
    $ voltar = Hide("md_cenas_narrativas_menu")
    $ contexto = md_narrativa_contexto(personagem_id, fase, tipo)
    $ cenas = md_narrativa_catalogo(personagem_id, fase, tipo) if contexto else []
    if fase == "banheiro" and not contexto:
        timer 0.01 action voltar

    add Solid("#000000C7")
    if comodo_atual == "master_room" and tipo in ("npc", "monstros"):
        use md_cenas_master_arte_md(personagem_id, nome_personagem, fase, tipo, cenas, pagina, voltar)
    else:
        frame:
            xalign 0.5
            yalign 0.5
            xsize 900
            padding (42, 36)
            background Solid("#281C29FA")

            vbox:
                spacing 20

                text reputacao_texto_md("CENAS", "SCENES"):
                    xalign 0.5
                    size 40
                    bold True
                    color "#E9C477"

                text nome_personagem:
                    xalign 0.5
                    size 30
                    color "#F1E8D8"

                if cenas:
                    viewport:
                        xsize 816
                        ysize 600
                        mousewheel True
                        draggable True
                        scrollbars "vertical"

                        vbox:
                            spacing 14
                            xfill True
                            for numero, inicio, final in cenas:
                                $ titulo = reputacao_texto_md("Cena {}", "Scene {}").format(numero)
                                if fase is not None:
                                    $ titulo += reputacao_texto_md(" | {} corações", " | {} hearts").format(md_acoes_requisito_momento_md(numero, fase))
                                textbutton titulo:
                                    xalign 0.5
                                    text_size 28
                                    sensitive md_narrativa_pode_abrir(personagem_id, fase, numero, tipo)
                                    action Show("md_cenas_narrativas_visualizador", numero=numero, inicio=inicio, final=final, personagem_id=personagem_id, fase=fase, tipo=tipo, nome_personagem=nome_personagem)

                else:
                    text reputacao_texto_md("Nenhuma cena narrativa disponivel.", "No story scenes available."):
                        xalign 0.5
                        size 25

                textbutton reputacao_texto_md("Voltar", "Back"):
                    xalign 0.5
                    text_size 27
                    action voltar

    key "K_ESCAPE" action voltar
    key "game_menu" action voltar


define MD_MONSTRA_FADE_CENA_MD = Dissolve(0.60)

screen md_cena_fundo_local_md():
    if main_menu:
        add Transform("images/ui/menu/Menu_inicial.png", xysize=(1920, 1080), fit="cover")
    else:
        $ fundo = imagem_cenario_mansao(comodo_atual)
        $ fundo = MD_FLORESTA_FUNDOS_ANIMADOS_MD.get(fundo, fundo)
        add fundo xysize (1920, 1080)


screen md_cena_emoldurada_md(midia, tamanho_cena=None):
    use md_cena_fundo_local_md

    # Compensa a margem transparente da moldura para as bordas do vídeo
    # terminarem sob a faixa dourada.
    $ tamanho_borda = tuple(lado + 2 * round(lado * 0.05) for lado in tamanho_cena) if tamanho_cena else (820, 820)
    $ tamanho_midia = tamanho_cena or (750, 750)
    fixed:
        xysize tamanho_borda
        align (0.5, 0.5)

        # O fundo e a mídia ficam dentro da borda. As laterais da tela
        # mostram o local atual, inclusive quando há um menu sob a cena.
        add Solid("#160e1300") xysize (700, 700) align (0.5, 0.5)
        add Transform(midia, xysize=tamanho_midia, fit="contain") align (0.5, 0.5)
        add "images/ui/hud/frame.png" xysize tamanho_borda align (0.5, 0.5)


screen md_narrativa_quadro_md(arquivo, ajuste="contain", emoldurar=False, tamanho_cena=None):
    default video_iniciado = None
    default video_concluido = None

    if arquivo is not None:
        $ midia = md_narrativa_midia(arquivo)
        if emoldurar:
            use md_cena_emoldurada_md(midia, tamanho_cena)
        else:
            add Transform(midia, xysize=(1920, 1080), fit=ajuste) align (0.5, 0.5)

    if md_narrativa_video_final_md(arquivo) and video_concluido != arquivo:
        $ iniciou = video_iniciado == arquivo
        $ concluir_video = SetLocalVariable("video_concluido", arquivo)
        timer 0.05 repeat True action Function(md_narrativa_verificar_video_final_md, midia, iniciou, SetLocalVariable("video_iniciado", arquivo), concluir_video, _update_screens=False)
        if not iniciou:
            # Se o player estiver indisponível, a cena ainda pode prosseguir.
            timer 2.0 action concluir_video
    else:
        transclude


screen md_narrativa_continuar_md(avancar):
    textbutton reputacao_texto_md("Continuar", "Continue"):
        xcenter 1490
        ycenter 0.5
        xminimum 300
        text_xalign 0.5
        text_size 32
        text_color "#E9C477"
        background Solid("#251018B0")
        hover_background Solid("#432321E6")
        padding (32, 18)
        action avancar


screen md_monstra_abertura_cena_md(nome, fala, avancar):
    add Solid("#000000")
    button:
        xfill True
        yfill True
        background None
        hover_background None
        action avancar

    vbox:
        xpos 160
        ypos 840
        xmaximum 1600
        spacing 16
        text nome size 34 color "#E9C477"
        text fala size 28 color "#FFFFFF"

    key "dismiss" action avancar


screen md_cenas_narrativas_visualizador(numero, inicio, final, personagem_id=None, fase=None, tipo=None, nome_personagem=None, evento_coracao=None, evento_silas=False, pela_galeria=False, parte_coracao=0, apos_vitoria=False):
    modal True
    zorder 330
    default fase_final = False
    default ocultar = False
    default fala_indice = 0
    default abertura_lida = False
    $ fala_abertura = md_monstra_fala_cena_md(personagem_id, numero) if tipo == "monstros" and not apos_vitoria else ""

    if evento_silas:
        # A tela de um save anterior pode ser avaliada enquanto é removida.
        $ permitido = False
        $ fechar = Hide("md_evento_silas_continuacao_md")
    elif evento_coracao is not None:
        $ evento = MD_EVENTOS_NARRATIVOS_MD.get((personagem_id, evento_coracao)) if pela_galeria else md_evento_narrativo_dados_md(personagem_id, evento_coracao)
        $ pares = md_evento_narrativo_continuacoes_md(personagem_id, evento_coracao, evento)
        $ par_valido = 0 <= parte_coracao < len(pares) and pares[parte_coracao] == (numero, inicio, final)
        $ acesso = md_galeria_evento_liberado_md(personagem_id, evento_coracao) if pela_galeria else md_evento_narrativo_pode_abrir_md(personagem_id, evento_coracao)
        $ permitido = par_valido and acesso
        $ fechar = Hide("md_evento_narrativo_continuacao_md", md_eventos_fade_cena_md)
        $ concluir = fechar if pela_galeria else Function(md_eventos_finalizar_cena_md, personagem_id, evento_coracao, tela="md_evento_narrativo_continuacao_md")
        if par_valido and parte_coracao + 1 < len(pares):
            $ concluir = md_evento_narrativo_abrir_par_md(personagem_id, evento_coracao, pares[parte_coracao + 1], parte_coracao + 1, evento, "md_evento_narrativo_continuacao_md", pela_galeria)
        $ roteiro = evento.get("roteiro_continuacao") if evento else None
    elif apos_vitoria:
        $ pendentes = md_combate_diario_md.get("cenas_vitoria_md", ()) if md_combate_diario_md else ()
        $ cena_atual = bool(pendentes and pendentes[0] == (personagem_id, numero))
        $ permitido = cena_atual and md_monstra_cena_numero_md(personagem_id, numero) == (numero, inicio, final)
        $ fechar = Function(md_ctb_avancar_cena_vitoria_md, personagem_id, numero) if cena_atual else Hide("md_monstra_cena_vitoria_md")
        $ concluir = fechar
        $ roteiro = None
    else:
        $ permitido = (md_narrativa_pode_abrir(personagem_id, fase, numero, tipo) and (numero, inicio, final) in md_narrativa_catalogo(personagem_id, fase, tipo))
        $ fechar = Hide("md_cenas_narrativas_visualizador")
        $ concluir = fechar
        $ roteiro = None

    if not permitido:
        timer 0.01 action fechar
    elif fala_abertura and not abertura_lida:
        $ avancar = [SetScreenVariable("abertura_lida", True), With(MD_MONSTRA_FADE_CENA_MD)]
        use md_monstra_abertura_cena_md(nome_personagem or md_monstra_nome_md(personagem_id), fala_abertura, avancar)
    else:
        $ etapa = "final" if fase_final else "inicio"
        $ arquivo = final if fase_final else inicio
        $ falas = md_narrativa_dialogos_md(personagem_id, numero, etapa, tipo, fase, nome_personagem, roteiro)
        $ atual = max(0, min(fala_indice, len(falas) - 1))
        $ ultimo = atual == len(falas) - 1
        $ nome_fala, texto_fala = falas[atual]

        use md_narrativa_quadro_md(arquivo, emoldurar=True):
            if not ocultar:
                frame:
                    xpos 120
                    ypos 870
                    xsize 1680
                    padding (30, 22)
                    background Solid("#2510184D")
                    vbox:
                        spacing 12
                        text nome_fala:
                            size 34
                            color "#E9C477"
                        text texto_fala:
                            size 28
                            color "#FFFFFF"
                            xmaximum 1600

                # No ultimo dialogo inicial, somente o botao avanca.
                if not fase_final and ultimo:
                    $ mudar_etapa = [SetScreenVariable("fase_final", True), SetScreenVariable("fala_indice", 0)]
                    use md_narrativa_continuar_md(mudar_etapa + [With(md_eventos_fade_cena_md)] if evento_coracao is not None else mudar_etapa)
                else:
                    # A camada transparente cobre toda a tela, inclusive a caixa de fala.
                    button:
                        xysize (1920, 1080)
                        background None
                        hover_background None
                        action If(ultimo, concluir, SetScreenVariable("fala_indice", atual + 1))

        key "K_h" action ToggleScreenVariable("ocultar")
    key "K_ESCAPE" action fechar
    key "game_menu" action fechar
