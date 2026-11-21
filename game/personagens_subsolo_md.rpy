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

    def subsolo_sincronizar_personagens_md():
        """Migra saves antigos sem sobrescrever obediencia nem treinos."""
        modelos = (
            ("nami", "Nami", "Nami.jfif"),
            ("robin", "Robin", "Robin.jfif"),
        )
        personagens = renpy.store.personagens_subsolo_md
        por_id = {p.get("id"): p for p in personagens}

        for ident, nome, imagem in modelos:
            if ident not in por_id:
                personagens.append({
                    "id": ident,
                    "nome": nome,
                    "imagem": imagem,
                    "habilidades": {"chicote": 0},
                    "obediencia": 0,
                    "ultimo_treino_dia_md": -1,
                    "ultimo_dialogo_dia_md": -1,
                    "treinos_concluidos": 0,
                    "treinos_falhos": 0,
                })
            else:
                p = por_id[ident]
                p.setdefault("nome", nome)
                p["imagem"] = imagem
                p.setdefault("obediencia", 0)
                p.setdefault("ultimo_treino_dia_md", -1)
                p.setdefault("ultimo_dialogo_dia_md", -1)

        # Conserva qualquer personagem de teste ja treinado no save.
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
        personagem = subsolo_buscar_personagem_md(personagem_id)

        if personagem is None:
            renpy.notify("Personagem nao encontrado.")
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

            text "Escolha quem recebera o treinamento:":
                xalign 0.5
                size 27

            if not personagens_subsolo_md:
                text "Nenhum personagem cadastrado.":
                    xalign 0.5
                    size 28

            else:
                for personagem in personagens_subsolo_md:
                    $ obediencia = personagem.get("obediencia", 0)
                    $ treinou_hoje = not subsolo_pode_treinar_md(personagem)

                    textbutton "{}  |  Obediencia: {}/100  |  {}".format(
                        personagem["nome"],
                        obediencia,
                        "Ja treinou hoje" if treinou_hoje else "Disponivel"
                    ):
                        xalign 0.5
                        text_size 26
                        action Function(subsolo_selecionar_personagem_md, personagem["id"])

            textbutton "Voltar":
                xalign 0.5
                text_size 28
                action Hide("painel_personagens_subsolo_md")

    key "K_ESCAPE" action Hide("painel_personagens_subsolo_md")