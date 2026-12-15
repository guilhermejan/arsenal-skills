# Monte seu cérebro: Obsidian + Graphify

🇺🇸 [English](BRAIN.md) · 🇧🇷 Português

O "cérebro" é o que faz o Claude lembrar de você entre uma conversa e outra.
Você não precisa explicar tudo de novo a cada conversa: ele consulta o cérebro antes de agir.

São duas peças, cada uma com um papel:

| Peça | Papel | O que é |
|---|---|---|
| **Obsidian** | A memória | Um app gratuito de anotações. As notas são arquivos de texto (Markdown) numa pasta do seu computador. Elas guardam decisões, ideias, o que deu certo e o histórico de cada projeto. |
| **Graphify** | O mapa | Uma ferramenta que lê as notas e o código e monta um mapa de quem se liga com quem. Serve para achar rápido a nota ou o arquivo certo. |

O terceiro ingrediente é uma **regra** no `CLAUDE.md`, que manda o Claude consultar os dois antes de qualquer tarefa.
Sem a regra, as peças ficam lá paradas.

> Jeito fácil: no Claude Code, diga **"monta meu cérebro seguindo o CEREBRO.md do arsenal-skills"**. Ele faz os passos abaixo com você, pedindo o seu ok em cada um.

---

## Passo 1: a memória (Obsidian)

1. Baixe o Obsidian no site oficial: https://obsidian.md (é gratuito).
2. Crie uma pasta para as notas. Sugestões:
   - Windows: `C:\cerebro`
   - Mac/Linux: `~/cerebro`
3. No Obsidian, escolha **"Open folder as vault"** e aponte para essa pasta.
4. Crie dentro dela três pastas: `Projetos`, `Decisões` e `Aprendizados`.

**Modelo de nota** (uma nota por assunto):

```markdown
# Nome do assunto

**Data:** 15/12/2026
**Projeto:** nome do projeto

## O que foi decidido
- ...

## Por quê
- ...

## Próximos passos
- ...
```

**Hábito que faz funcionar:** ao terminar uma tarefa importante, peça "anota isso no cérebro".
O Claude cria ou atualiza a nota certa. Nunca guarde senhas, chaves ou dados de clientes nas notas.

## Passo 2: o mapa (Graphify)

1. Instale a skill `graphify` (ela já está no pacote recomendado do Arsenal).
2. Instale o programa (precisa de Python 3.11 ou mais novo). O primeiro comando é o recomendado; o segundo é a alternativa:
   ```
   uv tool install graphifyy
   ```
   ```
   pipx install graphifyy
   ```
3. Gere o mapa das notas e de cada projeto. No Claude Code, dentro da pasta:
   ```
   /graphify
   ```
   O mapa fica em `graphify-out/graph.json`.
4. Depois de mexer bastante numa pasta, atualize o mapa com `graphify update .`.

## Passo 3: a regra (CLAUDE.md)

Copie o conteúdo de [`modelos-contexto/CLAUDE-cerebro.md`](modelos-contexto/CLAUDE-cerebro.md) para o seu `CLAUDE.md` global:

- Windows: `C:\Users\<você>\.claude\CLAUDE.md`
- Mac/Linux: `~/.claude/CLAUDE.md`

Troque o caminho da pasta pelo da sua. Se o arquivo já existir, **acrescente** a regra no começo; não apague o que já está lá.

Se você usa o Codex, coloque a mesma regra no `AGENTS.md` global dele (`~/.codex/AGENTS.md`).

## Passo 4: teste

Abra uma conversa nova e pergunte: **"o que você sabe sobre o projeto X?"**.
Ele deve dizer que consultou as notas e o mapa antes de responder.
Se ele responder sem consultar, confira se a regra está no `CLAUDE.md` certo e reinicie o Claude.

---

**Como ele usa as duas peças.** Obsidian para saber o que você quer e o que já foi decidido. Graphify para achar onde as coisas estão. Os arquivos atuais para confirmar se ainda é verdade.
Quando uma nota antiga e o código atual discordarem, ele deve avisar você, e não escolher sozinho.
