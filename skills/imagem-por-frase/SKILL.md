---
name: imagem-por-frase
description: >
  Escolhe e baixa a imagem ou o vídeo de banco gratuito que ilustra cada frase de um vídeo de fala (as "inserções"
  ou "b-roll"), e entrega uma tabela dizendo em que segundo cada uma entra. Use quando pedirem "acha imagem pra esse vídeo",
  "b-roll", "inserções", "ilustra as frases", "imagem de banco pra cada parte" ou mandarem o texto/legenda de um vídeo para ilustrar.
---

# A imagem certa para cada frase

Lê o que é dito no vídeo, decide o que mostrar em cada ideia e busca no Pixabay (banco gratuito, uso comercial liberado).
Script: `scripts/busca_imagem.py`.

## Preparação (uma vez por computador)
Antes do primeiro uso, confira e instale o que faltar, avisando a pessoa do que está fazendo:
1. **ffmpeg**: rode `ffmpeg -version`. Se não existir: Mac `brew install ffmpeg` · Windows `winget install Gyan.FFmpeg` · Linux `sudo apt install ffmpeg`.
2. **Python 3**: rode `python3 --version` (no Windows, `python --version`).
3. **Chave do Pixabay (gratuita)**: peça para a pessoa criar a conta em pixabay.com, copiar a chave em pixabay.com/api/docs e guardar no arquivo `~/.pixabay_key` (uma linha só) ou na variável `PIXABAY_API_KEY`. Nunca peça para ela colar a chave na conversa: ela mesma salva o arquivo.

## Passo a passo
1. Pegue o texto com os tempos: o `.srt` da skill **legenda-no-tempo** (ou o `cortes.txt` da **corte-de-pausas**). Sem tempo não dá para dizer onde a imagem entra.
2. **Marque as ideias que pedem imagem.** Regra: uma imagem a cada 3 a 6 segundos de fala, só onde ajuda a entender. Bons pontos: número ou dado, objeto ou lugar citado, antes e depois, exemplo concreto. Não ilustre o gancho (o rosto segura melhor) nem a chamada final.
3. Para cada ponto, escreva a busca **em inglês, com a IDEIA e não com as palavras**: "o cliente some depois do orçamento" vira `empty office waiting phone`, não `client disappears budget`. Prefira cena concreta a conceito ("calendar pages flipping", não "time management").
4. Busque e gere as miniaturas:
   `python3 scripts/busca_imagem.py video "<busca>" --n 6 --previa "<pasta>/opcoes-01.jpg"`
   Use `video` para movimento e `imagem` para foto. `--vertical` traz só material em pé. `--sem-ia` tira imagem gerada por IA.
5. **Abra a folha de miniaturas e escolha olhando.** A descrição engana (a busca "business owner" devolve dono de cachorro). Se nenhuma serve, troque a busca; não force.
6. Baixe a escolhida: mesma linha, com `--baixar N --saida "<pasta>/insercoes"`.
7. Entregue a tabela `insercoes.md`:

| entra em | sai em | frase | arquivo | por que essa |
|---|---|---|---|---|
| 00:07,2 | 00:10,5 | "as vendas subiram 30 %" | pixabay_139165.mp4 | gráfico subindo, sem texto em outro idioma |

## Regras de qualidade
- **Nada de rosto reconhecível de pessoa famosa nem marca de terceiros** aparecendo em destaque.
- Evite imagem com texto em inglês na tela, relógio ou tela de celular de outro país: denuncia que é banco.
- Não repita a mesma imagem. Varie entre vídeo e foto.
- Se a frase fala da própria pessoa ou do cliente dela, a melhor imagem é a real (foto, print, bastidor): peça em vez de buscar no banco.
- Guarde o link da fonte que o script mostra, para o caso de alguém perguntar a origem.


---
Skill do pacote "5 skills de edição", de Sérgio Rossi, fundador da OnTime Vídeos (@ontime.videos).
