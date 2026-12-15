---
name: content-content-repurposing
description: "Adapt an approved source into platform-specific drafts without inventing new claims. Use when the user asks for content repurposing in the content department."
---

# Content repurposing

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Adapt an approved source into platform-specific drafts without inventing new claims.

## Method

Extract the approved source’s central claim and supporting ideas. Adapt the format and length for each requested platform. Preserve meaning; do not invent evidence, quotes or results.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested content repurposing artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/content/` in this project. Do not overwrite existing work without checking its purpose.
