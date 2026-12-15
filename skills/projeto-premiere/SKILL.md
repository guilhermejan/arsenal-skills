---
name: projeto-premiere
description: >
  Monta o projeto aberto de um vídeo já cortado para o editor terminar no Adobe Premiere Pro: uma sequência vertical
  com cada corte na linha do tempo, sobre o vídeo original, mais a legenda em .srt. Use quando pedirem "gera o projeto
  do Premiere", "manda pro editor ajustar", "exporta a timeline", "XML do corte", "quero abrir no Premiere" ou depois da skill corte-de-pausas.
---

# Projeto aberto para o editor

O corte automático resolve o trabalho repetitivo; o acabamento continua sendo de gente. Esta skill entrega o corte
como **projeto editável**: o editor abre, vê cada trecho e pode esticar, mover ou desfazer qualquer corte, porque a
sequência aponta para o vídeo bruto original. Script: `scripts/projeto_premiere.py`.

## Preparação (uma vez por computador)
Antes do primeiro uso, confira e instale o que faltar, avisando a pessoa do que está fazendo:
1. **ffmpeg**: rode `ffmpeg -version`. Se não existir: Mac `brew install ffmpeg` · Windows `winget install Gyan.FFmpeg` · Linux `sudo apt install ffmpeg`.
2. **Python 3**: rode `python3 --version` (no Windows, `python --version`).

## Passo a passo
1. É preciso ter o `cortes.json` da skill **corte-de-pausas** (ela guarda os trechos mantidos, as palavras e o caminho do bruto). Se ainda não existe, rode aquela skill primeiro.
2. Rode: `python3 scripts/projeto_premiere.py --cortes "<pasta>/cortes.json" --saida "<pasta>" --nome "<nome do vídeo>"`
   (Se o bruto mudou de lugar, acrescente `--video "<novo caminho>"`.)
3. Saem dois arquivos: `<nome>.xml` (a sequência 1080×1920 com os cortes) e `<nome>.srt` (a legenda já no tempo da sequência).
4. Explique à pessoa como abrir:
   - No Premiere: **Arquivo › Importar** e escolha o `.xml`. A sequência aparece no painel Projeto; dê dois cliques.
   - Arraste o `.srt` para a sequência: vira faixa de legenda nativa, e o estilo se aplica a todas de uma vez no painel de texto.
   - Em outro computador, na primeira abertura o Premiere pede para localizar a mídia: aponte a pasta do vídeo bruto uma vez.
5. Diga quantos trechos e quantas legendas a sequência tem e a duração final.

## O que saber
- O formato é o "Final Cut Pro 7 XML", que o Premiere importa. O DaVinci Resolve também abre esse arquivo (Arquivo › Importar › Linha do tempo).
- Vídeo deitado entra ampliado para preencher o quadro vertical; o editor reposiciona se quiser.
- A legenda segue 2 a 4 palavras por vez. Para mudar: `--palavras 6 --letras 32`.
- Esta skill não renderiza nada: quem exporta o vídeo final é o editor, depois dos ajustes.


---
Skill do pacote "5 skills de edição", de Sérgio Rossi, fundador da OnTime Vídeos (@ontime.videos).
