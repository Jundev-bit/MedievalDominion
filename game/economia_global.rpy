
# ==========================================
# MEDIEVAL DOMINION - ECONOMIA GLOBAL
# ==========================================

# Impede receber a verba inicial mais de uma vez.
default verba_reformas_concedida = False

init python:

    # Formata 10000 como 10.000
    def formatar_ouro(valor):
        return "{:,}".format(valor).replace(",", ".")


    # GANHAR MOEDAS
    def ganhar_ouro(quantidade):

        if quantidade <= 0:
            return False

        renpy.store.ouro += quantidade

        renpy.notify(
            "Você recebeu {} moedas de ouro!".format(
                formatar_ouro(quantidade)
            )
        )

        renpy.restart_interaction()
        return True


    # GASTAR MOEDAS
    def gastar_ouro(quantidade):

        if quantidade <= 0:
            return False

        if renpy.store.ouro < quantidade:

            renpy.notify(
                "Ouro insuficiente! Você precisa de {} moedas.".format(
                    formatar_ouro(quantidade)
                )
            )
            return False

        renpy.store.ouro -= quantidade

        renpy.restart_interaction()
        return True


    # VERBA INICIAL PARA REFORMAS
    def conceder_verba_reformas():

        if renpy.store.verba_reformas_concedida:
            return False

        renpy.store.ouro += 10000
        renpy.store.verba_reformas_concedida = True

        return True
