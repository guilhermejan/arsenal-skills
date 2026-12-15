# Publicação

## Plano (15/12/2026)

Aprovado pelo dono do repositório em 15/12/2026 ("pode publicar").

- **GitHub:** criar o repositório público `guilhermejan/arsenal-skills` (a conta é confirmada pelo login do `gh`) e enviar o conteúdo.
  - Primeiro commit na branch `feat/estrutura-inicial`.
  - Como o repositório é novo e não existe outra `main` para revisar, a `main` nasce desse mesmo commit, por decisão do dono.
  - Daqui para frente, toda mudança entra por branch e PR.
- **Vercel:** publicar a pasta `site/publicar/` (gerada por `ferramentas/montar_site.py`) no projeto `claudestartshere`, em produção. Endereço esperado: https://claudestartshere.vercel.app.
- **Conferência depois de publicar:**
  - o site abre;
  - `instalar.md`, `catalogo.json` e `llms.txt` respondem;
  - o `git clone` do repositório funciona;
  - `skills/terceiros/skill-inspector` existe.
- **E-mail dos commits:** o e-mail privado do GitHub (`noreply`), nunca o e-mail pessoal.

## Resultado

Publicado em 15/12/2026.

- **GitHub:** https://github.com/guilhermejan/arsenal-skills (público).
  - `main` e `feat/estrutura-inicial` no commit `7529fbe`.
  - Commits assinados com o e-mail `noreply` do GitHub.
- **Vercel:** https://claudestartshere.vercel.app (projeto `claudestartshere`, produção).
- **Conferido no ar:**
  - o site responde 200;
  - `instalar.md`, `catalogo.json` e `llms.txt` respondem 200;
  - o `git clone` público funciona e traz `skills/terceiros/skill-inspector`;
  - o ZIP da `main` baixa (200);
  - `ferramentas/privadas.txt` e `.vercel/` ficaram fora do Git.
- **Varredura de dados pessoais no clone público:**
  - nenhum nome, e-mail, telefone, caminho local ou segredo;
  - o único identificador é o usuário `guilhermejan` nos links do repositório.

## Publicação 2 (15/12/2026): guia do cérebro, 5 skills novas e novo slogan

Aprovada pelo dono em 15/12/2026 ("Sim, publica").

- **GitHub:** PRs #1, #2 e #3 juntados na `main` (commit `53dc111`).
- **Vercel:** `site/publicar/` gerado a partir da `main` e publicado em https://claudestartshere.vercel.app.
- **Conferido no ar:**
  - `/`, `/instalar.md`, `/cerebro.md`, `/catalogo.json` e `/llms.txt` respondem 200;
  - o slogan "iniciante ou não" aparece no site;
  - a seção "Monte seu cérebro" está no site;
  - o catálogo tem 196 skills, incluindo `stitch-skills`, `video-shotcraft`, `knowledge-work-plugins`, `obsidian-skills`, `marketingskills` e `ecc`;
  - o roteiro tem o passo 3b (cérebro);
  - nenhum dado pessoal na página.

## Publicação 3 (15/12/2026): REA

Aprovada pelo dono em 15/12/2026 ("Sim, publica").

- **GitHub:** PRs #4 e #5 juntados na `main` (commit `19168f0`).
- **Vercel:** site gerado a partir da `main` e publicado em https://claudestartshere.vercel.app.
- **Conferido no ar:**
  - o site responde 200;
  - o catálogo tem 197 skills, com `rea` na categoria Segurança;
  - o roteiro tem a orientação sobre o `rea-agents setup`;
  - o topo mostra "as 197 skills mais úteis".

## Publicação 4 (15/12/2026): site e repositório em inglês, idioma automático

Aprovada pelo dono em 15/12/2026 ("Sim, publica").

- **GitHub:**
  - PRs #6 e #7 juntados na `main` (commit `d3ba102`).
  - Descrição do repositório trocada para o inglês.
- **Vercel:** publicados `/en/` e `/pt/`. A raiz `/` é um rewrite pelo `Accept-Language`: quem pede `pt*` recebe PT; os demais, EN.
- **Conferido no ar:**
  - `Accept-Language` `pt-BR` → PT; `en-US` → EN; `es-ES` → EN; sem cabeçalho → EN;
  - `/en/`, `/pt/`, `instalar.md`, `cerebro.md`, `catalogo.json` e `llms.txt` respondem 200;
  - o catálogo tem 202 skills, 155 com cópia no repositório (`no_repo` corrigido);
  - nenhum dado pessoal na página em inglês.
