# W2 outline: Programming Has Changed, and the Workbench Told Me

Outline and drafting instructions only, no prose. Follow-up to W1 (`blog/w1-blocking-ai-attribution-in-git-commits.md`). No word cap; Peter judges length from the draft. Every rule in `.claude/rules/blog-voice.md` applies. **PETER** marks an input only Peter can supply; the drafter asks before writing it.

## Inputs

- **Audience.** An engineer partway through the same search: working tickets with an AI agent, sure that one window holding ticket, code, agent, and browser "should just be easy". Explain Orca, herdr, cmux, AeroSpace, and SketchyBar in one clause each on first use. Never explain worktrees, tmux, or Claude Code.
- **The decision (becomes `excerpt`).** The agent now does the investigating, and the engineer's job is judgment. So build the workbench from finished tools, and when bending a tool gets hard, treat the friction as the signal to back out of the spike, keep its lessons, and restart the loop: research, options, spike.
- **Tone.** Celebratory. The change is huge, and it is good.
- **Evidence.** Dates from git. skuld repo (`~/programming/skuld-project/skuld`): `docs/adr/0002` to `0004`; issues repo `archive/` ticket Logs; dotfiles repo (chezmoi); the requirements baseline at `issues.worktrees/jira-tracker-move/spikes/workspace/requirements/requirements-baseline.md`; this repo's `docs/adr/0001` and `0003`. The research notes behind this outline are in the 2026-12-26 session; each claim below names its source.

## Outline

### The Decision

One to three sentences: the decision above, said as a position. Then the thought opener, a concrete scene: an obscure error pasted into Claude; Claude searches, walks the code, and names the cause in a file I would not have opened. Debugging as I knew it ended that day.

**PETER placeholder: the gold moment.** When, which project, what the error was, where the cause turned out to be. No transcript holds it (history on this Mac starts 2026-10-13). If it can't be recalled, open on the herdr event instead (Reason 1) and drop the "that day" line.

### The Fix

Orca as the end state, short. `orca.yaml` committed 2026-12-08, with `defaultTabs` (agent tab, Jira projects, GitHub PRs) as the config block. One sentence each on `orca-kickoff` and `orca-nvim-bridge` (`~/programming/OrcaMods`). **PETER:** what each plugin does.

Then the requirements in full, as bullets, because each hop failed a detail, not a headline. Source: requirements-baseline.md:50-61, 91-92.

- **One workspace per ticket:** ticket, editor on the worktree, Claude on the worktree, and its browser; one action swaps the whole workspace (W1). 5 to 10 open at once, each Claude's state (working, waiting, done) visible without switching in (W9).
- **Windows stay put:** pieces never land in the wrong place or steal focus (W10).
- **A real browser, not an HTML viewer:** signs in to GitHub (passkey or security key), Entra, Google, and Atlassian; runs LastPass, an ad blocker, and devtools extensions (W4). A link opens in its own ticket's browser, never another's (W5). Tabs survive switching and reboot (W6). Renders and scrolls without lag (W12). Answers HTTP basic-auth prompts (W13). Claude can read the page, run JavaScript, read the console, and screenshot (W7). All of these come up over the life of one HTML feature.
- **Tickets across repos:** one release holds issues from several repos, with order, blocked-by links, and a manual rank (T5, T6).

### Reason 1: The Agent Investigates; You Judge

Claim: investigation speed and depth now belong to the agent, and that's good. Three points.

1. **The gold moment** (placeholder above), or the herdr case if it stays out: Peter reported only "Brave window didn't come up when switching herdr workspaces" (2026-12-01). Claude recorded herdr's live events and found herdr sends `workspace_focused`; the helper accepted only `workspace.focused`, the name in herdr's own schema. One character between the docs and the runtime, found by observing, not reading.
2. **What I stopped doing:** reading stack traces, stepping through a debugger, writing the code. Flat statement, no apology.
3. **Agents take over only when the tools get out of the way.** That's why the workbench mattered, and it is the segue to Reason 2.

### Reason 2: Friction Tells You When to Back Out

Claim: every hop was a deliberate loop of research, options, and spike, not flailing. When enhancing a tool got truly hard, even with Claude, the friction meant I was out-building thousands of hours of someone else's work. The move was to back out of that rabbit hole, keep what the spike taught, and run the loop again with the lessons as new requirements. Not "a solution looking for a problem": each spike answered a real requirement and failed it on evidence.

**The collapse device.** One table carries every hop, so the prose tells only three movements. The table is evidence; the reader who wants detail reads it, the reader who doesn't skips it.

| Dates (2026) | Setup | What broke | Built, then deleted |
|---|---|---|---|
| Oct 10 – Nov 4 | gh-plan: a VS Code extension and Redmine | "a step that failed left nothing the human could see, repeat or do by hand" (skuld ADR 0002:21-24) | ~2,100 lines of extension JS |
| Nov 5, 5 hours | cmux | no reason recorded (chezmoi `045c83a`) | |
| Nov 5 – 8 | Ghostty + tmux + AeroSpace + Brave via AppleScript | focus races (`d7936f1`); 15 dotfile tuning commits in 2 days | |
| Nov 8 – 9 | One VS Code window per ticket, on AeroSpace | "No terminal can learn its window's id" (SK-0037) | 187-line extension, +429/−439 |
| Nov 9 – 12 | Native Desktops + SlotBar menu bar | an open window moved 1 time in 13 (SK-0043:138-141) | ~3,900 lines across 3 PRs |
| Nov 13 – 21 | One plan window with an Issues view | editor-group lock: "Spike didn't work" (SK-0069) | cleanup PR: 71 files, +12,850/−2,779 (`ba3f917`) |
| Nov 25 – Dec 1 | herdr, cmux again, Brave via Hammerspoon | no basic-auth prompts; cmux lagged on a GitHub PR page (W12, W13) | |
| Dec 1 → Dec 8 | Orca | meets the list except LastPass (Dec 15) | `3d8d805`: the stack retired from every machine |

**Movement 1: Glue.** I owned the seams between tools (extension, AppleScript, tmux). Each new setup brought several dozen tickets to make it whole; a few tickets in, one was truly hard even with Claude. Evidence: the 15 dotfile commits in two days, including making shift-enter reach Claude Code.

**Movement 2: Fighting the OS.** AeroSpace, then macOS Desktops through a private API, then a custom menu-bar app. The hard ticket was the OS itself: AeroSpace "has to run all the time and places every app's windows, with its own config and hotkeys" (skuld ADR 0003 §2); no public call creates a Desktop; SlotBar needed a self-signed certificate, an Accessibility grant, and a LaunchAgent.
- **A back-out, with its lesson.** The Desktops spike measured what it promised: an open window moved 1 time in 13, "Not reliable enough to build on" (SK-0043:138-141). ADR 0004 (skuld `docs/adr/0004-one-plan-window.md:14-33`) backed out and kept the lesson: what the human needs is the ticket's Claude in front of them, and VS Code already raises the window that shows a workspace. That lesson became the next loop's requirement (W1, W10). Tell this one as the model for every hop.
- **The cost, in Peter's terms.** One window out of place meant a 5-minute search across Desktops, and distrust of the system turned that into a hard context switch, at least once a day. **Source: Peter's memory; say so.** The record backs it with about 16 incidents in four weeks: a window on the right Desktop while the screen jumped back to Desktop 1 (3 of 17 trials, "with no pattern", SK-0043:129); a window AeroSpace never listed (SK-0030); a session's work lost with its misplaced worktree (SK-0003, Nov 10).
- **Distrust shows in the repairs.** A focus border thickened to 8 pixels, SlotBar's markers, a coloured Issues view: each new setup added a way to see the state of the system.

**Movement 3: Borrowing a host.** herdr, cmux, and Hammerspoon each held more of the workspace, and each failed the browser list. The doubt, in Peter's words (2026-11-27): "given everything we've tried: Redmine, issues-repo, other hosted services, self-hosting… What issue tracking solution would provide ALL of the requirements I have been working toward". The turn (2026-12-01): "No, let's spike Orca and give it all a fair shake."

**Respect for the tools.** Close the reason on this, said once: every hard ticket was a feature someone else already spent thousands of hours on (window placement, a browser engine, a terminal). Credit each project by name with a link: tmux, Ghostty, AeroSpace, SketchyBar, JankyBorders, herdr, cmux, Hammerspoon, Redmine, Orca. Blunt about what each could not do for this job; generous about the people.

**What the friction taught, as a call-out** (the voice rules allow one): signs it's time to back out of a spike.
- The fix needs a private API or a permission grant the tool never asked for.
- The hard ticket is a feature the tool's authors already spent thousands of hours on.
- The spike's own numbers say it isn't reliable enough to build on.

Then the loop itself, one line: research, options, spike; back out with the lessons; repeat. The table above is that loop run eight times. **PETER** confirms the three signs.

**Why I kept going.** One line in this reason: even with all the extra-curricular hours, Claude stayed a 10x multiplier, so the search paid for itself. Segue to Reason 3.

### Reason 3: The Human Is Still in the Loop, Daily

Claim: frequent, ordinary moments still need a human, about once per ticket. Three points.

1. **The `tt` report** (tempotag, 2026-10-15). Claude said my time report was right. Peter: "No, I've worked in worktree open window most of the day. I don't think this is right." The shell was running an old `tt.py` from `~/.config/tt/`. Claude checked the right code in the wrong environment; only the human knew what his day had been. Source: tempotag session `f740eaa4`.
2. **Where 30 years of intuition pays off:** networking and nondeterministic output. State it as a position. **PETER:** one example if one comes to mind; otherwise the point stands without an anecdote, with no invented one.
3. **The steady state:** Claude investigates, and I judge whether the answer matches the world. Requirements that read well still miss the real world: "Feels like our documented requirements don't meet the real world" (2026-12-17).

### Where It Doesn't Hold

One paragraph, limits only:
- Orca's browser still can't use LastPass's vault, and the cause is not settled (2026-12-15).
- I traded the editor (IntelliSense, refactoring, the debugger) for the agent; work an agent doesn't write still needs it.
- The window-search cost comes from memory, not measurement.
- Orca's idea of a workspace becomes the one you live in.

### The Charge

One line, celebratory, last line of prose. **PETER** writes or approves.

## Drafting instructions

- **Frontmatter.** `status: draft`, `categories: [Workbench]`, `tags: [claude-code, orca, workflow, workbench, agents]`, `excerpt` = the decision. Draft subtitle as in W1: `*Workbench track, W2 · Draft, YYYY-MM-DD*`.
- **Order.** Git order throughout (the table above).
- **Pronouns.** "I" for the evidence; "you" for the decision, the call-out, and the charge; "we" only for Peter and Claude at the bench.
- **Key terms, reused.** *Friction* in Reason 2, *judgment* in Reasons 1 and 3. No synonym rotation.
- **Sources.** One documentation link per tool named; **PETER** supplies the Orca URL. Verify every external claim before stating it; characterizing a product publicly is held to Editorial rule 4.
- **Redaction.** No hostnames, IP addresses, or Jira site names. Leave out the work ticket key `CIAM-163`, the CIAM project, and the work-Mac username in the SK-0003 Log. Blur them in screenshots.
- **Publish.** Preview with `uv run --script .claude/skills/wp-publish/wp_publish.py blog/w2-orca.md --html`; Peter flips `status:`.

## Open

- **The gold moment** (placeholder in The Decision).
- **A networking or nondeterministic-output example** (Reason 3, point 2).
- **Numbering.** `PLAN.md` reserves W2 for the workbench setup post; this follow-up takes W2. **PETER** decides whether the setup post becomes W3.
- **Work-machine session history** has not been searched; it may hold the gold moment.
- **skuld ADR 0003:25-26** says moving a window "failed 1 time in 13"; the spike log (SK-0043:138-141) says it succeeded 1 time in 13. Superseded ADR; fix optional.
