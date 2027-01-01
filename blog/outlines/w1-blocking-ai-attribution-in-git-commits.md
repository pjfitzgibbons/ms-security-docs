---
wp_id: 8282469942
status: publish
categories: [Workbench]
tags: [claude-code, agents, hooks, workbench]
excerpt: Whichever side of the AI-Attribution dialog you commit - here's how to enforce your decision.
---
# Managing AI Attribution in Git Commits

*Workbench track, W1 · Draft, 2026-09-22 · Claude Code v2.1.269*

---

There are several opinions about AI-Attribution in code commits, PR messages, and even the code content itself.

[Microsoft VS Code Copilot agent writes "Co-authored-by: " on all commits.](https://www.windowscentral.com/software-apps/this-could-cost-people-their-jobs-vs-code-added-copilot-as-co-author-without-permission-or-notice)

[Hacker News commentary](https://news.ycombinator.com/item?id=49502101) debates both sides - from total ban because 'an agent is not an author' to making vibe coding easier to analyze with metrics to moving to "AI-Assisted-by" (again, agent is not an author).

[Apache Software Foundation - Responsible AI Initiative](https://rai.apache.org/index.html) has a compendium of documentation to foster your legal an practical curiosity.
Ultimately, [ASF/RAI defers to Project Owners to write AI guidance and attribution instructions for that project](https://rai.apache.org/best-practices.html).

These boil down to two actions you may want to take in your own project and work regarding AI Attribution:

1. Total Ban - remove AI Attributions entirely from commits.
2. Enforcement (or consistency) - use a specific attribution text for every contribution.

Here's how to do both.

## The 'commit-msg' Git Hook

A `commit-msg` hook is a script git runs after you write a commit message and before the commit is made. Git passes it the path of the message file; the hook can rewrite that file, and git commits whatever the file holds when the hook exits.[^githooks] That makes it the one place every commit passes through, whichever agent wrote it: Claude Code, Copilot, Codex, Antigravity, or a human at the keyboard.

Both of our desired enforcements share one module, `agent_trailers.py`. It finds the attribution trailers and decides which of them name an agent:

```python
# agent_trailers.py (excerpt)

ATTRIBUTION_TRAILER = re.compile(
    r"^(?P<key>co-authored-by|ai-assisted-by|assisted-by)[ \t]*:[ \t]*(?P<identity>.*?)[ \t]*$",
    re.IGNORECASE | re.MULTILINE,
)

# Matched against the trailer's name part only, so a human co-author whose
# email happens to be at google.com or openai.com is left alone.
AGENT_NAME = re.compile(
    r"\b(?:claude|anthropic|copilot|codex|chatgpt|openai|gemini|antigravity|jules|"
    r"cursor|windsurf|codeium|aider|devin|cline|roo ?code|tabnine|junie|"
    r"amazon q|codewhisperer|opencode|goose|amp)\b",
    re.IGNORECASE,
)

# Addresses that only an agent uses, for a trailer whose name part is generic.
AGENT_EMAIL = re.compile(
    r"<(?:noreply@anthropic\.com|antigravity@google\.com|"
    r"[^>]*\[bot\]@users\.noreply\.github\.com)>",
    re.IGNORECASE,
)

def names_an_agent(identity: str) -> bool:
    name_part = identity.split("<", 1)[0]
    return bool(AGENT_NAME.search(name_part) or AGENT_EMAIL.search(identity))
```

The `MULTILINE` flag makes `^` and `$` match at every line, so the pattern finds a trailer anywhere in the message, not only on the subject line. A body that merely mentions Claude isn't a trailer and passes untouched. So does `Co-Authored-By: Jane Doe <jane@google.com>`: a real co-author is a legitimate record.

## Total Ban - Remove All Attributions

`commit-msg-remove` deletes every `Co-Authored-By`, `Assisted-by`, and `AI-Assisted-by` line that names an agent:

```python
# agent_trailers.py (excerpt)

def remove_agent_trailers(message: str) -> str:
    """The message without any Co-Authored-By or Assisted-by naming an agent."""
    without_trailers = ATTRIBUTION_TRAILER.sub(_drop_if_agent, message)
    return _collapse_blank_lines(without_trailers)

def _drop_if_agent(trailer: re.Match) -> str:
    return "" if names_an_agent(trailer["identity"]) else trailer[0]
```

```python
#!/usr/bin/env python3
# .git/hooks/commit-msg  (commit-msg-remove, beside agent_trailers.py)
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent_trailers import remove_agent_trailers

message_file = Path(sys.argv[1])  # git passes the path of the message being committed
message_file.write_text(remove_agent_trailers(message_file.read_text()))
```

A message with one agent and one human:

```
Test commit

Co-Authored-By: Copilot <copilot@github.com>
Co-Authored-By: Jane Doe <jane@example.com>
```

is committed as:

```
Test commit

Co-Authored-By: Jane Doe <jane@example.com>
```

## Enforcement (consistency) - Specific Text For All Attributions

`commit-msg-assisted-by` keeps the attribution and changes its meaning. An agent's `Co-Authored-By` becomes `Assisted-by`, the convention Fedora, OpenSSL, and the Linux kernel recommend, and the identity the agent wrote is kept as it was:[^assisted]

```python
# agent_trailers.py (excerpt)

def agent_co_authors_to_assisted_by(message: str) -> str:
    """The message with each agent's Co-Authored-By rewritten as Assisted-by, same identity."""
    return ATTRIBUTION_TRAILER.sub(_assisted_by_if_agent_co_author, message)

def _assisted_by_if_agent_co_author(trailer: re.Match) -> str:
    is_co_author = trailer["key"].lower() == "co-authored-by"
    if is_co_author and names_an_agent(trailer["identity"]):
        return f"Assisted-by: {trailer['identity']}"
    return trailer[0]
```

The hook file is the same five lines as the ban, calling `agent_co_authors_to_assisted_by`. The same message from above is committed as:

```
Test commit

Assisted-by: Copilot <copilot@github.com>
Co-Authored-By: Jane Doe <jane@example.com>
```

This normalizes agent-assist attributions, though it doesn't enforce them. A commit with no agent trailer at all passes unchanged, because the hook has no way to know if an agent was involved in the production of the code-change.

## Install and Test

Copy `agent_trailers.py` and one of the two hooks into `.git/hooks/`, rename the hook to `commit-msg`, and make it executable. For every repo on a machine, put them in one folder and point `git config --global core.hooksPath` at it.

The full files and their tests are in **PETER: link**. The suite is standard-library `unittest`, one command, no installs:

```
python3 test_agent_trailers.py
```

Ten tests: which identities name an agent and which are human, each policy on its own, and both hooks run the way git runs them, with a message file in and the rewritten file out.

## Why Claude Settings or CLAUDE.md Instructions Aren't Quite Good Enough

Claude Code has an `attribution` setting. `"attribution": false` turns off the commit trailer, the pull request text, and the session link; `attribution.commit` can carry your own text, such as an `Assisted-by` line.[^docs] A `CLAUDE.md` rule about attribution now takes precedence over that setting. Both change what the model is told. Neither checks what the model writes, because model output is probabilistic: an instruction raises the probability of the behaviour, yet cannot set P=1. The setting is still worth having; it means the hook rarely has anything to do.

The `commit-msg` hook is the check, and it covers every agent, not only Claude. While testing it, the test commit itself was refused: this repo also runs a Claude Code `PreToolUse` hook that blocks Claude attribution before the commit command runs. A `PreToolUse` hook stops the command inside Claude Code; the `commit-msg` hook fixes the message for everyone else.[^pretooluse]

## There Are Edge Cases

- The agent list is a list. A new agent name passes until someone adds it.
- `git commit --no-verify` skips the hook.  Commits made on GitHub itself, such as web edits and squash merges, never run a local hook. A server-side check closes that gap: a CI job on pull requests, or a ruleset that rejects a commit-message pattern where your GitHub plan offers one.[^rulesets]
- `Assisted-by` carries whatever identity the agent wrote. The hook doesn't add a model version the agent left out.

[^githooks]: Git documentation: [githooks, commit-msg](https://git-scm.com/docs/githooks#_commit_msg).
[^assisted]: [Fedora's AI-Assisted Contributions Policy](https://docs.fedoraproject.org/ca/council/policy/ai-contribution-policy/), [OpenSSL's AI policy](https://openssl-library.org/policies/general/ai-policy/), and the Linux kernel's [rules for AI coding assistants](https://docs.kernel.org/process/coding-assistants.html). Apache's draft guidance reserves `Co-authored-by:` for humans: [rai.apache.org](https://rai.apache.org/authored-by-tags.html).
[^docs]: Claude Code documentation: the [`attribution` setting](https://code.claude.com/docs/en/settings-reference#attribution), where `false` requires v2.1.281 or later and the older `includeCoAuthoredBy` key is listed as deprecated.
[^pretooluse]: The `PreToolUse` hook, its test suite, and a notebook that runs both: [gist](https://gist.github.com/pjfitzgibbons/d391cbad417897d95afba7bae7cd906a). Claude Code documentation: [hooks](https://code.claude.com/docs/en/hooks).
[^rulesets]: GitHub documentation: [creating rulesets for a repository](https://docs.github.com/en/enterprise-cloud@latest/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository).
