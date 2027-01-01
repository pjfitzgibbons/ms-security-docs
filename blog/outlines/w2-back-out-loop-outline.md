# W2 outline: Friction Tells You When to Back Out

Outline only; Peter writes the prose. Shape: scene, journey, turn, what changed. The voice rules in `.claude/rules/blog-voice.md` apply to sentences, pronouns, emphasis, mechanics, and redaction; its decision → reasons → charge structure does not apply to this post. Evidence and citations live in `blog/w2-orca-outline.md`. Target: about 1,000 words. **PETER** marks an input only Peter can supply.

## Inputs

- **Audience.** An engineer building their own setup with an AI agent, sure that some piece of it "should just be easy". Explain each tool in one clause on first use.
- **The one sentence (becomes `excerpt`).** Run every tooling attempt as a loop of research, options, and spike; when the spike's friction says you're out-building someone else's thousands of hours, back out, keep the lessons as requirements, and run the loop again.
- **Framing.** The hops are the loop running, not the subject. Not "a solution looking for a problem": each spike tested a real requirement and failed it on evidence.
- **Key term.** *Friction*, reused; no synonym rotation.

## Outline

### Scene

A window lost on the wrong Desktop. One window out of place meant a 5-minute search across Desktops before getting back to the task, and distrust of the system turned that into a hard context switch, at least once a day. **Source: Peter's memory; say so.** Supporting detail from the record: a window landed on the right Desktop while the screen jumped back to Desktop 1, in 3 of 17 trials, "with no pattern" (SK-0043:129).

### Journey

The loop, running.
- **The loop itself**, stated once: research the options against the full requirement list; spike the best one, with a number that says pass or fail; back out when the friction shows; write the lessons into the requirements and start again.
- **The requirement list**, briefly, so the reader sees what each spike was measured against: one workspace per ticket (ticket, editor, Claude, browser), windows that stay put, a real browser (logins, extensions, basic-auth prompts, no lag, Claude able to drive it), tickets across repos. Source: requirements-baseline.md:50-61, 91-92.
- **The table**, the loop run eight times, in git order. Copy it from `blog/w2-orca-outline.md` (Reason 2).
- **The pattern inside each run.** Each new setup brought several dozen tickets; a few tickets in, one was truly hard, even with Claude (Peter, 2026-12-26 interview).
- **Why the hours were worth it.** Claude stayed a 10x multiplier through all of it.

### Turn

**PETER picks one** (or keeps more than one, with one as the turn and the others as steps toward it).

1. **The Desktops spike: backing out of one spike.** An open window moved 1 time in 13, "Not reliable enough to build on" (SK-0043:138-141). ADR 0004 (skuld `docs/adr/0004-one-plan-window.md:14-33`) backed out and kept the lesson: what the human needs is the ticket's Claude in front of them, and VS Code already raises the window that shows a workspace. The lesson became requirements W1 and W10. Date: 2026-11-12.
2. **The Nov 27 question: doubting the whole search.** "Ok, given everything we've tried: Redmine, issues-repo, other hosted services, self-hosting (tried the idea). What issue tracking solution would provide ALL of the requirements I have been working toward for 3 months?" Source: session `07362bdc`, 2026-11-27T11:39Z.
3. **The Dec 1 decision: choosing a finished tool.** "No, let's spike Orca and give it all a fair shake. Capture ALL of this config though." Source: session `c54fbbcc`, 2026-12-01T13:05Z.

### What Changed

- **Friction is a signal, not a challenge.** Three signs it's time to back out (**PETER** confirms):
  - The fix needs a private API or a permission grant the tool never asked for (the Desktops spike: SkyLight, a self-signed certificate, an Accessibility grant, a LaunchAgent).
  - The hard ticket is a feature the tool's authors already spent thousands of hours on.
  - The spike's own numbers say it isn't reliable enough to build on.
- **Respect for the tools.** Every hard ticket was a feature someone else had already built. Credit each by name with a link: tmux, Ghostty, AeroSpace, SketchyBar, herdr, cmux, Hammerspoon, Orca. Blunt about what each couldn't do for this job; generous about the people.
- **The end state.** Orca met the list; on 2026-12-02 one commit retired the home-built stack from every machine (chezmoi `3d8d805`). LastPass still can't see its vault in Orca's browser (2026-12-15); say so.
- **The invitation.** Someone will know a fix for any one spike. The requirement was the whole list at once; invite the replies.

**Close:** one line. **PETER** writes.

## Drafting notes

- **Frontmatter.** `status: draft`, `categories: [Workbench]`, `tags: [claude-code, workbench, tooling, spikes]`, `excerpt` = the one sentence. Draft subtitle: `*Workbench track, W2 · Draft, YYYY-MM-DD*`.
- **Sources.** Footnote one documentation link per tool named. Characterizing a product publicly is held to Editorial rule 4: verify before naming.
- **Redaction.** No hostnames, IP addresses, or Jira site names; leave out `CIAM-163`, the CIAM project, and the work-Mac username.

## Open

- **The turn** (three options above).
- **The three signs** (What Changed).
- **Numbering**, shared with `blog/w2-agent-investigates-outline.md`.
