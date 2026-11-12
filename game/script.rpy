# MEDIEVAL DOMINION
# Versão 0.1 - Introdução

define narrador = Character(None)
define alaric = Character("Alaric")
define silas = Character("Silas", color="#D8B878")


image silas normal = "images/characters/silas_normal.png"


label start:

    scene black with fade

    # INTRODUÇÃO — PARTE 1: A CARTA MISTERIOSA

    scene expression "images/backgrounds/pov_olhar_janela.png" with fade

    narrador "Reino de Aethelgard."

    narrador "Durante gerações, a família Valerius foi conhecida por sua riqueza, influência e poder."

    narrador "Mas os anos passaram, e o nome Valerius lentamente desapareceu das conversas da nobreza."

    narrador "Em uma noite silenciosa, Alaric recebeu uma carta inesperada."

    scene expression "images/backgrounds/carta_selada.png" with fade

    alaric "O brasão dos Valerius..."

    alaric "Faz anos que não recebo notícias da família."

    narrador "Alaric examinou o pergaminho e começou a ler."

    narrador "A mensagem era curta e direta."

    narrador "\"Ao Senhor Alaric,\""

    narrador "Por ordem do Lorde Marven d'Valcrest, você está, por meio desta, formalmente convocado a Highridge Keep com a máxima urgência."

    narrador "Assuntos de extrema importância concernentes ao reino exigem sua presença imediata."

    narrador "Não se atrase."

    narrador "Assinado: Marven d'Valcrest."

    alaric "Assuntos de grande importância?"

    alaric "Por que tanto mistério? E por que agora?"

    narrador "A carta não explicava o motivo da convocação."

    narrador "Mesmo desconfiado, Alaric sabia que não poderia simplesmente ignorá-la."

    alaric "Muito bem... Parece que chegou a hora de retornar à Mansão Valerius."

    scene expression "images/backgrounds/sd_cs.png" with fade

    narrador "Na manhã seguinte, Alaric partiu rumo às terras de sua família."

    narrador "Ele ainda não imaginava o que encontraria ao chegar."

    jump intro_parte2


# INTRODUÇÃO — PARTE 2: A HERANÇA

label intro_parte2:

    

    scene black with fade

    narrador "Após uma longa jornada pelas estradas de Aethelgard, Alaric finalmente alcançou as antigas terras de sua família."

    narrador "A chuva havia cessado, mas o céu permanecia cinzento."

    scene expression "images/backgrounds/intro_chegada.png" with dissolve

    narrador "Diante dele estava a Mansão Valerius."

    narrador "A propriedade, outrora símbolo de riqueza e prestígio, agora apresentava sinais evidentes de abandono."

    alaric "Então... este é o estado da antiga mansão?"

    alaric "Parece que ninguém cuida deste lugar há anos."

    narrador "Enquanto Alaric observava a construção, a porta principal se abriu lentamente."

    show silas normal onlayer master zorder 100:
        zoom 0.65
        xalign 0.5
        yalign 1.0

    with dissolve

    silas "Senhor Alaric?"

    alaric "Sim. E você seria...?"

    silas "Meu nome é Silas. Sou a governanta desta propriedade."

    silas "Estávamos esperando sua chegada."

    alaric "Recebi uma carta exigindo minha presença com urgência."

    alaric "Mas ninguém se deu ao trabalho de explicar o motivo."

    silas "Compreendo sua indignação, senhor."

    silas "Infelizmente, tenho notícias que talvez sejam difíceis de receber."

    alaric "Notícias?"

    silas "Seu tio... faleceu recentemente."

    narrador "Por alguns instantes, Alaric permaneceu em silêncio."

    alaric "Meu tio está morto?"

    silas "Sim, senhor. Sinto muito por sua perda."

    alaric "E por que ninguém me informou antes?"

    silas "As circunstâncias foram complicadas. A propriedade passou por momentos difíceis."

    silas "Mas existe outra questão que preciso comunicar."

    alaric "Estou ouvindo."

    silas "Seu tio deixou um testamento."

    silas "De acordo com sua última vontade, o senhor é o único herdeiro da Mansão Valerius."

    alaric "Eu?"

    alaric "Ele deixou tudo isso para mim?"

    silas "Sim, senhor. A mansão e suas dependências agora estão sob sua responsabilidade."

    narrador "Alaric voltou os olhos para a construção deteriorada."

    alaric "Uma mansão abandonada..."

    alaric "Não sei se devo considerar isso uma herança ou um problema."

    silas "Talvez um pouco dos dois, senhor."

    silas "Mas acredito que a propriedade ainda possa recuperar sua antiga grandeza."

    alaric "Veremos."

    silas "De qualquer forma, o senhor deve estar exausto da viagem."

    silas "Preparei um quarto para que possa descansar."

    alaric "Agradeço, Silas."

    silas "Amanhã teremos outros assuntos importantes para tratar."

    narrador "Sem compreender completamente a situação, Alaric entrou na mansão que agora lhe pertencia."

    narrador "Ele ainda não sabia que sua herança escondia um problema muito maior."

    hide silas normal with dissolve

    scene black with fade

    return

