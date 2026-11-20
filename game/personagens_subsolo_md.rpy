# ==========================================
# MEDIEVAL DOMINION - PERSONAGENS DO SUBSOLO
# ==========================================
# Cadastro de teste e progresso persistente.
# Este arquivo NAO substitui treinamento_global.rpy.

# Substituir o personagem de teste por personagens reais quando
# o cadastro/aquisicao estiver implementado.
default personagens_subsolo_md = [
    {
        "id": "teste_01",
        "nome": "Personagem de teste",
        "habilidades": {"chicote": 0},
        "treinos_concluidos": 0,
        "treinos_falhos": 0,
    },
]

default personagem_treinamento_id_md = None

init python:

    def subsolo_buscar_personagem_md(personagem_id=None):
        if personagem_id is None:
            personagem_id = renpy.store.personagem_treinamento_id_md

        for personagem in renpy.store.personagens_subsolo_md:
            if personagem["id"] == personagem_id:
                return personagem

        return None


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
        # Protege contra registro duplicado caso a tela redesenhe.
        if getattr(jogo, "resultado_registrado_md", False):
            return

        if jogo.fase not in ("sucesso", "falha"):
            return

        personagem = subsolo_buscar_personagem_md()

        if personagem is None:
            renpy.notify("Sem personagem selecionado: resultado nao registrado.")
            return

        if jogo.fase == "sucesso":
            habilidades = personagem.setdefault("habilidades", {})
            nivel = habilidades.get(jogo.tipo, 0)
            habilidades[jogo.tipo] = min(100, nivel + 10)
            personagem["treinos_concluidos"] = personagem.get("treinos_concluidos", 0) + 1
        else:
            personagem["treinos_falhos"] = personagem.get("treinos_falhos", 0) + 1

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
                    $ habilidade = personagem.get("habilidades", {}).get("chicote", 0)

                    textbutton "{}  |  Chicote: {} / 100".format(personagem["nome"], habilidade):
                        xalign 0.5
                        text_size 28
                        action Function(subsolo_selecionar_personagem_md, personagem["id"])

            textbutton "Voltar":
                xalign 0.5
                text_size 28
                action Hide("painel_personagens_subsolo_md")

    key "K_ESCAPE" action Hide("painel_personagens_subsolo_md")
