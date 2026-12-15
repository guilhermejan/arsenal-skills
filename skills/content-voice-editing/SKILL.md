---
name: content-voice-editing
description: "Edit a draft against the supplied voice examples, preserving meaning and factual details. Use when the user asks for voice editing in the content department."
---

# Voice editing

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Edit a draft against the supplied voice examples, preserving meaning and factual details.

## Method

Infer concrete voice traits from the provided examples. Edit the draft while preserving factual content. Return the revised copy and a short note on any unclear or unsupported statement.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested voice editing artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/content/` in this project. Do not overwrite existing work without checking its purpose.
