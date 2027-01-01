# W2 outline: The Agent Investigates; You Judge

Outline only; Peter writes the prose. Shape: scene, journey, turn, what changed. The voice rules in `.claude/rules/blog-voice.md` apply to sentences, pronouns, emphasis, mechanics, and redaction; its decision → reasons → charge structure does not apply to this post. Evidence and citations live in `blog/w2-orca-outline.md`. Target: about 1,000 words. **PETER** marks an input only Peter can supply.

## Inputs

- **Audience.** An engineer with years of classical debugging who has started working with an AI agent and is unsure what is left of the job. Explain Claude Code in one clause on first use; never explain worktrees.
- **The one sentence (becomes `excerpt`).** Investigation now belongs to the agent, and the engineer's job is judgment: deciding whether the answer matches the world.
- **Tone.** Celebratory. The change is fundamental, and it's good.
- **Key term.** *Judgment*, reused; no synonym rotation.

## Outline

### Scene

The old way, at its most familiar: an obscure error, and the routine of reading the stack trace, opening files, stepping through the debugger. Thirty years of that routine. Keep it short and concrete; the reader has lived it.

**PETER:** a specific error from before the agent, if one comes to mind; otherwise a composite scene, written as one.

### Journey

The agent arrives as an assistant, not yet the investigator.
- Claude started as help with the code, while I still did the debugging.
- Claude only took over once the tools stopped getting in the way: one sentence on the workbench search (eight setups in eight weeks, ending on Orca), linking the loop post if it's published (`blog/w2-back-out-loop-outline.md`). No tour.

### Turn

**The gold moment.** An obscure error pasted into Claude; Claude searches, walks the code, and names the cause in a place I didn't expect. Debugging as I knew it ended there.

**PETER placeholder:** when, which project, what the error was, where the cause was. No transcript on this Mac holds it (history starts 2026-10-13).

**Fallback turn: the herdr event** (2026-12-01). Peter reported only "Brave window didn't come up when switching herdr workspaces". Claude wrote a probe, recorded herdr's live events, and found herdr sends `workspace_focused`; the helper accepted only `workspace.focused`, the name in herdr's own schema. One character between the docs and the runtime, found by watching, not reading. Source: session `c54fbbcc`, 2026-12-01T05:44Z. Weaker as a turn because it came late; usable as supporting evidence either way.

### What Changed

- **What I stopped doing:** reading stack traces, stepping through a debugger, writing the code. Flat statement, no apology.
- **What I still do, daily, about once per ticket: judgment.** The `tt` report (tempotag, 2026-10-15): Claude said my time report was right. Peter: "No, I've worked in worktree open window most of the day. I don't think this is right." The shell was running an old `tt.py` from `~/.config/tt/`. Claude checked the right code in the wrong environment; only the human knew what his day had been. Source: tempotag session `f740eaa4`.
- **Where 30 years of intuition pays off:** networking and nondeterministic output. **PETER:** one example if one comes to mind; no invented one.
- **For now.** The line between investigation and judgment keeps moving; say so plainly, then close celebratory.

**Close:** one line, celebratory. **PETER** writes.

## Drafting notes

- **Frontmatter.** `status: draft`, `categories: [Workbench]`, `tags: [claude-code, agents, debugging, workbench]`, `excerpt` = the one sentence. Draft subtitle: `*Workbench track, W2 · Draft, YYYY-MM-DD*`.
- **Pronouns.** "I" for the evidence; Claude named as the actor.
- **Sources.** Footnote one documentation link per tool named; verify each external claim first.
- **Redaction.** No hostnames, IP addresses, or Jira site names.

## Open

- **The gold moment** and a **networking example**; the work machine's session history may hold either.
- **Numbering.** This post and the loop post both come from MSS-1; **PETER** decides which takes W2.
