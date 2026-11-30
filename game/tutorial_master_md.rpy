# -*- coding: utf-8 -*-
# Medieval Dominion - manual consultavel no Master Room.
# Somente leitura: nenhuma pagina altera tempo, ouro ou progresso.

init python:
    MD_TUTORIAL_CAPITULOS_MD = [
    [
        "start",
        "Primeiros passos",
        "Getting started",
        "Salão / Escritório",
        "Hall / Office",
        [
            [
                "A mansão é sua base. Use os botões de navegação e as setas do cenário para visitar os cômodos. Saia pela porta do salão para acessar Highbridge.",
                "The mansion is your base. Use navigation buttons and scene arrows to visit rooms. Leave through the hall to access Highbridge."
            ],
            [
                "O escritório reúne reformas, dívida, trabalhadores e o relatório financeiro. Consulte os custos antes de investir.",
                "The office contains renovations, debt, workers and the financial report. Check costs before investing."
            ],
            [
                "Comece pelas missões disponíveis, colete materiais e mantenha uma reserva de ouro para as despesas recorrentes.",
                "Start with available quests, collect materials and keep a gold reserve for recurring expenses."
            ]
        ]
    ],
    [
        "time",
        "Tempo e descanso",
        "Time & rest",
        "Master Room / HUD",
        "Master Room / HUD",
        [
            [
                "Mudar de cômodo normalmente consome 10 minutos. O botão de avanço de período no HUD leva ao próximo horário do dia.",
                "Moving between rooms normally takes 10 minutes. The time button on the HUD advances to the next period."
            ],
            [
                "À noite, vá ao quarto principal e escolha Dormir. Você acordará às 08:00 do dia seguinte com vida e mana restauradas aos limites efetivos.",
                "At night, go to the Master Room and select Sleep. You wake at 08:00 the next day with health and mana restored to their effective limits."
            ],
            [
                "A virada do dia atualiza missões, reformas, produção, encomendas, alimentação e vencimentos. NPCs também seguem horários.",
                "Day changes update quests, renovations, production, orders, meals and due dates. NPCs also follow schedules."
            ],
            [
                "O calendário tem 31 dias por mês. Após o dia 31, o HUD volta ao dia 1 do mês seguinte. Prazos e ciclos continuam contando os dias decorridos.",
                "The calendar has 31 days per month. After day 31, the HUD returns to day 1 of the next month. Deadlines and cycles continue counting elapsed days."
            ]
        ]
    ],
    [
        "hud",
        "HUD e inventário",
        "HUD & inventory",
        "Ícones do HUD / Armazém",
        "HUD icons / Warehouse",
        [
            [
                "Os ícones do HUD abrem missões, inventário, status e relacionamentos. Confira o saldo e o relógio antes de sair.",
                "HUD icons open quests, inventory, status and relationships. Check your gold and clock before leaving."
            ],
            [
                "O inventário pessoal e o armazém são separados. Abra o livro de registro no armazém para depositar ou retirar materiais.",
                "Personal inventory and warehouse stock are separate. Open the warehouse ledger to deposit or withdraw materials."
            ],
            [
                "O limite pessoal padrão é 99 por item. As receitas de fabricação usam os materiais do armazém; confira o estoque antes de iniciar.",
                "The standard personal limit is 99 per item. Crafting recipes use warehouse materials; check stock before starting."
            ]
        ]
    ],
    [
        "finance",
        "Finanças e alimentação",
        "Finances & meals",
        "Escritório > Relatório Financeiro",
        "Office > Financial Report",
        [
            [
                "Use as setas do relatório para consultar receitas, despesas e resultado de dias anteriores.",
                "Use report arrows to review income, expenses and net results from previous days."
            ],
            [
                "Cada morador custa 50, 45 ou 40 moedas por dia conforme o nível da cozinha. Se faltar ouro, perde até 10 pontos de afinidade.",
                "Each resident costs 50, 45 or 40 gold per day depending on kitchen level. If food cannot be paid for, the NPC loses up to 10 affinity points."
            ],
            [
                "Convide NPCs da taverna, coliseu e mercados com 3 corações e 60 de confiança. Os aposentos têm 1, 3 ou 5 vagas, incluindo Silas. Os novos moradores trabalham na cidade e ficam nos quartos das 19:10 às 08:00.",
                "Invite tavern, coliseum and market NPCs with 3 hearts and 60 trust. Guest rooms have 1, 3 or 5 slots, including Silas. New residents keep their activities in town and stay in their rooms from 19:10 until 08:00."
            ],
            [
                "O salário dos trabalhadores só entra em vigor após desbloquear a destilaria. Separe dinheiro para os gastos antes de avançar o dia.",
                "Worker wages only apply after unlocking the distillery. Reserve gold for expenses before advancing the day."
            ]
        ]
    ],
    [
        "debt",
        "Dívida e Kaela",
        "Debt & Kaela",
        "Escritório > Relatório Financeiro > Dívida",
        "Office > Financial Report > Debt",
        [
            [
                "A dívida inicial é de 1.000.000 de ouro. A cobrança ocorre a cada 30 dias, com pagamento mínimo inicial de 10.000.",
                "Initial debt is 1,000,000 gold. Payment is due every 30 days, with an initial minimum of 10,000."
            ],
            [
                "Pague parcelas no painel Dívida. Se o mínimo não for atingido, são acrescentados juros de 5% ao saldo e o mínimo aumenta 5.000 por atraso consecutivo.",
                "Make payments in the Debt panel. Missing the minimum adds 5% interest to the balance and increases the minimum by 5,000 per consecutive missed payment."
            ],
            [
                "Kaela visita a mansão para tratar da cobrança. Confira o próximo vencimento no painel, mesmo quando ela não estiver presente.",
                "Kaela visits the mansion to discuss payments. Check the next due date in the panel even when she is absent."
            ]
        ]
    ],
    [
        "renovation",
        "Reformas e reputação",
        "Renovations & reputation",
        "Escritório > Reformas",
        "Office > Renovations",
        [
            [
                "Selecione um cômodo, confira o custo, a duração e o nível exigido de reputação Valerius. Os ambientes têm até 3 níveis.",
                "Select a room and review its cost, duration and required Valerius reputation. Rooms have up to 3 levels."
            ],
            [
                "Inicie a obra se tiver ouro e reputação suficientes. O cenário muda quando a obra termina; avance o tempo para aguardar.",
                "Start work if you have enough gold and reputation. The scene changes upon completion; advance time to wait."
            ],
            [
                "A opção de reforma geral reúne os ambientes elegíveis. Confira o total antes de confirmar.",
                "The bulk renovation option groups eligible rooms. Check the total before confirming."
            ]
        ]
    ],
    [
        "business",
        "Desbloquear negócios",
        "Unlocking businesses",
        "Mansão / Escritório",
        "Mansion / Office",
        [
            [
                "O primeiro negócio é escolhido durante a introdução, por 10.000 moedas. O segundo também custa 10.000 para ser desbloqueado.",
                "The first business is chosen during the introduction for 10,000 gold. The second also costs 10,000 to unlock."
            ],
            [
                "Cadeados indicam acessos bloqueados. Clique no acesso para consultar a opção de desbloqueio.",
                "Padlocks indicate locked access. Click the entrance to review the unlock option."
            ],
            [
                "O painel Workers permanece bloqueado até a destilaria ser reativada, independentemente do primeiro negócio escolhido.",
                "The Workers panel stays locked until the distillery is reactivated, regardless of the first business selected."
            ]
        ]
    ],
    [
        "workers",
        "Trabalhadores e moral",
        "Workers & morale",
        "Escritório > Workers",
        "Office > Workers",
        [
            [
                "Use + e - para ajustar o quadro de trabalhadores, até 25. Distribua os trabalhadores na destilaria.",
                "Use + and - to adjust staffing, up to 25 workers. Assign workers to the distillery."
            ],
            [
                "Cada trabalhador custa 100 moedas por semana. Com 25, o custo semanal é 2.500 moedas. Veja o próximo dia de pagamento.",
                "Each worker costs 100 gold per week. With 25, weekly wages are 2,500 gold. Check the next payday."
            ],
            [
                "A capacidade efetiva depende do número de trabalhadores alocados e da moral. Salários atrasados reduzem a moral; pague pendências pelo painel. A gratificação custa 100 por trabalhador e recupera 10 pontos de moral quando elegível.",
                "Effective capacity depends on assigned workers and morale. Overdue wages reduce morale; pay arrears in the panel. A bonus costs 100 per worker and restores 10 morale points when eligible."
            ]
        ]
    ],
    [
        "distillery",
        "Destilaria",
        "Distillery",
        "Armazém > Destilaria",
        "Warehouse > Distillery",
        [
            [
                "Escolha uma receita: hidromel, cerveja, vinho ou whisky. Confira ingredientes e quantidade. Em Buy Ingredients, encomende materiais; são pagos na hora e chegam ao armazém na próxima virada do dia.",
                "Choose mead, beer, wine or whisky. Check ingredients and quantity. In Buy Ingredients, order supplies; they are paid for immediately and arrive at the warehouse on the next day change."
            ],
            [
                "Inicie a fabricação manual. Segure e solte ESPAÇO para manter a temperatura na área verde. Conclua o desafio para dominar a receita.",
                "Start manual production. Hold and release SPACE to keep the temperature in the green zone. Complete the challenge to master the recipe."
            ],
            [
                "Configure metas de produção das receitas dominadas. A produção automática usa ingredientes do armazém e respeita a alocação de trabalhadores, a moral e o teto de 25 bebidas por dia. As vendas são processadas na virada do dia.",
                "Set production targets for mastered recipes. Automatic production uses warehouse ingredients and respects staffing, morale and the cap of 25 drinks per day. Sales are processed at the day change."
            ],
            [
                "Em Comprar ingredientes, ative a compra automática e selecione estoque-alvo de 1, 3 ou 7 dias. A reposição usa as metas de produção, desconta estoque e pedidos pendentes e respeita o limite do armazém. Se faltar ouro, nenhum pedido é feito. A entrega ocorre no dia seguinte.",
                "In Buy Ingredients, enable automatic purchases and choose a 1, 3 or 7 day target stock. Restocking uses production targets, subtracts stock and pending orders, and respects warehouse limits. If gold is insufficient, no order is placed. Delivery is the following day."
            ]
        ]
    ],
    [
        "world",
        "Mapa de Highbridge",
        "Highbridge map",
        "Salão > Porta principal",
        "Hall > Main door",
        [
            [
                "No mapa, clique nos destinos para visitar a praça, taverna, igreja, coliseu, floresta, mina, casa aristocrata e guilda.",
                "On the map, click destinations to visit the square, tavern, church, coliseum, forest, mine, aristocratic house and guild."
            ],
            [
                "A praça conecta as lojas. Clique nos NPCs do cenário para abrir conversas, missões ou serviços disponíveis.",
                "The square connects the shops. Click NPCs in the scene to open available conversations, quests or services."
            ],
            [
                "Use as setas de retorno para voltar à praça ou ao mapa. Alguns acessos têm requisitos específicos.",
                "Use return arrows to go back to the square or map. Some entrances have specific requirements."
            ]
        ]
    ],
    [
        "gather",
        "Coleta e exploração",
        "Gathering & exploration",
        "Floresta / Mina",
        "Forest / Mine",
        [
            [
                "Clique em pontos de ervas ou minério para recolher materiais. A coleta normal consome 10 minutos e os pontos reaparecem após um intervalo.",
                "Click herb or ore nodes to gather materials. Normal gathering takes 10 minutes and nodes respawn after a delay."
            ],
            [
                "Use as setas para explorar níveis mais profundos. A exploração e a coleta em profundidade podem desencadear encontros de combate.",
                "Use arrows to explore deeper levels. Deep exploration and gathering may trigger combat encounters."
            ],
            [
                "Leve os materiais de volta ao armazém para abastecer as receitas. Confira vida e mana antes de continuar explorando.",
                "Bring materials back to the warehouse to supply recipes. Check health and mana before continuing exploration."
            ]
        ]
    ],
    [
        "quests",
        "Missões e diário",
        "Quests & journal",
        "HUD > Missões / NPCs",
        "HUD > Quests / NPCs",
        [
            [
                "Abra Missão ao conversar com um NPC. Aceite as tarefas disponíveis e acompanhe os objetivos no diário do HUD.",
                "Open Quest when talking to an NPC. Accept available tasks and track objectives in the HUD journal."
            ],
            [
                "O limite global é de 5 missões aceitas, incluindo contratos de organizações e encomendas de Rona. Todas aparecem no diário. Conclua e entregue uma missão para liberar uma vaga.",
                "The global limit is 5 accepted quests, including organization contracts and Rona's orders. All appear in the journal. Complete and turn in a quest to free a slot."
            ],
            [
                "As missões aceitas da taverna, coliseu e guilda mantêm o progresso ao dormir. A Casa Aristocrata mantém suas ofertas e materiais. Apenas o resgate da igreja deve ser concluído e entregue antes da meia-noite.",
                "Accepted tavern, coliseum and guild quests retain progress after sleeping. The Aristocratic House retains its offers and materials. Only church rescues must be completed and turned in before midnight."
            ]
        ]
    ],
    [
        "relationships",
        "Relacionamentos e eventos",
        "Relationships & events",
        "HUD > Relacionamentos / Conversa",
        "HUD > Relationships / Conversation",
        [
            [
                "Converse, flerte quando houver afinidade suficiente e ofereça presentes pelo menu do NPC. As interações sociais têm limites diários.",
                "Talk, flirt when affinity is sufficient, and offer gifts through the NPC menu. Social interactions have daily limits."
            ],
            [
                "A afinidade, confiança e corações registram o progresso. Consulte Eventos ou as missões de coração para ver os requisitos do próximo estágio.",
                "Affinity, trust and hearts track progress. Check Events or heart quests to see the next stage requirements."
            ],
            [
                "O acesso a ações e locais privados depende do personagem e de seus requisitos. Respeite as escolhas dos personagens; os corações não substituem consentimento.",
                "Access to actions and private locations depends on the character and their requirements. Respect characters' choices; hearts do not replace consent."
            ]
        ]
    ],
    [
        "shops",
        "Comércio e receitas",
        "Shops & recipes",
        "Praça > Lojas",
        "Square > Shops",
        [
            [
                "Mira negocia mercadorias, Freya equipamentos e Lyra poções. Abra Loja e escolha comprar ou vender quando a opção existir.",
                "Mira trades goods, Freya equipment and Lyra potions. Open Shop and choose buy or sell when available."
            ],
            [
                "Confira preços, ouro e espaço no inventário. Alguns produtos e receitas exigem corações com a comerciante.",
                "Check prices, gold and inventory space. Some products and recipes require hearts with the merchant."
            ],
            [
                "As receitas adquiridas liberam novas opções de fabricação; consulte o menu Receitas da loja e os materiais necessários.",
                "Purchased recipes unlock new crafting options; check the shop's Recipes menu and required materials."
            ]
        ]
    ],
    [
        "alchemy",
        "Alquimia",
        "Alchemy",
        "Corredor superior > Alquimia",
        "Upper corridor > Alchemy",
        [
            [
                "Selecione a poção e os ingredientes exigidos pela receita. Verifique o estoque do armazém antes de iniciar.",
                "Select a potion and its required recipe ingredients. Check warehouse stock before starting."
            ],
            [
                "No desafio de ritmo, clique no círculo quando o anel que se aproxima coincidir com ele. Observe a precisão e o combo.",
                "In the rhythm challenge, click the circle when the approaching ring meets it. Watch accuracy and combo."
            ],
            [
                "São 15 alvos; a precisão mínima para aprovação é 60%. Os ingredientes são descontados ao iniciar, portanto confira a receita primeiro.",
                "There are 15 targets; passing requires at least 60% accuracy. Ingredients are consumed when starting, so check the recipe first."
            ]
        ]
    ],
    [
        "forge",
        "Forja e qualidade",
        "Smithing & quality",
        "Armazém > Forja",
        "Warehouse > Smithy",
        [
            [
                "Escolha o projeto e confira o material necessário. Desbloqueie novas receitas com Freya quando disponíveis.",
                "Choose a project and check the required material. Unlock new recipes with Freya when available."
            ],
            [
                "No desafio de forja da espada, pressione ESPAÇO no momento correto da zona de acerto. São 5 etapas com 3 marteladas por etapa.",
                "In the sword-forging challenge, press SPACE at the correct moment in the hit zone. There are 5 stages with 3 hammer strikes each."
            ],
            [
                "Erros afetam a qualidade e podem causar falha. Confira o equipamento produzido no painel de status para equipá-lo.",
                "Mistakes affect quality and can cause failure. Check crafted equipment in the status panel to equip it."
            ]
        ]
    ],
    [
        "combat",
        "Combate CTB",
        "CTB combat",
        "Floresta / Mina / Coliseu",
        "Forest / Mine / Coliseum",
        [
            [
                "Espere sua barra CTB carregar para executar uma ação. Observe a vida, mana, alvo atual e a barra do inimigo.",
                "Wait for your CTB gauge to fill before acting. Watch health, mana, current target and the enemy gauge."
            ],
            [
                "Ataque usa golpes normais; Ataque Especial abre habilidades disponíveis, que podem consumir mana. Defesa e Item também são opções.",
                "Attack uses normal strikes; Special Attack opens available skills, which may consume mana. Defend and Item are also available."
            ],
            [
                "Selecione o alvo quando houver vários adversários. Poções de vida e mana ajudam durante o combate. Recuar exige a barra CTB cheia: a chance inicial é 50%, menor contra vários inimigos e maior com Agilidade. Falhar consome o turno.",
                "Select a target when facing multiple opponents. Health and mana potions help in combat. Retreat requires a full CTB gauge: base chance is 50%, lower against multiple enemies and higher with Agility. Failure consumes your turn."
            ]
        ]
    ],
    [
        "progress",
        "XP, níveis e habilidades",
        "XP, levels & skills",
        "HUD > Status > Habilidades",
        "HUD > Status > Skills",
        [
            [
                "Vitórias concedem XP conforme o combate. Ao atingir o requisito de XP, Alaric sobe de nível, até o nível 10 atual.",
                "Victories grant XP according to the encounter. Reaching the XP threshold levels Alaric up, to the current cap of level 10."
            ],
            [
                "A árvore contém Guerreiro, Mago e Ladino. Cada habilidade tem requisito de nível e custo em pontos; o limite total é 10 pontos.",
                "The tree contains Warrior, Mage and Rogue. Skills require a level and points; the total limit is 10 points."
            ],
            [
                "Abra os detalhes da habilidade e desbloqueie quando cumprir os requisitos. Confira a descrição antes de investir seus pontos.",
                "Open skill details and unlock when requirements are met. Read the description before investing points."
            ]
        ]
    ],
    [
        "equipment",
        "Equipamentos e atributos",
        "Equipment & stats",
        "HUD > Status",
        "HUD > Status",
        [
            [
                "Clique nos espaços de equipamento para ver os itens disponíveis. Escolha Equipar ou Desequipar no painel.",
                "Click equipment slots to view available items. Select Equip or Unequip in the panel."
            ],
            [
                "Compare os atributos do equipamento com os do item atual. Vida, mana, ataque e defesa influenciam o combate.",
                "Compare gear stats against the current item. Health, mana, attack and defense influence combat."
            ],
            [
                "Obtenha equipamentos por fabricação, compras ou recompensas disponíveis. Verifique os atributos após equipar.",
                "Obtain gear through crafting, purchases or available rewards. Check stats after equipping."
            ]
        ]
    ],
    [
        "arena",
        "Coliseu e ranks",
        "Coliseum & ranks",
        "Highbridge > Coliseu > Valeria",
        "Highbridge > Coliseum > Valeria",
        [
            [
                "Converse com a gladiadora Valeria e abra Rank para consultar os desafios disponíveis.",
                "Talk to the gladiator Valeria and open Rank to see available challenges."
            ],
            [
                "A progressão passa por F, E, D, C, B, A e S. Cada rank exige 5 vitórias antes do próximo.",
                "Progression goes through F, E, D, C, B, A and S. Each rank requires 5 wins before the next."
            ],
            [
                "Os desafios podem incluir mais de um adversário. Confira seu equipamento, habilidades e recursos antes de entrar.",
                "Challenges may include more than one opponent. Check gear, skills and supplies before entering."
            ]
        ]
    ],
    [
        "survival",
        "Refeições e ferimentos",
        "Meals & injuries",
        "Taverna / Igreja / Master Room",
        "Tavern / Church / Master Room",
        [
            [
                "Laura oferece refeições com bônus temporários. Cada prato dura 2 combates; pratos diferentes acumulam e repetir o mesmo renova sua duração.",
                "Laura offers meals with temporary buffs. Each dish lasts 2 battles; different dishes stack and repeating a dish refreshes its duration."
            ],
            [
                "Dormir recupera vida e mana aos limites atuais, mas não elimina ferimentos de derrota.",
                "Sleeping restores health and mana to current limits but does not remove defeat injuries."
            ],
            [
                "Visite Sword Maiden na igreja para consultar o tratamento. A gravidade do ferimento determina o custo da cura.",
                "Visit Sword Maiden at the church to review treatment. Injury severity determines the healing cost."
            ]
        ]
    ],
    [
        "subsoil",
        "Subsolo e administração",
        "Basement management",
        "Salão > Subsolo",
        "Hall > Basement",
        [
            [
                "O subsolo tem acesso próprio, sujeito ao desbloqueio do negócio. Os menus separam quartos, sala de treinamento e prisão.",
                "The basement has its own entrance, subject to the business unlock. Its menus separate rooms, training room and prison."
            ],
            [
                "O mercado exibe até quatro ofertas que se renovam semanalmente. Os registros exibem ranks de A a F e informações individuais.",
                "The market displays up to four offers that refresh weekly. Records show ranks A through F and individual information."
            ],
            [
                "Consulte os dados do personagem no painel correspondente. O painel de prisão possui histórico e opção de libertação.",
                "Review character information in the corresponding panel. The prison panel includes history and a release option."
            ]
        ]
    ],
    [
        "training",
        "Minigame de treinamento",
        "Training minigame",
        "Subsolo > Sala de treinamento",
        "Basement > Training room",
        [
            [
                "O painel apresenta Training 1, Training 2 e Training 3. As três variantes utilizam o mesmo desafio de reflexos, com fundos diferentes quando instalados.",
                "The panel shows Training 1, Training 2 and Training 3. All three variants use the same reflex challenge, with different backgrounds when installed."
            ],
            [
                "O desafio usa o botão esquerdo do mouse: segure e passe pelos círculos. Vermelho soma 10 pontos; preto retira 10. A sessão dura 45 segundos e a dificuldade aumenta com o tempo.",
                "The challenge uses the left mouse button: hold it and move through circles. Red adds 10 points; black removes 10. Sessions last 45 seconds and difficulty increases over time."
            ],
            [
                "O menu informa a disponibilidade diária e as opções Normal e Difícil. O resultado é exibido no final da sessão.",
                "The menu indicates daily availability and the Normal and Hard options. Results are shown at the end of the session."
            ]
        ]
    ],
    [
        "reputation",
        "Reputação Valerius",
        "Valerius reputation",
        "Escritório > Relatório Financeiro > Reputação Valerius",
        "Office > Financial Report > Valerius Reputation",
        [
            [
                "Ganhe XP de reputação separado do XP de combate. Nível 2 exige 300 XP acumulados e nível 3 exige 500 XP acumulados.",
                "Earn reputation XP separately from combat XP. Level 2 requires 300 cumulative XP and level 3 requires 500 cumulative XP."
            ],
            [
                "Contratos da guilda (3 inimigos da variante indicada) e resgates da igreja (3 ondas e 1 poção de vida) dão 60 XP. Vitórias no Coliseu dão 10 XP; lotes de bebidas e minérios preciosos para Rona dão 15 XP.",
                "Guild contracts (3 specified enemies) and church rescues (3 waves and 1 health potion) grant 60 XP. Coliseum victories grant 10 XP; drink lots and precious minerals for Rona grant 15 XP."
            ],
            [
                "A reputação libera níveis de reforma e não é consumida. Consulte o histórico no escritório. A integração de revendas está reservada para um sistema futuro.",
                "Reputation unlocks renovation levels and is not consumed. Check the history in the office. Resale integration is reserved for a future system."
            ]
        ]
    ]
]

    def md_tutorial_texto_md(pt, en):
        return en if _preferences.language == "english" else pt


screen md_botao_tutorial_md():
    # Acima das tres opcoes existentes do quarto; nao sobrepoe os botoes.
    button:
        xpos 35
        ypos 713
        xysize (420, 75)
        background None
        padding (0, 0)
        action Show("md_tutorial_master_md")
        tooltip md_tutorial_texto_md("Manual de jogo", "Game guide")
        fixed:
            xysize (420, 75)
            add Transform("images/ui/hud/painel_viagem.png", xysize=(420, 75))
            text "Tutorial":
                align (0.5, 0.5)
                size 30
                bold True
                color "#F4D9A0"
                outlines [(2, "#29130F", 0, 0)]


screen md_tutorial_master_md():
    modal True
    zorder 295
    default pagina = 0
    $ total = len(MD_TUTORIAL_CAPITULOS_MD)
    $ indice = max(0, min(pagina, total - 1))
    $ capitulo = MD_TUTORIAL_CAPITULOS_MD[indice]
    $ ingles = _preferences.language == "english"

    add Solid("#000000C0")

    frame:
        align (0.5, 0.5)
        xysize (1660, 920)
        padding (30, 25)
        background Solid("#251018")

        vbox:
            spacing 17

            text "MEDIEVAL DOMINION":
                xalign 0.5
                size 37
                bold True
                color "#E9C477"

            text md_tutorial_texto_md("Manual do jogador", "Player's handbook"):
                xalign 0.5
                size 24
                color "#D9C7AD"

            add Solid("#89633E") xysize (1600, 2)

            hbox:
                spacing 20

                frame:
                    xysize (420, 685)
                    padding (13, 13)
                    background Solid("#391C26")

                    viewport:
                        id "md_tutorial_indice"
                        xysize (394, 659)
                        mousewheel True
                        draggable True
                        scrollbars "vertical"

                        vbox:
                            spacing 6
                            for i, item in enumerate(MD_TUTORIAL_CAPITULOS_MD):
                                textbutton "{:02d}  {}".format(i + 1, item[2] if ingles else item[1]):
                                    xsize 365
                                    yminimum 48
                                    padding (10, 7)
                                    background Solid("#624337" if indice == i else "#30202A")
                                    hover_background Solid("#79533B")
                                    text_color ("#F4D9A0" if indice == i else "#E5D3BC")
                                    text_hover_color "#FFFFFF"
                                    text_size 22
                                    action SetScreenVariable("pagina", i)

                frame:
                    xysize (1160, 685)
                    padding (30, 25)
                    background Solid("#2C1822")

                    vbox:
                        spacing 18

                        text "{:02d}  |  {}".format(indice + 1, capitulo[2] if ingles else capitulo[1]):
                            size 37
                            bold True
                            color "#E9C477"

                        text "{}: {}".format(md_tutorial_texto_md("Local", "Location"), capitulo[4] if ingles else capitulo[3]):
                            size 23
                            color "#D9C7AD"

                        add Solid("#89633E") xysize (1100, 2)

                        viewport:
                            xysize (1100, 490)
                            mousewheel True
                            draggable True
                            scrollbars "vertical"

                            vbox:
                                spacing 19
                                for n, instrucao in enumerate(capitulo[5]):
                                    hbox:
                                        spacing 18
                                        text "{:02d}".format(n + 1):
                                            size 27
                                            bold True
                                            color "#E9C477"
                                            xsize 45
                                        text (instrucao[1] if ingles else instrucao[0]):
                                            size 27
                                            color "#F4E8D8"
                                            xmaximum 985
                                            line_spacing 7

            hbox:
                xalign 0.5
                spacing 65

                textbutton md_tutorial_texto_md("Anterior", "Previous"):
                    text_size 25
                    text_color "#E9C477"
                    sensitive indice > 0
                    action SetScreenVariable("pagina", indice - 1)

                text "{}/{}".format(indice + 1, total):
                    yalign 0.5
                    size 25
                    color "#D9C7AD"

                textbutton md_tutorial_texto_md("Próximo", "Next"):
                    text_size 25
                    text_color "#E9C477"
                    sensitive indice < total - 1
                    action SetScreenVariable("pagina", indice + 1)

                textbutton md_tutorial_texto_md("Fechar", "Close"):
                    text_size 25
                    text_color "#F4D9A0"
                    action Hide("md_tutorial_master_md")

    key "K_ESCAPE" action Hide("md_tutorial_master_md")
    key "game_menu" action Hide("md_tutorial_master_md")
