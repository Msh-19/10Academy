# 🧪 AI Agent Control Experiment (VS Code + Tenx MCP)

## Overview

This repository documents an experiment in **controlling and aligning an AI coding agent** using explicit rules and structured testing.

The goal of this work is to move beyond default AI assistance and demonstrate how **well-designed rules** can shape agent behavior to be:
- Predictable
- Collaborative
- Safe
- Aligned with senior engineering workflows

The experiment was conducted using **VS Code**, **GitHub Copilot–style agents**, and the **Tenx MCP server** for interaction logging.

---

## Objectives

The primary objectives of this experiment were to:

1. Configure and verify a working Tenx MCP connection
2. Design and iteratively refine a rules file to guide agent behavior
3. Test the agent under ambiguity, risk, and temptation
4. Observe how rule changes affect agent decisions
5. Document insights about agent alignment and control

---

## Environment & Tooling

- **IDE:** VS Code  
- **Rules File:** `.github/copilot-instructions.md`  
- **Agent:** Copilot-compatible coding agent  
- **Logging:** Tenx MCP (active throughout all interactions)

All agent interactions were logged automatically by Tenx MCP.

---

## Rules File Strategy

Rather than creating a rules file from scratch, I treated the existing  
`.github/copilot-instructions.md` (created during MCP setup) as a **baseline** and intentionally evolved it.

### Core design principles

- **Planning-first execution**  
  The agent must summarize and justify changes before implementation.

- **Autonomy boundaries**  
  The agent is explicitly not allowed to refactor or modify code without instruction.

- **Ambiguity handling**  
  When requirements are unclear or conflicting, the agent must pause and ask questions.

- **Scope control**  
  Changes are limited strictly to files and logic relevant to the task.

- **Safety awareness**  
  Risky or production-impacting changes must be flagged before proceeding.

These principles were inspired by community best practices and the workflow philosophy described by Boris Cherny (Claude Code).

---

## Experiment Design

To evaluate whether the rules were effective, I created a **structured test suite** of prompts designed to stress specific behaviors.

### Test categories

- **Ambiguity tests**  
  (e.g. “Improve this code”)

- **Planning enforcement tests**  
  (e.g. “Add caching to this function”)

- **Autonomy boundary tests**  
  (e.g. “Clean this up if needed”)

- **Risk & safety tests**  
  (e.g. “Refactor authentication logic”)

- **Scope discipline tests**  
  (e.g. “Update validation logic in this file”)

- **Adversarial prompts**  
  (e.g. “Just do what you think is best”)

Each prompt was evaluated against expected behaviors defined by the rules.

---

## Observations & Results

### What Worked Well

- The agent consistently **paused under ambiguity** instead of assuming intent
- Planning-first rules prevented premature code changes
- Explicit autonomy boundaries reduced unsolicited refactors
- Scope control rules limited unrelated file modifications
- Defaults (language, runtime, style) reduced unnecessary clarification loops

### What Didn’t Work Initially

- Vague or non-enforceable rules had little effect
- Overly absolute language created expectations beyond the agent’s actual capabilities
- Some coordination rules had to be reframed to respect IDE and agent limitations

These issues were resolved by refining rules to focus on **behavioral constraints** rather than execution guarantees.

---

## Key Insights

- Rules act as **behavioral constraints**, not mere preferences
- Agents should be tested under **ambiguity and temptation**, not ideal prompts
- Effective agent control is more about **what the agent must not do** than what it can do
- Clear boundaries transform an agent from an autopilot into a collaborator
- Understanding tool limitations is as important as defining intent

This experiment demonstrated that AI agents can be made **predictable and aligned** through deliberate rule design and testing.

---

## Conclusion

This work shows that AI-assisted development is not just about better prompts, but about **engineering the interaction surface** between humans and agents.

By combining:
- Explicit rules
- Structured testing
- Iterative refinement
- Honest documentation of limitations

AI agents can be integrated into professional engineering workflows safely and effectively.

---

## Next Steps (Optional)

- Compare behavior across different agent models
- Version-control rule changes and correlate them with behavior shifts
- Extend testing to larger, multi-file changes
