# -*- coding: utf-8 -*-
# Eventos romanticos: cinco cenas dialogadas por personagem.
# Parte 1: Silas, Sasha, Thokash e Laura.

# Cenas de coração com mídias exclusivas. Cada parte aponta para um par
# de imagens e tem falas próprias para a pose inicial e para a final.
define MD_EVENTOS_CORACOES_POSES_MD = {
    ("silas", 3): (
        (
            ("images/cenas/narrativas/quarto_silas_3.png", (
                ("Silas", "Entra, Alaric. Encontrei uma coisa enquanto arrumava meu quarto.", "Come in, Alaric. I found something while tidying my room."),
                ("Alaric", "Espero que não seja mais uma lista de reparos.", "I hope it isn't another list of repairs."),
            )),
            ("images/cenas/narrativas/quarto_silas_3-1.png", (
                ("Silas", "É um bilhete de quando você chegou. Perguntava se eu tinha conseguido descansar.", "It's a note from when you arrived. You asked if I'd managed to get some rest."),
                ("Alaric", "Você guardou aquilo? Eu nem sabia se já podia chamá-la pelo nome.", "You kept it? I wasn't even sure if I could call you by your first name yet."),
            )),
            ("images/cenas/narrativas/quarto_silas_3-2.png", (
                ("Silas", "Foi a primeira vez em muito tempo que alguém me perguntou isso.", "It was the first time in a long while anyone had asked me that."),
                ("Alaric", "E hoje? Conseguiu descansar?", "And today? Did you get some rest?"),
            )),
            ("images/cenas/narrativas/quarto_silas_3-3.png", (
                ("Silas", "Consegui. E agora, se você puder ficar, quero lhe mostrar os outros bilhetes.", "I did. And if you can stay, I'd like to show you the other notes."),
            )),
        ),
        (
            (None, (
                ("Alaric", "Quantos bilhetes você guardou?", "How many notes did you keep?"),
                ("Silas", "Os que me fizeram sorrir. Quer ver o seu favorito?", "The ones that made me smile. Want to see your favorite?"),
                ("Alaric", "Como sabe qual é o meu favorito?", "How do you know which one is my favorite?"),
                ("Silas", "Porque você voltou para perguntar se eu vinha tomar chá. Duas vezes.", "Because you came back to ask whether I was joining you for tea. Twice."),
            ), (
                ("Alaric", "Eu queria ver você, não o chá.", "I wanted to see you, not have tea."),
                ("Silas", "Eu sabia. Foi por isso que aceitei.", "I knew. That's why I came."),
                ("Silas", "Fique até a vela apagar. Amanhã a gente lê os outros.", "Stay until the candle burns out. We can read the others tomorrow."),
            )),
        ),
    ),
    ("silas", 4): (
        (
            ("images/cenas/narrativas/banho_silas_4.png", (
                ("Alaric", "O trovão fez tremer as janelas. Você quer que eu feche a veneziana?", "The thunder shook the windows. Would you like me to close the shutter?"),
                ("Silas", "Deixe uma fresta. Gosto de ouvir a chuva quando tenho companhia.", "Leave it open a little. I like listening to the rain when I have company."),
            )),
        ),
        (
            (None, (
                ("Silas", "Antes, eu passava noites assim andando pela casa para conferir as portas.", "I used to spend nights like this walking around the manor to check the doors."),
                ("Alaric", "Eu as conferi antes de vir. Agora podemos ficar aqui.", "I checked them before I came. We can stay here now."),
                ("Silas", "É bom poder dividir essas pequenas preocupações com alguém.", "It's good to have someone to share those little worries with."),
                ("Alaric", "Posso segurar sua mão até a tempestade passar?", "May I hold your hand until the storm passes?"),
                ("Silas", "Pode. Mesmo depois que passar.", "You may. Even after it passes."),
            ), (
                ("Alaric", "A chuva está ficando mais fraca.", "The rain is letting up."),
                ("Silas", "Dá para ouvir a água pingando do telhado novo.", "You can hear the water dripping from the new roof."),
                ("Alaric", "Quer que eu fique mais um pouco?", "Would you like me to stay a little longer?"),
                ("Silas", "Quero. A veneziana pode esperar.", "I would. The shutter can wait."),
            )),
        ),
    ),
    ("silas", 5): (
        (
            ("images/cenas/narrativas/quarto_final_5.png", (
                ("Silas", "Deixei a última tarefa para amanhã. Esta noite é nossa, se você quiser.", "I left the last task for tomorrow. Tonight is ours, if you want it."),
                ("Alaric", "Quero, Silas. O que tinha em mente?", "I do, Silas. What did you have in mind?"),
            )),
        ),
        (
            (1, (
                ("Silas", "Quando você chegou, eu esperava que fosse embora assim que visse o estado da mansão.", "When you arrived, I expected you to leave as soon as you saw the state of the manor."),
                ("Alaric", "Pensei nisso uma vez. Na manhã seguinte, você já tinha posto duas xícaras na mesa.", "I thought about it once. The next morning, you'd already set two cups on the table."),
                ("Silas", "Eu também pensei em partir. Ainda bem que esperei pelo chá.", "I thought about leaving too. I'm glad I stayed for tea."),
                ("Alaric", "Posso chegar mais perto?", "May I come closer?"),
            ), (
                ("Silas", "Pode. Eu queria ouvir você dizer meu nome mais uma vez.", "You may. I wanted to hear you say my name once more."),
                ("Alaric", "Silas. Amanhã, eu ponho as duas xícaras na mesa.", "Silas. Tomorrow, I'll be the one to set out the two cups."),
                ("Silas", "A minha com mel. Você sempre esquece.", "Mine with honey. You always forget."),
            )),
            (2, (
                ("Alaric", "Você ainda pensa em como seria se tivesse ido embora?", "Do you ever think about what would have happened if you'd left?"),
                ("Silas", "Às vezes. Eu teria encontrado outro trabalho, talvez outra cidade.", "Sometimes. I'd have found another job, perhaps another town."),
                ("Silas", "O que eu queria mesmo era poder escolher onde ficar. Hoje eu escolho ficar aqui.", "What I really wanted was to choose where to stay. Today I choose to stay here."),
                ("Alaric", "Fico feliz que tenha me contado. O que posso fazer para que a casa seja sua também?", "I'm glad you told me. What can I do to make this home yours, too?"),
            ), (
                ("Silas", "Comece reservando uma manhã para nós no jardim. Quero plantar alecrim perto da janela.", "Start by setting aside a morning for us in the garden. I want to plant rosemary by the window."),
                ("Alaric", "Vou guardar a pá e as luvas para o primeiro dia de sol.", "I'll set aside the spade and gloves for the first sunny day."),
                ("Silas", "E hoje, fique perto de mim mais um pouco.", "And tonight, stay close to me a little longer."),
            )),
            (3, (
                ("Silas", "Já está quase amanhecendo. Feche os olhos um instante.", "It's almost dawn. Close your eyes for a moment."),
                ("Alaric", "Estou esperando.", "I'm waiting."),
                ("Silas", "Quero que você lembre desta noite quando o trabalho voltar a tomar conta do dia.", "I want you to remember tonight when work starts taking over your days again."),
                ("Alaric", "Vou lembrar. E, quando eu me perder nas tarefas, pode me chamar para o chá.", "I will. And when I get lost in my work, you can call me away for tea."),
            ), (
                ("Silas", "Então abra os olhos. Quero ver a luz chegar com você.", "Then open your eyes. I want to watch the light come in with you."),
                ("Alaric", "Bom dia, Silas.", "Good morning, Silas."),
                ("Silas", "Bom dia, Alaric. Ainda pode ficar mais um pouco.", "Good morning, Alaric. You can still stay a little longer."),
            )),
        ),
    ),
}

init 2 python:
    MD_EVENTOS_CORACOES_MD = {
        "silas": [
            [
                "Os livros da mansão",
                [
                    [
                        "Silas",
                        "Senhor Alaric, encontrei divergências nos registros de despesas do antigo administrador."
                    ],
                    [
                        "Alaric",
                        "Então vamos conferir cada conta juntos. Não quero que você carregue essa responsabilidade sozinha."
                    ],
                    [
                        "Silas",
                        "Agradeço, senhor. Meu receio era parecer incapaz de organizar os arquivos."
                    ],
                    [
                        "Alaric",
                        "Pelo contrário. Você percebeu o problema antes de qualquer outra pessoa."
                    ],
                    [
                        "Silas",
                        "Fico aliviada. Talvez possamos recuperar a credibilidade da casa com relatórios mensais."
                    ],
                    [
                        "Alaric",
                        "Faça isso. E inclua seu nome no trabalho; o mérito é seu."
                    ],
                    [
                        "Silas",
                        "Como desejar, senhor Alaric. Sua confiança significa muito para mim."
                    ]
                ]
            ],
            [
                "O peso das responsabilidades",
                [
                    [
                        "Silas",
                        "Peço desculpas pela demora, senhor. Passei a noite preparando as escalas dos trabalhadores."
                    ],
                    [
                        "Alaric",
                        "As escalas podem esperar até amanhã. Você também precisa descansar."
                    ],
                    [
                        "Silas",
                        "Receio que a mansão volte ao caos se eu afrouxar a vigilância."
                    ],
                    [
                        "Alaric",
                        "Não vou permitir isso. Vamos dividir as tarefas e treinar alguém para ajudá-la."
                    ],
                    [
                        "Silas",
                        "Não esperava que se preocupasse com meu descanso."
                    ],
                    [
                        "Alaric",
                        "Uma casa bem administrada começa pelas pessoas que a mantêm de pé."
                    ],
                    [
                        "Silas",
                        "Nesse caso... obrigada, Alaric. Posso chamá-lo assim quando estivermos a sós?"
                    ]
                ]
            ],
            [
                "Uma lembrança guardada",
                [
                    [
                        "Silas",
                        "Encontrei uma fotografia antiga da mansão. Eu era muito jovem quando comecei aqui."
                    ],
                    [
                        "Alaric",
                        "Você parece feliz nela. Por que a guardou escondida?"
                    ],
                    [
                        "Silas",
                        "Depois dos anos difíceis, olhar para o passado parecia uma forma de desistir do futuro."
                    ],
                    [
                        "Alaric",
                        "Ou uma forma de lembrar aquilo que vale a pena reconstruir."
                    ],
                    [
                        "Silas",
                        "Você sempre encontra uma maneira gentil de dizer essas coisas."
                    ],
                    [
                        "Alaric",
                        "Porque quero que esta casa volte a ser um lugar em que você possa sorrir."
                    ],
                    [
                        "Silas",
                        "Então... gostaria de colocar a fotografia na sala, ao lado de uma lembrança nossa."
                    ]
                ]
            ],
            [
                "A noite da tempestade",
                [
                    [
                        "Silas",
                        "A tempestade danificou o telhado da ala leste. Eu já preparei uma lista de reparos."
                    ],
                    [
                        "Alaric",
                        "Os reparos ficam por minha conta. Você está tremendo; venha se aquecer."
                    ],
                    [
                        "Silas",
                        "Não é frio. Tempestades me lembram a noite em que pensei que a mansão seria abandonada."
                    ],
                    [
                        "Alaric",
                        "Olhe para mim. Eu não vou deixar você enfrentar esse medo sozinha."
                    ],
                    [
                        "Silas",
                        "Quando fala assim, é difícil manter a compostura de uma governanta."
                    ],
                    [
                        "Alaric",
                        "Não precisa ser minha governanta a cada minuto."
                    ],
                    [
                        "Silas",
                        "Então me permita ficar aqui com você, Alaric. Sem títulos, só nós dois."
                    ]
                ]
            ],
            [
                "Além do dever",
                [
                    [
                        "Silas",
                        "Revisei os registros, paguei os fornecedores e organizei a agenda. Mas esqueci de uma coisa."
                    ],
                    [
                        "Alaric",
                        "O quê?"
                    ],
                    [
                        "Silas",
                        "De lhe dizer que já não fico ao seu lado apenas por dever."
                    ],
                    [
                        "Alaric",
                        "Eu também passei a esperar por nossas conversas, mais do que por qualquer relatório."
                    ],
                    [
                        "Silas",
                        "Passei tantos anos dizendo 'senhor' que tenho medo de falar o que realmente sinto."
                    ],
                    [
                        "Alaric",
                        "Diga no seu tempo. Vou ouvir até a última palavra."
                    ],
                    [
                        "Silas",
                        "Eu amo você, Alaric. Quero construir um lar ao seu lado, não apenas cuidar de uma mansão."
                    ],
                    [
                        "Alaric",
                        "E eu quero que nosso futuro seja uma escolha feita pelos dois."
                    ]
                ]
            ]
        ],
        "sasha": [
            [
                "Uma mesa reservada",
                [
                    [
                        "Sasha",
                        "Olha só quem ousou se aproximar. Espero que tenha algo mais interessante que coragem para oferecer."
                    ],
                    [
                        "Alaric",
                        "Trouxe uma pergunta: por que sempre observa a porta, mesmo quando está se divertindo?"
                    ],
                    [
                        "Sasha",
                        "Uma comandante que esquece as saídas acaba se tornando prêmio de caça."
                    ],
                    [
                        "Alaric",
                        "Então sente-se de frente para mim. Eu cuido da porta por alguns minutos."
                    ],
                    [
                        "Sasha",
                        "Hah! Um humano oferecendo proteção a mim? Você tem um charme perigosamente atrevido."
                    ],
                    [
                        "Alaric",
                        "Não é proteção. É a chance de você descansar sem perder a dignidade."
                    ],
                    [
                        "Sasha",
                        "Talvez eu aceite... mas só porque quero descobrir até onde vai essa sua ousadia."
                    ]
                ]
            ],
            [
                "O preço da liderança",
                [
                    [
                        "Sasha",
                        "Minha antiga tropa acha que ser a mais forte significa nunca duvidar de nada."
                    ],
                    [
                        "Alaric",
                        "E o que você acha?"
                    ],
                    [
                        "Sasha",
                        "Que a dúvida é um luxo que ninguém pode perceber em mim."
                    ],
                    [
                        "Alaric",
                        "Liderar também é escolher em quem confiar. Você não precisa fingir comigo."
                    ],
                    [
                        "Sasha",
                        "Cuidado, Alaric. Se continuar falando assim, vou pensar que pretende conquistar minha lealdade."
                    ],
                    [
                        "Alaric",
                        "Prefiro conquistar seu respeito. O resto só vale se você quiser."
                    ],
                    [
                        "Sasha",
                        "Que resposta provocadora... Pois bem, você ganhou uma segunda conversa."
                    ]
                ]
            ],
            [
                "O duelo de palavras",
                [
                    [
                        "Sasha",
                        "Tenho um desafio: diga uma ordem que eu tenha vontade de cumprir."
                    ],
                    [
                        "Alaric",
                        "Guarde sua espada por esta noite. Sua gente precisa da comandante inteira amanhã."
                    ],
                    [
                        "Sasha",
                        "Você não pediu que eu cedesse espaço. Pensou primeiro no bem do meu grupo."
                    ],
                    [
                        "Alaric",
                        "Ser forte não significa vencer sozinho todas as batalhas."
                    ],
                    [
                        "Sasha",
                        "Começo a entender por que outros seguem suas decisões."
                    ],
                    [
                        "Alaric",
                        "E eu começo a entender a mulher por trás desse sorriso de desafio."
                    ],
                    [
                        "Sasha",
                        "Não se anime demais, humano. Mas admito: quando você assume a liderança, eu gosto de observar."
                    ]
                ]
            ],
            [
                "A comandante e o coração",
                [
                    [
                        "Sasha",
                        "Um rival sugeriu que eu recusasse sua ajuda para não parecer subordinada a um humano."
                    ],
                    [
                        "Alaric",
                        "Você não precisa provar nada a ele. A escolha é sua."
                    ],
                    [
                        "Sasha",
                        "É justamente isso que me irrita. Você poderia se impor, mas prefere me respeitar."
                    ],
                    [
                        "Alaric",
                        "Quero que esteja ao meu lado porque confia em mim, nunca por medo."
                    ],
                    [
                        "Sasha",
                        "Talvez você seja mais forte do que eu imaginava... e não estou falando de músculos."
                    ],
                    [
                        "Alaric",
                        "Então aceite que, desta vez, eu conduza o caminho."
                    ],
                    [
                        "Sasha",
                        "Só desta vez? Ah, querido... talvez eu esteja começando a gostar quando você assume o comando."
                    ]
                ]
            ],
            [
                "Uma rendição escolhida",
                [
                    [
                        "Sasha",
                        "Eu ensaiei uma frase arrogante para recebê-lo. Não consegui dizer nenhuma palavra."
                    ],
                    [
                        "Alaric",
                        "Você não precisa me impressionar, Sasha."
                    ],
                    [
                        "Sasha",
                        "Passei a vida exigindo que reconhecessem minha força. Com você, descobri que também posso baixar a guarda."
                    ],
                    [
                        "Alaric",
                        "Você continua sendo uma comandante temível. Só não precisa enfrentar tudo sozinha."
                    ],
                    [
                        "Sasha",
                        "Se eu disser que quero seguir sua liderança, não confunda com fraqueza. É uma escolha minha."
                    ],
                    [
                        "Alaric",
                        "Nunca confundiria. Quero sua voz tão forte quanto a minha."
                    ],
                    [
                        "Sasha",
                        "Então escute bem: eu me apaixonei por você. E, por uma vez, admito com prazer que conquistou meu coração."
                    ],
                    [
                        "Alaric",
                        "Vou honrar essa confiança, todos os dias."
                    ]
                ]
            ]
        ],
        "thokash": [
            [
                "Um cumprimento difícil",
                [
                    [
                        "Thokash",
                        "HUMANO! Se veio me desafiar, escolha uma arma e pare de falar."
                    ],
                    [
                        "Alaric",
                        "Vim perguntar por que você está com a mão enfaixada."
                    ],
                    [
                        "Thokash",
                        "Uma velha ferida. Não preciso de piedade."
                    ],
                    [
                        "Alaric",
                        "Não estou oferecendo piedade. Conheço alguém que pode reforçar sua proteção antes da próxima luta."
                    ],
                    [
                        "Thokash",
                        "Hmph. Você pensa antes de abrir a boca. Já é mais que muitos guerreiros."
                    ],
                    [
                        "Alaric",
                        "Então posso sentar?"
                    ],
                    [
                        "Thokash",
                        "Pode. Mas não se acostume. Ainda quero testar sua força."
                    ]
                ]
            ],
            [
                "Honra entre guerreiros",
                [
                    [
                        "Thokash",
                        "Um mercador insultou minha tribo. Quase quebrei a mesa dele."
                    ],
                    [
                        "Alaric",
                        "O que você fez em vez disso?"
                    ],
                    [
                        "Thokash",
                        "Fui embora. E fiquei furiosa comigo mesma."
                    ],
                    [
                        "Alaric",
                        "Você se conteve para proteger seus companheiros de uma briga inútil. Isso é coragem."
                    ],
                    [
                        "Thokash",
                        "Ha! Nunca me chamaram de corajosa por não lutar."
                    ],
                    [
                        "Alaric",
                        "Nem toda vitória precisa deixar marcas."
                    ],
                    [
                        "Thokash",
                        "Você fala como alguém que merece dividir uma fogueira comigo, companheiro."
                    ]
                ]
            ],
            [
                "A fogueira da tribo",
                [
                    [
                        "Thokash",
                        "Quando eu era jovem, minha mãe dizia que amizade se prova dividindo a última refeição."
                    ],
                    [
                        "Alaric",
                        "Ela parecia uma líder sábia."
                    ],
                    [
                        "Thokash",
                        "Era. Morro de saudades dela, embora raramente admita."
                    ],
                    [
                        "Alaric",
                        "Você pode falar dela comigo. Não precisa transformar toda lembrança em uma luta."
                    ],
                    [
                        "Thokash",
                        "Ela teria gostado de você. Diria que sua coragem é quieta, mas teimosa."
                    ],
                    [
                        "Alaric",
                        "Então quero ouvir mais histórias, se você permitir."
                    ],
                    [
                        "Thokash",
                        "Permito. E talvez guarde um lugar ao seu lado quando a fogueira acender."
                    ]
                ]
            ],
            [
                "Dois escudos",
                [
                    [
                        "Thokash",
                        "Um dos meus irmãos de armas ficou ferido. Pensei que ele me culparia pela decisão."
                    ],
                    [
                        "Alaric",
                        "Ele precisa de ajuda ou de alguém para culpar?"
                    ],
                    [
                        "Thokash",
                        "De ajuda. Eu só não queria parecer fraca ao pedir."
                    ],
                    [
                        "Alaric",
                        "Vamos levar suprimentos e cuidar dele juntos. Ser companheira é saber dividir o peso."
                    ],
                    [
                        "Thokash",
                        "Por que você sempre encontra um jeito de lutar comigo, e não contra mim?"
                    ],
                    [
                        "Alaric",
                        "Porque tenho orgulho de estar do seu lado."
                    ],
                    [
                        "Thokash",
                        "Seu idiota... quando segura minha mão assim, é difícil fingir que somos só camaradas."
                    ]
                ]
            ],
            [
                "Meu lugar é com você",
                [
                    [
                        "Thokash",
                        "Preparei um discurso de guerreira. Mas toda vez que olho para você, esqueço as palavras."
                    ],
                    [
                        "Alaric",
                        "Podemos ficar em silêncio, se preferir."
                    ],
                    [
                        "Thokash",
                        "Não! Pela primeira vez, quero dizer algo sem me esconder atrás de um grito."
                    ],
                    [
                        "Alaric",
                        "Estou ouvindo."
                    ],
                    [
                        "Thokash",
                        "Você virou meu melhor companheiro, minha casa em qualquer estrada... e o homem que eu amo."
                    ],
                    [
                        "Alaric",
                        "Também amo você, Thokash. Não precisamos deixar a luta para trás, só caminhar juntos."
                    ],
                    [
                        "Thokash",
                        "Então venha cá, meu amor. Quero que todos saibam que escolhi você, não como troféu, mas como parceiro."
                    ]
                ]
            ]
        ],
        "laura": [
            [
                "A cliente da manhã",
                [
                    [
                        "Laura",
                        "Bem-vindo! A mesa de sempre está livre. Prefere pão fresco ou algo quente?"
                    ],
                    [
                        "Alaric",
                        "O que você recomendaria a alguém que passou a manhã resolvendo problemas?"
                    ],
                    [
                        "Laura",
                        "Um ensopado e cinco minutos sem pensar em contas."
                    ],
                    [
                        "Alaric",
                        "Parece uma boa receita. E como está a sua manhã?"
                    ],
                    [
                        "Laura",
                        "Movimentada. O fornecedor atrasou e estou tentando não demonstrar preocupação."
                    ],
                    [
                        "Alaric",
                        "Posso conversar com ele quando passar no mercado. Talvez consigamos outro horário de entrega."
                    ],
                    [
                        "Laura",
                        "Você faria isso? Obrigada. Começo a entender por que é um cliente tão bem-vindo."
                    ]
                ]
            ],
            [
                "O cliente de sempre",
                [
                    [
                        "Laura",
                        "Seu lugar já está preparado, Alaric. Sim, eu percebi que sempre vem nesse horário."
                    ],
                    [
                        "Alaric",
                        "Devo me sentir honrado?"
                    ],
                    [
                        "Laura",
                        "Só um pouquinho. Clientes habituais me ajudam a manter a taverna viva."
                    ],
                    [
                        "Alaric",
                        "Mas você parece cansada hoje."
                    ],
                    [
                        "Laura",
                        "As despesas subiram. Tenho medo de afastar as pessoas se aumentar os preços."
                    ],
                    [
                        "Alaric",
                        "Que tal um prato do dia com ingredientes locais? Assim você mantém uma opção acessível."
                    ],
                    [
                        "Laura",
                        "É uma boa ideia. Quem diria que meu cliente frequente também seria um ótimo conselheiro?"
                    ]
                ]
            ],
            [
                "Além do balcão",
                [
                    [
                        "Laura",
                        "Você já percebeu que nunca me pergunta apenas sobre o cardápio?"
                    ],
                    [
                        "Alaric",
                        "Porque existe uma pessoa por trás do balcão."
                    ],
                    [
                        "Laura",
                        "Às vezes esqueço disso. Desde que assumi a taverna, meus dias viraram listas e pedidos."
                    ],
                    [
                        "Alaric",
                        "Qual era seu sonho antes de tudo isso?"
                    ],
                    [
                        "Laura",
                        "Abrir uma pequena cozinha onde as pessoas pudessem contar histórias sem pressa."
                    ],
                    [
                        "Alaric",
                        "Então vamos reservar uma noite por semana para música e histórias. Você pode participar também."
                    ],
                    [
                        "Laura",
                        "Gostei da ideia... E gostei ainda mais que você tenha lembrado do meu sonho, amigo."
                    ]
                ]
            ],
            [
                "O sorriso depois do expediente",
                [
                    [
                        "Laura",
                        "A noite de histórias foi um sucesso. Só faltou uma pessoa quando todos saíram."
                    ],
                    [
                        "Alaric",
                        "Quem?"
                    ],
                    [
                        "Laura",
                        "Um certo cliente que sempre aparece quando preciso de coragem."
                    ],
                    [
                        "Alaric",
                        "Estou aqui. Quer conversar ou só descansar um pouco?"
                    ],
                    [
                        "Laura",
                        "Quero saber se você também sente falta das nossas conversas quando vai embora."
                    ],
                    [
                        "Alaric",
                        "Sinto. Às vezes invento motivos para voltar antes do jantar."
                    ],
                    [
                        "Laura",
                        "Ainda bem... Achei que fosse a única que estava deixando o coração falar mais alto."
                    ]
                ]
            ],
            [
                "Uma mesa para dois",
                [
                    [
                        "Laura",
                        "Fechei a taverna um pouco mais cedo. Há uma mesa reservada, mas não para clientes."
                    ],
                    [
                        "Alaric",
                        "Então para quem?"
                    ],
                    [
                        "Laura",
                        "Para nós. Passei tanto tempo preparando refeições para os outros que queria fazer uma só pensando em você."
                    ],
                    [
                        "Alaric",
                        "E eu trouxe flores, porque a noite merece algo especial."
                    ],
                    [
                        "Laura",
                        "Começamos falando de pedidos e preços. Agora, quando vejo você entrar, tudo parece mais leve."
                    ],
                    [
                        "Alaric",
                        "Eu me apaixonei pela mulher que tornou esta taverna um lar."
                    ],
                    [
                        "Laura",
                        "E eu me apaixonei por você, Alaric. Pode ficar depois que a última vela apagar?"
                    ]
                ]
            ]
        ]
    }
