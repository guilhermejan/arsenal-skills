---
name: legenda-no-tempo
description: >
  Gera a legenda de um vídeo de fala em frases curtas (2 a 4 palavras), no tempo em que cada frase é dita, em arquivo
  .srt, e opcionalmente grava a legenda em cima do vídeo. Use quando pedirem "legenda esse vídeo", "gera o srt",
  "legenda sincronizada", "legenda estilo Reels", "coloca legenda" ou depois de cortar um vídeo com a skill corte-de-pausas.
---

# Legenda no tempo da fala

Transcreve o vídeo com o tempo de cada palavra e monta legendas curtas, do jeito que se lê em vídeo vertical:
poucas palavras por vez, trocando junto com a fala. Script: `scripts/legenda.py`.

## Preparação (uma vez por computador)
Antes do primeiro uso, confira e instale o que faltar, avisando a pessoa do que está fazendo:
1. **ffmpeg**: rode `ffmpeg -version`. Se não existir: Mac `brew install ffmpeg` · Windows `winget install Gyan.FFmpeg` · Linux `sudo apt install ffmpeg`.
2. **Python 3**: rode `python3 --version` (no Windows, `python --version`).
3. **Transcritor**: rode `python3 -c "import faster_whisper"`. Se der erro: `pip install faster-whisper` (na 1ª transcrição ele baixa o modelo sozinho, cerca de 500 MB). Quem já tem o whisper.cpp pode usar: basta existir o comando `whisper-cli` e a variável `WHISPER_CPP_MODELO` apontar para o modelo `.bin`.

## Passo a passo
1. Descubra de onde vem o vídeo:
   - **Já foi cortado pela skill corte-de-pausas** (existe um `cortes.json`): use o bruto + os cortes. A legenda sai no tempo do vídeo cortado, sem transcrever de novo:
     `python3 scripts/legenda.py --video "<bruto>" --cortes "<pasta>/cortes.json" --saida "<pasta>"`
   - **Vídeo já pronto**: `python3 scripts/legenda.py --video "<video>" --saida "<pasta>"`
2. **Leia a legenda inteira** (o .srt é texto). Procure: nome próprio, marca, sigla e termo técnico escritos errado; número por extenso que ficaria melhor em algarismo.
3. Corrija com `--corrigir "errado=certo"` (pode repetir): `--corrigir "onthaime=OnTime" "claudi=Claude"`. A comparação ignora maiúscula e acento.
4. Entregue o `.srt` e diga quantas legendas saíram. Ele entra em qualquer editor (Premiere, CapCut, DaVinci) e no próprio Instagram/YouTube.
5. Se a pessoa quiser a legenda **gravada no vídeo**, acrescente `--queimar "<video final>"`. Sai `<nome>-legendado.mp4`, letra branca com contorno, embaixo. Se o ffmpeg do computador não tiver o filtro de legenda, o script avisa e o .srt continua valendo.

## Ajustes
| quer | use |
|---|---|
| legendas mais curtas (1 a 3 palavras) | `--palavras 3 --letras 16` |
| legendas mais longas | `--palavras 6 --letras 32` |
| letra maior ou menor no vídeo | `--tamanho 16` (padrão 13) |
| outro idioma | `--idioma en` |

## Regras de qualidade
- Nunca deixe a legenda terminar em palavra solta de ligação ("e", "de", "que"): o script já evita; se passar, ajuste `--palavras`.
- Não reescreva a fala. Legenda é o que a pessoa disse, com a grafia certa.
- O tempo vem da transcrição automática e pode variar alguns décimos de segundo. Avise a pessoa para assistir uma vez com a legenda antes de publicar.


---
Skill do pacote "5 skills de edição", de Sérgio Rossi, fundador da OnTime Vídeos (@ontime.videos).
