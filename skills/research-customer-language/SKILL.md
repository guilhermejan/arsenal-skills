---
name: research-customer-language
description: "Extract recurring phrases, objections and desired outcomes from supplied customer material. Use when the user asks for customer language in the research department."
---

# Customer language

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Extract recurring phrases, objections and desired outcomes from supplied customer material.

## Method

Keep quotes verbatim and tied to their source. Cluster repeated problems, desired outcomes and objections. Distinguish frequency in the sample from prevalence in the entire market.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested customer language artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/research/` in this project. Do not overwrite existing work without checking its purpose.
