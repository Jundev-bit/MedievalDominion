
# ==========================================
# MEDIEVAL DOMINION - INVENTARIO DE EQUIPAMENTOS
# ==========================================

# INVENTARIO SEPARADO DOS ITENS PESSOAIS
default inventario_equipamentos = {
    "espada_cobre": 1,
    "espada_aco": 1,
    "escudo_madeira": 1,
}

# EQUIPAMENTOS ATUALMENTE USADOS POR ALARIC
default equipamentos_equipados = {
    "arma": None,
    "escudo": None,
    "elmo": None,
    "peitoral": None,
    "luvas": None,
    "botas": None,
}

init python:

    # ==========================================
    # CATALOGO DE EQUIPAMENTOS
    # ==========================================

    CATALOGO_EQUIPAMENTOS = {

        # ARMAS

        "espada_cobre": {
            "nome": "Espada de Cobre",
            "tipo": "arma",
            "imagem": "images/items/weapons/espada_cobre.png",
            "dano": 5,
        },

        "espada_ferro": {
            "nome": "Espada de Ferro",
            "tipo": "arma",
            "dano": 10,
        },

        "espada_aco": {
            "nome": "Espada de Aço",
            "tipo": "arma",
            "dano": 15,
        },

        # ESCUDOS

        "escudo_madeira": {
            "nome": "Escudo de Madeira",
            "tipo": "escudo",
        },

        # ELMOS

        "elmo_ferro": {
            "nome": "Elmo de Ferro",
            "tipo": "elmo",
        },

        # PEITORAIS

        "peitoral_ferro": {
            "nome": "Peitoral de Ferro",
            "tipo": "peitoral",
        },

        # LUVAS

        "luvas_couro": {
            "nome": "Luvas de Couro",
            "tipo": "luvas",
        },

        # BOTAS

        "botas_couro": {
            "nome": "Botas de Couro",
            "tipo": "botas",
        },
    }

    # ==========================================
    # NOMES DAS CATEGORIAS
    # ==========================================

    NOMES_SLOTS = {
        "arma": "Armas",
        "escudo": "Escudos",
        "elmo": "Elmos",
        "peitoral": "Peitorais",
        "luvas": "Luvas",
        "botas": "Botas",
    }

    # ==========================================
    # CALCULO DE ATAQUE DO ALARIC
    # ==========================================

    def bonus_ataque_equipamentos_mc():

        bonus = 0

        for item_id in equipamentos_equipados.values():

            if item_id:

                dados = CATALOGO_EQUIPAMENTOS.get(item_id, {})

                bonus += dados.get("dano", 0)

        return bonus


    def calcular_ataque_total_alaric():

        return ataque_base_alaric + bonus_ataque_equipamentos_mc()


    # ==========================================
    # FILTRAR EQUIPAMENTOS POR CATEGORIA
    # ==========================================

    def listar_equipamentos_slot(tipo):

        resultado = []

        for item_id, quantidade in inventario_equipamentos.items():

            item = CATALOGO_EQUIPAMENTOS.get(item_id)

            if item and item["tipo"] == tipo and quantidade > 0:

                resultado.append((item_id, quantidade))

        return resultado


    # ==========================================
    # EQUIPAR ARMA DO ALARIC
    # ==========================================

    def equipar_arma_mc(item_id):

        dados = CATALOGO_EQUIPAMENTOS.get(item_id)

        # Verifica se o item realmente e uma arma.
        if not dados or dados["tipo"] != "arma":

            renpy.notify("Este item nao e uma arma.")
            return

        # Verifica se a arma existe no inventario.
        if inventario_equipamentos.get(item_id, 0) <= 0:

            renpy.notify("Voce nao possui esta arma.")
            return

        # Descobre qual arma Alaric esta usando.
        arma_antiga = equipamentos_equipados.get("arma")

        # Retira a nova arma do inventario.
        inventario_equipamentos[item_id] -= 1

        if inventario_equipamentos[item_id] <= 0:

            del inventario_equipamentos[item_id]

        # Devolve a arma antiga ao inventario.
        if arma_antiga is not None:

            inventario_equipamentos[arma_antiga] = (
                inventario_equipamentos.get(arma_antiga, 0) + 1
            )

        # Equipa a nova arma.
        equipamentos_equipados["arma"] = item_id

        renpy.notify("{} equipada!".format(dados["nome"]))

        renpy.restart_interaction()


# ==========================================
# JANELA DE SELECAO DE EQUIPAMENTOS
# ==========================================

screen janela_equipamentos_mc(tipo):

    default mensagem_equipamento = ""

    modal True
    zorder 310

    frame:

        xalign 0.5
        yalign 0.5

        xsize 850
        ysize 700

        background Solid("#290C17F5")
        padding (35, 30)

        vbox:

            spacing 16

            # TITULO DA CATEGORIA

            text NOMES_SLOTS.get(tipo, "Equipamentos"):

                size 38
                bold True
                color "#F4D28A"
                xalign 0.5

            # MENSAGEM DE CONFIRMACAO

            if mensagem_equipamento:

                text mensagem_equipamento:

                    size 24
                    color "#92D28C"
                    bold True
                    xalign 0.5

            text "Equipamentos disponíveis":

                size 25
                color "#FFFFFF"
                xalign 0.5

            # ==========================================
            # ARMA ATUALMENTE EQUIPADA
            # ==========================================

            if tipo == "arma":

                $ arma_equipada = equipamentos_equipados.get("arma")

                if arma_equipada:

                    text "Arma equipada: {}".format(
                        CATALOGO_EQUIPAMENTOS[arma_equipada]["nome"]
                    ):

                        size 24
                        color "#92D28C"
                        xalign 0.5

                else:

                    text "Arma equipada: Nenhuma":

                        size 24
                        color "#CCCCCC"
                        xalign 0.5

            # ==========================================
            # LISTA DE EQUIPAMENTOS
            # ==========================================

            $ itens = listar_equipamentos_slot(tipo)

            viewport:

                xsize 770
                ysize 320

                mousewheel True
                draggable True
                scrollbars "vertical"

                vbox:

                    spacing 12

                    if not itens:

                        text "Você não possui equipamentos desta categoria.":

                            size 24
                            color "#CCCCCC"

                    else:

                        for item_id, quantidade in itens:

                            $ dados = CATALOGO_EQUIPAMENTOS[item_id]

                            frame:

                                xfill True
                                background Solid("#4B1B2A")
                                padding (18, 15)

                                hbox:

                                    spacing 20
                                    yalign 0.5

                                    # IMAGEM DO EQUIPAMENTO

                                    if "imagem" in dados:

                                        add Transform(
                                            dados["imagem"],
                                            xysize=(110, 110),
                                            fit="contain"
                                        )

                                    # INFORMACOES DO EQUIPAMENTO

                                    vbox:

                                        spacing 8
                                        yalign 0.5

                                        text dados["nome"]:

                                            size 28
                                            color "#F4D28A"

                                        text "Quantidade: {}".format(quantidade):

                                            size 22
                                            color "#FFFFFF"

                                        # ==========================================
                                        # BONUS DE ATAQUE
                                        # ==========================================

                                        if dados.get("dano", 0) > 0:

                                            text "+{} de Ataque".format(dados["dano"]):

                                                size 22
                                                color "#92D28C"

                                        # ==========================================
                                        # BOTAO EQUIPAR
                                        # ==========================================

                                        if tipo == "arma":

                                            textbutton "Equipar":

                                                text_size 24
                                                text_color "#E9C477"

                                                action [
                                                    Function(equipar_arma_mc, item_id),
                                                    SetScreenVariable(
                                                        "mensagem_equipamento",
                                                        "{} equipada com sucesso!".format(dados["nome"])
                                                    )
                                                ]

            # ==========================================
            # BOTAO VOLTAR - ESTILO MEDIEVAL
            # ==========================================

            textbutton "← VOLTAR":

                xalign 0.5

                xsize 280
                ysize 65

                background Solid("#572131")
                hover_background Solid("#D4A65A")

                text_size 28
                text_bold True
                text_color "#F4D28A"
                text_hover_color "#2B0C17"

                text_xalign 0.5
                text_yalign 0.5

                action Hide("janela_equipamentos_mc")

    key "K_ESCAPE" action Hide("janela_equipamentos_mc")
