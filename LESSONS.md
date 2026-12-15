# Lessons: what worked

🇺🇸 English · 🇧🇷 [Português](LICOES.md)

Only the wins, after a lot of trial and error. They apply to beginners and to daily users.

## Security

1. **Review every skill before installing it.** Use `skill-inspector` (NVIDIA). A skill can tell Claude to run programs, send files out, or ask for too many permissions. Popular does not mean safe.
2. **Passwords, API keys and tokens never go in the chat** or in notes. Keep them in environment variables or a password manager.
3. **Be wary of skills that run code you can't see** or open ports on your machine. If the README itself mentions "arbitrary code execution", only use it knowing the risk.
4. **Read the license** before using something in paid work. Some allow non-commercial use only; others require credit or a notice that the content was AI-made.

## Working with Claude

5. **One step at a time, with approval.** For a video, for example: script, then voice, then effects, then animation. Nothing moves on until you say "ok". Redoing one step is cheap; redoing everything is expensive.
6. **Ask Claude to verify before saying it's done** (skill `verification-before-completion`). "Done" must come with proof: a screenshot, a test, a working link.
7. **When something breaks, find the cause first** (skill `systematic-debugging`). Randomly changing things makes it worse.
8. **Shape the idea before building** (skill `brainstorming`). Five minutes of questions save hours.
9. **Be specific.** "Make a website" gets you a generic site. "Landing page for my bakery in São Paulo, warm tone, WhatsApp button" gets you what you want.
10. **Correct Claude right away and ask it to remember.** It keeps preferences in memory and stops repeating the mistake.

## Memory and organization

11. **Have a "brain": Obsidian + Graphify.**
    - **Obsidian** (free) keeps your notes: decisions, ideas and what worked.
    - **Graphify** (skill `graphify`) builds a map that links those notes, your projects and the code.
    - Before any task, Claude checks both, so you don't have to explain everything again.
    - Step by step in [BRAIN.md](BRAIN.md).
12. **In code projects, use Git and one branch per change.** Never work directly on `main`; if something goes wrong, you just drop the branch.
13. **Save what worked so you can reuse it:** effects, scripts, text templates. Next time, Claude starts from there.

## Money and tools

14. **Prefer free, local tools when they are good.** Example: transcribe audio with `faster-whisper` on your computer instead of paying per minute.
15. **Before generating anything paid (image, video, voice), check your credits and ask for a quote.** Never repeat a paid generation just because it was slow: it may have worked and charged you twice.
16. **Publishing is your call.** Ask Claude to prepare the content and show it to you. Posting, sending and publishing only happen after your yes.
