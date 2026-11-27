# ==========================================
# MEDIEVAL DOMINION - COMPRA DO SEGUNDO NEGOCIO
# ==========================================
# O investimento inicial do script.rpy custa 10.000 moedas.
# Este preco vale para reativar o negocio nao escolhido.
# Os estados de desbloqueio sao os defaults existentes:
# negocio_bebidas_ativo e negocio_escravos_ativo.

init python:

    PRECO_SEGUNDO_NEGOCIO_MD = 10000

    NOMES_NEGOCIOS_MD = {
        "bebidas": "Destilaria",
        "escravos": "Negocio do Subsolo",
    }

    def negocio_ativo_md(negocio_id):
        if negocio_id == "bebidas":
            return bool(renpy.store.negocio_bebidas_ativo)
        if negocio_id == "escravos":
            return bool(renpy.store.negocio_escravos_ativo)
        return False

    def negocio_do_comodo_md(comodo):
        if comodo == "destilaria":
            return "bebidas"
        if comodo in ("subsolo", "quarto_escravo", "sala_torturar", "prisao_escravo"):
            return "escravos"
        return None

    def solicitar_desbloqueio_negocio_md(negocio_id):
        if negocio_id not in NOMES_NEGOCIOS_MD or negocio_ativo_md(negocio_id):
            return
        renpy.show_screen("painel_desbloqueio_negocio_md", negocio_id=negocio_id)
        renpy.restart_interaction()

    def comprar_segundo_negocio_md(negocio_id):
        if negocio_id not in NOMES_NEGOCIOS_MD:
            return False

        if negocio_ativo_md(negocio_id):
            renpy.hide_screen("painel_desbloqueio_negocio_md")
            return False

        # Impedir compras duplicadas e aproveitar o sistema financeiro existente.
        if not gastar_ouro(
            PRECO_SEGUNDO_NEGOCIO_MD,
            "Desbloqueio: " + NOMES_NEGOCIOS_MD[negocio_id]
        ):
            return False

        renpy.retain_after_load()
        if negocio_id == "bebidas":
            renpy.store.negocio_bebidas_ativo = True
            trabalhadores_iniciar_semana_md(renpy.store.dia_atual)
        else:
            renpy.store.negocio_escravos_ativo = True

        renpy.hide_screen("painel_desbloqueio_negocio_md")
        renpy.notify("{} desbloqueado! Acesse novamente para entrar.".format(
            NOMES_NEGOCIOS_MD[negocio_id]
        ))
        renpy.restart_interaction()
        return True


# Cadeado feito de formas simples: nao depende de uma imagem nova.
screen cadeado_negocio_md(tamanho=52):

    fixed:
        xsize tamanho
        ysize tamanho

        # Arco do cadeado.
        add Solid("#DDB65B"):
            xpos int(tamanho * 0.27)
            ypos int(tamanho * 0.08)
            xysize (int(tamanho * 0.46), int(tamanho * 0.48))

        add Solid("#312029"):
            xpos int(tamanho * 0.37)
            ypos int(tamanho * 0.18)
            xysize (int(tamanho * 0.26), int(tamanho * 0.30))

        # Corpo e fechadura.
        add Solid("#B78A36"):
            xpos int(tamanho * 0.13)
            ypos int(tamanho * 0.45)
            xysize (int(tamanho * 0.74), int(tamanho * 0.46))

        add Solid("#F4D989"):
            xpos int(tamanho * 0.19)
            ypos int(tamanho * 0.51)
            xysize (int(tamanho * 0.62), int(tamanho * 0.34))

        add Solid("#443025"):
            xpos int(tamanho * 0.47)
            ypos int(tamanho * 0.60)
            xysize (max(2, int(tamanho * 0.07)), int(tamanho * 0.17))


screen painel_desbloqueio_negocio_md(negocio_id):

    modal True
    zorder 410

    add Solid("#000000C9")

    $ nome_negocio = NOMES_NEGOCIOS_MD.get(negocio_id, "Negocio")
    $ preco_negocio = PRECO_SEGUNDO_NEGOCIO_MD
    $ saldo_suficiente = ouro >= preco_negocio
    $ ja_ativo = negocio_ativo_md(negocio_id)

    frame:
        xalign 0.5
        yalign 0.5
        xsize 850
        background Solid("#251018FA")
        padding (50, 42)

        vbox:
            spacing 24
            xalign 0.5

            text "NEGOCIO BLOQUEADO":
                xalign 0.5
                size 45
                color "#E9C477"
                bold True

            text nome_negocio:
                xalign 0.5
                size 36
                color "#FFFFFF"

            text __("Comprar acesso permanente a este negocio?"):
                xalign 0.5
                size 26
                color "#E8D5C0"

            text __("Preco: {} moedas de ouro").format(formatar_ouro(preco_negocio)):
                xalign 0.5
                size 30
                color "#F4D9A0"

            text __("Ouro disponivel: {}").format(formatar_ouro(ouro)):
                xalign 0.5
                size 28
                color ("#69D68B" if saldo_suficiente else "#FF8888")

            if ja_ativo:
                text __("Este negocio ja esta desbloqueado."):
                    xalign 0.5
                    size 25
                    color "#69D68B"
            else:
                if not saldo_suficiente:
                    text __("Ouro insuficiente para comprar."):
                        xalign 0.5
                        size 23
                        color "#FF8888"

                textbutton __("Comprar por {} ouro").format(formatar_ouro(preco_negocio)):
                    xalign 0.5
                    text_size 30
                    sensitive saldo_suficiente
                    action Function(comprar_segundo_negocio_md, negocio_id)

            textbutton "Cancelar":
                xalign 0.5
                text_size 27
                action Hide("painel_desbloqueio_negocio_md")

    key "K_ESCAPE" action Hide("painel_desbloqueio_negocio_md")
