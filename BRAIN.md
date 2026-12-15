# Build your brain: Obsidian + Graphify

🇺🇸 English · 🇧🇷 [Português](CEREBRO.md)

The "brain" is what lets Claude remember you from one conversation to the next. You stop re-explaining everything, because Claude checks the brain before acting.

It has two parts, each with its own job:

| Part | Job | What it is |
|---|---|---|
| **Obsidian** | The memory | A free note-taking app. Notes are plain text files (Markdown) in a folder on your computer: decisions, ideas, what worked, the history of each project. |
| **Graphify** | The map | A tool that reads the notes and the code and builds a map of what connects to what, so Claude finds the right note or file quickly. |

The third ingredient is a **rule** in `CLAUDE.md` that tells Claude to check both before any task. Without the rule, the parts just sit there.

> Easy way: in Claude Code, say **"build my brain following BRAIN.md from arsenal-skills"**. Claude goes through the steps below with you and asks for your ok at each one.

---

## Step 1: the memory (Obsidian)

1. Download Obsidian from the official site: https://obsidian.md (free).
2. Create a folder for your notes, for example `C:\brain` on Windows or `~/brain` on Mac and Linux.
3. In Obsidian, choose **"Open folder as vault"** and select that folder.
4. Inside it, create three folders: `Projects`, `Decisions` and `Learnings`.

**Note template** (one note per topic):

```markdown
# Topic name

**Date:** 2026-12-15
**Project:** project name

## What was decided
- ...

## Why
- ...

## Next steps
- ...
```

**The habit that makes it work:** when you finish an important task, say "note this in the brain". Claude creates or updates the right note.

Never store passwords, keys or client data in notes.

## Step 2: the map (Graphify)

1. Install the `graphify` skill. It is already in the Arsenal recommended pack.
2. Install the program (Python 3.11 or newer). Use one of these two commands; the first is recommended.
   ```
   uv tool install graphifyy
   ```
   ```
   pipx install graphifyy
   ```
3. Build the map of your notes and of each project. In Claude Code, inside the folder, run:
   ```
   /graphify
   ```
   The map is saved to `graphify-out/graph.json`.
4. After big changes in a folder, refresh the map with `graphify update .`.

## Step 3: the rule (CLAUDE.md)

Copy the content of [`modelos-contexto/CLAUDE-brain.md`](modelos-contexto/CLAUDE-brain.md) into your global `CLAUDE.md`:

- Windows: `C:\Users\<you>\.claude\CLAUDE.md`
- Mac/Linux: `~/.claude/CLAUDE.md`

Change the folder path to yours. If the file already exists, **add** the rule at the top; don't delete what is already there.

If you use Codex, put the same rule in its global `AGENTS.md` (`~/.codex/AGENTS.md`).

## Step 4: test it

Open a new conversation and ask: **"what do you know about project X?"** Claude should say it checked the notes and the map before answering. If it doesn't, check that the rule is in the right `CLAUDE.md` and restart Claude.

---

**How Claude uses the two parts:**
- Obsidian tells it what you want and what was already decided.
- Graphify tells it where things are.
- The current files confirm what is still true.

When an old note and the current code disagree, Claude should tell you instead of picking one on its own.
