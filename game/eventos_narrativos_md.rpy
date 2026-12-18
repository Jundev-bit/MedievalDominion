# -*- coding: utf-8 -*-
# Eventos cinematográficos do menu Eventos.
# Cadastre a chave (npc, nível de coração) e as etapas em ordem.
# Cada etapa tem um arquivo e falas no formato (nome, texto PT, texto EN).
# A continuação é opcional e usa o primeiro par completo na ordem indicada.
# Etapas com () procuram suas falas pelo nome do arquivo antes do roteiro padrão. Para uma continuação
# exclusiva, use images/cenas/npc/<npc>/eventos/cena_0-N_inicio e cena_0-N_final.
# As falas da continuação entram em "roteiro_continuacao", como no evento da Silas.
define MD_EVENTOS_NARRATIVOS_MD = {
    ("silas", 1): {
        "etapas": (
            ("images/cenas/narrativas/armazem_silas_1.png", (
                ("Silas", "As três últimas jarras estão na prateleira do meio. Pode conferir os lacres enquanto eu fecho o livro?", "The last three jars are on the middle shelf. Can you check the seals while I close the ledger?"),
                ("Alaric", "Estão intactos. Você passa tanto tempo neste corredor que já sabe de cor onde tudo fica.", "They're intact. You spend so much time in this aisle that you know where everything goes by heart."),
                ("Silas", "Quase tudo. Você sempre me surpreende quando aparece antes de eu terminar.", "Almost everything. You always surprise me when you show up before I'm finished."),
            )),
            ("images/cenas/narrativas/armazem_silas_1-1.png", (
                ("Alaric", "Posso te abraçar por trás, Silas? As anotações podem esperar um instante.", "May I hold you from behind, Silas? The ledger can wait a moment."),
                ("Silas", "Pode. Só vou apoiar o livro aqui antes que ele caia.", "You may. Let me set the ledger down before I drop it."),
                ("Alaric", "Quer ficar mais perto? Atrás das prateleiras, a gente pode conversar sem interromper a ronda.", "Would you like to stay close? We can talk behind the shelves without getting in the guard's way."),
                ("Silas", "Quero. Me acompanhe. O armazém já pode ficar fechado por hoje.", "I would. Come with me. The storeroom can stay closed for the day."),
            )),
        ),
        "cenas_continuacao": (0, 1),
        "nome_continuacao": "Silas",
        "roteiro_continuacao": {
            "inicio": (
                ("npc", "Pronto. Agora temos um momento só nosso.", "There. Now we have a moment to ourselves."),
                ("alaric", "Isso, de joelhos. Me dá esse caderno... agora põe a mão em mim.", "That's it, on your knees. Give me that ledger... now put your hand on me."),
                ("npc", "Aqui no chão? Desculpa, minha mão tá tremendo.", "Here on the floor? Sorry, my hand is shaking."),
                ("alaric", "Tá perfeito. Só aperta um pouco mais... devagar.", "It's perfect. Just squeeze a little harder... slowly."),
                ("npc", "É a primeira vez que eu faço isso de joelho, no meio do armazém, sem porta nenhuma.", "It's the first time I've done this on my knees, in the middle of a storeroom, with no door at all."),
                ("alaric", "Nem parece. Olha pra mim. Continua... isso, desse jeito. Tô gostando muito.", "You don't seem it. Look at me. Keep going... yes, just like that. I'm enjoying this a lot."),
                ("npc", "Fala baixo, o guarda da noite faz ronda aqui perto.", "Keep your voice down, the night guard patrols near here."),
                ("alaric", "Deixa ele rondar. Você me olhando de baixo assim tá me deixando louco.", "Let him patrol. You looking up at me like that is driving me crazy."),
                ("npc", "Alaric... então segura no meu cabelo. E não para de falar comigo.", "Alaric... then hold my hair. And don't stop talking to me."),
            ),
            "final": (
                ("alaric", "Isso, isso... não para. Vou gozar, Silas.", "Yes, yes... don't stop. I'm going to come, Silas."),
                ("npc", "Pode. Eu seguro.", "Go ahead. I've got you."),
                ("alaric", "Ah... merda...", "Ah... fuck..."),
                ("npc", "Peguei. Um pouco foi na minha cara.", "Got it. Some of it landed on my face."),
                ("alaric", "Obrigado. Sério, obrigado... você ficou uma delícia assim, de joelho, com o meu gozo na cara.", "Thank you. Really, thank you... you looked delicious like that, on your knees, with my cum on your face."),
                ("npc", "Não limpa ainda. Ainda falta acertar a última anotação.", "Don't wipe it yet. Still one last entry to fix."),
            ),
        },
    },
}

# Roteiros opcionais da galeria Cenas, por (tipo, npc, número da cena).
# Cada fala usa ("npc" ou "alaric", texto PT, texto EN).
define MD_NARRATIVA_DIALOGOS_MD = {}


# Falas das aberturas descobertas automaticamente, pelo nome sem extensão.
define MD_EVENTOS_FALAS_ABERTURA_MD = {
    "alquimia_lyra_1": (  # Cena 1: Handjob - Lyra tenta ignorar, mas cede ao toque manual
        ("Lyra",
        "Se veio pela poção violeta, observe apenas. Não quero que seu hálito quente contamine a mistura.",
        "If you're here for the violet potion, observe only. I don't want your hot breath to contaminate the mixture."),
        ("Alaric",
        "A poção está longe. É você que está irradiando calor agora, Lyra. Por que se afasta?",
        "The potion is far away. It's you who is radiating heat now, Lyra. Why do you pull away?"),
        ("Lyra",
        "É a temperatura do caldeirão. Pare de ficar tão perto... suas sombras estão tocando as minhas.",
        "It's the cauldron's temperature. Stop standing so close... your shadows are touching mine."),
        ("Alaric",
        "Minhas sombras querem te tocar. Deixe-me ver essa mistura de perto, bem de perto.",
        "My shadows want to touch you. Let me see this mixture up close, very up close."),
        ("Lyra",
        "Você é persistente como uma praga. Muito bem, mostre sua mão. Vamos ver se ela aquece o vidro mais rápido que o fogo.",
        "You are persistent as a plague. Very well, show me your hand. Let's see if it heats the glass faster than fire."),
        ("Alaric",
        "Sua pele é gelada sob a luz das velas. Gostaria de aquecê-la com meu polegar.",
        "Your skin is cold under the candlelight. I would like to warm it with my thumb."),
        ("Lyra",
        "Tente. Mas se sujar meu laboratório, vai pagar com juros. Agora me olhe nos olhos enquanto faz isso.",
        "Try. But if you stain my lab, you'll pay interest. Now look me in the eyes while you do it.")
    ),

    "alquimia_lyra_2": (  # Cena 2: Boobjob - Ela começa a notar o prazer, permitindo o contato íntimo do peito
        ("Lyra",
        "Olhe para o vapor. Quando ele fica lilás, é hora de tirar o caldeirão. Ou será que você só quer ver eu me curvar?",
        "Watch the steam. When it turns lilac, it's time to take the cauldron off. Or do you just want to watch me bend over?"),
        ("Alaric",
        "Meu foco está no vapor e em como seus quadris tocam minha perna quando você mexe a vara.",
        "My focus is on the steam and how your hips brush my leg when you stir the rod."),
        ("Lyra",
        "Está distraído. Ou talvez esteja ansioso para provar a poção... ou outra coisa mais macia.",
        "You are distracted. Or perhaps you are eager to taste the potion... or something softer."),
        ("Alaric",
        "Prefiro provar o suor no seu pescoço do que qualquer elixir desta loja.",
        "I prefer tasting the sweat on your neck rather than any elixir in this shop."),
        ("Lyra",
        "Imprudente. Mas... deixe-me sentir sua mão na minha cintura. Puxe-me contra meu próprio peito.",
        "Reckless. But... let me feel your hand on my waist. Pull me against my own chest."),
        ("Alaric",
        "Sua respiração falhou. O vapor está subindo, Lyra, mas você está corando sob meus dedos.",
        "Your breathing failed. The steam is rising, Lyra, but you are blushing under my fingers."),
        ("Lyra",
        "Cale-se e segure minha cintura com firmeza. Quero sentir a pressão dos meus seios contra sua mão até ficarem vermelhos.",
        "Be quiet and hold my waist firmly. I want to feel the pressure of my breasts against your hand until they turn red.")
    ),

    "alquimia_lyra_3": (  # Cena 3: Blowjob - Ela já não resiste tanto, permitindo que ele tome a iniciativa oral
        ("Lyra",
        "Na loja, ficamos de pé. Aqui, no escuro, posso permitir que você se ajoelhe diante da mestra.",
        "In the shop, we stand. Here, in the dark, I can allow you to kneel before the master."),
        ("Alaric",
        "Não quero ficar de joelhos por respeito. Quero ficar de joelhos para saborear sua boca.",
        "I don't want to kneel out of respect. I want to kneel to savor your mouth."),
        ("Lyra",
        "Você sempre foi guloso. Bem, o pão está fresco, mas minha garganta está seca de espera.",
        "You have always been greedy. Well, the bread is fresh, but my throat is dry from waiting."),
        ("Alaric",
        "Então pare de falar sobre pão e me dê o que realmente queremos. Abra-se para mim.",
        "Then stop talking about bread and give me what we really want. Open yourself to me."),
        ("Lyra",
        "Eu? Dominá-lo? Você é forte demais, Alaric. Talvez eu precise ser dominada para aceitar...",
        "Me? Dominate you? You are too strong, Alaric. Perhaps I need to be dominated to accept..."),
        ("Alaric",
        "Diga-me o que fazer, elfa. Sua voz é o único comando que importa agora.",
        "Tell me what to do, elf. Your voice is the only command that matters now."),
        ("Lyra",
        "Beba este vinho... ou melhor, prove como minha língua sabe deslizar pelo seu pau antes que eu mude de ideia.",
        "Drink this wine... or better yet, taste how my tongue knows to slide down your cock before I change my mind.")
    ),

    "alquimia_lyra_4": (  # Cena 4: Doggy Style em Pé - A resistência desapareceu, ela convida ativamente para a posição ereta
        ("Lyra",
        "Queria que você visse o laboratório à noite. As paredes brilham... assim como minha pele quando você me pega por trás.",
        "I wanted you to see the laboratory at night. The walls glow... just like my skin when you take me from behind."),
        ("Alaric",
        "Vim por causa do brilho nas janelas ou porque sei que você está esperando por mim de quatro?",
        "Did I come for the glow in the windows or because I know you are waiting for me on all fours?"),
        ("Lyra",
        "Ambas as coisas. Tire suas roupas. Quero ver seu corpo nu refletido no vidro mágico enquanto entra em mim.",
        "Both things. Take off your clothes. I want to see your naked body reflected in the magic glass as you enter me."),
        ("Alaric",
        "Você está tremendo. Não de frio, mas de expectativa. Venha cá, apoie-se na bancada.",
        "You are trembling. Not from cold, but from anticipation. Come here, lean against the counter."),
        ("Lyra",
        "Finalmente. Suas mãos são ásperas, perfeitas para marcar minha pele escura enquanto me penetra fundo.",
        "Finally. Your hands are rough, perfect for marking my dark skin as you penetrate me deeply."),
        ("Alaric",
        "Você cheira a magia antiga e desejo puro. Não há lugar melhor para estar do que dentro de você.",
        "You smell of ancient magic and pure desire. There is no better place to be than inside you."),
        ("Lyra",
        "Faça amor comigo, Alaric. Quebre a calma deste laboratório com sua força bruta, empurre-me contra o vidro!",
        "Make love to me, Alaric. Break the calm of this lab with your brute force, push me against the glass!")
    ),

    "alquimia_lyra_5": (  # Cena 5: Oral -> Missionary -> Cowgirl - Aceitação plena, alegria e intensidade máxima
        ("Lyra",
        "Deixei o laboratório em ordem. A loja pode esperar. Hoje, o único negócio importante somos nós. Comece me dando prazer com a boca.",
        "I put the lab in order. The shop can wait. Today, the only important business is us. Start by giving me pleasure with your mouth."),
        ("Alaric",
        "Então esta noite eu vim ver você. As poções podem esperar, mas sua boca não. Depois, vou te foder como deve ser.",
        "Then tonight I came to see you. The potions can wait, but your mouth cannot. Afterward, I will fuck you as it should be."),
        ("Lyra",
        "Pegue-me. Não com delicadeza de mercadorias frágeis, mas com a urgência de quem tem fome. Deite-se conosco.",
        "Take me. Not with the gentleness of fragile goods, but with the urgency of someone who is hungry. Lie down with me."),
        ("Alaric",
        "Você sabe exatamente o que dizer para me perder o controle. Meu pau já está duro só de pensar em te olhar de cima.",
        "You know exactly what to say to make me lose control. My cock is already hard just thinking about looking down at you."),
        ("Lyra",
        "Então levante-se e monte meu corpo. Quero ver seus olhos perdidos enquanto eu me movo sobre você, tomando tudo.",
        "Then get up and ride my body. I want to see your lost eyes while I move over you, taking everything."),
        ("Alaric",
        "Suas unhas na minha costas... sim, é assim que você gosta? Mais fundo, Lyra, me faça gritar.",
        "Your nails on my back... yes, is this how you like it? Deeper, Lyra, make me scream."),
        ("Lyra",
        "Mais fundo! Até sentir que nossas entranças estão entrelaçadas. Não pare até que eu grite seu nome como um feitiço final!",
        "Deeper! Until I feel our entrails intertwined. Don't stop until I scream your name like a final spell!")
    ),
    "ferreira_freya_1": (
        ("Freya",
         "Fique ao lado da porta, Alaric. Essa peça ainda vai soltar faísca quando eu bater.",
         "Stay by the door, Alaric. This piece will still throw sparks when I strike it."),
        ("Alaric",
         "Posso esperar. Quero ver o que você está fazendo com essa barra.",
         "I can wait. I want to see what you're making from that bar."),
    ),
    "ferreira_freya_2": (
        ("Alaric",
         "Você já largou o martelo, mas ainda está com o ombro tenso. Quer que eu ajude?",
         "You've put down the hammer, but your shoulder is still tense. Want me to help?"),
        ("Freya",
         "Pode. Só não conte a ninguém que a ferreira também se cansa.",
         "Go ahead. Just don't tell anyone that the smith gets tired too."),
    ),
    "ferreiro_freya_3": (
        ("Alaric",
         "Oi, Freya!",
         "Hey, Freya!"),
    ),
    "ferreiro_freya_3-1": (
        ("Freya",
         "Ah! Alaric, que susto!",
         "Ah! Alaric, you startled me!"),
        ("Freya",
         "Cuidado! As brasas vão cair em cima de você!",
         "Look out! The embers are coming down right on you!"),
    ),
    "ferreiro_freya_3-2": (
        ("Freya",
         "Abaixa!",
         "Get down!"),
        ("Freya",
         "Te tirei do caminho. Alguma brasa te acertou?",
         "I got you out of the way. Did any of the embers hit you?"),
        ("Alaric",
         "Nenhuma. Você chegou antes delas.",
         "None. You got to me first."),
    ),
    "ferreiro_freya_3-3": (
        ("Freya",
         "Ainda bem. Porque agora que estou tão perto, fiquei com vontade de te beijar.",
         "Good. Because now that I'm this close, I feel like kissing you."),
        ("Alaric",
         "Só ficou com vontade?",
         "Just feel like it?"),
        ("Freya",
         "Diz que quer também... e eu te surpreendo de novo.",
         "Tell me you want it too... and I'll surprise you again."),
    ),
    "ferreiro_freya_4": (
        ("Freya",
         "Sempre passo por esta fonte levando encomendas. Hoje é a primeira vez que sento para ouvi-la.",
         "I always pass this fountain while delivering orders. Today is the first time I've sat down to listen to it."),
        ("Alaric",
         "Podemos ficar no banco até a praça esvaziar. Você trouxe alguma encomenda hoje?",
         "We can stay on this bench until the square clears. Did you bring any orders today?"),
    ),
    "ferreiro_freya_4-1": (
        ("Freya",
         "Hoje eu só trouxe a mim mesma. E tinha outra coisa que eu queria fazer desde que sentamos.",
         "Today I only brought myself. And there's something else I've wanted to do since we sat down."),
        ("Alaric",
         "Também fiquei pensando nisso. Pode chegar mais perto.",
         "I've been thinking about it too. You can come closer."),
    ),
    "mercadoria_mira_1": (
        ("Mira",
         "Está olhando a janela ou os pacotes? Se foi pelos pacotes, acabei de conferir a remessa.",
         "Are you looking at the window or the packages? If it's the packages, I just checked the shipment."),
        ("Alaric",
         "Eu vim ver a dona da loja. Mas posso ajudar a conferir a próxima remessa.",
         "I came to see the shopkeeper. But I can help check the next shipment."),
    ),
    "mercadoria_mira_2": (
        ("Mira",
         "Sempre peço as ervas pelo nome no balcão. Faz tempo que não caminho pela trilha para vê-las crescer.",
         "I always order herbs by name from behind the counter. It's been a while since I walked the trail to see them growing."),
        ("Alaric",
         "Vamos sem pressa. Há um riacho logo depois destas árvores.",
         "Let's take our time. There's a stream just beyond these trees."),
    ),
    "mercadoria_mira_3": (
        ("Alaric",
         "Daqui dá para ver a fogueira inteira. Quer voltar para a roda ou ficar no banco?",
         "You can see the whole bonfire from here. Want to go back to the dancing or stay on the bench?"),
        ("Mira",
         "Ficar. Da loja eu escuto a festa todo ano, mas fazia tempo que eu não vinha só para aproveitar.",
         "Stay. I hear the festival from the shop every year, but it's been a while since I came just to enjoy it."),
    ),
    "mercadoria_mira_4": (
        ("Mira",
         "Reconheci esta erva pela flor. Segure a cesta enquanto eu separo as folhas.",
         "I recognized this herb by its flower. Hold the basket while I sort the leaves."),
        ("Alaric",
         "Claro. Espere um instante. Ouvi galhos estalando do outro lado da trilha.",
         "Of course. Wait a moment. I heard branches snapping on the other side of the trail."),
    ),
    "mercadoria_mira_4-1": (
        ("Alaric",
         "Mira, venha para perto de mim. Há alguém entre aquelas árvores.",
         "Mira, come closer to me. There's someone among those trees."),
        ("Mira",
         "Já vi. A cesta pode ficar. Vamos voltar juntos para a estrada.",
         "I see them. Leave the basket. Let's go back to the road together."),
    ),
    "mercadoria_mira_5": (
        ("Mira",
         "Pode entrar. Já fechei a loja, mas deixei a vela acesa para você.",
         "Come in. I've closed the shop, but I left the candle burning for you."),
        ("Alaric",
         "Que bom. Eu queria passar um tempo com você, longe do movimento do balcão.",
         "I'm glad. I wanted to spend some time with you away from the bustle at the counter."),
    ),
    "bar_laura_1": (
        ("Laura",
         "Experimente esta caneca. Abri o barril agora e quero saber o que achou.",
         "Try this mug. I just tapped the barrel, and I want to know what you think."),
        ("Alaric",
         "Só aceito se você se sentar comigo quando terminar de servir.",
         "Only if you sit with me when you've finished serving."),
    ),
    "bar_laura_2": (
        ("Laura",
         "Só falta passar o pano no balcão. Quer esperar aqui até eu fechar?",
         "I've only got the counter left to wipe down. Want to wait here until I close?"),
        ("Alaric",
         "Quero. Depois de uma noite inteira servindo os outros, você merece sentar um pouco.",
         "I do. After a whole night serving everyone else, you deserve to sit down for a while."),
    ),
    "bar_laura_3": (
        ("Alaric",
         "O salão enfim ficou em silêncio. Quer que eu vá embora ou que fique aqui com você?",
         "The hall's finally quiet. Would you like me to go or stay here with you?"),
        ("Laura",
         "Fique. Passei a noite esperando poder conversar com você sem ninguém chamar meu nome.",
         "Stay. I've waited all night to talk to you without someone calling my name."),
    ),
    "taverna_sasha_1": (
        ("Sasha",
         "Você sentou perto da lareira. Boa escolha. Com a caneca gelada daqui, pelo menos o fogo ajuda.",
         "You sat by the hearth. Good choice. At least the fire helps with how cold the mugs are here."),
        ("Alaric",
         "Escolhi pela companhia. A lareira foi sorte.",
         "I chose it for the company. The hearth was luck."),
    ),
    "taverna_sasha_2": (
        ("Sasha",
         "Lá dentro mal se ouvia o brinde. Aqui fora dá até para ouvir a chuva pingando.",
         "Inside you could barely hear the toast. Out here you can even hear the rain dripping."),
        ("Alaric",
         "Então vamos brindar de novo. Desta vez eu quero ouvir o que você tem a dizer.",
         "Then let's toast again. This time I want to hear what you have to say."),
    ),
    "taverna_sasha_3": (
        ("Sasha",
         "O chão ainda está molhado. Dê-me a mão um instante. A rua fica mais clara perto da próxima lamparina.",
         "The ground's still wet. Give me your hand for a moment. The street is brighter by the next lantern."),
        ("Alaric",
         "Posso segurar sua mão até lá. E depois, se você quiser.",
         "I can hold your hand until we get there. And afterwards, if you'd like."),
    ),
    "taverna_sasha_4": (
        ("",
         "A caneca de Sasha escorregou da mão. Ela adormeceu com o rosto apoiado no braço, no meio do barulho da taverna.",
         "Sasha's mug slipped from her hand. She fell asleep with her face on her arm amid the noise of the tavern."),
    ),
    "taverna_sasha_4-1": (
        ("",
         "Três homens se aproximaram da mesa. Um deles puxou a cadeira de Sasha enquanto os outros olhavam para a porta.",
         "Three men approached the table. One pulled back Sasha's chair while the others looked toward the door."),
    ),
    "taverna_sasha_4-2": (
        ("Alaric",
         "Aquela é a Sasha. Por que estão levando ela pela rua dos fundos?",
         "That's Sasha. Why are they taking her down the back street?"),
    ),
    "taverna_sasha_4-3": (
        ("Alaric",
         "Sasha! Consegue me ouvir?",
         "Sasha! Can you hear me?"),
        ("",
         "Ela não respondeu. Os homens se viraram para a porta.",
         "She didn't answer. The men turned toward the door."),
    ),
    "taverna_sasha_4-4": (
        ("Alaric",
         "Sasha, sou eu. Vamos sair daqui. Você consegue apoiar o braço no meu ombro?",
         "Sasha, it's me. Let's get out of here. Can you rest your arm on my shoulder?"),
    ),
    "taverna_sasha_4-5": (
        ("Sasha",
         "Onde estou? Alaric... você dormiu nessa cadeira a noite toda?",
         "Where am I? Alaric... did you sleep in that chair all night?"),
    ),
    "taverna_sasha_4-6": (
        ("Alaric",
         "Você está a salvo. Quer que eu chame a curandeira?",
         "You're safe. Would you like me to call the healer?"),
        ("Sasha",
         "Daqui a pouco. Primeiro, fique comigo e me conte o que aconteceu na taverna.",
         "In a little while. First, stay with me and tell me what happened at the tavern."),
    ),
    "taverna_thokash_1": (
        ("Thokash",
         "Cotovelo na mesa, Alaric. Quem perder paga a próxima rodada.",
         "Elbow on the table, Alaric. Loser buys the next round."),
        ("Alaric",
         "Combinado. Só peça para a plateia esperar o fim antes de apostar.",
         "Deal. Just ask the crowd to hold their bets until we're done."),
    ),
    "taverna_thokash_1-1": (
        ("Thokash",
         "Minha mão tocou a mesa. Você ganhou, Alaric! Eu pago a rodada, mas escolho o próximo desafio.",
         "My hand hit the table. You won, Alaric! I'll buy the round, but I get to pick the next challenge."),
        ("Alaric",
         "Combinado. Pelo barulho que a mesa fez, é melhor escolher um desafio ao ar livre.",
         "Deal. Judging by the noise the table made, we'd better pick something outdoors."),
    ),
    "taverna_thokash_2": (
        ("Thokash",
         "Ali vai o cervo! Era isso que eu queria dizer com um desafio ao ar livre.",
         "There goes the stag! This is what I had in mind for an outdoor challenge."),
        ("Alaric",
         "Na taverna, pelo menos a mesa não saía correndo!",
         "At the tavern, at least the table didn't run away!"),
    ),
    "taverna_thokash_2-1": (
        ("Thokash",
         "A carne já está no ponto. Quando chamei você para caçar comigo, achei que fosse reclamar do riacho.",
         "The meat's ready. When I asked you to hunt with me, I thought you'd complain about the stream."),
        ("Alaric",
         "Com essa fogueira e a sua companhia? Eu aceitaria até voltar com as botas molhadas.",
         "With this fire and your company? I'd even go back with wet boots."),
    ),
    "taverna_thokash_3": (
        ("Alaric",
         "À nossa caçada! E à Laura, que teve coragem de nos emprestar a mesma mesa.",
         "To our hunt! And to Laura, who was brave enough to lend us the same table."),
        ("Thokash",
         "À mesa! Desta vez o duelo é de canecas. Vamos ver se sua sorte continua.",
         "To the table! This time it's a duel of mugs. Let's see if your luck holds."),
    ),
    "taverna_thokash_3-1": (
        ("Thokash",
         "Olha a plateia, Alaric. Eles ainda lembram da nossa queda de braço.",
         "Look at the crowd, Alaric. They still remember our arm-wrestling match."),
        ("Alaric",
         "Eu também. Meu braço só parou de doer quando você me fez correr atrás daquele cervo.",
         "So do I. My arm only stopped aching when you made me run after that stag."),
    ),
    "taverna_thokash_3-2": (
        ("Thokash",
         "Última caneca. Ninguém começa antes de três.",
         "Last mug. Nobody starts before three."),
        ("Alaric",
         "Um, dois, três!",
         "One, two, three!"),
    ),
    "taverna_thokash_3-3": (
        ("Alaric",
         "Empatou. Se pedirem outra rodada, vai ter que ser de água.",
         "It's a tie. If they want another round, it'll have to be water."),
        ("Thokash",
         "Empate aceito. Já passei tempo demais olhando para a caneca em vez de olhar para você.",
         "I'll take the tie. I've spent too much time looking at my mug instead of looking at you."),
    ),
    "taverna_thokash_3-4": (
        ("Thokash",
         "Vem comigo. Lá em cima dá para conversar sem a taverna inteira escutar.",
         "Come with me. We can talk upstairs without the whole tavern listening in."),
        ("Alaric",
         "Eu vou. Só continua segurando a minha mão.",
         "I'm coming. Just keep holding my hand."),
    ),
    "taverna_thokash_3-5": (
        ("Thokash",
         "Devagar, Alaric. A cama já está atrás de você. Deixa eu buscar água?",
         "Easy, Alaric. The bed's right behind you. Shall I get you some water?"),
        ("Alaric",
         "Aceito. E depois, quer ficar um pouco comigo?",
         "I'd like that. And afterwards, would you stay with me for a while?"),
        ("Thokash",
         "Quero. Amanhã você escolhe a revanche. Por hoje, prefiro a sua companhia.",
         "I would. Tomorrow you can pick the rematch. Tonight, I'd rather have your company."),
    ),
}


# Roteiros cinematograficos por personagem, coracao e pose.
# Uma abertura com arquivo None mostra apenas o fundo preto e o diálogo.
define MD_EVENTOS_CORACOES_POSES_MD = {
    ("silas", 3): (
        (
            (None, (
                ("Alaric", "Hm... senti alguém cutucar meu ombro. Quem está aí?", "Mm... I felt someone poke my shoulder. Who's there?"),
            )),
            ("images/cenas/narrativas/quarto_silas_3.png", (
                ("Silas", "Alaric? Abra os olhos devagar. Sou eu.", "Alaric? Open your eyes slowly. It's me."),
            )),
            (None, (
                ("Alaric", "Silas? Só mais um instante. Fechei os olhos de novo sem querer.", "Silas? Just a moment. I closed my eyes again without meaning to."),
            )),
            ("images/cenas/narrativas/quarto_silas_3.png", (
                ("Silas", "Estou bem aqui, junto à cama. Consegue me enxergar agora?", "I'm right here beside the bed. Can you see me now?"),
            )),
            ("images/cenas/narrativas/quarto_silas_3-1.png", (
                ("Alaric", "Só enxergo você e as velas atrás de você. Que horas são?", "I can only see you and the candles behind you. What time is it?"),
            )),
            ("images/cenas/narrativas/quarto_silas_3-2.png", (
                ("Silas", "Ainda é cedo. Encontrei os seus bilhetes e queria mostrar um antes que a casa acorde.", "It's still early. I found your notes and wanted to show you one before the house wakes up."),
            )),
            ("images/cenas/narrativas/quarto_silas_3-3.png", (
                ("Alaric", "Agora sim, estou acordado. Sente aqui. Qual bilhete você trouxe?", "I'm awake now. Sit here. Which note did you bring?"),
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
                ("Alaric", "A água já esquentou. Quer que eu feche a veneziana enquanto você toma banho?", "The water's warm now. Would you like me to close the shutter while you bathe?"),
                ("Silas", "Deixe uma fresta para o vapor sair. E fique mais um pouco. Gosto de ouvir a chuva com você aqui.", "Leave it cracked to let the steam out. And stay a little longer. I like hearing the rain with you here."),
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
                ("Silas", "Deixei o trabalho lá embaixo. Quando você sentou aqui comigo, lembrei da primeira noite que passou nesta casa.", "I left the work downstairs. When you sat here with me, I remembered your first night in this house."),
                ("Alaric", "Eu me lembro dela. Fique aqui comigo, Silas. Quero ouvir o que você pensou naquela noite.", "I remember it. Stay here with me, Silas. I want to hear what you were thinking that night."),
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


# Roteiros e titulos dos eventos de coracao.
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
                "Provocação ardente",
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
                "Hora de brincar",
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
                "Resgate",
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
                "competição acirrada",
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
                "Caçadas entre guerreiro",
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
                "confiança compartilhada",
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

    MD_EVENTOS_CORACOES_MD.update({
        "valeria": [
            [
                "Regras da arena",
                [
                    [
                        "Valeria",
                        "Pare aí, Alaric. Antes de entrar na arena, aprenda a respeitar minhas regras."
                    ],
                    [
                        "Alaric",
                        "Estou ouvindo. Segurança primeiro, vitória depois."
                    ],
                    [
                        "Valeria",
                        "Ao menos não é um dos tolos que acha que coragem substitui disciplina."
                    ],
                    [
                        "Alaric",
                        "Você mantém tantas pessoas seguras. Quem cuida de você depois dos combates?"
                    ],
                    [
                        "Valeria",
                        "Eu cuido de mim. É meu trabalho... embora as noites de organização sejam exaustivas."
                    ],
                    [
                        "Alaric",
                        "Posso ajudar a revisar os equipamentos e a escala. Duas pessoas erram menos."
                    ],
                    [
                        "Valeria",
                        "Hmph. Apresente-se amanhã cedo, sem atrasos. E... obrigada."
                    ]
                ]
            ],
            [
                "O peso de uma decisão",
                [
                    [
                        "Valeria",
                        "Um lutador novato foi ferido porque ignorou uma ordem. Tive de suspender as próximas lutas."
                    ],
                    [
                        "Alaric",
                        "Você tomou a decisão certa. Os demais vão compreender."
                    ],
                    [
                        "Valeria",
                        "Não preciso que concorde comigo por gentileza. Preciso saber se estou sendo justa."
                    ],
                    [
                        "Alaric",
                        "Então converse com o ferido e com os outros lutadores. Ouça antes de decidir a punição."
                    ],
                    [
                        "Valeria",
                        "É irritante quando você encontra uma solução sensata tão depressa."
                    ],
                    [
                        "Alaric",
                        "Posso fingir que a ideia foi sua."
                    ],
                    [
                        "Valeria",
                        "Nem pense nisso! ...Mas fique. Quero sua opinião sobre o próximo treinamento."
                    ]
                ]
            ],
            [
                "Uma cadeira vazia",
                [
                    [
                        "Valeria",
                        "O Coliseu está silencioso hoje. Não se acostume, amanhã volto a gritar ordens."
                    ],
                    [
                        "Alaric",
                        "Gosto de ouvir sua voz mesmo quando não está comandando ninguém."
                    ],
                    [
                        "Valeria",
                        "Que elogio estranho... Está tentando me distrair?"
                    ],
                    [
                        "Alaric",
                        "Estou tentando descobrir por que nunca sai daqui nos dias de folga."
                    ],
                    [
                        "Valeria",
                        "Quando era jovem, perdi um combate importante. Prometi que nunca mais deixaria ninguém despreparado."
                    ],
                    [
                        "Alaric",
                        "Uma promessa nobre. Mas descanso também faz parte do treinamento."
                    ],
                    [
                        "Valeria",
                        "Você fala demais, Alaric. Talvez eu aceite caminhar com você, desde que não comente com os gladiadores."
                    ]
                ]
            ],
            [
                "Ordens que ninguém ouviu",
                [
                    [
                        "Valeria",
                        "Alaric! Preciso que venha imediatamente. Não é um pedido."
                    ],
                    [
                        "Alaric",
                        "O que aconteceu?"
                    ],
                    [
                        "Valeria",
                        "Nada grave. Eu... encontrei um registro antigo e lembrei de você."
                    ],
                    [
                        "Alaric",
                        "Então não era uma emergência. Era um convite?"
                    ],
                    [
                        "Valeria",
                        "Não fique com essa cara! Eu só queria conversar sem uma plateia."
                    ],
                    [
                        "Alaric",
                        "Gosto quando me chama pelo nome em vez de me mandar correr voltas."
                    ],
                    [
                        "Valeria",
                        "Hmph. Então sente aqui. E não faça comentários sobre eu ter guardado uma cadeira para você."
                    ]
                ]
            ],
            [
                "O segredo da comandante",
                [
                    [
                        "Valeria",
                        "Hoje você não precisa entrar na arena. Sua única tarefa é me escutar."
                    ],
                    [
                        "Alaric",
                        "Uma ordem que cumprirei com prazer."
                    ],
                    [
                        "Valeria",
                        "Passei semanas tentando convencer a mim mesma de que sua ausência não me faria falta."
                    ],
                    [
                        "Alaric",
                        "E conseguiu?"
                    ],
                    [
                        "Valeria",
                        "Claro que não, seu idiota! ...Eu me preocupo com você. Muito."
                    ],
                    [
                        "Alaric",
                        "Também me preocupo com você, Valeria. E quero estar ao seu lado fora do Coliseu."
                    ],
                    [
                        "Valeria",
                        "Se quiser me chamar para um encontro, faça direito. Não que eu esteja esperando... mas eu vou aceitar."
                    ],
                    [
                        "Alaric",
                        "Então está convidada para jantar comigo. Sem armaduras, sem ordens."
                    ],
                    [
                        "Valeria",
                        "Está bem. Mas eu escolho a sobremesa!"
                    ]
                ]
            ]
        ],
        "freya": [
            [
                "Faíscas na oficina",
                [
                    [
                        "Freya",
                        "Alaric! Chegou na hora certa. Olhe como esta lâmina ficou bonita!"
                    ],
                    [
                        "Alaric",
                        "O acabamento está ótimo. Você parece particularmente animada hoje."
                    ],
                    [
                        "Freya",
                        "Recebi uma encomenda difícil, mas estou sem cobre de boa qualidade."
                    ],
                    [
                        "Alaric",
                        "Conheço um fornecedor confiável. Posso colocar vocês em contato."
                    ],
                    [
                        "Freya",
                        "Sério? Você salvaria meu prazo e minha reputação!"
                    ],
                    [
                        "Alaric",
                        "Você faria o mesmo por alguém que gosta de trabalhar bem."
                    ],
                    [
                        "Freya",
                        "Ah, gosto mesmo! Passe amanhã para ver o resultado. Prometo até guardar um lugar perto da bigorna."
                    ]
                ]
            ],
            [
                "Uma invenção fora do comum",
                [
                    [
                        "Freya",
                        "Tenho uma ideia nova: uma ferramenta que poupa metade do esforço na têmpera!"
                    ],
                    [
                        "Alaric",
                        "Parece excelente. Por que ainda não construiu?"
                    ],
                    [
                        "Freya",
                        "Alguns ferreiros riram de mim. Disseram que inventar é perder tempo."
                    ],
                    [
                        "Alaric",
                        "Se o primeiro teste funcionar, seus resultados falarão mais alto."
                    ],
                    [
                        "Freya",
                        "Você acha? Eu adoro quando alguém acredita nas minhas ideias!"
                    ],
                    [
                        "Alaric",
                        "Posso ajudar a registrar o teste e medir o resultado."
                    ],
                    [
                        "Freya",
                        "Com você por perto, até os dias difíceis ficam divertidos!"
                    ]
                ]
            ],
            [
                "Uma tarde de descanso",
                [
                    [
                        "Freya",
                        "Ei, Alaric! Fechei a oficina mais cedo. É um crime, eu sei!"
                    ],
                    [
                        "Alaric",
                        "Até mesmo a melhor ferreira merece descansar. Aconteceu algo?"
                    ],
                    [
                        "Freya",
                        "Minha mão ficou dolorida. Se eu insistir, vou estragar o trabalho de amanhã."
                    ],
                    [
                        "Alaric",
                        "Tenho uma solução: descanso hoje e um passeio sem ferramentas."
                    ],
                    [
                        "Freya",
                        "Passeio? Com você? Ah, isso soa como uma aventura muito melhor!"
                    ],
                    [
                        "Alaric",
                        "Eu escolho um lugar tranquilo. Você escolhe o lanche."
                    ],
                    [
                        "Freya",
                        "Fechado! Só não reclame se eu acabar falando de espadas... e de como gosto da sua companhia."
                    ]
                ]
            ],
            [
                "Uma peça especial",
                [
                    [
                        "Freya",
                        "Fiz isto para você. Não é encomenda de cliente, nem teste de qualidade."
                    ],
                    [
                        "Alaric",
                        "Um pequeno pingente em forma de bigorna? É incrível."
                    ],
                    [
                        "Freya",
                        "É para lembrar que o melhor das coisas vem de trabalho, paciência e umas boas faíscas."
                    ],
                    [
                        "Alaric",
                        "Então vou guardá-lo com carinho. Mas por que decidiu me presentear?"
                    ],
                    [
                        "Freya",
                        "Porque você sempre chega quando preciso de ânimo. E porque fico feliz demais quando escuto seus passos."
                    ],
                    [
                        "Alaric",
                        "Talvez eu venha mais vezes, mesmo sem ter uma espada para encomendar."
                    ],
                    [
                        "Freya",
                        "Pode vir! Na verdade... eu ficaria muito feliz se viesse só para me ver."
                    ]
                ]
            ],
            [
                "Mais forte que o aço",
                [
                    [
                        "Freya",
                        "Alaric! Terminei minha melhor criação, mas hoje não quero falar de metal."
                    ],
                    [
                        "Alaric",
                        "Isso é realmente uma novidade."
                    ],
                    [
                        "Freya",
                        "Quero falar do que me faz acordar sorrindo e correr para abrir a oficina."
                    ],
                    [
                        "Alaric",
                        "Aposto que tem um nome."
                    ],
                    [
                        "Freya",
                        "Tem. Alaric! É você! Fico tão feliz perto de você que até esqueço o calor da forja."
                    ],
                    [
                        "Alaric",
                        "E eu admiro a alegria com que transforma problemas em possibilidades."
                    ],
                    [
                        "Freya",
                        "Então... quer construir algo comigo que não caiba numa bigorna? Um futuro nosso?"
                    ],
                    [
                        "Alaric",
                        "Quero. E prometo que teremos histórias para contar a cada nova faísca."
                    ],
                    [
                        "Freya",
                        "Ah! Você conseguiu me deixar ainda mais feliz do que quando acerto uma lâmina perfeita!"
                    ]
                ]
            ]
        ],
        "lyra": [
            [
                "A medida correta",
                [
                    [
                        "Lyra",
                        "Alaric, suas perguntas podem esperar até eu concluir esta mistura."
                    ],
                    [
                        "Alaric",
                        "Não quero atrapalhar. O que está tentando preparar?"
                    ],
                    [
                        "Lyra",
                        "Uma fórmula para reduzir os efeitos colaterais de um tônico. Os ingredientes são instáveis."
                    ],
                    [
                        "Alaric",
                        "Posso revisar as anotações com você. Às vezes outro par de olhos encontra um detalhe."
                    ],
                    [
                        "Lyra",
                        "Aceito, desde que siga as instruções à risca."
                    ],
                    [
                        "Alaric",
                        "Combinado. Você me ensina o método; eu ajudo a registrar cada resultado."
                    ],
                    [
                        "Lyra",
                        "Uma abordagem sensata. Sua presença talvez seja mais útil do que eu esperava."
                    ]
                ]
            ],
            [
                "Entre fórmulas e dúvidas",
                [
                    [
                        "Lyra",
                        "Há uma questão que não aparece nos livros: quando uma descoberta está pronta para ser compartilhada?"
                    ],
                    [
                        "Alaric",
                        "Quando a pessoa que a criou confia nos resultados, mas também nas consequências."
                    ],
                    [
                        "Lyra",
                        "Minha antiga mentora divulgou uma receita prematuramente. Muitas pessoas confiaram nela."
                    ],
                    [
                        "Alaric",
                        "Isso explica seu rigor. Você não precisa repetir os erros dela para provar seu valor."
                    ],
                    [
                        "Lyra",
                        "Você percebe coisas que eu prefiro não dizer."
                    ],
                    [
                        "Alaric",
                        "Aprendi a escutar antes de tirar conclusões."
                    ],
                    [
                        "Lyra",
                        "Interessante. Talvez eu deva reservar mais tempo para nossas conversas... em nome da pesquisa, claro."
                    ]
                ]
            ],
            [
                "Um experimento delicado",
                [
                    [
                        "Lyra",
                        "Preciso de uma opinião sobre algo que não consigo medir em frascos."
                    ],
                    [
                        "Alaric",
                        "Isso soa importante. Estou ouvindo."
                    ],
                    [
                        "Lyra",
                        "Às vezes fico esperando por uma pessoa específica, sem qualquer razão prática."
                    ],
                    [
                        "Alaric",
                        "E essa pessoa costuma aparecer?"
                    ],
                    [
                        "Lyra",
                        "Com frequência irritante. É pontual quando não peço e paciente quando preciso."
                    ],
                    [
                        "Alaric",
                        "Talvez ela também esteja interessada nas suas descobertas."
                    ],
                    [
                        "Lyra",
                        "Talvez... mas começo a suspeitar que meu interesse já não se limita à ciência. Não tire conclusões precipitadas."
                    ]
                ]
            ],
            [
                "Os segredos do laboratório",
                [
                    [
                        "Lyra",
                        "Você foi a única pessoa a quem mostrei meu caderno de fórmulas incompletas."
                    ],
                    [
                        "Alaric",
                        "É uma confiança que não pretendo desperdiçar."
                    ],
                    [
                        "Lyra",
                        "Há uma página em branco no final. Guardei para algo que ainda não compreendo."
                    ],
                    [
                        "Alaric",
                        "Uma pesquisa nova?"
                    ],
                    [
                        "Lyra",
                        "Uma hipótese: estar ao seu lado melhora meu humor de forma estatisticamente evidente."
                    ],
                    [
                        "Alaric",
                        "Posso ajudar na coleta de dados. Uma caminhada, talvez?"
                    ],
                    [
                        "Lyra",
                        "Aceito. E, se me oferecer a mão, não vou considerar uma interferência no experimento."
                    ]
                ]
            ],
            [
                "Uma conclusão inesperada",
                [
                    [
                        "Lyra",
                        "Cheguei a uma conclusão após meses de observação."
                    ],
                    [
                        "Alaric",
                        "Devo preparar papel e tinta?"
                    ],
                    [
                        "Lyra",
                        "Não será necessário. Minha conclusão diz respeito a você e a mim."
                    ],
                    [
                        "Alaric",
                        "Então prefiro escutar diretamente."
                    ],
                    [
                        "Lyra",
                        "Eu me apaixonei por você, Alaric. Não é efeito de poção, sugestão ou acidente."
                    ],
                    [
                        "Alaric",
                        "Fico feliz que tenha dito isso. Também me apaixonei por você."
                    ],
                    [
                        "Lyra",
                        "Seu sorriso confirma minhas suspeitas. Gostaria de continuar essa pesquisa ao longo de muitos anos."
                    ],
                    [
                        "Alaric",
                        "Com prazer. E sem necessidade de resultados apressados."
                    ]
                ]
            ]
        ],
        "mira": [
            [
                "O caderno escondido",
                [
                    [
                        "Mira",
                        "B-bom dia, Alaric! Desculpe a bagunça... derrubei meus cadernos quando você entrou."
                    ],
                    [
                        "Alaric",
                        "Posso ajudar a recolhê-los. Você escreve histórias?"
                    ],
                    [
                        "Mira",
                        "Às vezes... É um pequeno diário de viagens que nunca tive coragem de fazer."
                    ],
                    [
                        "Alaric",
                        "Você tem algum lugar com que sonha conhecer?"
                    ],
                    [
                        "Mira",
                        "Um vilarejo perto do mar. Minha mãe falava dele quando eu era criança."
                    ],
                    [
                        "Alaric",
                        "Podemos procurar um mapa e marcar o caminho. Um sonho fica menos distante quando tem um primeiro passo."
                    ],
                    [
                        "Mira",
                        "Obrigada... Eu nunca tinha contado isso a um cliente. Você me faz sentir que minhas ideias importam."
                    ]
                ]
            ],
            [
                "A mercadoria desaparecida",
                [
                    [
                        "Mira",
                        "Alaric... eu precisava perguntar algo, mas estou com vergonha."
                    ],
                    [
                        "Alaric",
                        "Pode falar. Não precisa encontrar as palavras perfeitas."
                    ],
                    [
                        "Mira",
                        "Faltaram itens no estoque e tenho medo de acusar alguém injustamente."
                    ],
                    [
                        "Alaric",
                        "Vamos conferir as entregas e as notas antes de concluir qualquer coisa."
                    ],
                    [
                        "Mira",
                        "Você não acha que sou uma comerciante incompetente?"
                    ],
                    [
                        "Alaric",
                        "Acho que você se importa o bastante para investigar com cuidado. Isso é responsabilidade."
                    ],
                    [
                        "Mira",
                        "O-obrigada. Se encontrarmos o erro, eu lhe devo um chá."
                    ],
                    [
                        "Alaric",
                        "Aceito o chá, mesmo que o erro esteja apenas em uma coluna da planilha."
                    ]
                ]
            ],
            [
                "Uma carta da família",
                [
                    [
                        "Mira",
                        "Recebi uma carta da minha irmã. Ela diz que estou desperdiçando a juventude atrás do balcão."
                    ],
                    [
                        "Alaric",
                        "E o que você sente quando lê isso?"
                    ],
                    [
                        "Mira",
                        "Medo de que ela tenha razão. Eu gosto da loja, mas também queria ser mais corajosa."
                    ],
                    [
                        "Alaric",
                        "Coragem não exige abandonar aquilo que você ama. Podemos planejar uma pequena viagem em um dia de folga."
                    ],
                    [
                        "Mira",
                        "V-você realmente iria comigo?"
                    ],
                    [
                        "Alaric",
                        "Claro. Você escolhe o destino; eu cuido dos preparativos."
                    ],
                    [
                        "Mira",
                        "Eu... acho que ficaria muito feliz. Talvez eu seja um pouco mais corajosa quando você está por perto."
                    ]
                ]
            ],
            [
                "Um segredo entre sorrisos",
                [
                    [
                        "Mira",
                        "Alaric, feche a porta por um instante. Preciso lhe mostrar algo..."
                    ],
                    [
                        "Alaric",
                        "O que aconteceu?"
                    ],
                    [
                        "Mira",
                        "Comecei a escrever uma história sobre uma comerciante e alguém que sempre aparece para ajudá-la."
                    ],
                    [
                        "Alaric",
                        "Parece uma história interessante. O que acontece com eles?"
                    ],
                    [
                        "Mira",
                        "E-eles vão ficando próximos... e ela não sabe como dizer que sente falta dele."
                    ],
                    [
                        "Alaric",
                        "Talvez ela possa começar com uma frase simples: 'Gosto de você e quero que fique'."
                    ],
                    [
                        "Mira",
                        "Eu... gosto de você e quero que fique, Alaric."
                    ],
                    [
                        "Alaric",
                        "Então fico. E prometo ler sua história quando você quiser mostrá-la."
                    ]
                ]
            ],
            [
                "O convite que guardou",
                [
                    [
                        "Mira",
                        "P-preparei duas xícaras de chá. A outra... é para você, se não se importar."
                    ],
                    [
                        "Alaric",
                        "Ficarei feliz. Você parece nervosa."
                    ],
                    [
                        "Mira",
                        "Um pouco. Passei dias tentando escrever um convite e rasguei todas as versões."
                    ],
                    [
                        "Alaric",
                        "Não precisa esconder o que sente. Sua voz é mais importante que o papel."
                    ],
                    [
                        "Mira",
                        "Então vou tentar... Quero viajar com você, rir de histórias bobas e abrir a loja sabendo que voltará para me ver."
                    ],
                    [
                        "Alaric",
                        "Também quero dividir essas coisas com você, Mira. Eu te amo."
                    ],
                    [
                        "Mira",
                        "E-eu também amo você, Alaric. Ainda fico tímida quando digo isso... mas agora é uma timidez feliz."
                    ],
                    [
                        "Alaric",
                        "Não precisa mudar quem é. É justamente essa Mira que eu amo."
                    ]
                ]
            ]
        ]
    })


# O segundo coração da Silas usa as falas de “O peso das responsabilidades”.
# As duas imagens do escritório vêm antes das poses cena_0-2.
init 2 python hide:
    falas_escritorio = tuple((nome, fala, None) for nome, fala in MD_EVENTOS_CORACOES_MD["silas"][1][1])
    MD_EVENTOS_CORACOES_POSES_MD[("silas", 2)] = (
        (
            ("images/cenas/narrativas/escritorio_silas_2.png", (
                ("Silas", "Trouxe chá para nós. Se continuar olhando para esses papéis, vai deixar a xícara esfriar.", "I brought tea for us. If you keep looking at those papers, your cup will get cold."),
                ("Alaric", "Já chega de contas por hoje. Você pode fazer uma pausa comigo?", "That's enough ledgers for today. Would you take a break with me?"),
            )),
            ("images/cenas/narrativas/escritorio_silas_2-1.png", (
                ("Silas", "Posso. Queria ficar aqui do seu lado um pouco, longe da mesa.", "I would. I'd like to stay by your side for a little while, away from the desk."),
                ("Alaric", "Então não volte para os papéis ainda. O chá ainda está quente.", "Then don't go back to the papers just yet. The tea is still warm."),
            )),
        ),
        ((None, falas_escritorio[4:6], falas_escritorio[6:]),),
    )


# Estados, transicoes e telas dos eventos de coracao.
default eventos_relacionamento_concluidos_md = {}
default md_eventos_narrativos_vistos_md = set()
default md_eventos_narrativos_revisoes_vistas_md = {}
# A primeira versão deste evento só tinha a abertura da queda de braço.
define MD_EVENTOS_NARRATIVOS_REVISOES_MD = {("thokash", 1): 1}
define md_eventos_fade_cena_md = Fade(0.30, 0.06, 0.36)
define md_eventos_fade_poses_md = Fade(0.50, 0.10, 0.60)
default md_eventos_coracoes_poses_vistos_md = {}
default persistent.md_galeria_eventos_md = set()


init 5 python:
    def md_eventos_catalogar_aberturas_md(arquivos, npcs):
        raiz = MD_NARRATIVA_LEGADO[0]
        padrao = _md_narrativa_re.compile(r"(.+)_([1-5])(?:-(\d+))?(\.[a-z0-9]+)")
        ids = sorted(npcs, key=len, reverse=True)
        aberturas = {}
        for arquivo in sorted(arquivos, key=str.casefold):
            caminho = arquivo.lower()
            if not caminho.startswith(raiz):
                continue
            m = padrao.fullmatch(caminho[len(raiz):])
            if not m:
                continue
            prefixo, nivel, parte, ext = m.groups()
            if "/" in prefixo or ext not in MD_NARRATIVA_EXTENSOES:
                continue
            npc = next((ident for ident in ids if prefixo == ident or prefixo.endswith("_" + ident)), None)
            if npc:
                partes = aberturas.setdefault((npc, int(nivel)), {})
                partes.setdefault(int(parte or 0), arquivo)
        return {chave: tuple(arquivos[parte] for parte in sorted(arquivos)) for chave, arquivos in aberturas.items()}

    def md_eventos_catalogar_continuacoes_md(arquivos):
        raiz = MD_NARRATIVA_RAIZES["npc"]
        padrao = _md_narrativa_re.compile(r"([^/]+)/(eventos/)?cena_0-([1-5])(?:-(\d+))?_(inicio|final)(\.[a-z0-9]+)")
        dados = {}
        for arquivo in sorted(arquivos, key=str.casefold):
            caminho = arquivo.lower()
            if not caminho.startswith(raiz):
                continue
            m = padrao.fullmatch(caminho[len(raiz):])
            if not m:
                continue
            npc, pasta_eventos, nivel, parte, etapa, ext = m.groups()
            if ext not in MD_NARRATIVA_EXTENSOES:
                continue
            chave = (md_narrativa_ident(npc), int(nivel))
            origem = (int(parte or 0), bool(pasta_eventos))
            etapas = dados.setdefault(chave, {}).setdefault(origem, {})
            prioridade = MD_NARRATIVA_EXTENSOES.index(ext)
            if etapa not in etapas or prioridade < etapas[etapa][0]:
                etapas[etapa] = (prioridade, arquivo)
        continuacoes = {}
        for chave, origens in dados.items():
            pares = continuacoes.setdefault(chave, {})
            # O par completo em eventos substitui o par antigo da mesma parte.
            for (parte, _), etapas in sorted(origens.items()):
                if "inicio" in etapas and "final" in etapas:
                    pares[parte] = (chave[1], etapas["inicio"][1], etapas["final"][1])
        return continuacoes

    MD_EVENTOS_ABERTURAS_MD = md_eventos_catalogar_aberturas_md(MD_NARRATIVA_ARQUIVOS, MD_EVENTOS_NPCS_MD)
    MD_EVENTOS_CONTINUACOES_MD = md_eventos_catalogar_continuacoes_md(MD_NARRATIVA_ARQUIVOS)

    def md_narrativa_cena_coracao_md(npc, nivel, parte=None):
        pares = MD_EVENTOS_CONTINUACOES_MD.get((npc, nivel), {})
        par = pares.get(parte or 0)
        if par or parte is None:
            return par
        # Compatibilidade com os nomes anteriores das poses da Silas.
        base = "{}{}/cena_{}-{}_".format(MD_NARRATIVA_RAIZES["npc"], npc, nivel, parte)
        inicio = next((base + "inicio" + ext for ext in MD_NARRATIVA_EXTENSOES if renpy.loadable(base + "inicio" + ext)), None)
        final = next((base + "final" + ext for ext in MD_NARRATIVA_EXTENSOES if renpy.loadable(base + "final" + ext)), None)
        return (nivel, inicio, final) if inicio and final else None

    def md_evento_narrativo_continuacoes_md(npc, nivel, evento=None):
        pares = MD_EVENTOS_CONTINUACOES_MD.get((npc, nivel), {})
        if pares:
            return tuple(pares.values())
        numeros = (evento or {}).get("cenas_continuacao", ())
        if numeros:
            existentes = {par[0]: par for par in md_narrativa_catalogo(npc, tipo="npc", incluir_cena_zero=0 in numeros)}
            primeiro = next((existentes[n] for n in numeros if n in existentes), None)
            if primeiro:
                return (primeiro,)
        return ()

    def md_evento_narrativo_completar_etapas_md(npc, nivel, etapas):
        roteiro = md_eventos_roteiro_cena_md(npc)
        falas_padrao = tuple((nome, fala, None) for nome, fala in roteiro[nivel - 1][1]) if nivel <= len(roteiro) else ()
        total_falas, total_etapas = len(falas_padrao), len(etapas)
        preenchidas = []
        for indice, (arquivo, falas) in enumerate(etapas):
            nome_arquivo = arquivo.rsplit("/", 1)[-1].rsplit(".", 1)[0].lower()
            if not falas:
                falas = MD_EVENTOS_FALAS_ABERTURA_MD.get(nome_arquivo, ())
            if not falas:
                inicio = indice * total_falas // total_etapas
                final = (indice + 1) * total_falas // total_etapas
                falas = falas_padrao[inicio:final]
            preenchidas.append((arquivo, falas))
        return tuple(preenchidas)

    def md_evento_narrativo_dados_md(npc, nivel):
        chave = (npc, nivel)
        evento = MD_EVENTOS_NARRATIVOS_MD.get(chave, {})
        roteirizadas = tuple((arquivo, falas) for arquivo, falas in evento.get("etapas", ()) if renpy.loadable(arquivo))
        arquivos = {arquivo for arquivo, _ in roteirizadas}
        etapas = roteirizadas + tuple((arquivo, ()) for arquivo in MD_EVENTOS_ABERTURAS_MD.get(chave, ()) if arquivo not in arquivos)
        if not etapas:
            return None
        return dict(evento, etapas=md_evento_narrativo_completar_etapas_md(npc, nivel, etapas))

    def md_evento_narrativo_pode_abrir_md(npc, nivel):
        if not 1 <= nivel <= md_eventos_limite_coracoes_md(npc):
            return False
        if md_eventos_disponivel_md(npc, nivel):
            return True
        if not md_eventos_feito_md(npc, nivel):
            return False
        evento = md_evento_narrativo_dados_md(npc, nivel)
        if evento:
            chave = (npc, nivel)
            if MD_EVENTOS_NARRATIVOS_REVISOES_MD.get(chave, 0) > md_eventos_narrativos_revisoes_vistas_md.get(chave, 0):
                return True
            return chave not in md_eventos_narrativos_vistos_md and not md_galeria_evento_liberado_md(npc, nivel)
        return not md_evento_narrativo_continuacoes_md(npc, nivel)

    def md_evento_narrativo_transicao_final_md(npc, nivel, evento=None, tela="md_evento_narrativo_md", pela_galeria=False):
        cenas = md_evento_narrativo_continuacoes_md(npc, nivel, evento)
        if cenas:
            return md_evento_narrativo_abrir_par_md(npc, nivel, cenas[0], 0, evento, tela, pela_galeria)
        if pela_galeria:
            return Hide(tela, md_eventos_fade_cena_md)
        return Function(md_eventos_finalizar_cena_md, npc, nivel, tela=tela)

    def md_evento_narrativo_abrir_par_md(npc, nivel, cena, parte, evento, tela, pela_galeria):
        numero, inicio, final = cena
        nome = (evento or {}).get("nome_continuacao", MD_EVENTOS_NOMES_MD.get(npc, npc))
        return [Hide(tela), Show("md_cenas_narrativas_visualizador", md_eventos_fade_poses_md,
            _tag="md_evento_narrativo_continuacao_md", numero=numero, inicio=inicio, final=final,
            personagem_id=npc, tipo="npc", nome_personagem=nome, evento_coracao=nivel,
            parte_coracao=parte, pela_galeria=pela_galeria)]


screen md_evento_narrativo_md(npc, nivel, pela_galeria=False):
    modal True
    zorder 380
    default etapa = 0
    default indice = 0
    default ocultar = False
    default quadro_inferior_visivel = False
    $ fechar = Hide("md_evento_narrativo_md", md_eventos_fade_cena_md)
    $ evento = md_evento_narrativo_dados_md(npc, nivel)
    $ permitido = md_galeria_evento_liberado_md(npc, nivel) if pela_galeria else md_evento_narrativo_pode_abrir_md(npc, nivel)

    if not evento or not permitido:
        timer 0.01 action fechar
    else:
        $ arquivo, falas = evento["etapas"][etapa]
        $ fala_atual = min(indice, len(falas) - 1)
        $ espera_quadro_inferior = (arquivo == "images/cenas/narrativas/ferreiro_freya_3-2.png" and indice == 0 and not quadro_inferior_visivel)
        use md_narrativa_quadro_md(arquivo, ajuste="cover"):
            if espera_quadro_inferior:
                # A divisão branca dos quadros termina em y=546 na tela de 1920×1080.
                add Solid("#000000") ypos 546 xysize (1920, 534)
                timer 1.0 action SetScreenVariable("quadro_inferior_visivel", True)

            if not ocultar:
                if espera_quadro_inferior:
                    $ avancar = NullAction()
                elif fala_atual + 1 < len(falas):
                    $ avancar = SetScreenVariable("indice", fala_atual + 1)
                elif etapa + 1 < len(evento["etapas"]):
                    $ avancar = [SetScreenVariable("etapa", etapa + 1), SetScreenVariable("indice", 0), With(md_eventos_fade_cena_md)]
                else:
                    $ avancar = md_evento_narrativo_transicao_final_md(npc, nivel, evento, pela_galeria=pela_galeria)

                if falas:
                    $ nome, pt, en = falas[fala_atual]
                    frame:
                        xpos 120
                        ypos 820
                        xsize 1680
                        padding (30, 22)
                        background Solid("#25101890")
                        vbox:
                            spacing 12
                            if nome:
                                text nome size 34 color "#E9C477"
                            text (__(pt) if en is None else reputacao_texto_md(pt, en)) size 28 color "#FFFFFF" xmaximum 1600

                button:
                    xysize (1920, 1080)
                    background None
                    hover_background None
                    action avancar

                key "dismiss" action avancar

        key "K_h" action ToggleScreenVariable("ocultar")

    key "K_ESCAPE" action fechar
    key "game_menu" action fechar


init 3 python:
    MD_EVENTOS_CENAS_ADICIONAIS_MD = {
        "kaela": (
            (("Além da cobrança", "Beyond the payment"),
             ("Hoje eu trouxe os recibos, mas confesso que esperava encontrar você.", "I brought the receipts today, but I admit I hoped to see you."),
             ("Vamos deixar as contas fechadas por um instante. Gostaria de saber como foi sua viagem.", "Let's close the books for a moment. I'd like to hear about your journey.")),
            (("Uma tarde sem pressa", "An unhurried afternoon"),
             ("Saio sempre antes de o chá esfriar. Hoje posso ficar mais um pouco.", "I always leave before the tea cools. Today I can stay a little longer."),
             ("Então vou servir outra xícara. Pode ficar o tempo que quiser.", "Then I'll pour another cup. Stay as long as you like.")),
            (("Um acordo pessoal", "A personal understanding"),
             ("Passei muito tempo medindo promessas em moedas. Com você, quero tentar outra coisa.", "I've spent too long measuring promises in coin. With you, I'd like to try something else."),
             ("Podemos começar com uma promessa simples. Diga-me quando quiser voltar.", "We can start with a simple promise. Tell me when you want to come back.")),
            (("Antes da partida", "Before departure"),
             ("Posso me despedir de você de outro jeito hoje?", "May I say goodbye to you differently today?"),
             ("Pode, se for o que você quer. Eu gostaria.", "You may, if you want to. I'd like that.")),
            (("A visita que escolhi", "The visit I chose"),
             ("Da próxima vez não venho pela mensalidade. Venho por nós.", "Next time I won't come for the payment. I'll come for us."),
             ("Vou esperar por você. E, quando chegar, teremos o dia inteiro.", "I'll be waiting. And when you arrive, we'll have the whole day.")),
        ),
        "rona": (
            (("Uma hora emprestada", "An hour of our own"),
             ("Planejei todos os compromissos da tarde. Deixei esta hora livre de propósito.", "I planned every appointment this afternoon. I left this hour free on purpose."),
             ("Se quiser dividir esse tempo comigo, guardo os papéis até amanhã.", "If you'd like to share it with me, I'll put the papers away until tomorrow.")),
            (("À mesa sem protocolo", "A table without protocol"),
             ("Na casa aristocrática, todo convite tem um motivo. O meu é só conversar com você.", "At the noble house, every invitation has a purpose. Mine is just to talk to you."),
             ("É um ótimo motivo. Conte-me algo que você raramente pode dizer lá.", "That's a fine reason. Tell me something you rarely get to say there.")),
            (("O que vale guardar", "What is worth keeping"),
             ("Guardei seu bilhete entre documentos importantes. Fez meu dia melhor.", "I kept your note among the important papers. It made my day better."),
             ("Fico feliz. Quer que eu escreva outro, ou prefere que eu diga pessoalmente?", "I'm glad. Shall I write another, or would you rather hear it in person?")),
            (("Um convite sincero", "An honest invitation"),
             ("Quero convidá-lo para uma noite a dois. Você gostaria?", "I'd like to invite you to spend an evening together. Would you like that?"),
             ("Gostaria, Rona. Escolha um lugar onde possamos estar à vontade.", "I'd like that, Rona. Choose somewhere we can both feel at ease.")),
            (("Sem formalidades", "Without ceremony"),
             ("Quando estou com você, não preciso ensaiar o que vou dizer.", "With you, I don't have to rehearse what I say."),
             ("Ainda bem. Quero conhecer tudo o que você escolher me contar.", "I'm glad. I want to hear whatever you choose to share.")),
        ),
        "nocturna": (
            (("Uma pausa no silêncio", "A pause in the silence"),
             ("Você percebeu que eu estava ali e, mesmo assim, esperou que eu falasse.", "You noticed I was there, and you still waited for me to speak."),
             ("Achei que você falaria quando quisesse. Não havia pressa.", "I thought you'd speak when you wanted to. There was no hurry.")),
            (("Sem vigília", "Off watch"),
             ("Hoje vim sem tarefa alguma. Queria descobrir como é ficar em silêncio com você.", "I came with no assignment today. I wanted to know what silence feels like with you."),
             ("A cadeira é sua. Podemos conversar quando der vontade.", "The chair is yours. We can talk whenever we feel like it.")),
            (("Um segredo simples", "A simple secret"),
             ("Meu segredo é pequeno. Passei o dia esperando por este momento.", "My secret is small. I've spent the day waiting for this moment."),
             ("Acho que guardamos o mesmo segredo.", "I think we've been keeping the same secret.")),
            (("Perto da luz", "Close to the light"),
             ("Posso sentar mais perto? Hoje não quero ficar do outro lado da mesa.", "May I sit closer? Tonight I don't want to stay across the table."),
             ("Pode. Eu também queria você mais perto.", "You may. I wanted you closer, too.")),
            (("O caminho de volta", "The way back"),
             ("Aprendi a partir sem deixar rastro. Com você, quero aprender a voltar.", "I learned to leave without a trace. With you, I want to learn to return."),
             ("Sempre que quiser voltar, podemos escolher juntos o próximo passo.", "Whenever you want to return, we can choose the next step together.")),
        ),
        "scarlett": (
            (("Entre dois contratos", "Between contracts"),
             ("Vim sem um contrato desta vez. Posso pedir só um pouco da sua companhia?", "I came without a contract this time. May I ask for a little of your company?"),
             ("Pode. E, pela primeira vez hoje, não vou perguntar qual é a missão.", "You may. And for the first time today, I won't ask what the mission is.")),
            (("Uma escolha minha", "My own choice"),
             ("Na guilda, todos perguntam o que eu aceitaria fazer. Você perguntou o que eu quero.", "At the guild, everyone asks what I'd agree to do. You asked what I want."),
             ("A resposta importa para mim. Mesmo que mude amanhã.", "The answer matters to me. Even if it changes tomorrow.")),
            (("Depois do trabalho", "After the work is done"),
             ("Terminei cedo para poder vê-lo. É mais fácil admitir isso do que eu imaginava.", "I finished early so I could see you. It's easier to admit than I expected."),
             ("Que bom que veio. Eu também tive vontade de vê-la.", "I'm glad you came. I wanted to see you, too.")),
            (("Uma aposta honesta", "An honest wager"),
             ("Minha pergunta é direta. Você gostaria que eu o beijasse?", "I'll ask plainly. Would you like me to kiss you?"),
             ("Gostaria, Scarlett. Se você ainda quiser.", "I would, Scarlett. If you still want to.")),
            (("Longe da guilda", "Away from the guild"),
             ("Quero um lugar onde possamos ser só nós dois por uma noite.", "I want somewhere we can just be ourselves for one evening."),
             ("Vamos escolher juntos. O importante é que os dois queiram estar lá.", "Let's choose together. What matters is that we both want to be there.")),
        ),
        "sword_maiden": (
            (("Uma vela acesa", "A lighted candle"),
             ("Depois que todos partem, costumo deixar uma vela acesa. Hoje pensei em você.", "After everyone leaves, I usually leave a candle burning. Today I thought of you."),
             ("Obrigado por me contar. Posso ficar até a chama baixar?", "Thank you for telling me. May I stay until the flame burns low?")),
            (("Um lugar tranquilo", "A quiet place"),
             ("Aqui posso ouvir outra coisa além dos pedidos de ajuda. Conte-me como você está.", "Here I can hear something besides requests for help. Tell me how you are."),
             ("Estou melhor agora. E gostaria de ouvir como você está também.", "I'm better now. And I'd like to hear how you are, too.")),
            (("Apoio", "Support"),
             ("De vez em quando, quero poder me apoiar em alguém sem precisar explicar tudo.", "Sometimes I want to lean on someone without having to explain everything."),
             ("Pode se apoiar em mim. E pode falar quando quiser.", "You can lean on me. And you can talk whenever you want.")),
            (("Um gesto de carinho", "A gesture of affection"),
             ("Eu gostaria de abraçá-lo. Você se sentiria à vontade?", "I'd like to hold you. Would you be comfortable with that?"),
             ("Sim. Eu também gostaria de abraçá-la.", "Yes. I'd like to hold you, too.")),
            (("O que sentimos", "What we feel"),
             ("O que sinto por você cresceu devagar. Hoje quero dizer que escolhi estar aqui.", "What I feel for you grew slowly. Today I want to say I chose to be here."),
             ("Eu também escolhi. Vamos continuar no ritmo que fizer sentido para nós dois.", "I chose this, too. Let's go at a pace that feels right for both of us.")),
        ),
    }

    def md_monstra_eventos_md(npc):
        t = reputacao_texto_md
        nome = md_monstra_nome_md(npc)
        base = (
            (("Um novo lar", "A new home"), ("Obrigada por respeitar minha escolha de morar aqui.", "Thank you for respecting my choice to live here."), ("Espero que se sinta em casa.", "I hope you feel at home.")),
            (("Amizade", "Friendship"), ("Gosto das nossas conversas.", "I enjoy our conversations."), ("Eu também.", "So do I.")),
            (("Confiança", "Trust"), ("Sinto que posso confiar em você.", "I feel I can trust you."), ("Quero merecer essa confiança.", "I want to deserve that trust.")),
            (("Um encontro", "A date"), ("Gostaria de passar uma noite tranquila ao seu lado.", "I would like to spend a quiet evening with you."), ("Será um prazer.", "It would be my pleasure.")),
            (("Escolhas do coração", "Choices of the heart"), ("Quero construir um futuro ao seu lado, se você também quiser.", "I want to build a future with you, if you want that too."), ("Quero, e sempre respeitarei suas escolhas.", "I do, and I will always respect your choices.")),
        )
        return [(t(*titulo), [(nome, t(*fala)), ("Alaric", t(*resposta))]) for titulo, fala, resposta in base]

    def md_eventos_roteiro_cena_md(npc):
        if npc in MD_MONSTRAS_MD:
            return md_monstra_eventos_md(npc)
        if npc in MD_EVENTOS_CENAS_ADICIONAIS_MD:
            nome = MD_EVENTOS_NOMES_MD[npc]
            return [
                (reputacao_texto_md(*titulo), [(nome, reputacao_texto_md(*fala)),
                                              ("Alaric", reputacao_texto_md(*resposta))])
                for titulo, fala, resposta in MD_EVENTOS_CENAS_ADICIONAIS_MD[npc]
            ]
        return MD_EVENTOS_CORACOES_MD.get(npc) or [
            (reputacao_texto_md("Evento {}", "Event {}").format(nivel), ()) for nivel in range(1, 6)]

    def md_eventos_pasta_cena_md(npc, nivel):
        return "images/eventos_coracao/{}/coracao_{:02d}/".format(npc, nivel)

    def md_eventos_cenario_cena_md(pasta, nivel):
        cenario = pasta + "cenario.webp"
        if renpy.loadable(cenario):
            return cenario
        locais = ("escritorio", "sala_refeicao", "salao", "sala_refeicao", "escritorio")
        local = locais[nivel - 1]
        if local == comodo_atual:
            local = "salao" if local != "salao" else "sala_refeicao"
        return imagem_cenario_mansao(local)

    def md_eventos_retrato_cena_md(npc):
        if npc in MD_HIGHBRIDGE_NPCS:
            return md_highbridge_retrato(npc)
        return md_morador_sprite_md(npc)

    def md_eventos_finalizar_cena_md(npc, nivel, video=None, tela="md_evento_coracao_cena_md"):
        if video and renpy.loadable(video):
            renpy.invoke_in_new_context(renpy.movie_cutscene, video, stop_music=False)
        if tela in ("md_evento_narrativo_md", "md_evento_narrativo_continuacao_md"):
            renpy.retain_after_load()
            chave = (npc, nivel)
            md_eventos_narrativos_vistos_md.add(chave)
            if chave in MD_EVENTOS_NARRATIVOS_REVISOES_MD:
                md_eventos_narrativos_revisoes_vistas_md[chave] = MD_EVENTOS_NARRATIVOS_REVISOES_MD[chave]
        md_eventos_concluir_md(npc, nivel)
        md_galeria_importar_eventos_md()
        renpy.hide_screen(tela)
        renpy.transition(md_eventos_fade_cena_md)

    def md_eventos_poses_etapas_md(npc, nivel, incluir_abertura=True):
        roteiro = MD_EVENTOS_CORACOES_POSES_MD.get((npc, nivel))
        if roteiro is None:
            return ()
        abertura, partes = roteiro
        etapas = []
        if incluir_abertura:
            etapas.extend((arquivo, falas) for arquivo, falas in abertura if arquivo is None or renpy.loadable(arquivo))
            arquivos = {arquivo for arquivo, _ in etapas}
            extras = tuple((arquivo, ()) for arquivo in MD_EVENTOS_ABERTURAS_MD.get((npc, nivel), ()) if arquivo not in arquivos)
            etapas.extend(md_evento_narrativo_completar_etapas_md(npc, nivel, extras))
        for parte, falas_inicio, falas_final in partes:
            par = md_narrativa_cena_coracao_md(npc, nivel, parte)
            if par is None:
                return ()
            etapas.extend(((par[1], falas_inicio), (par[2], falas_final)))
        return tuple(etapas)

    def md_eventos_poses_vistas_md(npc, nivel):
        return bool(renpy.store.md_eventos_coracoes_poses_vistos_md.get(md_eventos_id_md(npc, nivel)))

    def md_eventos_poses_pode_abrir_md(npc, nivel):
        if nivel > md_eventos_limite_coracoes_md(npc) or md_eventos_poses_vistas_md(npc, nivel):
            return False
        return md_eventos_disponivel_md(npc, nivel) or (
            md_eventos_feito_md(npc, nivel) and md_eventos_conhecida_md(npc)
            and md_eventos_coracoes_atual_md(npc) >= nivel
        )

    def md_eventos_poses_avancar_md(etapa, indice, nova_midia=False):
        tela = "md_evento_coracao_poses_md"
        renpy.set_screen_variable("etapa", etapa, screen=tela)
        renpy.set_screen_variable("indice", indice, screen=tela)
        if nova_midia:
            renpy.transition(md_eventos_fade_poses_md)
        renpy.restart_interaction()

    def md_eventos_poses_finalizar_md(npc, nivel):
        if not md_eventos_poses_pode_abrir_md(npc, nivel):
            return
        renpy.retain_after_load()
        renpy.store.md_eventos_coracoes_poses_vistos_md[md_eventos_id_md(npc, nivel)] = True
        md_eventos_finalizar_cena_md(npc, nivel, tela="md_evento_coracao_poses_md")


screen md_evento_coracao_poses_md(npc, nivel, pela_galeria=False):
    modal True
    zorder 380
    default etapa = 0
    default indice = 0
    default ocultar = False
    $ etapas = md_eventos_poses_etapas_md(npc, nivel, incluir_abertura=not pela_galeria)
    $ fechar = Hide("md_evento_coracao_poses_md", md_eventos_fade_poses_md)
    $ permitido = md_galeria_evento_liberado_md(npc, nivel) if pela_galeria else md_eventos_poses_pode_abrir_md(npc, nivel)

    if not etapas or not permitido:
        timer 0.01 action fechar
    else:
        $ arquivo, falas = etapas[etapa]
        $ fala_atual = min(indice, len(falas) - 1)
        $ vai_ao_video_final = fala_atual + 1 == len(falas) and etapa + 1 < len(etapas) and md_narrativa_video_final_md(etapas[etapa + 1][0])
        $ emoldurar = bool(arquivo and arquivo.lower().startswith(MD_NARRATIVA_RAIZES["npc"]))
        $ tamanho_cena = (854, 480) if npc == "silas" and nivel in (4, 5) else None
        if not emoldurar:
            add Solid("#000000")
        use md_narrativa_quadro_md(arquivo, emoldurar=emoldurar, tamanho_cena=tamanho_cena):
            if not ocultar:
                if fala_atual + 1 < len(falas):
                    $ avancar = Function(md_eventos_poses_avancar_md, etapa, fala_atual + 1)
                elif etapa + 1 < len(etapas):
                    $ avancar = Function(md_eventos_poses_avancar_md, etapa + 1, 0, nova_midia=True)
                else:
                    $ avancar = fechar if pela_galeria else Function(md_eventos_poses_finalizar_md, npc, nivel)

                if falas:
                    $ nome, pt, en = falas[fala_atual]
                    frame:
                        xpos 120
                        ypos (870 if emoldurar else 820)
                        xsize 1680
                        padding (30, 22)
                        background Solid("#25101890")
                        vbox:
                            spacing 12
                            text nome size 34 color "#E9C477"
                            text (__(pt) if en is None else reputacao_texto_md(pt, en)) size 28 color "#FFFFFF" xmaximum 1600

                if vai_ao_video_final:
                    use md_narrativa_continuar_md(avancar)
                else:
                    button:
                        xysize (1920, 1080)
                        background None
                        hover_background None
                        action avancar

                    key "dismiss" action avancar

        key "K_h" action ToggleScreenVariable("ocultar")

    key "K_ESCAPE" action fechar
    key "game_menu" action fechar


screen md_evento_coracao_cena_md(npc, nivel, pela_galeria=False):
    modal True
    zorder 380
    default indice = 0

    $ pode_abrir = md_galeria_evento_liberado_md(npc, nivel) if pela_galeria else md_evento_narrativo_pode_abrir_md(npc, nivel)
    $ titulo, falas = md_eventos_roteiro_cena_md(npc)[nivel - 1] if pode_abrir else ("", ())
    $ pasta = md_eventos_pasta_cena_md(npc, nivel)
    $ video = pasta + "final.webm"
    $ imagem_final = pasta + "final.webp"
    $ fechar_cena = Hide("md_evento_coracao_cena_md", md_eventos_fade_cena_md)
    $ exclusiva = md_evento_narrativo_continuacoes_md(npc, nivel)

    if not pode_abrir:
        timer 0.01 action fechar_cena
    elif indice < len(falas):
        add Transform(md_eventos_cenario_cena_md(pasta, nivel), xysize=(1920, 1080), fit="cover")
        $ retrato = md_eventos_retrato_cena_md(npc)
        if retrato and renpy.loadable(retrato):
            add Transform(retrato, xysize=(640, 735), fit="contain"):
                xalign 0.76
                yalign 0.53

        add Solid("#080609") xysize (1920, 76)
        text __(titulo):
            xalign 0.5
            ypos 22
            size 28
            color "#E9C477"

        $ nome, fala = falas[indice]
        if indice + 1 < len(falas):
            $ avancar = SetScreenVariable("indice", indice + 1)
        elif exclusiva:
            $ avancar = md_evento_narrativo_transicao_final_md(npc, nivel, tela="md_evento_coracao_cena_md", pela_galeria=pela_galeria)
        elif renpy.loadable(video) or renpy.loadable(imagem_final):
            $ avancar = [SetScreenVariable("indice", indice + 1), With(md_eventos_fade_cena_md)]
        else:
            $ avancar = Function(md_eventos_finalizar_cena_md, npc, nivel)

        frame:
            xfill True
            yalign 1.0
            padding (240, 26)
            background Solid("#0E0A10F2")
            vbox:
                spacing 10
                text __(nome) size 31 color "#E9C477"
                text __(fala) size 28 color "#FFFFFF" xmaximum 1440
                textbutton __("Continuar"):
                    xalign 1.0
                    text_size 25
                    action avancar
        key "dismiss" action avancar
    else:
        $ midia_final = video if renpy.loadable(video) else imagem_final if renpy.loadable(imagem_final) else None
        $ avancar = md_evento_narrativo_transicao_final_md(npc, nivel, tela="md_evento_coracao_cena_md", pela_galeria=pela_galeria)
        use md_narrativa_quadro_md(midia_final, emoldurar=True):
            textbutton reputacao_texto_md("Concluir cena", "Finish scene"):
                xalign 0.95
                yalign 0.94
                text_size 26
                background Solid("#0E0A10F2")
                padding (22, 12)
                action avancar
            key "dismiss" action avancar
    key "K_ESCAPE" action fechar_cena
    key "game_menu" action fechar_cena


init 3 python:
    MD_NPCS_EVENTOS_EM_BREVE_MD = ("rona", "sword_maiden", "nocturna", "scarlett")
    MD_NPCS_ACOES_EM_BREVE_MD = MD_NPCS_EVENTOS_EM_BREVE_MD + ("valeria",)
    MD_NPCS_LIMITES_CORACOES_MD = {"laura": 3, "sasha": 3, "thokash": 3, "valeria": 3, "vivian": 0}
    MD_NPCS_LIMITES_FIXOS_CORACOES_MD = ("sasha", "thokash")

    MD_EVENTOS_NPCS_MD = (
        "silas", "sasha", "thokash", "laura", "valeria", "freya", "lyra", "mira", "vespera",
        "kaela", "rona", "nocturna", "scarlett", "sword_maiden", "vivian",
    )
    MD_EVENTOS_NOMES_MD = {
        "silas": "Silas Kaede", "sasha": "Sasha", "thokash": "Thokash",
        "laura": "Laura", "valeria": "Valeria", "freya": "Freya",
        "lyra": "Lyra", "mira": "Mira", "vespera": "Vespera", "kaela": "Kaela Thul",
        "rona": "Rona", "nocturna": "Nocturna", "scarlett": "Scarlett", "sword_maiden": "Sword Maiden",
        "vivian": "Vivian",
    }

    def md_eventos_limite_coracoes_md(npc):
        limite = MD_NPCS_LIMITES_CORACOES_MD.get(npc, 5)
        if npc in MD_NPCS_LIMITES_FIXOS_CORACOES_MD:
            return limite
        while limite < 5 and (npc, limite + 1) in MD_EVENTOS_ABERTURAS_MD:
            limite += 1
        return limite

    def md_eventos_em_breve_md(npc, nivel=None):
        if npc not in MD_NPCS_EVENTOS_EM_BREVE_MD:
            return False
        niveis = (nivel,) if nivel is not None else range(1, 6)
        return not any((npc, n) in MD_EVENTOS_ABERTURAS_MD for n in niveis)

    def md_eventos_coracoes_atual_md(npc):
        s = renpy.store
        if npc in MD_HIGHBRIDGE_NPCS:
            atual = s.md_highbridge_coracoes.get(npc, 0)
        else:
            atual = getattr(s, npc + "_coracoes", 0)
        return max(0, min(md_eventos_limite_coracoes_md(npc), int(atual)))

    def md_eventos_afinidade_md(npc):
        s = renpy.store
        if npc in MD_HIGHBRIDGE_NPCS:
            return int(s.md_highbridge_afinidade.get(npc, 0))
        return int(getattr(s, npc + "_afinidade", 0))

    def md_eventos_conhecida_md(npc):
        s = renpy.store
        if npc in MD_HIGHBRIDGE_NPCS:
            return bool(s.md_highbridge_conhecidas.get(npc, False))
        return bool(getattr(s, npc + "_conhecida", False))

    def md_eventos_fala_md(npc, tipo="saudacao"):
        indice = md_eventos_coracoes_atual_md(npc)
        tabelas = {
            "saudacao": MD_EVENTOS_SAUDACOES_MD,
            "conversar": MD_EVENTOS_CONVERSAS_MD,
            "flertar": MD_EVENTOS_FLERTES_MD,
        }
        falas = tabelas.get(tipo, {}).get(npc)
        if not falas:
            return ""
        return __(falas[min(indice, len(falas) - 1)])

    def md_eventos_id_md(npc, nivel):
        return "{}_evento_{}".format(npc, nivel)

    def md_eventos_feito_md(npc, nivel):
        return bool(renpy.store.eventos_relacionamento_concluidos_md.get(
            md_eventos_id_md(npc, nivel), False
        ))

    def md_eventos_tela_cena_md(npc, nivel):
        if (npc, nivel) in MD_EVENTOS_CORACOES_POSES_MD:
            return "md_evento_coracao_poses_md"
        if md_evento_narrativo_dados_md(npc, nivel):
            return "md_evento_narrativo_md"
        return "md_evento_coracao_cena_md"

    def md_galeria_importar_eventos_md():
        # Saves anteriores já guardam quais eventos e poses foram vistos.
        vistos = set()
        for npc in MD_EVENTOS_NPCS_MD:
            for nivel in range(1, 6):
                if (npc, nivel) in MD_EVENTOS_CORACOES_POSES_MD:
                    concluido = md_eventos_poses_vistas_md(npc, nivel)
                else:
                    concluido = md_eventos_feito_md(npc, nivel) and md_galeria_evento_tem_cena_md(npc, nivel)
                if concluido:
                    vistos.add((npc, nivel))
        if vistos - persistent.md_galeria_eventos_md:
            persistent.md_galeria_eventos_md = persistent.md_galeria_eventos_md | vistos
            renpy.save_persistent()

    def md_galeria_evento_tem_cena_md(npc, nivel):
        if (npc, nivel) in MD_EVENTOS_CORACOES_POSES_MD:
            return bool(md_eventos_poses_etapas_md(npc, nivel, incluir_abertura=False))
        return bool(MD_EVENTOS_CONTINUACOES_MD.get((npc, nivel)))

    def md_galeria_rever_cena_md(npc, nivel):
        if not md_galeria_evento_liberado_md(npc, nivel):
            return None
        if (npc, nivel) in MD_EVENTOS_CORACOES_POSES_MD:
            return Show("md_evento_coracao_poses_md", md_eventos_fade_poses_md, npc=npc, nivel=nivel, pela_galeria=True)
        evento = MD_EVENTOS_NARRATIVOS_MD.get((npc, nivel))
        return md_evento_narrativo_transicao_final_md(npc, nivel, evento, tela="md_evento_narrativo_continuacao_md", pela_galeria=True)

    def md_galeria_miniatura_md(npc, nivel):
        roteiro = MD_EVENTOS_CORACOES_POSES_MD.get((npc, nivel))
        cenas = (tuple(md_narrativa_cena_coracao_md(npc, nivel, parte) for parte, _, _ in roteiro[1]) if roteiro
                 else md_evento_narrativo_continuacoes_md(npc, nivel))
        for cena in cenas:
            if cena:
                for arquivo in cena[1:]:
                    base, extensao = arquivo.rsplit(".", 1)
                    if extensao.lower() != "webm":
                        return arquivo
                    for alternativa in MD_NARRATIVA_EXTENSOES[1:]:
                        if renpy.loadable(base + alternativa):
                            return base + alternativa
        return None

    def md_galeria_catalogo_md():
        catalogo = {}
        for npc in MD_EVENTOS_NPCS_MD:
            niveis = range(1, md_eventos_limite_coracoes_md(npc) + 1)
            cenas = {nivel: md_galeria_miniatura_md(npc, nivel) for nivel in niveis if md_galeria_evento_tem_cena_md(npc, nivel)}
            if cenas or any((npc, nivel) in MD_EVENTOS_ABERTURAS_MD for nivel in niveis):
                catalogo[npc] = cenas
        return catalogo

    def md_galeria_evento_liberado_md(npc, nivel):
        return (
            1 <= nivel <= md_eventos_limite_coracoes_md(npc)
            and (npc, nivel) in persistent.md_galeria_eventos_md
            and md_galeria_evento_tem_cena_md(npc, nivel)
        )

    def md_eventos_disponivel_md(npc, nivel):
        if md_eventos_em_breve_md(npc, nivel):
            return False
        if npc in MD_MONSTRAS_MD and (npc not in md_monstros_moradoras_md or not md_morador_no_quarto_md(npc)):
            return False
        if npc not in MD_EVENTOS_NPCS_MD or not 1 <= nivel <= md_eventos_limite_coracoes_md(npc):
            return False
        if not md_eventos_conhecida_md(npc) or md_eventos_feito_md(npc, nivel):
            return False
        atual = md_eventos_coracoes_atual_md(npc)
        if nivel <= atual:
            # Saves antigos: eventos ainda nao vistos podem ser assistidos.
            return True
        if npc == "silas":
            # A quest original de Silas continua responsavel por dar coracoes.
            return False
        return nivel == atual + 1 and md_eventos_afinidade_md(npc) >= 100

    def md_eventos_concluir_md(npc, nivel):
        """Verifica novamente o requisito para evitar progresso duplicado."""
        if not md_eventos_disponivel_md(npc, nivel):
            return False
        s = renpy.store
        renpy.retain_after_load()
        atual = md_eventos_coracoes_atual_md(npc)
        if nivel == atual + 1 and npc != "silas":
            if npc in MD_HIGHBRIDGE_NPCS:
                s.md_highbridge_coracoes[npc] = nivel
                s.md_highbridge_afinidade[npc] = 0
            else:
                setattr(s, npc + "_coracoes", nivel)
                setattr(s, npc + "_afinidade", 0)
        s.eventos_relacionamento_concluidos_md[md_eventos_id_md(npc, nivel)] = True
        if npc in MD_HIGHBRIDGE_NPCS:
            s.md_highbridge_confianca[npc] = min(100, s.md_highbridge_confianca.get(npc, 0) + 5)
        else:
            atributo = npc + "_confianca"
            setattr(s, atributo, min(100, int(getattr(s, atributo, 0)) + 5))
        # Atualiza a saudacao da conversa que permaneceu aberta atras
        # do evento, sem precisar trocar de local ou fechar o menu.
        tela = ("conversa_silas" if npc == "silas" else
                "md_highbridge_conversa" if npc in MD_HIGHBRIDGE_NPCS else
                "md_mira_loja_menu_global" if npc == "mira" else
                "md_loja_especializada_menu")
        if npc != "vespera" and npc not in MD_MONSTRAS_MD and renpy.get_screen(tela):
            fala = md_eventos_fala_md(npc, "saudacao")
            if fala:
                renpy.set_screen_variable("fala", fala, screen=tela)
        renpy.notify(__("Evento de {} concluido: coracao {}! +5 confianca.").format(
            MD_EVENTOS_NOMES_MD[npc], nivel
        ))
        renpy.restart_interaction()
        return True


define 6 MD_GALERIA_CATALOGO_MD = md_galeria_catalogo_md()


screen md_eventos_coracoes_md(npc):
    modal True
    zorder 290
    $ em_breve = md_eventos_em_breve_md(npc)
    add Solid("#000000D0")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1120
        ysize (300 if em_breve else 880)
        padding (36, 30)
        background Solid("#251018F7")
        vbox:
            spacing 18
            text __("EVENTOS DE CORACAO - {}").format(MD_EVENTOS_NOMES_MD.get(npc, npc)):
                size 36
                xalign 0.5
                color "#E9C477"
            if em_breve:
                text reputacao_texto_md("Em breve", "Coming soon"):
                    xalign 0.5
                    size 30
                    color "#F1D296"
            else:
                $ roteiros = md_eventos_roteiro_cena_md(npc)
                $ coracoes = md_eventos_coracoes_atual_md(npc)
                $ limite = md_eventos_limite_coracoes_md(npc)
                $ afinidade = md_eventos_afinidade_md(npc)
                text reputacao_texto_md("Corações: {}/{} | Afinidade: {}/100", "Hearts: {}/{} | Affinity: {}/100").format(coracoes, limite or 5, afinidade):
                    size 24
                    color "#F4D9A0"
                for indice, entrada in enumerate(roteiros):
                    $ nivel = indice + 1
                    $ futuro = nivel > limite or md_eventos_em_breve_md(npc, nivel)
                    $ usa_poses = (npc, nivel) in MD_EVENTOS_CORACOES_POSES_MD
                    if usa_poses:
                        $ concluido = md_eventos_poses_vistas_md(npc, nivel)
                        $ pode_assistir = md_eventos_poses_pode_abrir_md(npc, nivel)
                        $ liberado = pode_assistir and bool(md_eventos_poses_etapas_md(npc, nivel))
                        $ arte_pendente = pode_assistir and not liberado
                        $ rever = False
                    else:
                        $ liberado = md_eventos_disponivel_md(npc, nivel)
                        $ concluido = md_eventos_feito_md(npc, nivel)
                        $ arte_pendente = False
                        $ rever = concluido and md_evento_narrativo_pode_abrir_md(npc, nivel)
                    frame:
                        xsize 1030
                        background Solid("#432630DE")
                        padding (13, 9)
                        hbox:
                            spacing 12
                            text "♥ {}".format(nivel):
                                size 26
                                color "#E9C477"
                                xsize 74
                            vbox:
                                xsize 680
                                text __(entrada[0]) size 24 color "#FFFFFF"
                                text (
                                    reputacao_texto_md("Disponível em uma versão futura.", "Available in a future version.") if futuro else
                                    __("Concluido") if concluido else
                                    __("Disponivel") if liberado else
                                    reputacao_texto_md("Aguardando as artes da cena.", "Waiting for scene artwork.") if arte_pendente else
                                    __("Complete a quest de Silas para obter {} coracao(oes)").format(nivel) if npc == "silas" else
                                    __("Requer {} coracao(oes) ou 100 afinidade no proximo nivel").format(nivel)
                                ):
                                    size 18
                                    color ("#92D28C" if concluido and not futuro else "#F1D296")
                            if futuro:
                                use cadeado_negocio_md(40)
                            elif not concluido or rever:
                                textbutton (reputacao_texto_md("Rever", "Replay") if rever else __("Iniciar")):
                                    text_size 22
                                    sensitive (liberado or rever)
                                    action Show(md_eventos_tela_cena_md(npc, nivel), md_eventos_fade_poses_md if usa_poses else md_eventos_fade_cena_md, npc=npc, nivel=nivel)
            textbutton __("Voltar"):
                xalign 0.5
                text_size 24
                action Hide("md_eventos_coracoes_md")

    key "K_ESCAPE" action Hide("md_eventos_coracoes_md")


# Compatibilidade com a tela de eventos dos saves antigos.
init python:
    EVENTOS_RELACIONAMENTO_MD = {

        "silas": [

            {
                "id": "silas_evento_1",
                "nome": "Um novo começo",
                "coracoes": 1,
                "fala": "Conheci esta mansão em tempos melhores, senhor Alaric. Espero poder vê-la prosperar novamente.",
            },

            {
                "id": "silas_evento_2",
                "nome": "Um momento de confiança",
                "coracoes": 2,
                "fala": "Confesso que sua chegada mudou muitas coisas. Sinto que posso confiar mais no senhor.",
            },

            {
                "id": "silas_evento_3",
                "nome": "Planos para o futuro",
                "coracoes": 3,
                "fala": "Gostaria de continuar ao seu lado enquanto reconstruímos a propriedade.",
            },

            {
                "id": "silas_evento_4",
                "nome": "Uma promessa",
                "coracoes": 4,
                "fala": "Independentemente das dificuldades, espero que possamos enfrentá-las juntos.",
            },

            {
                "id": "silas_evento_5",
                "nome": "Um vínculo especial",
                "coracoes": 5,
                "fala": "A Mansão Valerius voltou a ser meu lar. E sou grata por compartilhar esta história com você.",
            },

        ],

    }


    # CONSULTAR CORACOES DE QUALQUER PERSONAGEM

    def relacionamento_coracoes_md(npc_id):

        return getattr(
            renpy.store,
            npc_id + "_coracoes",
            0
        )


    # VERIFICAR EVENTO CONCLUIDO

    def relacionamento_evento_concluido_md(evento_id):

        return eventos_relacionamento_concluidos_md.get(
            evento_id, False
        )


    # VERIFICAR DISPONIBILIDADE DO EVENTO

    def relacionamento_pode_evento_md(npc_id, evento):

        conhecida = getattr(
            renpy.store,
            npc_id + "_conhecida",
            False
        )

        return (

            conhecida

            and relacionamento_coracoes_md(npc_id)
            >= evento["coracoes"]

            and not relacionamento_evento_concluido_md(
                evento["id"]
            )

        )


    # CONCLUIR EVENTO DE RELACIONAMENTO

    def relacionamento_concluir_evento_md(npc_id, evento_id):

        dados = NPCS_ROTINA_MD.get(npc_id)

        if dados is None:
            return

        if not renpy.get_screen(dados["tela_conversa"]):
            return

        eventos = EVENTOS_RELACIONAMENTO_MD.get(npc_id, [])

        for evento in eventos:

            if evento["id"] != evento_id:
                continue

            if not relacionamento_pode_evento_md(npc_id, evento):
                return

            renpy.retain_after_load()

            eventos_relacionamento_concluidos_md[evento_id] = True

            # RECOMPENSA DE CONFIANCA

            variavel = npc_id + "_confianca"

            atual = getattr(renpy.store, variavel, 0)

            ganho = max(0, min(5, 100 - atual))

            setattr(
                renpy.store,
                variavel,
                atual + ganho
            )

            renpy.notify(
                __("Evento concluído! Confiança +{}").format(ganho)
            )

            renpy.restart_interaction()

            return


screen painel_eventos_relacionamento_md(npc_id):

    modal True
    zorder 230

    default evento_selecionado = None

    $ eventos = EVENTOS_RELACIONAMENTO_MD.get(npc_id, [])
    $ dados_npc = NPCS_ROTINA_MD.get(npc_id, {})

    add Solid("#000000BB")

    frame:

        xalign 0.5
        yalign 0.5

        xsize 1100

        padding (40, 35)

        background Solid("#251018F5")

        vbox:

            spacing 22

            text __("EVENTOS - ") + dados_npc.get("nome", npc_id):

                xalign 0.5
                size 38
                color "#E9C477"

            if evento_selecionado is None:

                for evento in eventos:

                    $ concluido = relacionamento_evento_concluido_md(evento["id"])

                    $ disponivel = relacionamento_pode_evento_md(npc_id, evento)

                    frame:

                        xsize 1000

                        padding (20, 12)

                        background Solid("#391C26")

                        hbox:

                            spacing 25

                            vbox:

                                xsize 690

                                text evento["nome"]:

                                    size 28
                                    color "#F4D9A0"

                                text (
                                    "Concluído"
                                    if concluido
                                    else __("Requer {} coração(ões)").format(evento["coracoes"])
                                ):

                                    size 22

                                    color (
                                        "#69D68B"
                                        if concluido
                                        else "#D9C7AD"
                                    )

                            textbutton "Iniciar":

                                yalign 0.5

                                text_size 25

                                sensitive disponivel

                                action SetScreenVariable(
                                    "evento_selecionado",
                                    evento
                                )

            else:

                text evento_selecionado["nome"]:

                    xalign 0.5

                    size 33
                    color "#E9C477"

                text evento_selecionado["fala"]:

                    xmaximum 980

                    size 30
                    color "#FFFFFF"

                textbutton "Concluir evento":

                    xalign 0.5

                    text_size 28

                    action [

                        Function(
                            relacionamento_concluir_evento_md,
                            npc_id,
                            evento_selecionado["id"]
                        ),

                        SetScreenVariable(
                            "evento_selecionado", None
                        )

                    ]

            textbutton "Voltar":

                xalign 0.5

                text_size 28

                action If(
                    evento_selecionado is None,
                    Hide("painel_eventos_relacionamento_md"),
                    SetScreenVariable("evento_selecionado", None)
                )

    key "K_ESCAPE" action Hide("painel_eventos_relacionamento_md")


# Traducoes dos roteiros e do menu de eventos de coracao.
translate english strings:
    # silas — 1
    old "Os livros da mansão"
    new "The Manor Ledgers"

    old "Senhor Alaric, encontrei divergências nos registros de despesas do antigo administrador."
    new "Lord Alaric, I found discrepancies in the former steward's expense records."

    old "Então vamos conferir cada conta juntos. Não quero que você carregue essa responsabilidade sozinha."
    new "Then we'll check every account together. I don't want you to carry that responsibility alone."

    old "Agradeço, senhor. Meu receio era parecer incapaz de organizar os arquivos."
    new "Thank you, my lord. I was afraid you might think I couldn't keep the records in order."

    old "Pelo contrário. Você percebeu o problema antes de qualquer outra pessoa."
    new "Quite the opposite. You noticed the problem before anyone else."

    old "Fico aliviada. Talvez possamos recuperar a credibilidade da casa com relatórios mensais."
    new "That's a relief. Perhaps monthly reports could help restore the household's credibility."

    old "Faça isso. E inclua seu nome no trabalho; o mérito é seu."
    new "Do that. And put your name on the work. The credit is yours."

    old "Como desejar, senhor Alaric. Sua confiança significa muito para mim."
    new "As you wish, Lord Alaric. Your trust means a great deal to me."

    # silas — 2
    old "O peso das responsabilidades"
    new "The Weight of Responsibility"

    old "Peço desculpas pela demora, senhor. Passei a noite preparando as escalas dos trabalhadores."
    new "Forgive the delay, my lord. I spent the night drawing up the workers' schedules."

    old "As escalas podem esperar até amanhã. Você também precisa descansar."
    new "The schedules can wait until tomorrow. You need rest, too."

    old "Receio que a mansão volte ao caos se eu afrouxar a vigilância."
    new "I'm afraid the manor will fall into chaos again if I let my guard down."

    old "Não vou permitir isso. Vamos dividir as tarefas e treinar alguém para ajudá-la."
    new "I won't let that happen. We'll share the work and train someone to help you."

    old "Não esperava que se preocupasse com meu descanso."
    new "I hadn't expected you to worry about whether I was getting enough rest."

    old "Uma casa bem administrada começa pelas pessoas que a mantêm de pé."
    new "A well-run household starts with looking after the people who keep it standing."

    old "Nesse caso... obrigada, Alaric. Posso chamá-lo assim quando estivermos a sós?"
    new "In that case... thank you, Alaric. May I call you that when we're alone?"

    # silas — 3
    old "Uma lembrança guardada"
    new "A Keepsake"

    old "Encontrei uma fotografia antiga da mansão. Eu era muito jovem quando comecei aqui."
    new "I found an old photograph of the manor. I was very young when I started here."

    old "Você parece feliz nela. Por que a guardou escondida?"
    new "You look happy in it. Why did you keep it hidden?"

    old "Depois dos anos difíceis, olhar para o passado parecia uma forma de desistir do futuro."
    new "After those difficult years, looking back felt like giving up on the future."

    old "Ou uma forma de lembrar aquilo que vale a pena reconstruir."
    new "Or it could remind us what's worth rebuilding."

    old "Você sempre encontra uma maneira gentil de dizer essas coisas."
    new "You always find a kind way to say these things."

    old "Porque quero que esta casa volte a ser um lugar em que você possa sorrir."
    new "Because I want this house to be a place where you can smile again."

    old "Então... gostaria de colocar a fotografia na sala, ao lado de uma lembrança nossa."
    new "Then... I'd like to put the photograph in the hall, beside a keepsake of our own."

    # silas — 4
    old "A noite da tempestade"
    new "The Night of the Storm"

    old "A tempestade danificou o telhado da ala leste. Eu já preparei uma lista de reparos."
    new "The storm damaged the east wing roof. I've already drawn up a list of repairs."

    old "Os reparos ficam por minha conta. Você está tremendo; venha se aquecer."
    new "I'll see to the repairs. You're shaking. Come and warm yourself."

    old "Não é frio. Tempestades me lembram a noite em que pensei que a mansão seria abandonada."
    new "It isn't the cold. Storms remind me of the night I thought the manor would be abandoned."

    old "Olhe para mim. Eu não vou deixar você enfrentar esse medo sozinha."
    new "Look at me. I won't let you face that fear alone."

    old "Quando fala assim, é difícil manter a compostura de uma governanta."
    new "When you speak like that, it's hard to keep a housekeeper's composure."

    old "Não precisa ser minha governanta a cada minuto."
    new "You don't have to be my housekeeper every minute of the day."

    old "Então me permita ficar aqui com você, Alaric. Sem títulos, só nós dois."
    new "Then let me stay here with you, Alaric. No titles, just the two of us."

    # silas — 5
    old "Além do dever"
    new "Beyond Duty"

    old "Revisei os registros, paguei os fornecedores e organizei a agenda. Mas esqueci de uma coisa."
    new "I've reviewed the ledgers, paid the suppliers, and arranged the schedule. But I forgot one thing."

    old "O quê?"
    new "What was it?"

    old "De lhe dizer que já não fico ao seu lado apenas por dever."
    new "To tell you that duty is no longer the only reason I stay by your side."

    old "Eu também passei a esperar por nossas conversas, mais do que por qualquer relatório."
    new "I've come to look forward to our conversations more than any report, too."

    old "Passei tantos anos dizendo 'senhor' que tenho medo de falar o que realmente sinto."
    new "I've spent so many years saying 'my lord' that I'm afraid to say what I really feel."

    old "Diga no seu tempo. Vou ouvir até a última palavra."
    new "Take your time. I'll listen to every word."

    old "Eu amo você, Alaric. Quero construir um lar ao seu lado, não apenas cuidar de uma mansão."
    new "I love you, Alaric. I want to build a home with you, not simply look after a manor."

    old "E eu quero que nosso futuro seja uma escolha feita pelos dois."
    new "And I want that future to be something we both choose."

    # sasha — 1
    old "Uma mesa reservada"
    new "A Reserved Table"

    old "Olha só quem ousou se aproximar. Espero que tenha algo mais interessante que coragem para oferecer."
    new "Look who dared to come over. I hope you've brought something more interesting than courage."

    old "Trouxe uma pergunta: por que sempre observa a porta, mesmo quando está se divertindo?"
    new "I've brought a question: why do you always watch the door, even when you're enjoying yourself?"

    old "Uma comandante que esquece as saídas acaba se tornando prêmio de caça."
    new "A commander who forgets the exits ends up as someone's quarry."

    old "Então sente-se de frente para mim. Eu cuido da porta por alguns minutos."
    new "Then sit across from me. I'll watch the door for a few minutes."

    old "Hah! Um humano oferecendo proteção a mim? Você tem um charme perigosamente atrevido."
    new "Hah! A human offering me protection? You've got a dangerously brazen charm."

    old "Não é proteção. É a chance de você descansar sem perder a dignidade."
    new "It's not protection. It's a chance to rest without losing face."

    old "Talvez eu aceite... mas só porque quero descobrir até onde vai essa sua ousadia."
    new "I might take you up on it... but only because I want to see just how bold you are."

    # sasha — 2
    old "O preço da liderança"
    new "The Price of Leadership"

    old "Minha antiga tropa acha que ser a mais forte significa nunca duvidar de nada."
    new "My old company thinks being the strongest means never doubting anything."

    old "E o que você acha?"
    new "And what do you think?"

    old "Que a dúvida é um luxo que ninguém pode perceber em mim."
    new "That doubt is a luxury I can't let anyone see in me."

    old "Liderar também é escolher em quem confiar. Você não precisa fingir comigo."
    new "Leading also means choosing whom to trust. You don't have to pretend with me."

    old "Cuidado, Alaric. Se continuar falando assim, vou pensar que pretende conquistar minha lealdade."
    new "Careful, Alaric. Keep talking like that and I'll think you're trying to win my loyalty."

    old "Prefiro conquistar seu respeito. O resto só vale se você quiser."
    new "I'd rather earn your respect. The rest only matters if you want it."

    old "Que resposta provocadora... Pois bem, você ganhou uma segunda conversa."
    new "What a provocative answer... Very well. You've earned another conversation."

    # sasha — 3
    old "O duelo de palavras"
    new "A Duel of Words"

    old "Tenho um desafio: diga uma ordem que eu tenha vontade de cumprir."
    new "I have a challenge for you: give me an order I'd actually want to follow."

    old "Guarde sua espada por esta noite. Sua gente precisa da comandante inteira amanhã."
    new "Put away your sword for tonight. Your people need their commander in one piece tomorrow."

    old "Você não pediu que eu cedesse espaço. Pensou primeiro no bem do meu grupo."
    new "You didn't ask me to yield any ground. You thought of my people first."

    old "Ser forte não significa vencer sozinho todas as batalhas."
    new "Being strong doesn't mean winning every battle on your own."

    old "Começo a entender por que outros seguem suas decisões."
    new "I'm beginning to see why others follow your lead."

    old "E eu começo a entender a mulher por trás desse sorriso de desafio."
    new "And I'm beginning to understand the woman behind that defiant smile."

    old "Não se anime demais, humano. Mas admito: quando você assume a liderança, eu gosto de observar."
    new "Don't get carried away, human. But I'll admit I like watching you take the lead."

    # sasha — 4
    old "A comandante e o coração"
    new "The Commander and Her Heart"

    old "Um rival sugeriu que eu recusasse sua ajuda para não parecer subordinada a um humano."
    new "A rival suggested I refuse your help so I wouldn't look subordinate to a human."

    old "Você não precisa provar nada a ele. A escolha é sua."
    new "You have nothing to prove to him. It's your choice."

    old "É justamente isso que me irrita. Você poderia se impor, mas prefere me respeitar."
    new "That's exactly what irritates me. You could throw your weight around, but you'd rather respect me."

    old "Quero que esteja ao meu lado porque confia em mim, nunca por medo."
    new "I want you beside me because you trust me, never because you're afraid."

    old "Talvez você seja mais forte do que eu imaginava... e não estou falando de músculos."
    new "Maybe you're stronger than I thought... and I'm not talking about muscle."

    old "Então aceite que, desta vez, eu conduza o caminho."
    new "Then let me lead the way this time."

    old "Só desta vez? Ah, querido... talvez eu esteja começando a gostar quando você assume o comando."
    new "Just this time? Oh, darling... I might be starting to enjoy it when you take command."

    # sasha — 5
    old "Uma rendição escolhida"
    new "A Surrender of My Own Choosing"

    old "Eu ensaiei uma frase arrogante para recebê-lo. Não consegui dizer nenhuma palavra."
    new "I rehearsed something arrogant to say when you arrived. I couldn't get a word out."

    old "Você não precisa me impressionar, Sasha."
    new "You don't have to impress me, Sasha."

    old "Passei a vida exigindo que reconhecessem minha força. Com você, descobri que também posso baixar a guarda."
    new "I've spent my life demanding that people recognize my strength. With you, I've learned I can let my guard down."

    old "Você continua sendo uma comandante temível. Só não precisa enfrentar tudo sozinha."
    new "You're still a formidable commander. You simply don't have to face everything alone."

    old "Se eu disser que quero seguir sua liderança, não confunda com fraqueza. É uma escolha minha."
    new "If I tell you I want to follow your lead, don't mistake it for weakness. It's my choice."

    old "Nunca confundiria. Quero sua voz tão forte quanto a minha."
    new "I never would. I want your voice to be as strong as mine."

    old "Então escute bem: eu me apaixonei por você. E, por uma vez, admito com prazer que conquistou meu coração."
    new "Then listen closely: I've fallen in love with you. And for once, I'll gladly admit you've won my heart."

    old "Vou honrar essa confiança, todos os dias."
    new "I'll honor that trust every day."

    # thokash — 1
    old "Um cumprimento difícil"
    new "A Rough Greeting"

    old "HUMANO! Se veio me desafiar, escolha uma arma e pare de falar."
    new "HUMAN! If you've come to challenge me, pick a weapon and stop talking."

    old "Vim perguntar por que você está com a mão enfaixada."
    new "I came to ask why your hand is bandaged."

    old "Uma velha ferida. Não preciso de piedade."
    new "An old wound. I don't need pity."

    old "Não estou oferecendo piedade. Conheço alguém que pode reforçar sua proteção antes da próxima luta."
    new "I'm not offering pity. I know someone who can reinforce your gear before the next fight."

    old "Hmph. Você pensa antes de abrir a boca. Já é mais que muitos guerreiros."
    new "Hmph. You think before you open your mouth. That's more than I can say for most warriors."

    old "Então posso sentar?"
    new "May I sit, then?"

    old "Pode. Mas não se acostume. Ainda quero testar sua força."
    new "You may. Don't get used to it. I still want to test your strength."

    # thokash — 2
    old "Honra entre guerreiros"
    new "Honor Among Warriors"

    old "Um mercador insultou minha tribo. Quase quebrei a mesa dele."
    new "A merchant insulted my tribe. I nearly broke his table."

    old "O que você fez em vez disso?"
    new "What did you do instead?"

    old "Fui embora. E fiquei furiosa comigo mesma."
    new "I walked away. And I was furious with myself."

    old "Você se conteve para proteger seus companheiros de uma briga inútil. Isso é coragem."
    new "You held back to spare your companions a pointless fight. That takes courage."

    old "Ha! Nunca me chamaram de corajosa por não lutar."
    new "Ha! No one's ever called me brave for not fighting."

    old "Nem toda vitória precisa deixar marcas."
    new "Not every victory has to leave a scar."

    old "Você fala como alguém que merece dividir uma fogueira comigo, companheiro."
    new "You sound like someone worth sharing a fire with, comrade."

    # thokash — 3
    old "A fogueira da tribo"
    new "The Tribe's Campfire"

    old "Quando eu era jovem, minha mãe dizia que amizade se prova dividindo a última refeição."
    new "When I was young, my mother said you prove your friendship by sharing your last meal."

    old "Ela parecia uma líder sábia."
    new "She sounds like a wise leader."

    old "Era. Morro de saudades dela, embora raramente admita."
    new "She was. I miss her terribly, though I rarely admit it."

    old "Você pode falar dela comigo. Não precisa transformar toda lembrança em uma luta."
    new "You can talk about her with me. You don't have to turn every memory into a fight."

    old "Ela teria gostado de você. Diria que sua coragem é quieta, mas teimosa."
    new "She would have liked you. She'd have called your courage quiet but stubborn."

    old "Então quero ouvir mais histórias, se você permitir."
    new "Then I'd like to hear more stories, if you'll let me."

    old "Permito. E talvez guarde um lugar ao seu lado quando a fogueira acender."
    new "I will. I might even save myself a place by your side when the fire is lit."

    # thokash — 4
    old "Dois escudos"
    new "Two Shields"

    old "Um dos meus irmãos de armas ficou ferido. Pensei que ele me culparia pela decisão."
    new "One of my brothers-in-arms was wounded. I thought he'd blame me for the decision."

    old "Ele precisa de ajuda ou de alguém para culpar?"
    new "Does he need help, or someone to blame?"

    old "De ajuda. Eu só não queria parecer fraca ao pedir."
    new "Help. I just didn't want to look weak by asking."

    old "Vamos levar suprimentos e cuidar dele juntos. Ser companheira é saber dividir o peso."
    new "Let's take him supplies and care for him together. Companions share the burden."

    old "Por que você sempre encontra um jeito de lutar comigo, e não contra mim?"
    new "Why do you always find a way to fight alongside me instead of against me?"

    old "Porque tenho orgulho de estar do seu lado."
    new "Because I'm proud to stand at your side."

    old "Seu idiota... quando segura minha mão assim, é difícil fingir que somos só camaradas."
    new "You idiot... when you hold my hand like that, it's hard to pretend we're only comrades."

    # thokash — 5
    old "Meu lugar é com você"
    new "My Place Is With You"

    old "Preparei um discurso de guerreira. Mas toda vez que olho para você, esqueço as palavras."
    new "I prepared a warrior's speech. But every time I look at you, I forget the words."

    old "Podemos ficar em silêncio, se preferir."
    new "We can sit in silence, if you'd prefer."

    old "Não! Pela primeira vez, quero dizer algo sem me esconder atrás de um grito."
    new "No! For once, I want to say something without hiding behind a shout."

    old "Estou ouvindo."
    new "I'm listening."

    old "Você virou meu melhor companheiro, minha casa em qualquer estrada... e o homem que eu amo."
    new "You've become my closest companion, my home on any road... and the man I love."

    old "Também amo você, Thokash. Não precisamos deixar a luta para trás, só caminhar juntos."
    new "I love you too, Thokash. We don't have to leave the fight behind. We just have to walk together."

    old "Então venha cá, meu amor. Quero que todos saibam que escolhi você, não como troféu, mas como parceiro."
    new "Then come here, my love. I want everyone to know I chose you as my partner, not as a trophy."

    # laura — 1
    old "A cliente da manhã"
    new "A Morning Customer"

    old "Bem-vindo! A mesa de sempre está livre. Prefere pão fresco ou algo quente?"
    new "Welcome! Your usual table is free. Would you prefer fresh bread or something hot?"

    old "O que você recomendaria a alguém que passou a manhã resolvendo problemas?"
    new "What would you recommend to someone who's spent the morning solving problems?"

    old "Um ensopado e cinco minutos sem pensar em contas."
    new "A stew and five minutes without thinking about the accounts."

    old "Parece uma boa receita. E como está a sua manhã?"
    new "That sounds like a good recipe. How's your morning going?"

    old "Movimentada. O fornecedor atrasou e estou tentando não demonstrar preocupação."
    new "Busy. My supplier is late, and I'm trying not to look worried."

    old "Posso conversar com ele quando passar no mercado. Talvez consigamos outro horário de entrega."
    new "I can speak to him when I pass through the market. Perhaps we can arrange a different delivery time."

    old "Você faria isso? Obrigada. Começo a entender por que é um cliente tão bem-vindo."
    new "You'd do that? Thank you. I'm beginning to see why I'm always glad to have you here."

    # laura — 2
    old "O cliente de sempre"
    new "The Usual Customer"

    old "Seu lugar já está preparado, Alaric. Sim, eu percebi que sempre vem nesse horário."
    new "Your seat is ready, Alaric. Yes, I've noticed you always come at this hour."

    old "Devo me sentir honrado?"
    new "Should I be honored?"

    old "Só um pouquinho. Clientes habituais me ajudam a manter a taverna viva."
    new "A little. Regulars help me keep the tavern alive."

    old "Mas você parece cansada hoje."
    new "But you look tired today."

    old "As despesas subiram. Tenho medo de afastar as pessoas se aumentar os preços."
    new "Costs have gone up. I'm afraid I'll drive people away if I raise prices."

    old "Que tal um prato do dia com ingredientes locais? Assim você mantém uma opção acessível."
    new "What about a daily special made with local ingredients? That would keep one dish affordable."

    old "É uma boa ideia. Quem diria que meu cliente frequente também seria um ótimo conselheiro?"
    new "That's a good idea. Who knew my regular customer would turn out to be such a good adviser?"

    # laura — 3
    old "Além do balcão"
    new "Beyond the Counter"

    old "Você já percebeu que nunca me pergunta apenas sobre o cardápio?"
    new "Have you noticed you never ask me only about the menu?"

    old "Porque existe uma pessoa por trás do balcão."
    new "Because there's a person behind the counter."

    old "Às vezes esqueço disso. Desde que assumi a taverna, meus dias viraram listas e pedidos."
    new "Sometimes I forget that. Since I took over the tavern, my days have become nothing but lists and orders."

    old "Qual era seu sonho antes de tudo isso?"
    new "What did you dream of before all this?"

    old "Abrir uma pequena cozinha onde as pessoas pudessem contar histórias sem pressa."
    new "Opening a little kitchen where people could tell stories without rushing."

    old "Então vamos reservar uma noite por semana para música e histórias. Você pode participar também."
    new "Then let's set aside one evening a week for music and stories. You can join in, too."

    old "Gostei da ideia... E gostei ainda mais que você tenha lembrado do meu sonho, amigo."
    new "I like the idea... and I like even more that you remembered my dream, my friend."

    # laura — 4
    old "O sorriso depois do expediente"
    new "A Smile After Closing"

    old "A noite de histórias foi um sucesso. Só faltou uma pessoa quando todos saíram."
    new "Story night was a success. After everyone left, there was only one person I missed."

    old "Quem?"
    new "Who?"

    old "Um certo cliente que sempre aparece quando preciso de coragem."
    new "A certain customer who always turns up when I need courage."

    old "Estou aqui. Quer conversar ou só descansar um pouco?"
    new "I'm here. Would you like to talk, or just rest for a while?"

    old "Quero saber se você também sente falta das nossas conversas quando vai embora."
    new "I want to know whether you miss our conversations when you leave, too."

    old "Sinto. Às vezes invento motivos para voltar antes do jantar."
    new "I do. Sometimes I make up excuses to come back before supper."

    old "Ainda bem... Achei que fosse a única que estava deixando o coração falar mais alto."
    new "I'm glad... I thought I was the only one letting my heart speak louder."

    # laura — 5
    old "Uma mesa para dois"
    new "A Table for Two"

    old "Fechei a taverna um pouco mais cedo. Há uma mesa reservada, mas não para clientes."
    new "I closed the tavern a little early. There's a table reserved, but it isn't for customers."

    old "Então para quem?"
    new "Who is it for, then?"

    old "Para nós. Passei tanto tempo preparando refeições para os outros que queria fazer uma só pensando em você."
    new "For us. I've spent so long cooking for others that I wanted to make one meal with only you in mind."

    old "E eu trouxe flores, porque a noite merece algo especial."
    new "And I brought flowers, because tonight deserves something special."

    old "Começamos falando de pedidos e preços. Agora, quando vejo você entrar, tudo parece mais leve."
    new "We started out talking about orders and prices. Now when I see you come in, everything feels lighter."

    old "Eu me apaixonei pela mulher que tornou esta taverna um lar."
    new "I fell in love with the woman who made this tavern a home."

    old "E eu me apaixonei por você, Alaric. Pode ficar depois que a última vela apagar?"
    new "And I fell in love with you, Alaric. Will you stay after the last candle goes out?"

    # valeria — 1
    old "Regras da arena"
    new "Rules of the Arena"

    old "Pare aí, Alaric. Antes de entrar na arena, aprenda a respeitar minhas regras."
    new "Stop right there, Alaric. Before you enter the arena, learn to respect my rules."

    old "Estou ouvindo. Segurança primeiro, vitória depois."
    new "I'm listening. Safety first, victory second."

    old "Ao menos não é um dos tolos que acha que coragem substitui disciplina."
    new "At least you're not one of those fools who thinks courage can replace discipline."

    old "Você mantém tantas pessoas seguras. Quem cuida de você depois dos combates?"
    new "You keep so many people safe. Who takes care of you after the fights?"

    old "Eu cuido de mim. É meu trabalho... embora as noites de organização sejam exaustivas."
    new "I take care of myself. It's my job... though the nights spent organizing everything are exhausting."

    old "Posso ajudar a revisar os equipamentos e a escala. Duas pessoas erram menos."
    new "I can help check the equipment and the roster. Two people are less likely to miss something."

    old "Hmph. Apresente-se amanhã cedo, sem atrasos. E... obrigada."
    new "Hmph. Report tomorrow morning, on time. And... thank you."

    # valeria — 2
    old "O peso de uma decisão"
    new "The Weight of a Decision"

    old "Um lutador novato foi ferido porque ignorou uma ordem. Tive de suspender as próximas lutas."
    new "A novice fighter was hurt because he ignored an order. I had to suspend the next bouts."

    old "Você tomou a decisão certa. Os demais vão compreender."
    new "You made the right decision. The others will understand."

    old "Não preciso que concorde comigo por gentileza. Preciso saber se estou sendo justa."
    new "I don't need you to agree out of kindness. I need to know whether I'm being fair."

    old "Então converse com o ferido e com os outros lutadores. Ouça antes de decidir a punição."
    new "Then talk to the injured fighter and the others. Hear them out before deciding on a punishment."

    old "É irritante quando você encontra uma solução sensata tão depressa."
    new "It's irritating how quickly you find a sensible solution."

    old "Posso fingir que a ideia foi sua."
    new "I can pretend it was your idea."

    old "Nem pense nisso! ...Mas fique. Quero sua opinião sobre o próximo treinamento."
    new "Don't you dare! ...But stay. I want your opinion on the next training session."

    # valeria — 3
    old "Uma cadeira vazia"
    new "An Empty Chair"

    old "O Coliseu está silencioso hoje. Não se acostume, amanhã volto a gritar ordens."
    new "The Coliseum is quiet today. Don't get used to it. Tomorrow I'll be shouting orders again."

    old "Gosto de ouvir sua voz mesmo quando não está comandando ninguém."
    new "I like hearing your voice even when you aren't giving anyone orders."

    old "Que elogio estranho... Está tentando me distrair?"
    new "What an odd compliment... Are you trying to distract me?"

    old "Estou tentando descobrir por que nunca sai daqui nos dias de folga."
    new "I'm trying to find out why you never leave this place on your days off."

    old "Quando era jovem, perdi um combate importante. Prometi que nunca mais deixaria ninguém despreparado."
    new "When I was young, I lost an important bout. I swore I'd never let anyone go in unprepared again."

    old "Uma promessa nobre. Mas descanso também faz parte do treinamento."
    new "A noble promise. But rest is part of training, too."

    old "Você fala demais, Alaric. Talvez eu aceite caminhar com você, desde que não comente com os gladiadores."
    new "You talk too much, Alaric. I might take a walk with you, provided you don't tell the gladiators."

    # valeria — 4
    old "Ordens que ninguém ouviu"
    new "Orders No One Heard"

    old "Alaric! Preciso que venha imediatamente. Não é um pedido."
    new "Alaric! I need you here immediately. That's an order."

    old "O que aconteceu?"
    new "What happened?"

    old "Nada grave. Eu... encontrei um registro antigo e lembrei de você."
    new "Nothing serious. I... found an old record and thought of you."

    old "Então não era uma emergência. Era um convite?"
    new "So it wasn't an emergency. Was it an invitation?"

    old "Não fique com essa cara! Eu só queria conversar sem uma plateia."
    new "Don't look at me like that! I just wanted to talk without an audience."

    old "Gosto quando me chama pelo nome em vez de me mandar correr voltas."
    new "I like it when you call me by name instead of telling me to run laps."

    old "Hmph. Então sente aqui. E não faça comentários sobre eu ter guardado uma cadeira para você."
    new "Hmph. Then sit here. And don't say a word about me saving you a chair."

    # valeria — 5
    old "O segredo da comandante"
    new "The Commander's Secret"

    old "Hoje você não precisa entrar na arena. Sua única tarefa é me escutar."
    new "You don't need to enter the arena today. Your only task is to listen to me."

    old "Uma ordem que cumprirei com prazer."
    new "An order I'll gladly follow."

    old "Passei semanas tentando convencer a mim mesma de que sua ausência não me faria falta."
    new "I spent weeks trying to convince myself I wouldn't miss you when you were gone."

    old "E conseguiu?"
    new "And did you manage it?"

    old "Claro que não, seu idiota! ...Eu me preocupo com você. Muito."
    new "Of course not, you idiot! ...I care about you. A lot."

    old "Também me preocupo com você, Valeria. E quero estar ao seu lado fora do Coliseu."
    new "I care about you too, Valeria. And I want to spend time with you outside the Coliseum."

    old "Se quiser me chamar para um encontro, faça direito. Não que eu esteja esperando... mas eu vou aceitar."
    new "If you want to ask me out, do it properly. Not that I've been waiting... but I will say yes."

    old "Então está convidada para jantar comigo. Sem armaduras, sem ordens."
    new "Then you're invited to dinner with me. No armor, no orders."

    old "Está bem. Mas eu escolho a sobremesa!"
    new "Fine. But I choose dessert!"

    # freya — 1
    old "Faíscas na oficina"
    new "Sparks in the Workshop"

    old "Alaric! Chegou na hora certa. Olhe como esta lâmina ficou bonita!"
    new "Alaric! You're just in time. Look how beautifully this blade turned out!"

    old "O acabamento está ótimo. Você parece particularmente animada hoje."
    new "The finish is excellent. You seem especially cheerful today."

    old "Recebi uma encomenda difícil, mas estou sem cobre de boa qualidade."
    new "I got a difficult commission, but I'm out of good copper."

    old "Conheço um fornecedor confiável. Posso colocar vocês em contato."
    new "I know a reliable supplier. I can put you in touch."

    old "Sério? Você salvaria meu prazo e minha reputação!"
    new "Really? You'd save my deadline and my reputation!"

    old "Você faria o mesmo por alguém que gosta de trabalhar bem."
    new "You'd do the same for someone who takes pride in their work."

    old "Ah, gosto mesmo! Passe amanhã para ver o resultado. Prometo até guardar um lugar perto da bigorna."
    new "I certainly do! Come by tomorrow to see how it turns out. I'll even save you a spot by the anvil."

    # freya — 2
    old "Uma invenção fora do comum"
    new "An Unusual Invention"

    old "Tenho uma ideia nova: uma ferramenta que poupa metade do esforço na têmpera!"
    new "I've got a new idea: a tool that takes half the work out of quenching!"

    old "Parece excelente. Por que ainda não construiu?"
    new "It sounds excellent. Why haven't you built it yet?"

    old "Alguns ferreiros riram de mim. Disseram que inventar é perder tempo."
    new "Some smiths laughed at me. They said inventing things was a waste of time."

    old "Se o primeiro teste funcionar, seus resultados falarão mais alto."
    new "If the first test works, your results will speak louder than they ever could."

    old "Você acha? Eu adoro quando alguém acredita nas minhas ideias!"
    new "You think so? I love it when someone believes in my ideas!"

    old "Posso ajudar a registrar o teste e medir o resultado."
    new "I can help record the test and measure the results."

    old "Com você por perto, até os dias difíceis ficam divertidos!"
    new "With you around, even the hard days are fun!"

    # freya — 3
    old "Uma tarde de descanso"
    new "An Afternoon Off"

    old "Ei, Alaric! Fechei a oficina mais cedo. É um crime, eu sei!"
    new "Hey, Alaric! I closed the shop early. A crime, I know!"

    old "Até mesmo a melhor ferreira merece descansar. Aconteceu algo?"
    new "Even the best smith deserves a rest. Did something happen?"

    old "Minha mão ficou dolorida. Se eu insistir, vou estragar o trabalho de amanhã."
    new "My hand started aching. If I push it, I'll ruin tomorrow's work."

    old "Tenho uma solução: descanso hoje e um passeio sem ferramentas."
    new "I have a solution: rest today and take a walk without any tools."

    old "Passeio? Com você? Ah, isso soa como uma aventura muito melhor!"
    new "A walk? With you? Oh, that sounds like a much better adventure!"

    old "Eu escolho um lugar tranquilo. Você escolhe o lanche."
    new "I'll pick somewhere quiet. You choose the snacks."

    old "Fechado! Só não reclame se eu acabar falando de espadas... e de como gosto da sua companhia."
    new "Deal! Just don't complain if I end up talking about swords... and how much I like your company."

    # freya — 4
    old "Uma peça especial"
    new "A Special Piece"

    old "Fiz isto para você. Não é encomenda de cliente, nem teste de qualidade."
    new "I made this for you. It's not a customer's commission or a quality test."

    old "Um pequeno pingente em forma de bigorna? É incrível."
    new "A little anvil pendant? It's wonderful."

    old "É para lembrar que o melhor das coisas vem de trabalho, paciência e umas boas faíscas."
    new "It's to remind you that the best things come from work, patience, and a few good sparks."

    old "Então vou guardá-lo com carinho. Mas por que decidiu me presentear?"
    new "Then I'll treasure it. But what made you decide to give me a present?"

    old "Porque você sempre chega quando preciso de ânimo. E porque fico feliz demais quando escuto seus passos."
    new "Because you always come by when I need cheering up. And because I get far too happy when I hear your footsteps."

    old "Talvez eu venha mais vezes, mesmo sem ter uma espada para encomendar."
    new "Maybe I'll come by more often, even when I have no sword to order."

    old "Pode vir! Na verdade... eu ficaria muito feliz se viesse só para me ver."
    new "Please do! Actually... I'd be very happy if you came just to see me."

    # freya — 5
    old "Mais forte que o aço"
    new "Stronger Than Steel"

    old "Alaric! Terminei minha melhor criação, mas hoje não quero falar de metal."
    new "Alaric! I finished my finest piece, but today I don't want to talk about metal."

    old "Isso é realmente uma novidade."
    new "Now that really is something new."

    old "Quero falar do que me faz acordar sorrindo e correr para abrir a oficina."
    new "I want to talk about what makes me wake up smiling and rush to open the shop."

    old "Aposto que tem um nome."
    new "I bet it has a name."

    old "Tem. Alaric! É você! Fico tão feliz perto de você que até esqueço o calor da forja."
    new "It does. Alaric! It's you! I'm so happy around you I even forget the heat of the forge."

    old "E eu admiro a alegria com que transforma problemas em possibilidades."
    new "And I admire the joy with which you turn problems into possibilities."

    old "Então... quer construir algo comigo que não caiba numa bigorna? Um futuro nosso?"
    new "So... would you like to build something with me that won't fit on an anvil? A future of our own?"

    old "Quero. E prometo que teremos histórias para contar a cada nova faísca."
    new "I would. And I promise we'll have a story to tell with every new spark."

    old "Ah! Você conseguiu me deixar ainda mais feliz do que quando acerto uma lâmina perfeita!"
    new "Ah! You've made me even happier than when I get a blade just right!"

    # lyra — 1
    old "A medida correta"
    new "The Right Measure"

    old "Alaric, suas perguntas podem esperar até eu concluir esta mistura."
    new "Alaric, your questions can wait until I finish this mixture."

    old "Não quero atrapalhar. O que está tentando preparar?"
    new "I don't want to interrupt. What are you trying to make?"

    old "Uma fórmula para reduzir os efeitos colaterais de um tônico. Os ingredientes são instáveis."
    new "A formula to reduce a tonic's side effects. The ingredients are unstable."

    old "Posso revisar as anotações com você. Às vezes outro par de olhos encontra um detalhe."
    new "I can go over your notes with you. Sometimes a second pair of eyes catches a detail."

    old "Aceito, desde que siga as instruções à risca."
    new "Very well, provided you follow my instructions to the letter."

    old "Combinado. Você me ensina o método; eu ajudo a registrar cada resultado."
    new "Agreed. You teach me the method, and I'll help record every result."

    old "Uma abordagem sensata. Sua presença talvez seja mais útil do que eu esperava."
    new "A sensible approach. Your presence may be more useful than I expected."

    # lyra — 2
    old "Entre fórmulas e dúvidas"
    new "Between Formulas and Doubts"

    old "Há uma questão que não aparece nos livros: quando uma descoberta está pronta para ser compartilhada?"
    new "There's a question the books don't answer: when is a discovery ready to be shared?"

    old "Quando a pessoa que a criou confia nos resultados, mas também nas consequências."
    new "When the person who made it trusts both the results and the consequences."

    old "Minha antiga mentora divulgou uma receita prematuramente. Muitas pessoas confiaram nela."
    new "My old mentor shared a recipe prematurely. Many people put their trust in her."

    old "Isso explica seu rigor. Você não precisa repetir os erros dela para provar seu valor."
    new "That explains your rigor. You don't have to repeat her mistakes to prove your worth."

    old "Você percebe coisas que eu prefiro não dizer."
    new "You notice things I'd rather leave unsaid."

    old "Aprendi a escutar antes de tirar conclusões."
    new "I've learned to listen before drawing conclusions."

    old "Interessante. Talvez eu deva reservar mais tempo para nossas conversas... em nome da pesquisa, claro."
    new "Interesting. Perhaps I should set aside more time for our conversations... in the name of research, of course."

    # lyra — 3
    old "Um experimento delicado"
    new "A Delicate Experiment"

    old "Preciso de uma opinião sobre algo que não consigo medir em frascos."
    new "I need an opinion on something I can't measure in a flask."

    old "Isso soa importante. Estou ouvindo."
    new "That sounds important. I'm listening."

    old "Às vezes fico esperando por uma pessoa específica, sem qualquer razão prática."
    new "Sometimes I find myself waiting for one particular person, for no practical reason."

    old "E essa pessoa costuma aparecer?"
    new "And does that person usually turn up?"

    old "Com frequência irritante. É pontual quando não peço e paciente quando preciso."
    new "With irritating regularity. Punctual when I haven't asked, and patient when I need it."

    old "Talvez ela também esteja interessada nas suas descobertas."
    new "Perhaps that person is interested in your discoveries, too."

    old "Talvez... mas começo a suspeitar que meu interesse já não se limita à ciência. Não tire conclusões precipitadas."
    new "Perhaps... but I'm beginning to suspect my interest is no longer limited to science. Don't jump to conclusions."

    # lyra — 4
    old "Os segredos do laboratório"
    new "Secrets of the Laboratory"

    old "Você foi a única pessoa a quem mostrei meu caderno de fórmulas incompletas."
    new "You're the only person I've shown my notebook of unfinished formulas."

    old "É uma confiança que não pretendo desperdiçar."
    new "I don't intend to squander that trust."

    old "Há uma página em branco no final. Guardei para algo que ainda não compreendo."
    new "There's a blank page at the end. I saved it for something I don't yet understand."

    old "Uma pesquisa nova?"
    new "A new line of research?"

    old "Uma hipótese: estar ao seu lado melhora meu humor de forma estatisticamente evidente."
    new "A hypothesis: being by your side improves my mood by a statistically significant amount."

    old "Posso ajudar na coleta de dados. Uma caminhada, talvez?"
    new "I can help gather data. A walk, perhaps?"

    old "Aceito. E, se me oferecer a mão, não vou considerar uma interferência no experimento."
    new "I accept. And if you offer me your hand, I won't consider it interference with the experiment."

    # lyra — 5
    old "Uma conclusão inesperada"
    new "An Unexpected Conclusion"

    old "Cheguei a uma conclusão após meses de observação."
    new "I've reached a conclusion after months of observation."

    old "Devo preparar papel e tinta?"
    new "Should I fetch paper and ink?"

    old "Não será necessário. Minha conclusão diz respeito a você e a mim."
    new "That won't be necessary. My conclusion concerns you and me."

    old "Então prefiro escutar diretamente."
    new "Then I'd rather hear it directly."

    old "Eu me apaixonei por você, Alaric. Não é efeito de poção, sugestão ou acidente."
    new "I've fallen in love with you, Alaric. It isn't the result of a potion, a suggestion, or an accident."

    old "Fico feliz que tenha dito isso. Também me apaixonei por você."
    new "I'm glad you told me. I've fallen in love with you, too."

    old "Seu sorriso confirma minhas suspeitas. Gostaria de continuar essa pesquisa ao longo de muitos anos."
    new "Your smile confirms my suspicions. I'd like to continue this research for many years."

    old "Com prazer. E sem necessidade de resultados apressados."
    new "Gladly. There's no need to rush the results."

    # mira — 1
    old "O caderno escondido"
    new "The Hidden Notebook"

    old "B-bom dia, Alaric! Desculpe a bagunça... derrubei meus cadernos quando você entrou."
    new "G-good morning, Alaric! Forgive the mess... I dropped my notebooks when you came in."

    old "Posso ajudar a recolhê-los. Você escreve histórias?"
    new "I can help pick them up. Do you write stories?"

    old "Às vezes... É um pequeno diário de viagens que nunca tive coragem de fazer."
    new "Sometimes... it's a little journal of journeys I've never had the courage to take."

    old "Você tem algum lugar com que sonha conhecer?"
    new "Is there somewhere you dream of visiting?"

    old "Um vilarejo perto do mar. Minha mãe falava dele quando eu era criança."
    new "A village by the sea. My mother used to tell me about it when I was a child."

    old "Podemos procurar um mapa e marcar o caminho. Um sonho fica menos distante quando tem um primeiro passo."
    new "We can find a map and mark the route. A dream feels closer once you've taken the first step."

    old "Obrigada... Eu nunca tinha contado isso a um cliente. Você me faz sentir que minhas ideias importam."
    new "Thank you... I've never told a customer about that before. You make me feel like my ideas matter."

    # mira — 2
    old "A mercadoria desaparecida"
    new "The Missing Goods"

    old "Alaric... eu precisava perguntar algo, mas estou com vergonha."
    new "Alaric... there's something I need to ask, but I'm embarrassed."

    old "Pode falar. Não precisa encontrar as palavras perfeitas."
    new "Go ahead. You don't have to find the perfect words."

    old "Faltaram itens no estoque e tenho medo de acusar alguém injustamente."
    new "Some goods are missing from stock, and I'm afraid of accusing someone unfairly."

    old "Vamos conferir as entregas e as notas antes de concluir qualquer coisa."
    new "Let's check the deliveries and receipts before we draw any conclusions."

    old "Você não acha que sou uma comerciante incompetente?"
    new "You don't think I'm an incompetent merchant?"

    old "Acho que você se importa o bastante para investigar com cuidado. Isso é responsabilidade."
    new "I think you care enough to investigate carefully. That's what being responsible looks like."

    old "O-obrigada. Se encontrarmos o erro, eu lhe devo um chá."
    new "Th-thank you. If we find the mistake, I owe you a cup of tea."

    old "Aceito o chá, mesmo que o erro esteja apenas em uma coluna da planilha."
    new "I'll take the tea even if the mistake is only in one column of the ledger."

    # mira — 3
    old "Uma carta da família"
    new "A Letter From Home"

    old "Recebi uma carta da minha irmã. Ela diz que estou desperdiçando a juventude atrás do balcão."
    new "I received a letter from my sister. She says I'm wasting my youth behind the counter."

    old "E o que você sente quando lê isso?"
    new "And how do you feel when you read it?"

    old "Medo de que ela tenha razão. Eu gosto da loja, mas também queria ser mais corajosa."
    new "I'm afraid she's right. I like the shop, but I'd like to be braver, too."

    old "Coragem não exige abandonar aquilo que você ama. Podemos planejar uma pequena viagem em um dia de folga."
    new "Being brave doesn't mean giving up what you love. We can plan a little trip on a day off."

    old "V-você realmente iria comigo?"
    new "Y-you'd really come with me?"

    old "Claro. Você escolhe o destino; eu cuido dos preparativos."
    new "Of course. You choose the destination, and I'll make the arrangements."

    old "Eu... acho que ficaria muito feliz. Talvez eu seja um pouco mais corajosa quando você está por perto."
    new "I... think I'd be very happy. Maybe I'm a little braver when you're around."

    # mira — 4
    old "Um segredo entre sorrisos"
    new "A Secret Between Smiles"

    old "Alaric, feche a porta por um instante. Preciso lhe mostrar algo..."
    new "Alaric, close the door for a moment. I need to show you something..."

    old "Comecei a escrever uma história sobre uma comerciante e alguém que sempre aparece para ajudá-la."
    new "I've started writing a story about a merchant and someone who always turns up to help her."

    old "Parece uma história interessante. O que acontece com eles?"
    new "It sounds like an interesting story. What happens to them?"

    old "E-eles vão ficando próximos... e ela não sabe como dizer que sente falta dele."
    new "Th-they grow close... and she doesn't know how to tell him that she misses him."

    old "Talvez ela possa começar com uma frase simples: 'Gosto de você e quero que fique'."
    new "Maybe she could start with something simple: 'I like you, and I want you to stay.'"

    old "Eu... gosto de você e quero que fique, Alaric."
    new "I... like you, and I want you to stay, Alaric."

    old "Então fico. E prometo ler sua história quando você quiser mostrá-la."
    new "Then I'll stay. And I promise to read your story whenever you're ready to show me."

    # mira — 5
    old "O convite que guardou"
    new "The Invitation She Kept"

    old "P-preparei duas xícaras de chá. A outra... é para você, se não se importar."
    new "I-I made two cups of tea. The other one... is for you, if you don't mind."

    old "Ficarei feliz. Você parece nervosa."
    new "I'd be happy to have it. You look nervous."

    old "Um pouco. Passei dias tentando escrever um convite e rasguei todas as versões."
    new "A little. I spent days trying to write an invitation and tore up every version."

    old "Não precisa esconder o que sente. Sua voz é mais importante que o papel."
    new "You don't have to hide what you feel. Your voice matters more than the paper."

    old "Então vou tentar... Quero viajar com você, rir de histórias bobas e abrir a loja sabendo que voltará para me ver."
    new "Then I'll try... I want to travel with you, laugh at silly stories, and open the shop knowing you'll come back to see me."

    old "Também quero dividir essas coisas com você, Mira. Eu te amo."
    new "I want to share those things with you, too, Mira. I love you."

    old "E-eu também amo você, Alaric. Ainda fico tímida quando digo isso... mas agora é uma timidez feliz."
    new "I-I love you too, Alaric. I still get shy when I say it... but now it's a happy sort of shyness."

    old "Não precisa mudar quem é. É justamente essa Mira que eu amo."
    new "You don't need to change. That's exactly the Mira I love."

    # Vespera
    old "Uma nova amizade"
    new "A new friendship"

    old "É agradável ter alguém com quem conversar."
    new "It is nice to have someone to talk to."

    old "Sempre podemos conversar."
    new "We can always talk."

    old "Depois do expediente"
    new "After work"

    old "Gosto da tranquilidade da mansão ao anoitecer."
    new "I enjoy the quiet of the manor at dusk."

    old "Você merece descansar."
    new "You deserve some rest."

    old "Aprendi a confiar em você, Alaric."
    new "I have learned to trust you, Alaric."

    old "Fico feliz por nossa amizade."
    new "I am glad for our friendship."

    old "Um convite"
    new "An invitation"

    old "Gostaria de passar mais tempo juntos."
    new "I would like to spend more time together."

    old "Eu também gostaria."
    new "I would like that too."

    old "Um novo começo"
    new "A new beginning"

    old "Você se tornou muito importante para mim."
    new "You have become very important to me."

    old "Você também é importante para mim."
    new "You are important to me too."

    # Menus e conclusão do evento
    old "EVENTOS DE CORACAO - {}"
    new "HEART EVENTS - {}"

    old "Concluido"
    new "Completed"

    old "Complete a quest de Silas para obter {} coracao(oes)"
    new "Complete Silas's quest to unlock heart level {}"

    old "Continuar"
    new "Continue"

    old "Evento de {} concluido: coracao {}! +5 confianca."
    new "{}'s heart event {} is complete! +5 Trust."
