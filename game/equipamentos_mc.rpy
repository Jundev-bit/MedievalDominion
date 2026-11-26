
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
    "elmo": None,
    "mao_esquerda": None,
    "mao_direita": None,
    "peitoral": None,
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
            "maos": 1,
            "imagem": "images/items/weapons/espada_cobre.png",
            "dano": 5,
        },

        "espada_ferro": {
            "nome": "Espada de Ferro",
            "tipo": "arma",
            "maos": 1,
            "dano": 10,
        },

        "espada_aco": {
            "nome": "Espada de Aço",
            "tipo": "arma",
            "maos": 1,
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
    # CINCO SLOTS: CABECA, DUAS MAOS, TORSO E PES
    # ==========================================

    NOMES_SLOTS = {
        "elmo": "Elmo",
        "mao_esquerda": "Mão esquerda",
        "mao_direita": "Mão direita",
        "peitoral": "Peitoral",
        "botas": "Botas",
    }

    MD_SLOTS_MAOS_MC = ("mao_esquerda", "mao_direita")
    MD_ARMAS_DUAS_MAOS_MC = (
        "espada_longa_cobre_ferro",
        "espada_longa_ferro_aco",
    )

    def md_item_duas_maos_mc(item_id):
        dados = CATALOGO_EQUIPAMENTOS.get(item_id, {})
        return dados.get("tipo") == "arma" and (
            int(dados.get("maos", 2 if item_id in MD_ARMAS_DUAS_MAOS_MC else 1)) == 2
        )

    def md_normalizar_equipamentos_mc():
        """Migra equipamentos antigos sem perder itens em saves existentes."""
        s = renpy.store
        eq = s.equipamentos_equipados
        if not isinstance(eq, dict):
            return
        antigos = ("arma", "escudo", "luvas")
        if (all(slot in eq for slot in NOMES_SLOTS)
                and not any(chave in eq for chave in antigos)):
            return

        novo = {chave: eq.get(chave) for chave in NOMES_SLOTS}
        devolver = []

        if eq.get("arma"):
            if not novo["mao_direita"]:
                novo["mao_direita"] = eq["arma"]
            else:
                devolver.append(eq["arma"])

        if eq.get("escudo"):
            if not novo["mao_esquerda"]:
                novo["mao_esquerda"] = eq["escudo"]
            else:
                devolver.append(eq["escudo"])

        if eq.get("luvas"):
            devolver.append(eq["luvas"])

        # Compatibilidade com equipamentos de arquivos antigos ou mods.
        for chave, item in eq.items():
            if chave not in NOMES_SLOTS and chave not in antigos and item:
                devolver.append(item)

        # Uma arma de duas maos fica na mao direita e bloqueia a esquerda.
        if md_item_duas_maos_mc(novo["mao_esquerda"]):
            if novo["mao_direita"]:
                devolver.append(novo["mao_direita"])
            novo["mao_direita"] = novo["mao_esquerda"]
            novo["mao_esquerda"] = None
        if md_item_duas_maos_mc(novo["mao_direita"]) and novo["mao_esquerda"]:
            devolver.append(novo["mao_esquerda"])
            novo["mao_esquerda"] = None

        renpy.retain_after_load()
        for item in devolver:
            s.inventario_equipamentos[item] = s.inventario_equipamentos.get(item, 0) + 1
        s.equipamentos_equipados = novo

    def md_mao_bloqueada_mc(tipo):
        if tipo != "mao_esquerda":
            return False
        return md_item_duas_maos_mc(
            renpy.store.equipamentos_equipados.get("mao_direita")
        )

    def md_item_compativel_slot_mc(item_id, tipo):
        dados = CATALOGO_EQUIPAMENTOS.get(item_id, {})
        if tipo in MD_SLOTS_MAOS_MC:
            return dados.get("tipo") in ("arma", "escudo")
        return tipo in NOMES_SLOTS and dados.get("tipo") == tipo

    def md_pode_equipar_item_mc(item_id, tipo):
        if not md_item_compativel_slot_mc(item_id, tipo):
            return False
        eq = renpy.store.equipamentos_equipados
        dados = CATALOGO_EQUIPAMENTOS[item_id]
        if (tipo == "mao_esquerda" and md_mao_bloqueada_mc(tipo)
                and not md_item_duas_maos_mc(item_id)):
            return False
        if dados["tipo"] == "escudo":
            outra = "mao_direita" if tipo == "mao_esquerda" else "mao_esquerda"
            if CATALOGO_EQUIPAMENTOS.get(eq.get(outra), {}).get("tipo") == "escudo":
                return False
        return True

    # ==========================================
    # ATRIBUTOS: CADA ITEM EQUIPADO CONTA UMA VEZ
    # ==========================================

    def bonus_ataque_equipamentos_mc():
        md_normalizar_equipamentos_mc()
        return sum(
            CATALOGO_EQUIPAMENTOS.get(item_id, {}).get("dano", 0)
            for item_id in renpy.store.equipamentos_equipados.values() if item_id
        )

    def calcular_ataque_total_alaric():
        return ataque_base_alaric + bonus_ataque_equipamentos_mc()

    def bonus_defesa_equipamentos_mc():
        md_normalizar_equipamentos_mc()
        return sum(
            CATALOGO_EQUIPAMENTOS.get(item_id, {}).get("defesa", 0)
            for item_id in renpy.store.equipamentos_equipados.values() if item_id
        )

    def calcular_defesa_total_alaric():
        return defesa_base_alaric + bonus_defesa_equipamentos_mc()

    def listar_equipamentos_slot(tipo):
        md_normalizar_equipamentos_mc()
        return [
            (item_id, quantidade)
            for item_id, quantidade in renpy.store.inventario_equipamentos.items()
            if quantidade > 0 and md_item_compativel_slot_mc(item_id, tipo)
        ]

    def comunicar_equipamento_mc(mensagem):
        if renpy.get_screen("janela_equipamentos_mc"):
            renpy.set_screen_variable(
                "mensagem_equipamento", mensagem, screen="janela_equipamentos_mc"
            )
        else:
            renpy.notify(mensagem)
        renpy.restart_interaction()

    # ==========================================
    # EQUIPAR - ESPADAS DUPLAS, ESPADA+ESCUDO, DUAS MAOS
    # ==========================================

    def equipar_item_mc(item_id, tipo):
        md_normalizar_equipamentos_mc()
        s = renpy.store
        dados = CATALOGO_EQUIPAMENTOS.get(item_id)
        if not dados or not md_item_compativel_slot_mc(item_id, tipo):
            comunicar_equipamento_mc("Equipamento incompatível com este slot.")
            return False
        if s.inventario_equipamentos.get(item_id, 0) < 1:
            comunicar_equipamento_mc("Você não possui este equipamento.")
            return False
        if not md_pode_equipar_item_mc(item_id, tipo):
            if md_mao_bloqueada_mc(tipo):
                mensagem = "Desequipe a arma de duas mãos antes de usar a outra mão."
            else:
                mensagem = "Não é possível utilizar dois escudos."
            comunicar_equipamento_mc(mensagem)
            return False

        duas_maos = md_item_duas_maos_mc(item_id)
        destino = "mao_direita" if duas_maos else tipo
        eq = s.equipamentos_equipados
        # A espada longa substitui ambos os itens, mas so e guardada uma vez.
        devolvidos = []
        if duas_maos:
            for mao in MD_SLOTS_MAOS_MC:
                if eq.get(mao):
                    devolvidos.append(eq[mao])
        elif eq.get(destino):
            devolvidos.append(eq[destino])

        renpy.retain_after_load()
        s.inventario_equipamentos[item_id] -= 1
        if s.inventario_equipamentos[item_id] <= 0:
            del s.inventario_equipamentos[item_id]
        for antigo in devolvidos:
            s.inventario_equipamentos[antigo] = s.inventario_equipamentos.get(antigo, 0) + 1

        if duas_maos:
            eq["mao_esquerda"] = None
            eq["mao_direita"] = item_id
        else:
            eq[destino] = item_id

        comunicar_equipamento_mc("{} — equipado com sucesso!".format(dados["nome"]))
        return True

    # Compatibilidade com codigos mais antigos que equipam a arma principal.
    def equipar_arma_mc(item_id):
        return equipar_item_mc(item_id, "mao_direita")

    def desequipar_item_mc(tipo):
        md_normalizar_equipamentos_mc()
        if tipo not in NOMES_SLOTS:
            return False
        # Clicar na mao ocupada por uma espada longa remove essa espada.
        destino = "mao_direita" if md_mao_bloqueada_mc(tipo) else tipo
        eq = renpy.store.equipamentos_equipados
        item_id = eq.get(destino)
        if item_id is None:
            comunicar_equipamento_mc("Nenhum equipamento neste slot.")
            return False

        renpy.retain_after_load()
        inv = renpy.store.inventario_equipamentos
        inv[item_id] = inv.get(item_id, 0) + 1
        eq[destino] = None
        comunicar_equipamento_mc("{} — removido com sucesso!".format(
            CATALOGO_EQUIPAMENTOS.get(item_id, {}).get("nome", item_id)
        ))
        return True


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

                            text __("+{} de Ataque").format(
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

            text __("Equipamentos disponíveis"):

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

                        text __("Você não possui outros equipamentos desta categoria."):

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

                                            text __("+{} de Ataque").format(dados["dano"]):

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

            textbutton __("← VOLTAR"):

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
