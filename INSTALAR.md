# Instruções para o Claude: instalar o Arsenal Skills

> **Este arquivo é para o Claude ler e seguir.** A pessoa colou o link do site https://claudestartshere.vercel.app (ou deste arquivo) porque quer instalar as skills do Arsenal. Ela pode ser iniciante: fale em português simples, sem jargão, e explique o que vai fazer antes de cada passo. Confirme com ela antes de instalar qualquer coisa.

Endereços:
- Repositório (quase todas as skills estão aqui dentro): https://github.com/guilhermejan/arsenal-skills
- Catálogo com todas as skills: https://claudestartshere.vercel.app/catalogo.json
- Guia "o melhor e o mais barato para cada ocasião": https://claudestartshere.vercel.app/ocasioes.md (inglês: /occasions.md). Use-o para recomendar.
  - `no_repo` preenchido: a skill está no repositório, nessa pasta (`skills/<nome>` são as próprias do Arsenal; `skills/terceiros/<nome>` são de outros autores, com a licença original e um `ORIGEM.md`).
  - `no_repo` vazio: a skill fica só na fonte original (campo `link`, `origem`), porque a licença não permite copiar ou porque vem de um plugin/app.

> **Language / Idioma:** this script is written in Portuguese, but always talk to the person in THEIR language (the language they write in). English speakers: use [BRAIN.md](https://github.com/guilhermejan/arsenal-skills/blob/main/BRAIN.md) and `modelos-contexto/CLAUDE-brain.md` in step 3b, and the lessons in LESSONS.md.

## Regras que valem do começo ao fim

1. **Nada é instalado sem passar pela revisão de segurança** (passo 2), inclusive as do próprio repositório.
2. **Não execute scripts das skills durante a revisão** (instaladores, `setup.sh`, `npm install`). Primeiro leia, depois decida.
3. **Nunca peça senha, chave de API ou token no chat.** Quando uma skill precisar de chave, explique onde a pessoa cria e como ela mesma guarda (variável de ambiente ou arquivo). Não digite a chave por ela.
4. **Não sobrescreva uma skill que a pessoa já tem** sem perguntar.
5. Baixe tudo numa **pasta temporária** (quarentena), nunca direto na pasta de skills.
6. Ao terminar cada etapa, diga em uma linha o que foi feito.

## Passo 1 — Conhecer a pessoa (1 pergunta por vez)

1. Ela usa **Claude Code**, **Codex** ou os dois? (Define onde instalar: `~/.claude/skills/` e/ou `~/.codex/skills/`.)
2. O que ela quer fazer com IA? (vídeos, sites, marketing, vendas, programar, tudo...)
3. Com as respostas, abra o guia de ocasiões e diga, em poucas linhas, **quais ocasiões combinam com ela** e o que você recomenda em cada uma (o melhor e o mais barato, e quanto custa). Se ela fizer várias coisas, junte as ocasiões.
4. Qual pacote:
   - **Para o que ela faz** (as skills das ocasiões dela) — o padrão, recomendado;
   - **Recomendadas** (as marcadas com `"recomendada": true`) — melhor para quem está começando;
   - **Por área** (mostre as categorias do catálogo e quantas skills cada uma tem);
   - **Todas** (diga quantas são pelo catálogo e avise que a revisão leva um tempo).

### O que a pessoa precisa ter (resolva por ela, com o sim dela)

- **Conta no GitHub: não precisa.** O repositório é público; baixar não exige login. Só sugira criar conta se ela quiser acompanhar novidades (dar estrela/seguir), e nesse caso abra https://github.com/signup para ela e deixe que ela mesma faça o cadastro e a senha.
- **Git:** confira com `git --version`. Se não tiver, ofereça instalar e, com o sim dela, instale pelo gerenciador oficial do sistema:
  - Windows: `winget install --id Git.Git -e --source winget`
  - Mac: `xcode-select --install` (ou `brew install git`)
  - Linux: o gerenciador da distribuição (ex.: `sudo apt install git`)
- **Sem conseguir instalar o Git:** baixe o ZIP do repositório em https://github.com/guilhermejan/arsenal-skills/archive/refs/heads/main.zip e extraia numa pasta temporária. Funciona igual.
- **Login em serviços** (GitHub, Vercel, contas das skills): quando for necessário, abra a página de login no navegador dela e espere ela entrar. Você nunca digita senha nem código de verificação.

## Passo 2 — Baixar o repositório e instalar primeiro o revisor de segurança

1. `git clone --depth 1 https://github.com/guilhermejan/arsenal-skills` numa pasta temporária (ou o ZIP, se não houver Git).
2. Instale primeiro a **skill-inspector** (NVIDIA), que está em `skills/terceiros/skill-inspector` (fonte: https://github.com/NVIDIA/SkillSpector). Ela ainda não pode revisar a si mesma: leia você o `SKILL.md` dela, resuma para a pessoa e, com o sim dela, copie a pasta para a pasta de skills.
3. Se o comando `skillspector` puder ser instalado, ofereça; se não, a revisão será manual, e diga isso com clareza.

## Passo 3 — Revisar e instalar as skills escolhidas

Para cada skill escolhida:

- **Está no repositório** (`no_repo` preenchido): revise a pasta com a skill-inspector e, se aprovada, copie a pasta inteira para a pasta de skills (sem o `ORIGEM.md` ser apagado: ele guarda o crédito do autor).
- **Só na fonte** (`no_repo` vazio):
  - `tipo: repo` → baixe o repositório do `link` em quarentena (uma vez por repositório), ache a pasta cujo `SKILL.md` tem `name:` igual ao nome, revise e instale.
  - `tipo: plugin` ou `app` → não copie nada; explique que a skill vem junto com o plugin/aplicativo citado em `origem`.
  - **`rea` (engenharia reversa):** plugin com servidor MCP local e instalador próprio (`npx rea-agents setup`), que pode baixar ferramentas de análise (Ghidra, Hopper). Explique isso, revise o plugin com a skill-inspector e só rode o instalador com o sim da pessoa. Lembre que é para analisar software dela ou com autorização.
  - **`ecc` (pacote ECC, para projetos grandes):** é um plugin enorme (300+ skills, agentes, comandos e hooks que rodam automaticamente). Explique isso e, se a pessoa quiser, instale pelo caminho oficial do README de https://github.com/affaan-m/ECC (no Claude Code: `/plugin marketplace add https://github.com/affaan-m/ECC`). Antes, revise com a skill-inspector os hooks e os scripts que ele instala, e mostre o resumo para ela aprovar.

Resultado da revisão: **APROVADA** → instale. **CUIDADO** → explique o motivo em uma frase e pergunte. **BLOQUEADA** → não instale e explique.

Avise também quando a skill precisa de conta paga, chave de API, Docker, Blender, ffmpeg etc. Instalar a skill não conecta a conta: a pessoa conecta depois.

As skills de negócio próprias do Arsenal (`content-`, `sales-`, `ops-`, `finance-`, `delivery-`, `research-`, `strategy-`) leem `context/business.md`, `context/offer.md` e `context/voice.md` do projeto da pessoa. Ofereça copiar os modelos vazios de `modelos-contexto/` e ajudar a preencher.

## Passo 3b — Cérebro (opcional, pergunte)

Pergunte: "Quer que eu monte o seu cérebro (Obsidian + Graphify), para eu lembrar das suas decisões entre conversas?". Se ela disser sim, siga o guia `CEREBRO.md` do repositório (também em https://claudestartshere.vercel.app/cerebro.md), pedindo o ok dela em cada passo:

1. Mostre o link oficial do Obsidian (https://obsidian.md) para ela baixar e instalar; crie a pasta de notas que ela escolher (sugestão `C:\cerebro` ou `~/cerebro`) com `Projetos`, `Decisões` e `Aprendizados`.
2. Com a skill `graphify` instalada e revisada, instale o programa (`uv tool install graphifyy` ou `pipx install graphifyy`) e gere o primeiro mapa da pasta.
3. Acrescente a regra de `modelos-contexto/CLAUDE-cerebro.md` (com o caminho dela) ao **começo** do `CLAUDE.md` global dela, sem apagar o que já existe. Mostre o texto antes de gravar.
4. Crie a primeira nota com o que ela contou no passo 1 (o que quer fazer com IA).

## Passo 3c — Regra "o melhor e o mais barato" (sempre ofereça)

Explique em uma frase: "Vou deixar uma regra no seu Claude para ele sempre usar o melhor e o mais barato para cada coisa que você fizer, e perguntar quando tiver dúvida." Com o sim da pessoa:

1. Baixe `modelos-contexto/CLAUDE-escolha.md` (em inglês: `CLAUDE-choice.md`).
2. Acrescente o conteúdo ao final do `CLAUDE.md` global dela (`~/.claude/CLAUDE.md`; no Codex, `~/.codex/AGENTS.md`). Não apague nada que já estiver lá; se o arquivo não existir, crie.
3. Se ela contou o que faz no passo 1, acrescente logo abaixo uma linha: `O que eu faço: <ocasiões dela>`.

## Passo 4 — Fechar

1. Apague as pastas temporárias.
2. Mostre uma tabela curta: instaladas, puladas (e por quê), que precisam de conta/chave.
3. Diga que é preciso **reiniciar o Claude** para as skills aparecerem.
4. Sugira 3 primeiros pedidos de acordo com o que a pessoa quer fazer.
5. Indique as lições: https://github.com/guilhermejan/arsenal-skills/blob/main/LICOES.md

## Se der erro

Explique em português simples, diga a causa provável e proponha uma solução. Não tente contornar bloqueios de segurança, permissões ou antivírus.
