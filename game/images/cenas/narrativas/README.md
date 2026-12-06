# Medieval Dominion — catálogo global de cenas narrativas

Esta pasta é destinada a cenas narrativas não sexuais. Todos os personagens
utilizam o mesmo catálogo e visualizador, incluindo NPCs e moradores do subsolo.
As mídias íntimas antigas não são importadas automaticamente.

## Adicionar uma cena

Crie uma pasta com o ID do personagem, em minúsculas, e adicione os dois arquivos:

    <id>/cena_1_inicio.webp
    <id>/cena_1_final.webp

Também são aceitos PNG, JPG, JPEG, JFIF e WEBM. Imagens e vídeos podem ser
combinados. O número do arquivo é o número do botão: 1, 2, 3, ... 12, etc.
O catálogo é carregado no início do jogo. Reinicie após adicionar arquivos.

Os NPCs livres acessam pelo menu Ações > Cenas narrativas. Seus requisitos
de corações e contexto continuam ativos: 3 para a primeira cena, 4 para a
segunda e 5 da terceira em diante. Personagens do subsolo acessam pelo seu
menu de conversa.

## Variantes narrativas de local

Opcionalmente, para NPCs livres, utilize:

    <id>/local/cena_1_inicio.webp
    <id>/local/cena_1_final.webp
    <id>/mansao/cena_1_inicio.webp
    <id>/mansao/cena_1_final.webp

Um par completo do local atual tem prioridade sobre o par geral do mesmo
número. Sem um par específico completo, utiliza-se o par geral. As variantes
não são lidas no menu do subsolo. Os caminhos narrativos antigos também
continuam aceitos.

O visualizador permite alternar entre início e final, ocultar a interface
com H e voltar ao menu. Não é necessário alterar arquivos RPY para novas cenas.
