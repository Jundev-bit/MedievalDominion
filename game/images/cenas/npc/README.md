# Catálogo compartilhado de cenas narrativas

Os três diretórios usam o mesmo formato de arquivo, para acontecimentos narrativos não sexuais. Não importam automaticamente conteúdo íntimo dos sistemas antigos.

- npc: NPCs livres com romance habilitado; por exemplo, silas, laura, freya.
- escravos: personagens do subsolo; por exemplo, fern.
- monstros: moradoras monstruosas; por exemplo, orc, lagarto, fantasma, zombie (também são aceitos os IDs internos).

Dentro de cada pasta crie o diretório com o ID do personagem. Adicione um par completo por número:

    cena_1_inicio.webp
    cena_1_final.webp

PNG, WEBP, JPG, JPEG, JFIF e WEBM são aceitos, inclusive formatos mistos no mesmo par. Os números são ordenados numericamente e não há quantidade fixa. Reinicie o jogo após adicionar novos arquivos.

Os eventos únicos de coração ficam em `images/cenas/npc/<id>/eventos/`. Para o primeiro coração, use `cena_0-1_inicio` e `cena_0-1_final`. Para o quinto coração com várias partes, use `cena_0-5-1_inicio` e `cena_0-5-1_final`, depois `cena_0-5-2_inicio` e `cena_0-5-2_final`, e assim por diante. Um par completo em `eventos` tem prioridade sobre um par do mesmo evento e parte na pasta antiga do NPC.

Os NPCs livres mantêm os requisitos de corações: 3 para a primeira cena, 4 para a segunda e 5 da terceira em diante. Opcionalmente, use as subpastas local e mansao dentro do ID do NPC para variantes narrativas por localização. Pares completos específicos têm prioridade sobre os gerais. Os monstros têm acesso pelo quarto após se tornarem moradoras.

As antigas pastas narrativas continuam compatíveis. Os catálogos íntimos e a galeria de lembranças antigos não foram modificados nem migrados. O catálogo não verifica a natureza de uma imagem: use somente recursos apropriados à finalidade narrativa indicada.
