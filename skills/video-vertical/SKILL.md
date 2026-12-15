---
name: video-vertical
description: >
  Transforma um vídeo gravado deitado (16:9) em vídeo vertical (9:16, 1080×1920) para Reels, Shorts e TikTok,
  mantendo o rosto de quem fala no centro do quadro. Use quando pedirem "vira esse vídeo em vertical", "passa pra 9:16",
  "reenquadra pro Reels", "vídeo deitado pra vertical" ou mandarem um vídeo horizontal para postar em formato vertical.
---

# Vídeo deitado em vertical

Corta as laterais do vídeo deitado e entrega em 1080×1920, com a pessoa no centro. Script: `scripts/vertical.py`.

## Preparação (uma vez por computador)
Antes do primeiro uso, confira e instale o que faltar, avisando a pessoa do que está fazendo:
1. **ffmpeg**: rode `ffmpeg -version`. Se não existir: Mac `brew install ffmpeg` · Windows `winget install Gyan.FFmpeg` · Linux `sudo apt install ffmpeg`.
2. **Python 3**: rode `python3 --version` (no Windows, `python --version`).

## Passo a passo
1. Gere o quadro-guia para ver onde a pessoa está:
   `python3 scripts/vertical.py --video "<video>" --saida "<pasta>" --quadro`
2. **Abra e olhe `quadro-guia.jpg`.** Ele tem 9 linhas verdes: a 1ª fica a 10 % da largura, a 2ª a 20 %, até a 9ª a 90 %. Veja em qual posição está o meio do rosto (ex.: entre a 6ª e a 7ª linha = 0.65).
3. Rode o corte com essa posição: `python3 scripts/vertical.py --video "<video>" --saida "<pasta>" --x 0.65`
4. Confira o resultado: tire um quadro do vídeo novo (`ffmpeg -ss 3 -i "<nome>-vertical.mp4" -frames:v 1 conferir.jpg`) e olhe. Rosto inteiro, com um pouco de ar dos dois lados? Se cortou orelha ou ombro, ajuste o `--x` em 0.03 a 0.05 e rode de novo.
5. Entregue `<nome>-vertical.mp4` e diga a posição usada.

Atalho: sem `--x`, o script tenta achar o rosto sozinho (quando o computador tem o OpenCV com detector de rosto) e avisa quando não conseguiu e usou o centro. Mesmo no automático, faça o passo 4.

## Limites (diga à pessoa quando for o caso)
- O corte é **fixo**: serve para quem fala parado ou se mexe pouco. Se a pessoa anda de um lado para o outro, divida o vídeo em trechos e use um `--x` para cada um.
- Duas pessoas lado a lado não cabem em 9:16: escolha uma por trecho, ou mantenha o vídeo deitado.
- Texto ou slide que ocupa a tela inteira vai ser cortado nas laterais.
- Vídeo que já é vertical só é ajustado para 1080×1920.


---
Skill do pacote "5 skills de edição", de Sérgio Rossi, fundador da OnTime Vídeos (@ontime.videos).
