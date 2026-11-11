# MEDIEVAL DOMINION
# Versão 0.1 - Introdução

define narrador = Character(None)
define alaric = Character("Alaric")

label start:

    scene black with fade

    narrador "Reino de Aethelgard."

    narrador "Durante muitos anos, a família Valerius foi conhecida por sua riqueza e influência."

    narrador "Mas até mesmo as famílias mais poderosas podem cair no esquecimento."

    narrador "Em uma noite fria, uma carta inesperada chegou às mãos de Alaric Valerius."

    alaric "Uma carta? Quem poderia estar me procurando?"

    narrador "O envelope estava marcado com o antigo brasão da família."

    narrador "Ao abrir a correspondência, Alaric encontrou uma notícia inesperada."

    narrador "Seu tio havia falecido."

    narrador "E toda a propriedade da família, incluindo a antiga mansão, havia sido deixada para ele."

    alaric "A Mansão Valerius... Então agora ela pertence a mim."

    narrador "Sem conhecer os segredos que o aguardavam, Alaric decidiu retornar às terras de sua família."

    narrador "Sua jornada estava apenas começando."

    return

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show eileen happy

    # These display lines of dialogue.

    e "You've created a new Ren'Py game."

    e "Once you add a story, pictures, and music, you can release it to the world!"

    
    # This ends the game.

    return
