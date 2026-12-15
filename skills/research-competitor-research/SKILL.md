---
name: research-competitor-research
description: "Compare named competitors using current primary sources and a consistent comparison framework. Use when the user asks for competitor research in the research department."
---

# Competitor research

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Compare named competitors using current primary sources and a consistent comparison framework.

## Method

Use comparable current official sources for each competitor. Compare the same dimensions. Cite URLs and observation dates, and mark unavailable information rather than filling gaps.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested competitor research artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/research/` in this project. Do not overwrite existing work without checking its purpose.
