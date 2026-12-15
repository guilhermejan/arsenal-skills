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

## Publicação 5 (15/12/2026): "para que serve" e guia por ocasião

Aprovada pelo dono em 15/12/2026 ("Sim, publica").

- **O quê:** "para que serve" em PT/EN para todas as skills (PR #9), guia "o melhor e o mais barato" por ocasião, regra CLAUDE-escolha/choice e 7 ferramentas novas (PR #10).
- **Commit publicado:** 9d2f0ff (merge da PR #10 na main). Destino: projeto Vercel `claudestartshere`, produção https://claudestartshere.vercel.app.
- **Conferido no ar:**
  - navegador em pt-BR recebe a página em PT e en-US recebe a página em EN, as duas com a seção de ocasiões;
  - ocasioes.md, occasions.md, instalar.md (com o passo 3c), catalogo.json e llms.txt respondem 200;
  - o catálogo tem 209 skills, todas com "para que serve", e 155 estão no repositório;
  - a varredura de dados pessoais nas páginas não achou nada.

## Publicação 6 (15/12/2026): Doomscroll

Aprovada pelo dono em 15/12/2026 ("Sim, publica").

- **GitHub:** PR #12 juntada na `main` (commit `518d3bf`).
- **Vercel:** site gerado a partir da `main` e publicado em https://claudestartshere.vercel.app.
- **Conferido no ar:**
  - pt-BR recebe PT e en-US recebe EN, as duas com o doomscroll;
  - o catálogo tem 210 skills, todas com "para que serve";
  - ocasioes.md e occasions.md citam o doomscroll em Pesquisa, YouTube e Instagram;
  - nenhum dado pessoal nas páginas, nem o token do link de origem.

## Publicação 7 (15/12/2026): revisão do site e cabeçalhos de segurança

Aprovada pelo dono em 15/12/2026 ("Sim, publica").

- **GitHub:** PR #13 juntada na `main` (commit `590f263`).
- **Mudanças:**
  - menu ☰ no celular;
  - bloco do Claude recolhido;
  - og-pt.png e og-en.png;
  - tabela recolhida nas 24 recomendadas;
  - 8 destaques;
  - duplicada `zach-3d-films` removida, ficando 209 skills;
  - CSP com hash dos scripts e demais cabeçalhos de segurança (revisão VibeSec).
- **Conferido no ar:**
  - os cabeçalhos CSP, X-Frame-Options, nosniff, Referrer-Policy, Permissions-Policy, HSTS e COOP estão presentes;
  - og-pt.png e og-en.png respondem 200, e cada idioma aponta a sua imagem;
  - a página roda sob a CSP sem erro no console;
  - a página mostra 8 destaques, 18 ocasiões e 24 de 209 linhas.

## Publicação 8 (15/12/2026): etiqueta "pago"

Aprovada pelo dono em 15/12/2026 ("Sim, publica").

- **GitHub:** PR #14 juntada na `main` (commit `d74c340`).
- **Decisão:** a etiqueta "pago" vai só no que cobra de verdade para usar. Hoje é só o doomscroll, porque o treg cobra por chamada. PentAGI, MiroFish e Strix são open source e rodam com modelo local ou grátis.
- **Conferido no ar:**
  - o catálogo marca como pago só o doomscroll;
  - a página tem 4 etiquetas PAGO, e a versão em inglês mostra PAID;
  - ocasioes.md tem 3 "(pago)" e diz que o MiroFish é open source;
  - nenhum erro no console.

## Publicação 9 (15/12/2026): estrelas do GitHub

Aprovada pelo dono em 15/12/2026 ("ja publica, gostei").

- **GitHub:** PR #15 juntada na `main` (commit `1c176ab`).
- **Mudança:**
  - cada skill mostra as estrelas do repositório de origem, com a estrela em amarelo;
  - a lista vai da que tem mais estrelas para a que tem menos;
  - os números vêm de `ferramentas/buscar_estrelas.py` e foram contados em 15/12/2026.

## Publicação 10 (15/12/2026): sem a nota explicativa das estrelas

Aprovada pelo dono em 15/12/2026 ("tira isso, ngm precisa saber").

- **GitHub:** PR #16 juntada na `main` (commit `e3a94a9`). Tira só o parágrafo explicativo; as estrelas e a ordem continuam.
- **Conferido no ar:** `/pt/` e `/en/` estão sem a nota, mas continuam com a ordenação por estrelas e a estrela amarela.

## Publicação 11 (15/12/2026): aviso de skills verificadas

Aprovada pelo dono em 15/12/2026 ("pode publicar"), com o pedido de tirar a data do aviso.

- **GitHub:** PR #18 juntada na `main` (commit `630a326`). Detalhes em `VERIFICACAO.md`.
- **Mudança:** a seção de segurança diz que as 154 skills do repositório foram verificadas e que nada malicioso foi encontrado. Ela também traz os avisos da media-use e da watch, e o limite: as skills que ficam só no link são revisadas na instalação.
- **Conferido no ar:** `/pt/` e `/en/` mostram o aviso, sem data e com o link para `VERIFICACAO.md`, que responde 200.
