# Cenas de NPCs

Use esta pasta para cadastrar mídias do menu **Ações → Momentos** dos NPCs com romance. Reserve-a para cenas de adultos que consentem livremente.

## Início e final de uma cena

Use o mesmo nome-base para os dois arquivos. Por exemplo, `encontro.webm` abre a cena e `encontro_climax.webp` aparece ao escolher **Ver final**. Quando houver duas mídias com o mesmo nome e sufixo, o jogo prioriza o vídeo WEBM. Formatos aceitos: PNG, WEBP, JPG, JPEG, JFIF e WEBM. Uma imagem `despedida.webp` ou `farewell.webp` pode ilustrar o encerramento.

Na raiz da pasta do NPC ou em `gallery/`, cada par ganha seu próprio botão na ordem alfabética do nome-base. Assim, três pares dão três cenas e oito pares dão oito cenas. Se houver somente um arquivo do par, o jogo mostra a mídia disponível. A Cena 1 exige 3 corações, a Cena 2 exige 4 e a Cena 3 em diante exige 5.

## Escolher o número e o local

Use pastas numeradas para escolher o botão da cena ou cadastrar mídias da mansão. A numeração pode ir além de três. Os caminhos abaixo começam em `game/images/cenas/npcs/`.

| Cena | Corações necessários | Local original da Laura | Laura morando na mansão |
| --- | --- | --- | --- |
| 1 | 3 | `laura/local/cena_1/` | `laura/mansao/cena_1/` |
| 2 | 4 | `laura/local/cena_2/` | `laura/mansao/cena_2/` |
| 3 | 5 | `laura/local/cena_3/` | `laura/mansao/cena_3/` |

Coloque o par na pasta da cena. A pasta numerada tem prioridade sobre o par atribuído automaticamente ao mesmo número. Antes da mudança, os Momentos funcionam no local do NPC. Após a mudança, o menu oferece as cenas da mansão na conversa em um quarto. As três primeiras opções aparecem como **Em breve** quando estão sem mídia.

Pastas de outras categorias continuam disponíveis para os NPCs já habilitados. A categoria `private` ou `privado` exige quatro corações.

IDs existentes: `silas`, `kaela`, `mira`, `freya`, `lyra`, `laura`, `sasha`, `thokash`, `rona`, `nocturna`, `scarlett`, `sword_maiden`, `valeria`, `vespera`.
