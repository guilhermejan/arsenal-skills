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
