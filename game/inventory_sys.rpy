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
        }

    })

    IMAGENS_ITENS.update({
        "pocao_vida": "images/items/potions/pot_vid.png",
        "pocao_mana": "images/items/potions/pot_man.png",
        "pocao_ataque": "images/items/potions/pot_ata.png",
        "pocao_defesa": "images/items/potions/pot_def.png"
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

        inventario_quantidades[item_id] = (
            inventario_quantidades.get(item_id, 0) + quantidade
        )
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

        inventario_quantidades[item_id] -= quantidade

        armazem_quantidades[item_id] = (
            armazem_quantidades.get(item_id, 0) + quantidade
        )

        renpy.restart_interaction()
        return True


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

    default item_selecionado = "erva_vermelha"

    # Cenario do armazem
    add "images/backgrounds/armazem_nivel_1_abandonado.png" xysize (1920, 1080)

    # Escurecimento para facilitar a leitura
    add Solid("#00000099")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1150
        ysize 850
        background Solid("#251018EE")
        padding (35, 30)

        vbox:
            spacing 20

            text "ARMAZÉM VALERIUS":
                size 45
                color "#F4D9A0"
                xalign 0.5

            text "Selecione um material para depositar ou retirar.":
                size 25
                color "#FFFFFF"
                xalign 0.5

            hbox:
                spacing 35

                # LISTA DE MATERIAIS
                vbox:
                    spacing 12

                    for item_id in ITENS_INVENTARIO:

                        if ITENS_INVENTARIO[item_id]["categoria"] in ("Erva", "Material"):

                            textbutton ITENS_INVENTARIO[item_id]["nome"]:
                                xsize 360
                                text_size 26
                                text_color "#E9C477"
                                action SetScreenVariable(
                                    "item_selecionado",
                                    item_id
                                )

                # DETALHES DO MATERIAL
                vbox:
                    spacing 22
                    xsize 600

                    text ITENS_INVENTARIO[item_selecionado]["nome"]:
                        size 36
                        color "#E9C477"

                    text "Inventário pessoal: {}".format(
                        inventario_quantidades.get(item_selecionado, 0)
                    ):
                        size 28

                    text "Estoque do armazém: {}".format(
                        quantidade_armazem(item_selecionado)
                    ):
                        size 28

                    text ITENS_INVENTARIO[item_selecionado]["utilidade"]:
                        size 24
                        color "#D9C7AD"

                    hbox:
                        spacing 15

                        textbutton "Depositar 1":
                            action Function(
                                depositar_armazem,
                                item_selecionado,
                                1
                            )

                        textbutton "Depositar tudo":
                            action Function(
                                depositar_armazem,
                                item_selecionado,
                                inventario_quantidades.get(item_selecionado, 0)
                            )

                    hbox:
                        spacing 15

                        textbutton "Retirar 1":
                            action Function(
                                retirar_armazem,
                                item_selecionado,
                                1
                            )

                        textbutton "Retirar até 99":
                            action Function(
                                retirar_armazem,
                                item_selecionado,
                                min(
                                    quantidade_armazem(item_selecionado),
                                    max(0, 99 - inventario_quantidades.get(item_selecionado, 0))
                                )
                            )

    textbutton "Voltar ao salão":
        xpos 1530
        ypos 970
        text_size 30
        action Hide("armazem_deposito")

    key "K_ESCAPE" action Hide("armazem_deposito")
