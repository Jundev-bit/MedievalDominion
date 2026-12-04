
# ==========================================
# MEDIEVAL DOMINION - EVENTOS DE RELACIONAMENTO
# ==========================================

default eventos_relacionamento_concluidos_md = {}

# Mulheres do Subsolo descobertas em conversas: preservado nos saves.
default md_relacionamentos_subsolo_conhecidas_md = {}


init python:

    EVENTOS_RELACIONAMENTO_MD = {

        "silas": [

            {
                "id": "silas_evento_1",
                "nome": "Histórias do passado",
                "coracoes": 1,
                "fala": "Conheci esta mansão em tempos melhores, senhor Alaric. Espero poder vê-la prosperar novamente.",
            },

            {
                "id": "silas_evento_2",
                "nome": "Um momento de confiança",
                "coracoes": 2,
                "fala": "Confesso que sua chegada mudou muitas coisas. Sinto que posso confiar mais no senhor.",
            },

            {
                "id": "silas_evento_3",
                "nome": "Planos para o futuro",
                "coracoes": 3,
                "fala": "Gostaria de continuar ao seu lado enquanto reconstruímos a propriedade.",
            },

            {
                "id": "silas_evento_4",
                "nome": "Uma promessa",
                "coracoes": 4,
                "fala": "Independentemente das dificuldades, espero que possamos enfrentá-las juntos.",
            },

            {
                "id": "silas_evento_5",
                "nome": "Um vínculo especial",
                "coracoes": 5,
                "fala": "A Mansão Valerius voltou a ser meu lar. E sou grata por compartilhar esta história com você.",
            },

        ],

    }


    # DIALOGOS CONFORME O RELACIONAMENTO

    DIALOGOS_SILAS_MD = (

        "A mansão precisa de muitos reparos, senhor.",

        "É bom conversar com o senhor novamente.",

        "Sua companhia torna meus dias mais agradáveis.",

        "Estava esperando encontrar o senhor hoje.",

        "Temos construído muitas lembranças juntos.",

        "Estou feliz por fazer parte da sua vida.",

    )


    def dialogo_relacionamento_silas_md():

        indice = max(0, min(5, silas_coracoes))

        return __(DIALOGOS_SILAS_MD[indice])


    # CONSULTAR CORACOES DE QUALQUER PERSONAGEM

    def relacionamento_coracoes_md(npc_id):

        return getattr(
            renpy.store,
            npc_id + "_coracoes",
            0
        )


    # VERIFICAR EVENTO CONCLUIDO

    def relacionamento_evento_concluido_md(evento_id):

        return eventos_relacionamento_concluidos_md.get(
            evento_id, False
        )


    # VERIFICAR DISPONIBILIDADE DO EVENTO

    def relacionamento_pode_evento_md(npc_id, evento):

        conhecida = getattr(
            renpy.store,
            npc_id + "_conhecida",
            False
        )

        return (

            conhecida

            and relacionamento_coracoes_md(npc_id)
            >= evento["coracoes"]

            and not relacionamento_evento_concluido_md(
                evento["id"]
            )

        )


    # CONCLUIR EVENTO DE RELACIONAMENTO

    def relacionamento_concluir_evento_md(npc_id, evento_id):

        dados = NPCS_ROTINA_MD.get(npc_id)

        if dados is None:
            return

        if not renpy.get_screen(dados["tela_conversa"]):
            return

        eventos = EVENTOS_RELACIONAMENTO_MD.get(npc_id, [])

        for evento in eventos:

            if evento["id"] != evento_id:
                continue

            if not relacionamento_pode_evento_md(npc_id, evento):
                return

            renpy.retain_after_load()

            eventos_relacionamento_concluidos_md[evento_id] = True

            # RECOMPENSA DE CONFIANCA

            variavel = npc_id + "_confianca"

            atual = getattr(renpy.store, variavel, 0)

            ganho = max(0, min(5, 100 - atual))

            setattr(
                renpy.store,
                variavel,
                atual + ganho
            )

            renpy.notify(
                "Evento concluído! Confiança +{}".format(ganho)
            )

            renpy.restart_interaction()

            return


# Registro do Subsolo e perfis adicionais do menu de relacionamento.
init python:

    def md_relacionamentos_registrar_subsolo_md(personagem_id):
        """Registra o primeiro contato com a personagem em seu quarto."""
        pessoa = subsolo_buscar_personagem_md(personagem_id)
        if (pessoa is None or not subsolo_personagem_adquirido_md(pessoa)
                or pessoa.get("genero_md", "feminino") != "feminino"):
            return False
        ident = str(pessoa["id"])
        conhecidos = renpy.store.md_relacionamentos_subsolo_conhecidas_md
        if ident not in conhecidos:
            renpy.retain_after_load()
            conhecidos[ident] = {"afinidade": 0, "confianca": 0, "coracoes": 0}
        return True

    def md_relacionamentos_romance_visivel_md(npc):
        return (
            npc in MD_EVENTOS_NPCS_MD
            and npc not in MD_MONSTRAS_MD
            and md_eventos_conhecida_md(npc)
        )

    def md_relacionamentos_extras_md():
        """Lista os romances conhecidos que usam o perfil adicional."""
        resultado = []
        if negocio_ativo_md("escravos") and md_relacionamentos_romance_visivel_md("vespera"):
            resultado.append("resident:vespera")
        for npc_id in MD_HIGHBRIDGE_NPCS:
            if md_relacionamentos_romance_visivel_md(npc_id):
                resultado.append("highbridge:" + npc_id)
        return resultado

    def md_relacionamentos_perfil_extra_md(chave):
        """Obtém nome, retrato e progresso do romance para o menu."""
        s = renpy.store
        tipo, _, ident = chave.partition(":")
        if not md_relacionamentos_romance_visivel_md(ident):
            return None

        if tipo == "resident" and ident == "vespera" and negocio_ativo_md("escravos"):
            return {"nome": "Vespera", "imagem": "images/npcs/vespera.png", "afinidade": s.vespera_afinidade, "confianca": s.vespera_confianca, "coracoes": s.vespera_coracoes, "descricao": reputacao_texto_md("Carcereira e moradora da mansão.", "Warden and manor resident.")}

        if tipo == "highbridge" and ident in MD_HIGHBRIDGE_NPCS:
            return {
                "nome": MD_HIGHBRIDGE_NPCS[ident]["nome"],
                "imagem": md_highbridge_retrato(ident),
                "afinidade": s.md_highbridge_afinidade.get(ident, 0),
                "confianca": s.md_highbridge_confianca.get(ident, 0),
                "coracoes": s.md_highbridge_coracoes.get(ident, 0),
                "descricao": "Habitante de Highbridge. Perfil de relacionamento em desenvolvimento.",
            }

        return None

# ==========================================
# MENU DE EVENTOS
# ==========================================

screen painel_eventos_relacionamento_md(npc_id):

    modal True
    zorder 230

    default evento_selecionado = None

    $ eventos = EVENTOS_RELACIONAMENTO_MD.get(npc_id, [])
    $ dados_npc = NPCS_ROTINA_MD.get(npc_id, {})

    add Solid("#000000BB")

    frame:

        xalign 0.5
        yalign 0.5

        xsize 1100

        padding (40, 35)

        background Solid("#251018F5")

        vbox:

            spacing 22

            text "EVENTOS - " + dados_npc.get("nome", npc_id):

                xalign 0.5
                size 38
                color "#E9C477"

            if evento_selecionado is None:

                for evento in eventos:

                    $ concluido = relacionamento_evento_concluido_md(evento["id"])

                    $ disponivel = relacionamento_pode_evento_md(npc_id, evento)

                    frame:

                        xsize 1000

                        padding (20, 12)

                        background Solid("#391C26")

                        hbox:

                            spacing 25

                            vbox:

                                xsize 690

                                text evento["nome"]:

                                    size 28
                                    color "#F4D9A0"

                                text (
                                    "Concluído"
                                    if concluido
                                    else "Requer {} coração(ões)".format(evento["coracoes"])
                                ):

                                    size 22

                                    color (
                                        "#69D68B"
                                        if concluido
                                        else "#D9C7AD"
                                    )

                            textbutton "Iniciar":

                                yalign 0.5

                                text_size 25

                                sensitive disponivel

                                action SetScreenVariable(
                                    "evento_selecionado",
                                    evento
                                )

            else:

                text evento_selecionado["nome"]:

                    xalign 0.5

                    size 33
                    color "#E9C477"

                text evento_selecionado["fala"]:

                    xmaximum 980

                    size 30
                    color "#FFFFFF"

                textbutton "Concluir evento":

                    xalign 0.5

                    text_size 28

                    action [

                        Function(
                            relacionamento_concluir_evento_md,
                            npc_id,
                            evento_selecionado["id"]
                        ),

                        SetScreenVariable(
                            "evento_selecionado", None
                        )

                    ]

            textbutton "Voltar":

                xalign 0.5

                text_size 28

                action If(
                    evento_selecionado is None,
                    Hide("painel_eventos_relacionamento_md"),
                    SetScreenVariable("evento_selecionado", None)
                )

    key "K_ESCAPE" action Hide("painel_eventos_relacionamento_md")

