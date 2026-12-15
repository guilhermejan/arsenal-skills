---
name: corte-de-pausas
description: >
  Corta um vídeo de fala gravado para a câmera: tira as pausas, a palavra travada e a frase repetida (fica sempre a
  última versão), mostra um relatório do que saiu e grava o vídeo cortado. Use quando pedirem "corta as pausas",
  "tira os erros de gravação", "limpa esse bruto", "deixa a fala seca", "corta os silêncios" ou mandarem um vídeo bruto para cortar.
---

# Corte de pausas e erros

Recebe um vídeo bruto de alguém falando e devolve o mesmo vídeo só com a fala boa. O trabalho é feito no computador
da pessoa, com o script `scripts/corta_pausas.py` (ele usa o ffmpeg e uma transcrição com o tempo de cada palavra).

## Preparação (uma vez por computador)
Antes do primeiro uso, confira e instale o que faltar, avisando a pessoa do que está fazendo:
1. **ffmpeg**: rode `ffmpeg -version`. Se não existir: Mac `brew install ffmpeg` · Windows `winget install Gyan.FFmpeg` · Linux `sudo apt install ffmpeg`.
2. **Python 3**: rode `python3 --version` (no Windows, `python --version`).
3. **Transcritor**: rode `python3 -c "import faster_whisper"`. Se der erro: `pip install faster-whisper` (na 1ª transcrição ele baixa o modelo sozinho, cerca de 500 MB). Quem já tem o whisper.cpp pode usar: basta existir o comando `whisper-cli` e a variável `WHISPER_CPP_MODELO` apontar para o modelo `.bin`.

## As regras do corte
- **Pausa sai.** Sobra um respiro curto entre as falas (0,06 s de folga, pausa máxima de 0,12 s).
- **Travou no meio da palavra, sai.** ("pa- para" vira "para".)
- **Falou a mesma frase duas vezes, fica a ÚLTIMA.** Quem erra costuma repetir até acertar: a boa é a última.
- **Todo corte cai numa pausa de verdade**, nunca no meio de uma sílaba.
- Não mexe no conteúdo: não resume, não troca a ordem, não tira frase "fraca". Isso é decisão de quem gravou.

## Passo a passo
1. Pergunte qual é o vídeo (caminho do arquivo) e crie uma pasta de trabalho ao lado dele (ex.: `corte/`).
2. Rode: `python3 scripts/corta_pausas.py --video "<bruto>" --saida "<pasta>"`
3. **Leia o relatório `cortes.txt` inteiro** antes de entregar. Confira três coisas:
   - "O que saiu e por quê": alguma remoção tirou uma frase que NÃO era repetição? Se sim, rode de novo com `--sim 0.75` (mais exigente).
   - "Texto que ficou": sobrou fala fora do conteúdo (conversa com alguém, "corta aí", teste de microfone, recomeço que o script não pegou)? Anote o tempo que aparece entre colchetes.
   - A frase final de cada ideia está inteira?
4. Para tirar as sobras, rode de novo acrescentando `--remover ini-fim` (segundos do bruto), uma faixa para cada sobra. Ex.: `--remover 12.4-15.0 31.2-33.9`.
5. Quando o texto estiver limpo, rode com `--render` para gravar `<nome>-cortado.mp4` e diga à pessoa: duração antes e depois, quantas remoções e o que foi tirado.
6. Mostre o texto final e peça para ela assistir uma vez. Corte de fala sempre merece um par de olhos.

## Ajustes
| se acontecer | faça |
|---|---|
| ficou "picotado", sem respiro | `--folga 0.10 --pausa-max 0.20` |
| ambiente barulhento, não achou as pausas | `--ruido -30dB` (ou `-27dB`) |
| tirou frase que não era repetição | `--sim 0.75` |
| não pegou uma repetição | `--sim 0.5`, ou tire à mão com `--remover` |
| vídeo em outro idioma | `--idioma en` (ou es, etc.) |

## O que esta skill não faz
Não escolhe as melhores partes, não põe música, zoom nem imagem. Entrega o corte limpo e o arquivo `cortes.json`,
que as skills **legenda-no-tempo** e **projeto-premiere** usam em seguida.


---
Skill do pacote "5 skills de edição", de Sérgio Rossi, fundador da OnTime Vídeos (@ontime.videos).
