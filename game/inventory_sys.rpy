# ==========================================
# MEDIEVAL DOMINION - INVENTARIO V0.1
# ==========================================

init python:

    ITENS_INVENTARIO = {
        "erva_vermelha": {
            "nome": "Erva Vermelha",
            "curto": "Vermelha",
            "descricao": "Uma erva medicinal de folhas avermelhadas, encontrada em florestas e campos.",
            "utilidade": "Usada com Erva Verde para fabricar Pocoes de Vida.",
            "categoria": "Erva"
        },

        "erva_azul": {
            "nome": "Erva Azul",
            "curto": "Azul",
            "descricao": "Uma planta azulada que armazena pequenas quantidades de energia magica.",
            "utilidade": "Usada com Erva Verde para fabricar Pocoes de Mana.",
            "categoria": "Erva"
        },

        "erva_verde": {
            "nome": "Erva Verde",
            "curto": "Verde",
            "descricao": "Uma planta comum utilizada para estabilizar misturas alquimicas.",
            "utilidade": "Ingrediente necessario para criar Pocoes de Vida e de Mana.",
            "categoria": "Erva"
        },

        "ferro": {
            "nome": "Ferro",
            "curto": "Ferro",
            "descricao": "Minerio resistente, utilizado por ferreiros.",
            "utilidade": "Material para fabricar armas, armaduras e equipamentos.",
            "categoria": "Material"
        },

        "cobre": {
            "nome": "Cobre",
            "curto": "Cobre",
            "descricao": "Metal relativamente maleavel e facil de trabalhar.",
            "utilidade": "Utilizado na criacao de componentes e equipamentos.",
            "categoria": "Material"
        },

        "bronze": {
            "nome": "Bronze",
            "curto": "Bronze",
            "descricao": "Liga metalica usada na producao de equipamentos.",
            "utilidade": "Permite fabricar armas, armaduras e componentes.",
            "categoria": "Material"
        },

        "aco": {
            "nome": "Aço",
            "curto": "Aço",
            "descricao": "Barras de aço recolhidas no último mapa da mina.",
            "utilidade": "Entregue o aço a Freya na missão de venda.",
            "categoria": "Material"
        },

        "rosa": {
            "nome": "Rosa",
            "curto": "Rosa",
            "descricao": "Uma bela rosa vermelha de perfume delicado.",
            "utilidade": "Presente para personagens romanticas. Pode aumentar a afinidade.",
            "categoria": "Presente"
        },

        "chocolate": {
            "nome": "Chocolate",
            "curto": "Chocolate",
            "descricao": "Um doce refinado preparado com ingredientes selecionados.",
            "utilidade": "Presente para personagens romanticas. Pode aumentar a afinidade.",
            "categoria": "Presente"
        },

        "buque_flores": {
            "nome": "Buquê de Flores",
            "curto": "Buquê",
            "descricao": "Um arranjo elegante com flores de diferentes cores.",
            "utilidade": "Presente especial que pode aumentar a afinidade de uma personagem.",
            "categoria": "Presente"
        }
    }

    # IMAGENS DOS ITENS
    IMAGENS_ITENS = {
        "erva_vermelha": "images/items/materials/erva_red.jpg",
        "erva_azul": "images/items/materials/erva_blue.png",
        "erva_verde": "images/items/materials/erva_green.png",

        "ferro": "images/items/materials/ferro.png",
        "cobre": "images/items/materials/cobre.png",
        "bronze": "images/items/materials/bronze.png",
        "aco": "images/items/materials/Aco.png",

        "rosa": "images/items/materials/rosa.png",
        "chocolate": "images/items/materials/choco.png",
        "buque_flores": "images/items/materials/buque.png"
    }


# ==========================================
# CADASTRO DAS POCOES
# ==========================================

init python:

    ITENS_INVENTARIO.update({

        "pocao_vida": {
            "nome": "Poção de Vida",
            "curto": "Vida",
            "descricao": "Uma poção vermelha de propriedades medicinais.",
            "utilidade": "Restaura pontos de vida.",
            "categoria": "Poção"
        },

        "pocao_mana": {
            "nome": "Poção de Mana",
            "curto": "Mana",
            "descricao": "Uma poção azul carregada de energia mágica.",
            "utilidade": "Restaura pontos de mana.",
            "categoria": "Poção"
        },

        "pocao_ataque": {
            "nome": "Poção de Ataque",
            "curto": "Ataque",
            "descricao": "Uma poção que fortalece o poder ofensivo.",
            "utilidade": "Aumenta temporariamente o ataque.",
            "categoria": "Poção"
        },

        "pocao_defesa": {
            "nome": "Poção de Defesa",
            "curto": "Defesa",
            "descricao": "Uma poção que fortalece a resistência física.",
            "utilidade": "Aumenta temporariamente a defesa.",
            "categoria": "Poção"
        },

        # Poções temporárias para testar a velocidade do minigame.
        # O atributo raridade é apenas informativo; a velocidade
        # é definida pelo ID em alquimia_ritmo_md.rpy.
        "pocao_teste_rara": {
            "nome": "Poção Rara (Teste)",
            "curto": "Rara",
            "descricao": "Poção de teste da raridade rara.",
            "utilidade": "Teste do desafio de alquimia com velocidade 20% maior.",
            "categoria": "Poção",
            "raridade": "rara"
        },

        "pocao_teste_epica": {
            "nome": "Poção Épica (Teste)",
            "curto": "Épica",
            "descricao": "Poção de teste da raridade épica.",
            "utilidade": "Teste do desafio de alquimia com velocidade 30% maior.",
            "categoria": "Poção",
            "raridade": "epica"
        }

    })

    IMAGENS_ITENS.update({
        "pocao_vida": "images/items/potions/pot_vid.png",
        "pocao_mana": "images/items/potions/pot_man.png",
        "pocao_ataque": "images/items/potions/pot_ata.png",
        "pocao_defesa": "images/items/potions/pot_def.png",

        # Reutiliza ícones existentes até as artes definitivas.
        "pocao_teste_rara": "images/items/potions/pot_ata.png",
        "pocao_teste_epica": "images/items/potions/pot_def.png"
    })


# Quantidades iniciais para testar o inventario.
default inventario_quantidades = {
    "erva_vermelha": 3,
    "erva_azul": 3,
    "erva_verde": 3,
    "ferro": 2,
    "cobre": 2,
    "bronze": 2,
    "rosa": 1,
    "chocolate": 3,
    "buque_flores": 3
}


init python:

    
    def adicionar_item(item_id, quantidade=1):

        if item_id not in ITENS_INVENTARIO or quantidade <= 0:
            return False

        atual = inventario_quantidades.get(item_id, 0)

        # Impedir ultrapassar 99 unidades.
        if atual + quantidade > 99:
            return False

        inventario_quantidades[item_id] = atual + quantidade

        return True

    def remover_item(item_id, quantidade=1):
        atual = inventario_quantidades.get(item_id, 0)

        if quantidade <= 0 or atual < quantidade:
            return False

        inventario_quantidades[item_id] = atual - quantidade
        return True

# ==========================================
# ARMAZEM COMPARTILHADO DA MANSAO
# ==========================================

default armazem_quantidades = {}

init python:

    LIMITE_PESSOAL = 99

    def quantidade_armazem(item_id):
        return armazem_quantidades.get(item_id, 0)


    def depositar_armazem(item_id, quantidade=1):

        if quantidade <= 0:
            return False

        if inventario_quantidades.get(item_id, 0) < quantidade:
            return False

        quantidade = min(quantidade, md_armazem_vagas_md(item_id))
        if quantidade <= 0:
            renpy.notify(reputacao_texto_md("Armazém cheio para este material.", "Warehouse full for this material."))
            return False

        renpy.retain_after_load()
        inventario_quantidades[item_id] -= quantidade

        armazem_quantidades[item_id] = (
            armazem_quantidades.get(item_id, 0) + quantidade
        )

        renpy.restart_interaction()
        return True

        # DEPOSITAR TODOS OS MATERIAIS DO INVENTARIO

    def depositar_todos_armazem_md():

        total = 0

        for item_id, dados in ITENS_INVENTARIO.items():

            if dados["categoria"] not in ("Erva", "Material", "Ingrediente"):
                continue

            quantidade = inventario_quantidades.get(item_id, 0)

            if quantidade <= 0:
                continue

            quantidade = min(quantidade, md_armazem_vagas_md(item_id))
            if quantidade > 0 and depositar_armazem(item_id, quantidade):

                total += quantidade

        if total > 0:

            renpy.notify(
                "{} materiais depositados no armazém.".format(total)
            )

        else:

            renpy.notify("Nenhum material para depositar.")

        renpy.restart_interaction()    

    def retirar_armazem(item_id, quantidade=1):

        if quantidade <= 0:
            return False

        estoque = armazem_quantidades.get(item_id, 0)
        pessoal = inventario_quantidades.get(item_id, 0)

        if estoque < quantidade:
            return False

        if pessoal + quantidade > LIMITE_PESSOAL:
            return False

        armazem_quantidades[item_id] -= quantidade
        inventario_quantidades[item_id] = pessoal + quantidade

        renpy.restart_interaction()
        return True


    def consumir_armazem(ingredientes):

        # Verifica todos os ingredientes antes de consumir.
        for item_id, quantidade in ingredientes.items():

            if quantidade <= 0:
                return False

            if quantidade_armazem(item_id) < quantidade:
                return False

        # Consome somente se todos estiverem disponiveis.
        for item_id, quantidade in ingredientes.items():

            armazem_quantidades[item_id] -= quantidade

        renpy.restart_interaction()
        return True

# ==========================================
# TELA DE ARMAZENAMENTO DA MANSAO
# ==========================================


screen armazem_deposito():

    modal True
    zorder 200

    default item_selecionado = None
    default pagina_materiais = 0
    default pagina_estoque = 0

    # ==========================================
    # ORGANIZACAO DOS MATERIAIS
    # ==========================================

    $ materiais = [item_id for item_id, dados in ITENS_INVENTARIO.items() if dados["categoria"] in ("Erva", "Material")]

    $ total_paginas = max(1, (len(materiais) + 5) // 6)

    $ pagina_lista = min(pagina_materiais, total_paginas - 1)

    $ inicio_lista = pagina_lista * 6

    $ materiais_visiveis = materiais[inicio_lista:inicio_lista + 6]

    # ITENS REALMENTE DEPOSITADOS

    $ estoque = [item_id for item_id in materiais if quantidade_armazem(item_id) > 0]

    $ total_paginas_estoque = max(1, (len(estoque) + 49) // 50)

    $ pagina_atual_estoque = min(pagina_estoque, total_paginas_estoque - 1)

    $ estoque_visivel = estoque[pagina_atual_estoque * 50:pagina_atual_estoque * 50 + 50]

    # QUANTIDADES DO ITEM SELECIONADO

    $ pessoal = inventario_quantidades.get(item_selecionado, 0)

    $ armazenado = quantidade_armazem(item_selecionado)

    $ pode_retirar = min(armazenado, max(0, LIMITE_PESSOAL - pessoal))

    $ total_depositavel = sum(min(inventario_quantidades.get(item_id, 0), md_armazem_vagas_md(item_id)) for item_id in materiais)


    # ==========================================
    # FUNDO DO MENU
    # ==========================================

    add Solid("#000000BB")

    fixed:

        xalign 0.5
        yalign 0.5

        xysize (1408, 1056)

        add Transform(
            ("images/ui/menu/warehouse_EN.png" if _preferences.language == "english" else "images/ui/menu/warehouse.png"),
            xysize=(1408, 1056)
        )


        # ==========================================
        # LISTA DE MATERIAIS - CINCO POR PAGINA
        # ==========================================

        for indice, item_id in enumerate(materiais_visiveis):

            textbutton __(ITENS_INVENTARIO[item_id]["nome"]):

                xpos 65
                ypos (176 + indice * 44)

                xsize 230
                ysize 40

                background (
                    Solid("#792D3EAA")
                    if item_selecionado == item_id
                    else None
                )

                hover_background Solid("#D9B66A33")

                text_size 22
                text_color "#F4D9A0"
                text_xalign 0.5
                text_yalign 0.5

                action SetScreenVariable(
                    "item_selecionado",
                    item_id
                )


        text reputacao_texto_md("Limite: {}/material", "Capacity: {}/material").format(md_armazem_capacidade_md()):
            xpos 65
            ypos 465
            size 18
            color "#E9C477"

        # NUMERO DA PAGINA

        text "{}/{}".format(pagina_lista + 1, total_paginas):

            xpos 180
            ypos 439

            xanchor 0.5
            yanchor 0.5

            size 18
            color "#E9C477"


        # ==========================================
        # SETA PARA TROCAR A LISTA DE MATERIAIS
        # ==========================================

        button:

            xpos 310
            ypos 265

            xsize 55
            ysize 75

            background None
            hover_background Solid("#FFD70033")

            sensitive total_paginas > 1

            action SetScreenVariable(
                "pagina_materiais",
                (pagina_lista + 1) % total_paginas
            )

            tooltip "Próxima página de materiais"


        # ==========================================
        # BOTAO DEPOSITAR 1
        # ==========================================

        button:

            xpos 373
            ypos 170

            xsize 215
            ysize 48

            background None
            hover_background Solid("#FFD70033")
            insensitive_background Solid("#00000066")

            sensitive (
                item_selecionado in materiais
                and pessoal > 0
                and md_armazem_vagas_md(item_selecionado) > 0
            )

            action Function(
                depositar_armazem,
                item_selecionado,
                1
            )


        # ==========================================
        # BOTAO DEPOSITAR TUDO DO ITEM SELECIONADO
        # ==========================================

        button:

            xpos 611
            ypos 170

            xsize 220
            ysize 48

            background None
            hover_background Solid("#FFD70033")
            insensitive_background Solid("#00000066")

            sensitive (
                item_selecionado in materiais
                and pessoal > 0
                and md_armazem_vagas_md(item_selecionado) > 0
            )

            action Function(
                depositar_armazem,
                item_selecionado,
                pessoal
            )


        # ==========================================
        # BOTAO RETIRAR 1
        # ==========================================

        button:

            xpos 855
            ypos 170

            xsize 210
            ysize 48

            background None
            hover_background Solid("#FFD70033")
            insensitive_background Solid("#00000066")

            sensitive (
                item_selecionado in materiais
                and pode_retirar > 0
            )

            action Function(
                retirar_armazem,
                item_selecionado,
                1
            )


        # ==========================================
        # BOTAO RETIRAR ATE 99
        # ==========================================

        button:

            xpos 1088
            ypos 170

            xsize 228
            ysize 48

            background None
            hover_background Solid("#FFD70033")
            insensitive_background Solid("#00000066")

            sensitive (
                item_selecionado in materiais
                and pode_retirar > 0
            )

            action Function(
                retirar_armazem,
                item_selecionado,
                pode_retirar
            )


        # ==========================================
        # DEPOSITO GERAL
        # ==========================================

        button:

            xpos 485
            ypos 247

            xsize 710
            ysize 60

            background None
            hover_background Solid("#FFD70033")
            insensitive_background Solid("#00000066")

            sensitive total_depositavel > 0

            action Function(depositar_todos_armazem_md)


        # ==========================================
        # INFORMACOES DO ITEM SELECIONADO
        # ==========================================

        if item_selecionado in materiais:

            $ dados = ITENS_INVENTARIO[item_selecionado]

            if item_selecionado in IMAGENS_ITENS:

                add Transform(
                    IMAGENS_ITENS[item_selecionado],
                    xysize=(100, 100),
                    fit="contain"
                ):

                    xpos 385
                    ypos 350


            vbox:

                xpos 510
                ypos 350

                spacing 5
                xsize 790

                text __(dados["nome"]):

                    size 30
                    bold True
                    color "#F4D9A0"

                text __("Inventário pessoal: {}    |    Armazém: {}").format(pessoal, armazenado):

                    size 23
                    color "#FFFFFF"

                text __(dados["utilidade"]):

                    size 20
                    color "#D9C7AD"

                    xmaximum 790

        else:

            text "Selecione um material ou um item do estoque.":

                xpos 830
                ypos 400

                xanchor 0.5
                yanchor 0.5

                size 26
                color "#F4D9A0"


        # ==========================================
        # INVENTARIO VISUAL DO ARMAZEM
        # 50 SLOTS - 10 COLUNAS E 5 LINHAS
        # ==========================================

        for indice in range(50):

            $ coluna = indice % 10
            $ linha = indice // 10

            $ slot_x = 171 + coluna * 118.5
            $ slot_y = 575 + linha * 88.5

            if indice < len(estoque_visivel):

                $ item_id = estoque_visivel[indice]

                button:

                    xpos int(slot_x)
                    ypos int(slot_y)

                    xanchor 0.5
                    yanchor 0.5

                    xsize 94
                    ysize 74

                    padding (0, 0)

                    background (
                        Solid("#D9B66A55")
                        if item_selecionado == item_id
                        else None
                    )

                    hover_background Solid("#FFD70033")

                    action [

                        SetScreenVariable(
                            "item_selecionado",
                            item_id
                        ),

                        SetScreenVariable(
                            "pagina_materiais",
                            materiais.index(item_id) // 6
                        )

                    ]

                    tooltip ITENS_INVENTARIO[item_id]["nome"]

                    fixed:

                        xysize (94, 74)

                        if item_id in IMAGENS_ITENS:

                            add Transform(
                                IMAGENS_ITENS[item_id],
                                xysize=(64, 64),
                                fit="contain"
                            ):

                                xalign 0.5
                                yalign 0.5

                        text str(quantidade_armazem(item_id)):

                            xalign 0.95
                            yalign 0.95

                            size 20
                            bold True
                            color "#FFFFFF"

                            outlines [(2, "#000000", 0, 0)]


        # ==========================================
        # PAGINACAO EXTRA DO ESTOQUE
        # ==========================================

        if total_paginas_estoque > 1:

            textbutton "Anterior":

                xpos 450
                ypos 980

                text_size 20
                text_color "#E9C477"

                action SetScreenVariable(
                    "pagina_estoque",
                    (pagina_atual_estoque - 1) % total_paginas_estoque
                )

            text "{}/{}".format(pagina_atual_estoque + 1, total_paginas_estoque):

                xpos 704
                ypos 992

                xanchor 0.5

                size 20
                color "#F4D9A0"

            textbutton __("Próxima"):

                xpos 850
                ypos 980

                text_size 20
                text_color "#E9C477"

                action SetScreenVariable(
                    "pagina_estoque",
                    (pagina_atual_estoque + 1) % total_paginas_estoque
                )


    # ==========================================
    # FECHAR MENU
    # ==========================================

    textbutton __("Voltar"):

        xpos 1720
        ypos 970

        text_size 30
        text_color "#E9C477"

        action Hide("armazem_deposito")

    key "K_ESCAPE" action Hide("armazem_deposito")
