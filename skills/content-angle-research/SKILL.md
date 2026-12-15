---
name: content-angle-research
description: "Find distinct audience-relevant angles supported by the supplied evidence or cited research. Use when the user asks for angle research in the content department."
---

# Angle research

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Find distinct audience-relevant angles supported by the supplied evidence or cited research.

## Method

Identify the audience’s problem and the source idea. Produce distinct outcomes or misconceptions to explore. Attach evidence to factual angles and label opinions or untested ideas.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested angle research artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/content/` in this project. Do not overwrite existing work without checking its purpose.
