
# ==========================================
# MEDIEVAL DOMINION - SISTEMA DE EQUIPAMENTOS
# ==========================================

# INVENTARIO INDEPENDENTE
default inventario_equipamentos = {
    "espada_cobre": 1,
    "espada_aco": 1,
    "escudo_madeira": 1,
}

# EQUIPAMENTOS UTILIZADOS POR ALARIC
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
            "defesa": 5,
        },

        # ELMOS

        "elmo_ferro": {
            "nome": "Elmo de Ferro",
            "tipo": "elmo",
            "defesa": 4,
        },

        # PEITORAIS

        "peitoral_ferro": {
            "nome": "Peitoral de Ferro",
            "tipo": "peitoral",
            "defesa": 10,
        },

        # LUVAS

        "luvas_couro": {
            "nome": "Luvas de Couro",
            "tipo": "luvas",
            "defesa": 2,
        },

        # BOTAS

        "botas_couro": {
            "nome": "Botas de Couro",
            "tipo": "botas",
            "defesa": 2,
        },
    }

    # ==========================================
    # CATEGORIAS DOS EQUIPAMENTOS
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
    # CALCULO DE ATAQUE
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
    # CALCULO DE DEFESA
    # ==========================================

    def bonus_defesa_equipamentos_mc():

        bonus = 0

        for item_id in equipamentos_equipados.values():

            if item_id:

                dados = CATALOGO_EQUIPAMENTOS.get(item_id, {})
                bonus += dados.get("defesa", 0)

        return bonus


    def calcular_defesa_total_alaric():

        return defesa_base_alaric + bonus_defesa_equipamentos_mc()


    # ==========================================
    # FILTRAR EQUIPAMENTOS
    # ==========================================

    def listar_equipamentos_slot(tipo):

        resultado = []

        for item_id, quantidade in inventario_equipamentos.items():

            dados = CATALOGO_EQUIPAMENTOS.get(item_id)

            if dados and dados["tipo"] == tipo and quantidade > 0:

                resultado.append((item_id, quantidade))

        return resultado


    # ==========================================
    # MENSAGEM DE EQUIPAMENTOS
    # ==========================================

    def comunicar_equipamento_mc(mensagem):

        if renpy.get_screen("janela_equipamentos_mc"):

            renpy.set_screen_variable(
                "mensagem_equipamento",
                mensagem,
                screen="janela_equipamentos_mc"
            )

        else:

            renpy.notify(mensagem)

        renpy.restart_interaction()


    # ==========================================
    # EQUIPAR QUALQUER EQUIPAMENTO
    # ==========================================

    def equipar_item_mc(item_id, tipo):

        dados = CATALOGO_EQUIPAMENTOS.get(item_id)

        # VERIFICA SE O ITEM EXISTE
        if not dados:

            comunicar_equipamento_mc("Equipamento inexistente.")
            return

        # VERIFICA A CATEGORIA
        if tipo not in NOMES_SLOTS or dados["tipo"] != tipo:

            comunicar_equipamento_mc("Equipamento incompatível.")
            return

        # VERIFICA O INVENTARIO
        if inventario_equipamentos.get(item_id, 0) <= 0:

            comunicar_equipamento_mc("Você não possui este equipamento.")
            return

        # IDENTIFICA O EQUIPAMENTO ANTERIOR
        renpy.retain_after_load()

        item_antigo = equipamentos_equipados.get(tipo)

        # RETIRA O NOVO ITEM DO INVENTARIO
        inventario_equipamentos[item_id] -= 1

        if inventario_equipamentos[item_id] <= 0:

            del inventario_equipamentos[item_id]

        # DEVOLVE O EQUIPAMENTO ANTERIOR
        if item_antigo is not None:

            inventario_equipamentos[item_antigo] = (
                inventario_equipamentos.get(item_antigo, 0) + 1
            )

        # EQUIPA O NOVO ITEM
        equipamentos_equipados[tipo] = item_id

        comunicar_equipamento_mc(
            "{} — equipado com sucesso!".format(dados["nome"])
        )


    # COMPATIBILIDADE COM A FUNCAO ANTERIOR
    def equipar_arma_mc(item_id):

        equipar_item_mc(item_id, "arma")


    # ==========================================
    # DESEQUIPAR QUALQUER EQUIPAMENTO
    # ==========================================

    def desequipar_item_mc(tipo):

        if tipo not in NOMES_SLOTS:
            return

        item_id = equipamentos_equipados.get(tipo)

        if item_id is None:

            comunicar_equipamento_mc("Nenhum equipamento neste slot.")
            return

        dados = CATALOGO_EQUIPAMENTOS.get(item_id, {})

        renpy.retain_after_load()

        # DEVOLVE O ITEM AO INVENTARIO
        inventario_equipamentos[item_id] = (
            inventario_equipamentos.get(item_id, 0) + 1
        )

        # LIMPA O SLOT
        equipamentos_equipados[tipo] = None

        comunicar_equipamento_mc(
            "{} — removido com sucesso!".format(
                dados.get("nome", item_id)
            )
        )


# ==========================================
# JANELA DE EQUIPAMENTOS
# ==========================================

screen janela_equipamentos_mc(tipo):

    default mensagem_equipamento = ""

    modal True
    zorder 310

    $ equipado = equipamentos_equipados.get(tipo)
    $ dados_equipado = CATALOGO_EQUIPAMENTOS.get(equipado, {})
    $ itens = listar_equipamentos_slot(tipo)

    frame:

        xalign 0.5
        yalign 0.5

        xsize 850
        ysize 800

        background Solid("#290C17F5")
        padding (35, 30)

        vbox:

            spacing 14
            xfill True

            # ==========================================
            # TITULO
            # ==========================================

            text NOMES_SLOTS.get(tipo, "Equipamentos"):

                size 38
                bold True
                color "#F4D28A"
                xalign 0.5

            # MENSAGEM DE CONFIRMACAO
            fixed:

                xfill True
                ysize 40

                text mensagem_equipamento:

                    size 23
                    color "#F4D28A"
                    xalign 0.5
                    yalign 0.5

            # ==========================================
            # EQUIPAMENTO ATUAL
            # ==========================================

            frame:

                xfill True
                ysize 130

                background Solid("#401723")
                padding (15, 12)

                vbox:

                    spacing 8
                    xfill True

                    if equipado:

                        text "Equipado: {}".format(
                            dados_equipado.get("nome", equipado)
                        ):

                            size 24
                            color "#92D28C"

                        if dados_equipado.get("dano", 0) > 0:

                            text "+{} de Ataque".format(
                                dados_equipado["dano"]
                            ):

                                size 21
                                color "#92D28C"

                        if dados_equipado.get("defesa", 0) > 0:

                            text "+{} de Defesa".format(
                                dados_equipado["defesa"]
                            ):

                                size 21
                                color "#92D28C"

                        textbutton "DESEQUIPAR":

                            xalign 1.0

                            background Solid("#78313B")
                            hover_background Solid("#A74747")

                            text_size 20
                            text_bold True
                            text_color "#FFFFFF"

                            action Function(
                                desequipar_item_mc,
                                tipo
                            )

                    else:

                        text "Nenhum equipamento neste slot.":

                            size 23
                            color "#CCCCCC"
                            xalign 0.5

            # ==========================================
            # INVENTARIO DISPONIVEL
            # ==========================================

            text "Equipamentos disponíveis":

                size 25
                color "#F4D28A"
                xalign 0.5

            viewport:

                xsize 770
                ysize 320

                mousewheel True
                draggable True
                scrollbars "vertical"

                vbox:

                    spacing 12

                    if not itens:

                        text "Você não possui outros equipamentos desta categoria.":

                            size 23
                            color "#CCCCCC"
                            xmaximum 720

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

                                    # IMAGEM DO ITEM
                                    fixed:

                                        xsize 110
                                        ysize 110

                                        if dados.get("imagem") and renpy.loadable(dados["imagem"]):

                                            add Transform(
                                                dados["imagem"],
                                                xysize=(110, 110),
                                                fit="contain"
                                            ):

                                                xalign 0.5
                                                yalign 0.5

                                        else:

                                            text "Sem imagem":

                                                size 15
                                                color "#AA8890"
                                                xalign 0.5
                                                yalign 0.5

                                    # INFORMACOES DO ITEM
                                    vbox:

                                        spacing 8
                                        yalign 0.5

                                        text __(dados["nome"]):

                                            size 28
                                            color "#F4D28A"

                                        text "Quantidade: {}".format(quantidade):

                                            size 22
                                            color "#FFFFFF"

                                        # ATAQUE
                                        if dados.get("dano", 0) > 0:

                                            text "+{} de Ataque".format(dados["dano"]):

                                                size 22
                                                color "#92D28C"

                                        # DEFESA
                                        if dados.get("defesa", 0) > 0:

                                            text "+{} de Defesa".format(dados["defesa"]):

                                                size 22
                                                color "#92D28C"

                                        # EQUIPAR
                                        textbutton "EQUIPAR":

                                            xsize 180
                                            ysize 44

                                            background Solid("#572131")
                                            hover_background Solid("#D4A65A")

                                            text_size 22
                                            text_bold True
                                            text_color "#F4D28A"
                                            text_hover_color "#290C17"
                                            text_xalign 0.5

                                            action Function(
                                                equipar_item_mc,
                                                item_id,
                                                tipo
                                            )

            # ==========================================
            # BOTAO VOLTAR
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
