# ==========================================
# MEDIEVAL DOMINION - PERSONAGENS DO SUBSOLO
# ==========================================
# Cadastro persistente de personagens do subsolo.
# Retratos carregados de game/images/slaves/ (plural).
default personagens_subsolo_md = [
    {
        "id": "nami",
        "nome": "Nami",
        "imagem": "Nami.jfif",
        "adquirido_md": False,
        "leilao_inicializado_md": True,
        "habilidades": {"chicote": 0},
        "obediencia": 0,
        "ultimo_treino_dia_md": -1,
        "ultimo_dialogo_dia_md": -1,
        "treinos_concluidos": 0,
        "treinos_falhos": 0,
    },
    {
        "id": "robin",
        "nome": "Robin",
        "imagem": "Robin.jfif",
        "adquirido_md": False,
        "leilao_inicializado_md": True,
        "habilidades": {"chicote": 0},
        "obediencia": 0,
        "ultimo_treino_dia_md": -1,
        "ultimo_dialogo_dia_md": -1,
        "treinos_concluidos": 0,
        "treinos_falhos": 0,
    },
]

default personagem_treinamento_id_md = None
default origem_treino_subsolo_md = "lista"

init python:

    # Valor inicial editavel dos novos personagens descobertos por retrato.
    # Os personagens dos saves existentes permanecem disponiveis.
    PRECO_NOVO_PERSONAGEM_SUBSOLO_MD = 500
    SUBSOLO_BONUS_ID_MD = "chi"
    SUBSOLO_PRECOS_RANK_MD = {"A": 10000, "B": 7500, "C": 5000, "D": 3000, "E": 1500, "F": 500}
    SUBSOLO_CAPACIDADE_QUARTOS_MD = {1: 6, 2: 10, 3: 15}

    def subsolo_catalogo_retratos_md():
        """Support legacy flat portraits and rank folders in slave/slaves."""
        extensoes = {".png": 0, ".webp": 1, ".jpg": 2, ".jpeg": 3, ".jfif": 4}
        encontrados = {}
        for arquivo in sorted(renpy.list_files()):
            partes = arquivo.split("/")
            if len(partes) not in (3, 4) or partes[0] != "images" or partes[1] not in ("slave", "slaves"):
                continue
            rank = "F"
            if len(partes) == 4:
                rank = partes[2].strip().upper().replace("_", " ").replace("-", " ")
                if rank.startswith("RANK"):
                    rank = rank[4:].strip()
            if rank not in SUBSOLO_PRECOS_RANK_MD or "." not in partes[-1]:
                continue
            nome, ext = partes[-1].rsplit(".", 1)
            extensao = "." + ext.lower()
            ident = nome.strip().lower().replace(" ", "_")
            if extensao not in extensoes or not ident or ident in ("download", "retrato", "thumbnail", "thumb"):
                continue
            if not renpy.loadable(arquivo):
                continue
            prioridade = (0 if len(partes) == 4 else 1, extensoes[extensao], arquivo)
            candidato = (prioridade, nome.replace("_", " "), arquivo, rank)
            if ident not in encontrados or prioridade < encontrados[ident][0]:
                encontrados[ident] = candidato
        return [(ident, dados[1], dados[2], dados[3]) for ident, dados in sorted(encontrados.items())]


    def subsolo_criar_cadastro_md(ident, nome, imagem, adquirido=False, rank="F"):
        return {
            "id": ident,
            "nome": nome,
            "imagem": imagem,
            "adquirido_md": bool(adquirido),
            "rank_md": rank,
            "preco_aquisicao_md": SUBSOLO_PRECOS_RANK_MD[rank],
            "habilidades": {"chicote": 0},
            "obediencia": 0,
            "ultimo_treino_dia_md": -1,
            "ultimo_dialogo_dia_md": -1,
            "treinos_concluidos": 0,
            "treinos_falhos": 0,
        }


    def subsolo_sincronizar_personagens_md():
        """Preserva saves e adiciona novos retratos sem apagar progresso."""
        personagens = renpy.store.personagens_subsolo_md
        por_id = {str(p.get("id", "")).lower(): p for p in personagens}

        # Nami e Robin ja estavam no jogo, portanto ficam disponiveis.
        for ident, nome, imagem in (
            ("nami", "Nami", "Nami.jfif"),
            ("robin", "Robin", "Robin.jfif"),
        ):
            if ident not in por_id:
                novo = subsolo_criar_cadastro_md(ident, nome, imagem, False)
                novo["leilao_inicializado_md"] = True
                personagens.append(novo)
                por_id[ident] = novo

        # Novas imagens surgem no catalogo como indisponiveis ate
        # aquisicao. Duplicatas .png/.jpg do mesmo nome nao duplicam NPC.
        for ident, nome, caminho, rank in subsolo_catalogo_retratos_md():
            if ident in por_id:
                # Atualiza o retrato, nunca o progresso da personagem.
                por_id[ident]["imagem"] = caminho
                por_id[ident]["rank_md"] = rank
                if not subsolo_personagem_adquirido_md(por_id[ident]):
                    por_id[ident]["preco_aquisicao_md"] = SUBSOLO_PRECOS_RANK_MD[rank]
            else:
                novo = subsolo_criar_cadastro_md(ident, nome, caminho, False, rank)
                personagens.append(novo)
                por_id[ident] = novo

        for pessoa in personagens:
            # Migrar Nami e Robin de saves anteriores: eram entregues
            # gratuitamente; agora aparecem no leilao ate a compra.
            if (pessoa.get("id") in ("nami", "robin")
                    and not pessoa.get("leilao_inicializado_md", False)):
                pessoa["adquirido_md"] = bool(
                    pessoa.get("comprado_no_leilao_md", False)
                )
                pessoa["leilao_inicializado_md"] = True

            # Nao desbloquear automaticamente retratos em saves antigos.
            pessoa.setdefault("adquirido_md", False)
            pessoa.setdefault("rank_md", "F")
            if not pessoa.get("adquirido_md", False):
                pessoa["preco_aquisicao_md"] = SUBSOLO_PRECOS_RANK_MD.get(pessoa["rank_md"], PRECO_NOVO_PERSONAGEM_SUBSOLO_MD)
            else:
                pessoa.setdefault("preco_aquisicao_md", PRECO_NOVO_PERSONAGEM_SUBSOLO_MD)
            pessoa.setdefault("obediencia", 0)
            pessoa.setdefault("ultimo_treino_dia_md", -1)
            pessoa.setdefault("ultimo_dialogo_dia_md", -1)
            pessoa.setdefault("treinos_concluidos", 0)
            pessoa.setdefault("treinos_falhos", 0)
            pessoa.setdefault("habilidades", {"chicote": 0})
            if (pessoa["id"] == SUBSOLO_BONUS_ID_MD
                    and negocio_ativo_md("escravos") and not md_artista_livre_md(pessoa)):
                pessoa["adquirido_md"] = True
            md_formacao_migrar_md(pessoa)

        # Saves da mesma semana podem ainda conter a oferta antiga.
        ofertas = renpy.store.md_leilao_ofertas_md
        if SUBSOLO_BONUS_ID_MD in ofertas:
            ofertas[:] = [ident for ident in ofertas if ident != SUBSOLO_BONUS_ID_MD]

        # Retira somente o placeholder nao utilizado de versoes antigas.
        personagens[:] = [
            p for p in personagens
            if not (
                p.get("id") == "teste_01"
                and p.get("obediencia", 0) == 0
                and p.get("treinos_concluidos", 0) == 0
                and p.get("treinos_falhos", 0) == 0
                and p.get("ultimo_treino_dia_md", -1) == -1
            )
        ]


    def subsolo_ativar_negocio_md():
        renpy.store.negocio_escravos_ativo = True
        subsolo_sincronizar_personagens_md()


    def subsolo_personagem_adquirido_md(personagem):
        if personagem is None or md_artista_livre_md(personagem):
            return False
        if personagem["id"] == SUBSOLO_BONUS_ID_MD and not negocio_ativo_md("escravos"):
            return False
        return bool(personagem.get("adquirido_md", True))


    def subsolo_personagem_comercializavel_md(personagem):
        return (
            personagem is not None
            and personagem["id"] != SUBSOLO_BONUS_ID_MD
            and not md_artista_livre_md(personagem)
            and not subsolo_personagem_adquirido_md(personagem)
        )


    def subsolo_personagens_disponiveis_md():
        return [
            p for p in renpy.store.personagens_subsolo_md
            if subsolo_personagem_adquirido_md(p)
        ]

    def subsolo_capacidade_quartos_md(nivel=None):
        if nivel is None:
            nivel = md_bonus_reforma_nivel_md("quarto_escravo")
        return SUBSOLO_CAPACIDADE_QUARTOS_MD[nivel]


    def subsolo_personagens_catalogo_md():
        return [
            p for p in renpy.store.personagens_subsolo_md
            if subsolo_personagem_comercializavel_md(p)
        ]


    def subsolo_adquirir_personagem_md(personagem_id):
        """Desbloqueia um quarto individual pagando o valor do cadastro."""
        personagem = subsolo_buscar_personagem_md(personagem_id)
        if not subsolo_personagem_comercializavel_md(personagem):
            return False

        # Compra apenas durante o leilao; catalogo do Subsolo e consulta.
        if (renpy.store.comodo_atual != "mercado_escravos"
                or personagem_id not in renpy.store.md_leilao_ofertas_md):
            renpy.notify("Esta oferta esta disponivel apenas no leilao.")
            return False

        if not negocio_ativo_md("escravos"):
            renpy.notify("Desbloqueie o negocio do Subsolo primeiro.")
            return False

        if len(subsolo_personagens_disponiveis_md()) >= subsolo_capacidade_quartos_md():
            renpy.notify(reputacao_texto_md("Os quartos do Subsolo estão lotados.", "The Basement rooms are full."))
            return False

        preco = max(1, int(personagem.get(
            "preco_aquisicao_md", PRECO_NOVO_PERSONAGEM_SUBSOLO_MD
        )))
        if not gastar_ouro(preco, "Cadastro do Subsolo: " + personagem["nome"]):
            return False

        renpy.retain_after_load()
        personagem["adquirido_md"] = True
        personagem["comprado_no_leilao_md"] = True
        renpy.notify(__("{} foi encaminhada ao quarto do Subsolo.").format(personagem["nome"]))
        renpy.restart_interaction()
        return True


    def subsolo_buscar_personagem_md(personagem_id=None):
        if personagem_id is None:
            personagem_id = renpy.store.personagem_treinamento_id_md

        for personagem in renpy.store.personagens_subsolo_md:
            if personagem["id"] == personagem_id:
                return personagem

        return None


    def subsolo_pode_treinar_md(personagem=None):
        """Cada personagem tem direito a apenas uma sessao por dia."""
        if personagem is None:
            personagem = subsolo_buscar_personagem_md()

        return (
            personagem is not None
            and subsolo_personagem_adquirido_md(personagem)
            and personagem.get("ultimo_treino_dia_md", -1) != renpy.store.dia_atual
        )


    def subsolo_marcar_treino_md(personagem_id):
        """Reserva a tentativa diaria ao iniciar, inclusive se sair antes do fim."""
        personagem = subsolo_buscar_personagem_md(personagem_id)
        if not subsolo_pode_treinar_md(personagem):
            renpy.notify("Este personagem ja treinou hoje. Aguarde o proximo dia.")
            return False

        renpy.retain_after_load()
        personagem["ultimo_treino_dia_md"] = renpy.store.dia_atual
        return True


    def subsolo_selecionar_personagem_md(personagem_id):
        if renpy.store.comodo_atual != "sala_torturar":
            return
        renpy.store.origem_treino_subsolo_md = "lista"
        personagem = subsolo_buscar_personagem_md(personagem_id)

        if personagem is None or not subsolo_personagem_adquirido_md(personagem):
            renpy.notify("Personagem ainda nao disponivel.")
            return

        renpy.store.personagem_treinamento_id_md = personagem_id
        renpy.hide_screen("painel_personagens_subsolo_md")
        renpy.show_screen("painel_treinamentos_md")
        renpy.restart_interaction()


    def subsolo_registrar_resultado_md(jogo):
        """Credita a obediencia ao personagem da sessao, apenas uma vez."""
        if getattr(jogo, "resultado_registrado_md", False):
            return

        if jogo.estado != "concluido":
            return

        personagem = subsolo_buscar_personagem_md(jogo.personagem_id_md)
        if personagem is None:
            renpy.notify("Personagem nao encontrado: resultado nao registrado.")
            return

        # Todos os treinos completos melhoram obediencia.
        # Bom desempenho aumenta o ganho, sem exigir pontuacao 100.
        saldo = max(0, jogo.cortados - 2 * jogo.bombas)
        ganho = min(10, 1 + saldo // 5)

        anterior = max(0, min(100, personagem.get("obediencia", 0)))
        depois = min(100, anterior + ganho)

        renpy.retain_after_load()
        personagem["obediencia"] = depois
        personagem["treinos_concluidos"] = personagem.get("treinos_concluidos", 0) + 1

        jogo.obediencia_antes_md = anterior
        jogo.obediencia_depois_md = depois
        jogo.ganho_obediencia_md = depois - anterior
        jogo.resultado_registrado_md = True


screen painel_personagens_subsolo_md():

    modal True
    zorder 200

    add Solid("#000000BB")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 950
        padding (45, 35)
        background Solid("#251018F5")

        vbox:
            spacing 24

            text "PERSONAGENS DO SUBSOLO":
                xalign 0.5
                size 40
                color "#E9C477"

            text __("Escolha quem recebera o treinamento:"):
                xalign 0.5
                size 27

            if not subsolo_personagens_disponiveis_md():
                text "Nenhum personagem disponivel.":
                    xalign 0.5
                    size 28

            else:
                for personagem in subsolo_personagens_disponiveis_md():
                    $ obediencia = personagem.get("obediencia", 0)
                    $ treinou_hoje = not subsolo_pode_treinar_md(personagem)

                    textbutton __("{}  |  Obediencia: {}/100  |  {}").format(
                        personagem["nome"],
                        obediencia,
                        __("Ja treinou hoje") if treinou_hoje else __("Disponivel")
                    ):
                        xalign 0.5
                        text_size 26
                        action Function(subsolo_selecionar_personagem_md, personagem["id"])

            textbutton __("Voltar"):
                xalign 0.5
                text_size 28
                action Hide("painel_personagens_subsolo_md")

    key "K_ESCAPE" action Hide("painel_personagens_subsolo_md")