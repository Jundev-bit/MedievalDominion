# MEDIEVAL DOMINION
# Versão 0.1 - Introdução

# ==========================================
# PERSONAGENS
# ==========================================

define narrador = Character(None)
define alaric = Character("Alaric")
define silas = Character("Silas", color="#D8B878")
define kaela = Character("Kaela Thul", color="#C76B70")
define freya = Character("Freya", color="#C98B5B")
define mira = Character("Mira", color="#aeeef0")
define lyra = Character("Lyra", color="#ad27a2")

# ==========================================
# IMAGENS DOS NPCs
# ==========================================

# Sprites padronizados: utilizar arquivos reais e limitar ao espaco da tela.
image silas normal = Transform("images/npcs/Silas_normal.png", xysize=(680, 900), fit="contain")
image kaela normal = Transform("images/npcs/kaela_fullbody.png", xysize=(680, 900), fit="contain")
image freya normal = Transform("images/npcs/freya_normal.png", xysize=(680, 900), fit="contain")
image mira normal = Transform("images/npcs/mira_normal.png", xysize=(680, 900), fit="contain")
image lyra normal = Transform("images/npcs/lyra_normal.png", xysize=(680, 900), fit="contain")

# NEGÓCIOS DA MANSÃO

default ouro = 0
default negocio_bebidas_ativo = False
default negocio_escravos_ativo = False
default primeiro_negocio = ""

# ==========================================
# RELACIONAMENTO
# ==========================================

# PERSONAGENS CONHECIDAS

default silas_conhecida = False
default kaela_conhecida = False
default freya_conhecida = False
default mira_conhecida = False
default lyra_conhecida = False

# SILAS KAEDE
default silas_afinidade = 0
default silas_confianca = 20
default silas_coracoes = 0

# KAELA THUL
default kaela_afinidade = 0
default kaela_confianca = 0
default kaela_coracoes = 0

# FREYA
default freya_afinidade = 0
default freya_confianca = 0
default freya_coracoes = 0

# MIRA
default mira_afinidade = 0
default mira_confianca = 0
default mira_coracoes = 0

# LYRA
default lyra_afinidade = 0
default lyra_confianca = 0
default lyra_coracoes = 0

# 100 pontos de afinidade liberam uma quest de coração. Máximo: 5 corações.
init python:
    def ganhar_afinidade_silas(pontos):
        dados = renpy.store

        # A afinidade só volta a zero ao entregar a quest de coração.
        if pontos <= 0 or dados.silas_coracoes >= 5:
            return (0, 0)

        disponivel = max(0, 100 - dados.silas_afinidade)
        recebidos = min(pontos, disponivel)

        if recebidos > 0:
            renpy.retain_after_load()
            dados.silas_afinidade += recebidos

        # Se o diário estiver cheio, a quest aguarda a próxima vaga.
        if dados.silas_afinidade >= 100:
            quest_verificar_coracao_silas_mc()

        # Preserva o retorno usado pelas conversas, flertes e presentes.
        return (recebidos, 0)

# Recompensas para a interface clicável de conversa do sandbox.
init python:
    def sandbox_silas_conversar():
        pontos, coracoes = ganhar_afinidade_silas(md_bonus_conversa_salao_md("silas", 2))
        ganho_confianca = max(0, min(1, 100 - renpy.store.silas_confianca))

        if ganho_confianca > 0:
            renpy.retain_after_load()
            renpy.store.silas_confianca += ganho_confianca

        renpy.notify("Silas: Afinidade +{} | Confiança +{}".format(pontos, ganho_confianca))

        # Conversar após aceitar a missão cumpre o objetivo provisório.
        quest_id = quest_coracao_silas_id_mc()

        if quest_id is not None and quest_requisito_coracao_silas_mc(quest_id):
            if quest_estado_mc(quest_id) == "em_andamento":
                quest_avancar_mc(quest_id, 1)

    def sandbox_silas_flertar():
        pontos, coracoes = ganhar_afinidade_silas(5)
        renpy.notify("Silas: Afinidade +{}".format(pontos))
        if coracoes:
            renpy.notify("Silas: +{} coração!".format(coracoes))


# ==========================================
# TRANSFORM PADRÃO PARA NPCs NO DIÁLOGO
# ==========================================

transform npc_dialogo_direita:
    xalign 0.96
    yalign -0.70
    zoom 1.70

transform npc_dialogo_direita2:
    xalign 0.96
    yalign -0.70
    zoom 1.70

transform npc_dialogo_esquerda:
    zoom 1.30
    xalign 0.22
    yalign 1.0    



label start:

    scene black with fade

    # INTRODUÇÃO — PARTE 1: A CARTA MISTERIOSA

    scene expression "images/backgrounds/pov_olhar_janela_resultado.webp" with fade

    narrador "Reino de Aethelgard."

    narrador "Durante gerações, a família Valerius foi conhecida por sua riqueza, influência e poder."

    narrador "Mas os anos passaram, e o nome Valerius lentamente desapareceu das conversas da nobreza."

    narrador "Em uma noite silenciosa, Alaric recebeu uma carta inesperada."

    scene expression "images/backgrounds/carta_selada_resultado.webp" with fade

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

    scene expression "images/backgrounds/sd_cs_resultado.webp" with fade

    narrador "Na manhã seguinte, Alaric partiu rumo às terras de sua família."

    narrador "Ele ainda não imaginava o que encontraria ao chegar."

    jump intro_parte2

# ==========================================
# INTRODUÇÃO — PARTE 2: A MANSÃO VALERIUS
# ==========================================

label intro_parte2:

    scene black with fade

    narrador "Após uma longa viagem pelas estradas de Aethelgard, Alaric finalmente chegou às antigas terras de sua família."

    scene expression "images/backgrounds/intro_chegada_resultado.webp" with fade

    narrador "Diante dele estava a Mansão Valerius."

    alaric "Então esta é a antiga propriedade da família..."

    alaric "Está em condições piores do que eu imaginava."

    narrador "A porta principal se abriu lentamente."

    show silas normal at npc_dialogo_direita
    with dissolve

    $ silas_conhecida = True

    silas "Senhor Alaric Valerius?"

    alaric "Sim. E você seria...?"

    silas "Silas, senhor. Sou a governanta desta propriedade."

    silas "Seja bem-vindo à Mansão Valerius."

    alaric "Recebi uma convocação urgente, mas ninguém explicou o motivo."

    silas "Receio que tenha notícias difíceis de receber."

    silas "Seu tio faleceu recentemente, senhor."

    alaric "Meu tio... morreu?"

    silas "Sim. Sinto muito."

    alaric "E por que ninguém me informou antes?"

    silas "Houve complicações com os assuntos da propriedade."

    silas "Mas seu tio deixou um testamento."

    silas "O senhor foi nomeado herdeiro de toda a Mansão Valerius."

    alaric "Então tudo isto agora pertence a mim?"

    silas "Exatamente, senhor."

    alaric "Gostaria de conhecer o lugar antes de tomar qualquer decisão."

    silas "Naturalmente. Permita-me acompanhá-lo."


    # HALL PRINCIPAL

    hide silas normal

    scene expression "images/backgrounds/hall/salao_principal_nivel_1_abandonado_resultado.webp" with fade

    show silas normal at npc_dialogo_direita
    with dissolve

    narrador "Os dois atravessaram a entrada e chegaram ao salão principal."

    alaric "Este salão já deve ter sido impressionante."

    alaric "Agora há poeira por toda parte. Até os móveis parecem abandonados."

    silas "Antigamente recebíamos nobres e comerciantes aqui."

    silas "Hoje, raramente recebemos visitantes."

    alaric "Quantas pessoas ainda trabalham na mansão?"

    silas "Atualmente, apenas eu permaneço aqui."

    alaric "Você cuida de tudo sozinha?"

    silas "Faço o possível, senhor."

    alaric "Entendo... Continue."


    # SALÃO DE REFEIÇÕES

    hide silas normal

    scene expression "images/backgrounds/salao_refeicao/salao_refeicao_nivel_1_abandonado_resultado.webp" with dissolve

    show silas normal at npc_dialogo_direita
    with dissolve

    silas "Este é o salão de refeições."

    alaric "Uma mesa tão grande, mas nenhuma pessoa para ocupá-la."

    silas "Houve uma época em que quase todos os lugares estavam ocupados."

    alaric "Imagino que aqueles dias tenham acabado há bastante tempo."

    silas "Infelizmente, sim."


    # COZINHA

    hide silas normal

    scene expression "images/backgrounds/cozinha nv 1_resultado.webp" with dissolve

    show silas normal at npc_dialogo_direita
    with dissolve

    silas "Aqui fica a cozinha."

    alaric "Os armários estão praticamente vazios."

    silas "Temos poucos suprimentos. Preciso administrá-los cuidadosamente."

    alaric "Uma mansão deste tamanho não deveria estar passando por isso."

    silas "Concordo, senhor."


    # FORJA

    hide silas normal

    scene expression "images/backgrounds/ferreiro/ferreiro_nivel_1_abandonado_resultado.webp" with dissolve

    show silas normal at npc_dialogo_direita
    with dissolve

    silas "Esta é a antiga forja da família."

    alaric "Uma forja particular?"

    silas "Sim. Aqui eram fabricadas armas e armaduras."

    alaric "As ferramentas ainda parecem aproveitáveis."

    silas "Talvez seja possível restaurar a oficina."

    alaric "Seria útil. Não pretendo depender de equipamentos de segunda mão."


    # LABORATÓRIO DE ALQUIMIA

    hide silas normal

    scene expression "images/backgrounds/alquimia/alquimia_01_abandonada_resultado.webp" with dissolve

    show silas normal at npc_dialogo_direita
    with dissolve

    silas "E este é o laboratório de alquimia."

    alaric "Frascos, equipamentos, livros de receitas..."

    alaric "Parece que ninguém trabalha aqui há anos."

    silas "O antigo alquimista deixou a propriedade há bastante tempo."

    alaric "Se conseguirmos recuperar o laboratório, poderemos produzir nossas próprias poções."

    silas "Seria uma grande vantagem, senhor."


    # ARMAZÉM

    hide silas normal

    scene expression "images/backgrounds/warehouse/armazem_nivel_1_abandonado_resultado.webp" with dissolve

    show silas normal at npc_dialogo_direita
    with dissolve

    silas "Este é o armazém."

    alaric "Mais um espaço praticamente vazio."

    silas "Antigamente guardávamos alimentos, minérios, ingredientes e mercadorias."

    alaric "Pelo menos temos espaço para armazenar recursos quando a produção voltar a funcionar."


    # ESCRITÓRIO

    hide silas normal

    scene expression "images/backgrounds/office/escritorio_nivel_1_abandonado_resultado.webp" with dissolve

    show silas normal at npc_dialogo_direita
    with dissolve

    silas "Este era o escritório particular de seu tio."

    alaric "Livros de contabilidade, documentos e contratos..."

    alaric "Ele parecia ter muitos negócios."

    silas "Sim, senhor. Alguns foram bastante importantes para a família."

    alaric "E estes documentos espalhados?"

    silas "São registros que ainda precisam ser organizados."

    alaric "Há alguma coisa que eu deva saber?"

    silas "Existem assuntos financeiros pendentes."

    silas "Mas creio que será melhor conversarmos sobre isso depois que o senhor descansar."

    alaric "Assuntos financeiros?"

    alaric "Muito bem. Depois examinarei esses documentos com calma."


    # QUARTO DE HÓSPEDES

    hide silas normal

    scene expression "images/backgrounds/hospede/quarto_de_hospedes_nivel_1_abandonado_resultado.webp" with dissolve

    show silas normal at npc_dialogo_direita
    with dissolve

    silas "Este é o quarto de hóspedes."

    alaric "Parece que não recebe ninguém há muito tempo."

    silas "Precisaremos reformá-lo antes de receber visitantes novamente."

    alaric "Coloque na lista de prioridades."


    # MASTER ROOM

    hide silas normal

    scene expression "images/backgrounds/master/master_room nv 1_resultado.webp" with fade

    show silas normal at npc_dialogo_direita
    with dissolve

    silas "Finalmente, senhor, estes são seus aposentos."

    alaric "O quarto principal..."

    alaric "Pelo menos parece estar em condições melhores que os outros."

    silas "Limpei e preparei o ambiente antes de sua chegada."

    alaric "Agradeço, Silas."

    silas "Há muito trabalho pela frente, senhor."

    alaric "Disso eu não tenho dúvidas."

    alaric "Mas a mansão ainda pode ser recuperada."

    silas "Fico feliz em ouvi-lo dizer isso."

    alaric "Por hoje, preciso descansar."

    silas "Naturalmente, senhor."

    silas "Desejo-lhe uma boa noite."

    hide silas normal with dissolve

    narrador "Silas deixou o quarto, fechando cuidadosamente a porta."

    alaric "Uma propriedade enorme, completamente abandonada..."

    alaric "Meu tio deixou mais problemas do que respostas."

    alaric "Amanhã começarei a descobrir como reconstruir este lugar."

    narrador "Exausto da viagem, Alaric finalmente adormeceu."

    scene black with fade

    narrador "Na manhã seguinte..."

    jump intro_parte3


# ==========================================
# INTRODUÇÃO — PARTE 3: A DÍVIDA
# ==========================================

label intro_parte3:

    # PRIMEIRA MANHÃ NA MANSÃO

    scene expression "images/backgrounds/master/master_room nv 1_resultado.webp" with fade

    narrador "A luz da manhã atravessava as janelas do quarto principal."

    narrador "Alaric despertou lentamente após sua primeira noite na Mansão Valerius."

    alaric "Já amanheceu..."

    alaric "Uma mansão inteira para reconstruir."

    alaric "Meu tio realmente deixou muito trabalho para mim."

    narrador "Enquanto Alaric organizava seus pensamentos, alguém bateu à porta."

    silas "Senhor Alaric? Está acordado?"

    alaric "Sim, Silas. Pode entrar."

    show silas normal at npc_dialogo_direita
    with dissolve

    silas "Bom dia, senhor. Espero que tenha descansado bem."

    alaric "O suficiente. Ainda estou tentando me acostumar com este lugar."

    silas "Compreendo, senhor."

    silas "Desculpe incomodá-lo tão cedo, mas temos uma visitante."

    alaric "Uma visitante?"

    silas "Sim. Uma mulher chamada Kaela Thul."

    silas "Ela afirma representar uma organização financeira."

    alaric "Uma organização financeira?"

    alaric "Mal cheguei e já tenho alguém procurando por mim?"

    silas "Ela disse que o assunto é urgente."

    alaric "Todos parecem ter assuntos urgentes comigo ultimamente."

    silas "Receio que esta visita seja importante."

    alaric "Muito bem. Onde ela está?"

    silas "Aguardando no salão principal."

    alaric "Diga que estou indo."

    silas "Como desejar, senhor."

    hide silas normal with dissolve


    # HALL PRINCIPAL — ENCONTRO COM KAELA

    scene expression "images/backgrounds/hall/salao_principal_nivel_1_abandonado_resultado.webp" with fade

    narrador "Poucos minutos depois, Alaric desceu até o salão principal."

    narrador "Uma mulher desconhecida aguardava perto da antiga escadaria."

    narrador "Ela observava a deterioração da mansão com uma expressão difícil de interpretar."

    show kaela normal at npc_dialogo_direita2
    with dissolve

    $ kaela_conhecida = True
    
    kaela "Alaric Valerius, presumo?"

    alaric "Sim. E você deve ser Kaela Thul."

    kaela "Exatamente."

    kaela "Representante do Sindicato da Moeda Sangrenta."

    alaric "Nunca ouvi falar dessa organização."

    kaela "Não me surpreende."

    kaela "Seu tio costumava manter certos negócios longe dos assuntos familiares."

    alaric "O que isso tem a ver comigo?"

    kaela "Tudo, senhor Valerius."

    kaela "Vim tratar das obrigações financeiras desta propriedade."

    alaric "Obrigações financeiras?"

    kaela "Parece que a governanta ainda não lhe explicou."

    alaric "Cheguei ontem. Não tive tempo nem de conhecer todos os problemas deste lugar."

    kaela "Então permita-me apresentar o maior deles."

    kaela "Seu tio realizou diversos empréstimos com nosso Sindicato."

    kaela "Parte do dinheiro foi utilizada em investimentos que fracassaram."

    kaela "Outros empréstimos foram realizados para cobrir dívidas anteriores."

    alaric "E suponho que nada disso tenha terminado bem."

    kaela "Uma observação bastante precisa."

    alaric "Quanto ele devia?"

    kaela "Um milhão de moedas de ouro."

    alaric "..."

    alaric "Um milhão?!"

    kaela "1.000.000 de moedas de ouro, para ser exata."

    alaric "Isso é completamente absurdo!"

    alaric "Como alguém consegue acumular uma dívida desse tamanho?"

    kaela "Seu tio era um homem de grandes ambições."

    kaela "Infelizmente, suas habilidades financeiras não acompanhavam seus planos."

    alaric "E agora vocês esperam que eu pague tudo isso?"

    kaela "A propriedade está vinculada às obrigações registradas pelo Sindicato."

    kaela "E o senhor assumiu sua administração."

    alaric "Então herdei uma mansão arruinada e uma dívida gigantesca."

    kaela "Receio que sim."

    alaric "Imagino que queira receber imediatamente."

    kaela "Se eu exigisse toda a quantia hoje, nossa conversa seria bastante curta."

    kaela "Não. O Sindicato permitirá pagamentos mensais."

    alaric "Explique."


    # REGRAS DA COBRANÇA

    kaela "Retornarei uma vez por mês para recolher o pagamento mínimo exigido."

    kaela "Esse valor será informado antes da data de cobrança."

    kaela "O senhor poderá pagar mais do que o mínimo, se tiver recursos."

    kaela "Qualquer pagamento adicional reduzirá sua dívida mais rapidamente."

    alaric "E se eu não conseguir pagar?"

    kaela "Nesse caso, sua dívida receberá juros."

    kaela "Além disso, atrasos sucessivos poderão aumentar o pagamento mínimo dos meses seguintes."

    alaric "Ou seja, quanto mais tempo eu atrasar, pior será minha situação."

    kaela "Exatamente."

    alaric "Existe um prazo para pagar tudo?"

    kaela "Não estabelecemos uma data final para a quitação integral."

    kaela "Entretanto, a obrigação mensal continuará existindo enquanto houver dívida."

    alaric "E se eu decidir ignorar o Sindicato?"

    kaela "Não recomendaria essa decisão."

    kaela "Nossos superiores não costumam demonstrar muita paciência com devedores."

    alaric "Isso foi uma ameaça?"

    kaela "Considere um conselho profissional."

    narrador "Kaela retirou alguns documentos de sua pasta."

    kaela "Estes são os registros financeiros da propriedade."

    kaela "Acredito que encontrará informações úteis no antigo escritório de seu tio."

    alaric "Silas mencionou alguns documentos ontem."

    kaela "Então sugiro examiná-los com atenção."

    kaela "Se pretende recuperar a mansão, precisará de uma fonte de renda."

    alaric "E suponho que você não tenha nenhuma sugestão."

    kaela "Na verdade, tenho."

    kaela "Esta propriedade possui instalações que poderiam voltar a produzir mercadorias."

    kaela "A antiga família Valerius já foi conhecida por seus negócios."

    kaela "Talvez o senhor consiga reconstruir parte daquela atividade."

    alaric "Você parece conhecer bastante esta propriedade."

    kaela "Meu trabalho exige que eu conheça os investimentos de nossos devedores."


    # DESPEDIDA DE KAELA

    kaela "Por enquanto, isso é tudo."

    alaric "E quando voltará?"

    kaela "Daqui a um mês."

    kaela "Espero encontrar algum progresso quando retornar."

    alaric "Não posso prometer nada."

    kaela "Não preciso de promessas, senhor Valerius."

    kaela "Preciso de pagamentos."

    narrador "Kaela recolheu seus documentos e caminhou em direção à saída."

    kaela "Até o próximo mês."

    hide kaela normal with dissolve

    narrador "A cobradora deixou a propriedade."


    # ALARIC E SILAS — APÓS A VISITA

    show silas normal at npc_dialogo_direita
    with dissolve

    silas "Senhor Alaric..."

    alaric "Silas."

    alaric "Você sabia dessa dívida?"

    silas "Sabia que existiam problemas financeiros."

    silas "Mas nunca tive acesso completo aos contratos de seu tio."

    alaric "Um milhão de moedas de ouro..."

    alaric "Como vamos conseguir pagar uma quantia dessas?"

    silas "A mansão ainda possui instalações que podem ser recuperadas."

    silas "Talvez possamos reativar a produção e estabelecer novos negócios."

    alaric "Precisaremos de materiais, trabalhadores e dinheiro."

    silas "Sim, senhor."

    alaric "E, pelo que vi ontem, praticamente não temos nada disso."

    silas "Mas temos a propriedade."

    silas "E agora temos alguém disposto a administrá-la."

    narrador "Alaric observou o salão deteriorado por alguns instantes."

    alaric "Muito bem."

    alaric "Primeiro precisamos organizar as finanças."

    alaric "Depois veremos quais instalações podem voltar a funcionar."

    silas "Por onde deseja começar, senhor?"

    alaric "Pelo escritório."

    alaric "Quero descobrir exatamente o que meu tio deixou para trás."

    silas "Como desejar."


    # ENCERRAMENTO DA INTRODUÇÃO

    hide silas normal with dissolve

    # O DIÁRIO DO ANTIGO SENHOR VALERIUS

    scene expression "images/backgrounds/office/escritorio_nivel_1_abandonado_resultado.webp" with fade

    narrador "Alaric entrou no antigo escritório de seu tio."

    narrador "O ambiente estava coberto de poeira. Livros de contabilidade, contratos e documentos ocupavam quase todas as prateleiras."

    alaric "Muito bem, tio..."

    alaric "Vamos descobrir o que você estava fazendo com tanto dinheiro."

    narrador "Enquanto examinava a escrivaninha, Alaric encontrou um pequeno diário de couro escuro."

    narrador "Na capa, havia o brasão da família Valerius."

    alaric "Um diário?"

    narrador "Alaric abriu o livro cuidadosamente."

    narrador "As primeiras páginas continham registros financeiros e observações sobre os negócios da família."

    alaric "Parece que meu tio mantinha um registro pessoal de suas atividades."

    narrador "Entre dezenas de anotações, dois negócios apareciam constantemente."


    # PRIMEIRO NEGÓCIO — PRODUÇÃO DE BEBIDAS

    alaric "Primeiro... produção de bebidas."

    narrador "O diário descrevia uma antiga operação de fabricação e comercialização de bebidas."

    narrador "Vinhos, cervejas, licores e outras receitas eram produzidos nas instalações da propriedade."

    narrador "Comerciantes compravam os produtos e os distribuíam por diferentes regiões de Aethelgard."

    alaric "Então a mansão já teve uma produção própria..."

    narrador "Segundo as anotações, esse negócio havia sido uma das principais fontes de renda da família."

    narrador "Os lucros permitiam manter os funcionários, realizar reformas e financiar novas atividades."

    alaric "Isso explica por que temos tantas instalações abandonadas."

    alaric "Se conseguirmos recuperar a produção, talvez seja possível reconstruir uma fonte de renda."


    # SEGUNDO NEGÓCIO — COMÉRCIO DE PESSOAS ESCRAVIZADAS

    narrador "Alaric virou algumas páginas."

    narrador "O título seguinte chamou imediatamente sua atenção."

    alaric "Comércio de escravos...?"

    narrador "Seu tio também participava de um mercado de pessoas escravizadas, negociadas como propriedades por comerciantes de diferentes regiões."

    narrador "Os registros descreviam aquisições, treinamento para serviços específicos e revendas por preços superiores aos valores pagos originalmente."

    alaric "Ele comprava pessoas, treinava suas habilidades e depois as vendia..."

    alaric "E, aparentemente, não se importava com quem fosse o comprador."

    narrador "O diário continha nomes de compradores, contratos antigos e valores recebidos."

    narrador "Algumas páginas também mencionavam pessoas que haviam permanecido trabalhando na propriedade."

    alaric "Esse negócio parece ter movimentado uma quantidade enorme de dinheiro."

    narrador "Entretanto, as anotações mais recentes revelavam uma situação preocupante."


    # A QUEDA FINANCEIRA DA FAMÍLIA

    narrador "Com o passar dos anos, a produção de bebidas havia diminuído."

    narrador "Os gastos com manutenção aumentaram, contratos comerciais foram perdidos e vários investimentos fracassaram."

    narrador "O segundo negócio também havia enfrentado perdas, disputas comerciais e conflitos com organizações rivais."

    alaric "Então ele começou a perder dinheiro nos dois lados..."

    narrador "Em vez de reduzir suas operações, o antigo senhor Valerius recorreu a empréstimos."

    narrador "Cada novo empréstimo parecia destinado a cobrir as perdas do anterior."

    narrador "Nas últimas páginas, o nome do Sindicato da Moeda Sangrenta aparecia repetidamente."

    alaric "Então foi assim que tudo começou."

    alaric "Ele tentou sustentar negócios cada vez mais caros usando dinheiro emprestado."

    narrador "Uma última anotação estava escrita com a tinta já desbotada."

    narrador "\"Se ao menos uma das antigas atividades voltar a prosperar, talvez a família ainda consiga recuperar sua posição.\""

    alaric "Você apostou tudo na recuperação da fortuna..."

    alaric "E deixou as consequências para quem viesse depois."


    # DECISÃO DE ALARIC

    
    # ==========================================
    # A PRIMEIRA DECISÃO DE ALARIC
    # ==========================================

    narrador "Alaric fechou o diário de seu tio."

    alaric "Dois negócios que um dia renderam fortunas..."

    alaric "E agora não passam de lembranças."

    narrador "Ao guardar o diário, Alaric percebeu uma pequena chave escondida entre suas páginas."

    alaric "Uma chave?"

    narrador "Após examinar a escrivaninha, encontrou uma gaveta com uma fechadura antiga."

    narrador "A chave se encaixou perfeitamente."

    narrador "Dentro havia uma bolsa pesada, vários documentos e um pequeno registro financeiro."

    alaric "O que temos aqui?"

    narrador "Alaric abriu a bolsa e encontrou uma quantidade considerável de moedas de ouro."

    $ ouro = 10000

    narrador "10.000 moedas de ouro!"

    alaric "Finalmente uma boa notícia."

    alaric "Parece que meu tio não perdeu absolutamente tudo."

    narrador "O registro indicava que aquela quantia havia sido reservada para reativar uma das antigas operações comerciais."

    alaric "Uma reserva de emergência..."

    alaric "Interessante."

    narrador "Entretanto, o dinheiro não seria suficiente para restaurar os dois negócios."

    alaric "Tenho dinheiro para começar, mas precisarei escolher."

    alaric "Primeiro recupero uma fonte de renda."

    alaric "Depois, quando os lucros começarem a aparecer, poderei investir no segundo negócio."

    narrador "Alaric observou novamente as anotações do diário."

    alaric "Dinheiro, influência, poder..."

    alaric "Com riqueza suficiente, não precisarei aceitar ordens de ninguém."

    alaric "E pretendo aproveitar todos os prazeres que essa fortuna puder proporcionar."

    alaric "Muito bem. Qual negócio devo reativar primeiro?"

    # ESCOLHA DO JOGADOR

    menu:

        "Reativar a produção de bebidas":

            $ ouro -= 10000
            $ negocio_bebidas_ativo = True
            $ trabalhadores_iniciar_semana_md(dia_atual)
            $ primeiro_negocio = "bebidas"

            alaric "Começarei pela produção de bebidas."

            alaric "Os antigos comerciantes já conhecem o nome Valerius."

            alaric "Se conseguirmos recuperar as receitas e as instalações, teremos mercadorias para vender."

            narrador "Alaric separou o dinheiro necessário para reativar a produção."

            narrador "A antiga operação de bebidas foi escolhida como primeiro investimento."


        "Reativar o antigo comércio de escravos":

            $ ouro -= 10000
            $ subsolo_ativar_negocio_md()
            $ primeiro_negocio = "escravos"

            alaric "Meu tio construiu parte de sua fortuna nesse mercado."

            alaric "Os registros ainda contêm contatos, contratos e informações sobre as organizações envolvidas."

            alaric "Talvez seja possível recuperar essa operação."

            narrador "Alaric separou os recursos necessários para reabrir o antigo estabelecimento comercial."

            narrador "A decisão também o colocaria novamente em contato com um mercado marcado por exploração, rivalidades e disputas de poder."


    # APÓS A ESCOLHA

    narrador "A escolha estava feita."

    alaric "Este será apenas o primeiro investimento."

    alaric "Quando tiver dinheiro suficiente, poderei recuperar o outro negócio."

    alaric "Mas antes preciso fazer esta propriedade voltar a produzir riqueza."

    narrador "Alaric guardou o diário na escrivaninha."

    alaric "Muito bem, tio."

    alaric "Vamos descobrir se consigo administrar melhor esta fortuna do que você."

    scene black with fade

    narrador "Uma nova vida começa na Mansão Valerius."

    jump inicio_sandbox


# ==========================================
# MEDIEVAL DOMINION - INÍCIO DO SANDBOX
# ==========================================

label inicio_sandbox:

    $ divida_inicializar_md()

    # Saldo inicial para recuperar a mansao.
    $ conceder_verba_reformas()

    $ hud_desbloqueada = True

    scene expression "images/backgrounds/hall/salao_principal_nivel_1_abandonado_resultado.webp" with fade

    narrador "Mansão Valerius — Primeiro dia."

    show silas normal at npc_dialogo_direita
    with dissolve

    silas "Senhor Alaric, estamos prontos para começar."

    if primeiro_negocio == "bebidas":

        silas "Prepararei as instalações para retomarmos a produção de bebidas."

    elif primeiro_negocio == "escravos":

        silas "Organizarei os registros e as instalações do antigo estabelecimento comercial."

    silas "Ainda temos muitos problemas para resolver."

    alaric "Eu sei, Silas."

    alaric "Mas agora esta propriedade está sob meu comando."

    alaric "Vamos começar."

    hide silas normal with dissolve

    jump menu_mansao


# ==========================================
# NAVEGACAO VISUAL DA MANSAO (SANDBOX)
# ==========================================

# Tela passiva: o call screen suspende o script enquanto o jogador
# interage com a HUD persistente e os menus de NPCs. Nao possui
# Return(), timer nem botoes: nao pode encerrar a espera sozinho.
screen md_mansao_aguardar_exploracao_md():
    zorder -100
    modal False
    null width 1 height 1


label menu_mansao:

    $ renpy.retain_after_load()

    # Cenario na master (continua visivel com H) e exploracao na
    # camada screens. Ambos persistem durante os menus da cidade.
    show screen cenario_personagens_h_md(comodo=comodo_atual) onlayer master
    show screen exploracao_salao

    # Sem while/pause: Ren'Py espera por uma interacao de tela.
    # Ao contrario de uma pausa, um clique fora dos menus nao
    # avanca o script nem cai na label visitar_escritorio.
    call screen md_mansao_aguardar_exploracao_md

    # Protecao: se alguma tela externa usar Return() por engano,
    # reabre a exploracao em vez de continuar para visitar_escritorio.
    jump menu_mansao


label visitar_escritorio:

    # Legacy save return point. Actual navigation is handled by
    # trocar_comodo_10min; never overwrite the loaded location here.
    $ renpy.retain_after_load()

    jump menu_mansao



# ==========================================
# INTERAÇÃO COM SILAS KAEDE
# ==========================================

label conversar_silas:

    show silas normal at npc_dialogo_direita
    with dissolve

    silas "Precisa de alguma coisa, senhor Alaric?"

    jump menu_interacao_silas


label menu_interacao_silas:

    menu:
        "Conversar":

            alaric "Gostaria de conhecer você melhor, Silas."
            silas "Naturalmente, senhor."
            silas "Trabalho nesta propriedade há alguns anos."
            silas "Mesmo durante os momentos difíceis, nunca abandonei a mansão."
            alaric "Sua dedicação é admirável."
            silas "Agradeço, senhor."

            $ pontos, novos_coracoes = ganhar_afinidade_silas(md_bonus_conversa_salao_md("silas", 2))
            $ pontos_confianca = min(1, 100 - silas_confianca)
            $ silas_confianca += pontos_confianca

            if pontos > 0:
                $ renpy.notify("Silas: Afinidade +{}".format(pontos))
                pause 1.5
            if pontos_confianca > 0:
                $ renpy.notify("Silas: Confiança +{}".format(pontos_confianca))
                pause 1.5
            if novos_coracoes > 0:
                $ renpy.notify("Silas: +{} coração!".format(novos_coracoes))
                pause 2.0

            jump menu_interacao_silas

        "Presentear":

            alaric "Gostaria de lhe oferecer alguma coisa."
            silas "É muita gentileza sua, senhor."
            narrador "O sistema de presentes ainda não está disponível."
            jump menu_interacao_silas

        "Flertar":

            if silas_confianca >= 30:
                alaric "Sabe, Silas, você é uma mulher bastante interessante e sexy."
                silas "Não esperava ouvir isso de você, senhor."
                alaric "Eu costumo dizer o que penso."
                silas "Você está ficando cada vez mais ousado, senhor Alaric."
                silas "Percebo que terei de me acostumar com isso."

                $ pontos, novos_coracoes = ganhar_afinidade_silas(5)
                if pontos > 0:
                    $ renpy.notify("Silas: Afinidade +{}".format(pontos))
                    pause 1.5
                if novos_coracoes > 0:
                    $ renpy.notify("Silas: +{} coração!".format(novos_coracoes))
                    pause 2.0
            else:
                silas "Acho que ainda precisamos nos conhecer melhor."

            jump menu_interacao_silas

        "Pedir ajuda":

            alaric "Silas, precisamos conversar sobre os negócios."
            if primeiro_negocio == "bebidas":
                silas "Nossa prioridade é recuperar a produção de bebidas."
                silas "Precisaremos organizar os ingredientes e as instalações."
            elif primeiro_negocio == "escravos":
                silas "Precisaremos examinar os contratos e os registros do antigo estabelecimento."
                silas "Também será necessário verificar a situação das pessoas que permaneceram vinculadas à propriedade."
            alaric "Entendido."
            jump menu_interacao_silas

        "Status dos personagens":
            call screen status_personagens
            jump menu_interacao_silas

        "Voltar":
            hide silas normal with dissolve
            jump menu_mansao


# Compatibilidade com a antiga opção de status.
label status_silas:
    call screen status_personagens
    jump menu_interacao_silas


label consultar_financas:

    scene expression "images/backgrounds/office/escritorio_nivel_1_abandonado_resultado.webp" with fade

    narrador "Ouro disponível: [ouro] moedas."

    narrador "Dívida com o Sindicato: 1.000.000 de moedas de ouro."

    if primeiro_negocio == "bebidas":

        narrador "Primeiro investimento: Produção de Bebidas."

    elif primeiro_negocio == "escravos":

        narrador "Primeiro investimento: Antigo Comércio de Escravos."

    jump menu_mansao


# ==========================================
# TELA DE STATUS — reutilizável para NPCs
# ==========================================
screen status_personagens(via_hud=False):

    modal True
    zorder 100
    default indice_npc = 0

    # Índices das personagens já conhecidas
    $ disponiveis = []

    if silas_conhecida:
        $ disponiveis.append(0)

    if kaela_conhecida:
        $ disponiveis.append(1)

    if freya_conhecida:
        $ disponiveis.append(2)

    if mira_conhecida:
        $ disponiveis.append(3)

    if lyra_conhecida:
        $ disponiveis.append(4)

    # Inclui automaticamente as mulheres conhecidas de outros cenarios.
    $ disponiveis.extend(md_relacionamentos_extras_md())

    $ npc_atual = disponiveis[indice_npc % len(disponiveis)] if disponiveis else -1
    $ nome = "Nenhuma personagem conhecida"
    $ afinidade = 0
    $ confianca = 0
    $ coracoes = 0
    $ descricao = "Converse com uma personagem para desbloquear seu perfil."

    add "images/ui/menu/status_personagens.png" xysize (1920, 1080)

    if npc_atual == 0:
        $ nome = "Silas Kaede"
        $ afinidade = silas_afinidade
        $ confianca = silas_confianca
        $ coracoes = silas_coracoes
        $ descricao = "Governanta da Mansão Valerius. Leal, reservada e inteligente."

        # Retrato da Silas. A imagem fica restrita ao painel à esquerda.
        add Transform("images/npcs/Silas_normal.png", xysize=(455, 700), fit="contain") xpos 365 ypos 140

    elif npc_atual == 1:
        $ nome = "Kaela Thul"
        $ afinidade = kaela_afinidade
        $ confianca = kaela_confianca
        $ coracoes = kaela_coracoes
        $ descricao = "Representante do Sindicato da Moeda Sangrenta. Dados ainda não implementados."

        add "images/npcs/kaela_fullbody.png":
            xpos 350
            ypos 140
            xysize (700, 700)
            fit "contain"

    elif npc_atual == 2:
        $ nome = "Freya Ironheart"
        $ afinidade = freya_afinidade
        $ confianca = freya_confianca
        $ coracoes = freya_coracoes
        $ descricao = "Ferreira de Aethelgard. Forte, competitiva e determinada."

        add "images/npcs/freya_normal.png":
            xpos 365
            ypos 140
            xysize (455, 700)
            fit "contain"
            
    elif npc_atual == 3:
        $ nome = "Mira"
        $ afinidade = mira_afinidade
        $ confianca = mira_confianca
        $ coracoes = mira_coracoes
        $ descricao = "Personagem de Aethelgard. Perfil em desenvolvimento."

        add "images/npcs/mira_normal.png":
            xpos 365
            ypos 140
            xysize (455, 700)
            fit "contain" 

    elif npc_atual == 4:
        $ nome = "Lyra"
        $ afinidade = lyra_afinidade
        $ confianca = lyra_confianca
        $ coracoes = lyra_coracoes
        $ descricao = "Personagem de Aethelgard. Perfil em desenvolvimento."

        add "images/npcs/lyra_normal.png":
            xpos 365
            ypos 140
            xysize (455, 700)
            fit "contain"

    elif isinstance(npc_atual, str):
        $ perfil_extra = md_relacionamentos_perfil_extra_md(npc_atual)
        if perfil_extra:
            $ nome = perfil_extra["nome"]
            $ afinidade = perfil_extra["afinidade"]
            $ confianca = perfil_extra["confianca"]
            $ coracoes = perfil_extra["coracoes"]
            $ descricao = perfil_extra["descricao"]
            if perfil_extra["imagem"]:
                add Transform(perfil_extra["imagem"], xysize=(455, 700), fit="contain"):
                    xpos 365
                    ypos 140

    # Placa superior do personagem.
    text __(nome):
        xalign 0.685
        ypos 113
        xsize 660
        text_align 0.5
        size 43
        color "#dfd497"
    

    # Os cinco corações vazios já fazem parte do fundo.
    # Os conquistados recebem corações vermelhos sobrepostos.
    for i in range(coracoes):
        add Transform(
            "images/ui/hud/coracao.png",
            xysize=(155, 155),
            fit="contain"
        ):
            xpos (1105 + i * 116)
            ypos 302

            xanchor 0.5
            yanchor 0.5

    # Oculta apenas os números ilustrados na arte de fundo.
    add Solid("#29130F") xpos 1120 ypos 397 xysize (173, 60)
    add Solid("#29130F") xpos 1510 ypos 397 xysize (173, 60)

    text "[afinidade]/100":
        xpos 1120
        ypos 405
        xsize 173
        text_align 0.5
        size 35
        color "#F4D9A0"

    text "[confianca]/100":
        xpos 1510
        ypos 405
        xsize 173
        text_align 0.5
        size 35
        color "#F4D9A0"

    text __(descricao):
        xpos 950
        ypos 605
        xsize 740
        size 30
        color "#EAD7BC"

    # As áreas clicáveis coincidem com as setas desenhadas no fundo.
    button:
        xpos 260
        ypos 388
        xysize (95, 145)
        background None
        action SetScreenVariable("indice_npc", (indice_npc - 1) % max(1, len(disponiveis)))

    # SETA ESQUERDA
    button:
        xpos 260
        ypos 388
        xysize (95, 145)
        background None
        action SetScreenVariable("indice_npc", (indice_npc - 1) % max(1, len(disponiveis)))

    # SETA DIREITA
    button:
        xpos 830
        ypos 388
        xysize (95, 145)
        background None
        action SetScreenVariable("indice_npc", (indice_npc + 1) % max(1, len(disponiveis)))

    # BOTÃO VOLTAR
    textbutton "Voltar":
        xpos 1660
        ypos 950
        xsize 170
        ysize 65

        text_size 34
        text_color "#F4D9A0"
        background Solid("#29130F")
        hover_background Solid("#684022")

        action If(
            via_hud,
            Hide("status_personagens"),
            Return()
        )    