# Start here (from zero)

🇺🇸 English · 🇧🇷 [Português](COMECE-AQUI.md)

Never used any of this? This is the whole path, and it takes about 15 minutes.

## 1. What a "skill" is

Claude is an AI. A **skill** is a manual that teaches Claude to do one specific task very well: edit video, build a website, write captions, review security, and so on. You install it once. From then on, Claude uses it whenever the task calls for it.

## 2. Install Claude Code

Claude Code is Claude working on your computer: it edits files and runs programs. You need a Claude subscription (Pro or Max).

- **Easiest:** download the Claude desktop app at https://claude.ai/download and open the **Code** tab.
- **From the terminal:**
  - Windows (PowerShell): `irm https://claude.ai/install.ps1 | iex`
  - Mac or Linux: `curl -fsSL https://claude.ai/install.sh | bash`
  - Then type `claude` and log in.

## 3. Paste one link

Open Claude Code and paste:

```
https://claudestartshere.vercel.app
```

Claude will:
1. Ask you 2 or 3 questions: what you want to do and which skills you want.
2. Install **skill-inspector** first. It is NVIDIA's security reviewer.
3. Review each skill before installing it and warn you if one looks suspicious.
4. Show you what it installed and suggest your first requests.

Whenever it asks for permission, read the request before accepting.

## 4. Restart Claude and use it

Close Claude and open it again. Now just ask. For example:

- "Build a landing page for my bakery" (uses `design-taste-frontend`).
- "Watch this video and tell me the key points: <link>" (uses `watch`).
- "Find the bug in this form before changing anything" (uses `systematic-debugging`).

To call a skill by name, type `/` and its name, for example `/brainstorming`.

## 5. Before going further

- Read the [lessons](LESSONS.md). They are the rules that avoided headaches here: review before installing, approve step by step, never paste a password into the chat.
- The full list, with each skill's source, is in the [catalog](CATALOGO.md).
