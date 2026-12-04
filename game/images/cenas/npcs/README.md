# Cenas de NPCs

Use esta pasta para cadastrar mídias do menu **Ações → Momentos** dos NPCs com romance. Reserve-a para cenas de adultos que consentem livremente.

| Cena | Corações necessários | Local original da Laura | Laura morando na mansão |
| --- | --- | --- | --- |
| 1 | 3 | `laura/local/cena_1/` | `laura/mansao/cena_1/` |
| 2 | 4 | `laura/local/cena_2/` | `laura/mansao/cena_2/` |
| 3 | 5 | `laura/local/cena_3/` | `laura/mansao/cena_3/` |

Os caminhos da tabela começam em `game/images/cenas/npcs/`. Troque `laura` pelo ID do personagem. Coloque, por exemplo, `01.webp` ou `01.webm` na pasta da cena. É possível adicionar mais etapas com nomes como `02.webp` e `03.webm`. Formatos aceitos: PNG, WEBP, JPG, JPEG, JFIF e WEBM. Uma imagem `despedida.webp` ou `farewell.webp` pode ilustrar o encerramento.

Antes da mudança, os Momentos funcionam no local do NPC. Após a mudança, o menu oferece as três cenas da mansão na conversa em um quarto. Cenas sem mídia aparecem como **Em breve**.

Para cenas locais sem pasta própria, as mídias já existentes na raiz do NPC ou em `gallery/` são aproveitadas em ordem de nome. Arquivos com o mesmo nome-base ficam juntos, inclusive imagens com o sufixo `_climax`. Os dois primeiros grupos ficam nas Cenas 1 e 2, e os demais são etapas da Cena 3. Pastas de outras categorias continuam disponíveis para os NPCs já habilitados. A categoria `private` ou `privado` exige quatro corações.

IDs existentes: `silas`, `kaela`, `mira`, `freya`, `lyra`, `laura`, `sasha`, `thokash`, `rona`, `nocturna`, `scarlett`, `sword_maiden`, `valeria`, `vespera`.
