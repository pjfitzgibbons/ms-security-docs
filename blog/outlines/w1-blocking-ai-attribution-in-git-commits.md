---
wp_id: 8282469942
status: publish
categories: [Workbench]
tags: [claude-code, agents, hooks, workbench]
excerpt: Whichever side of the AI attribution dialogue you commit to—here's how to enforce your decision.
---

# Managing AI Attribution in Git Commits

_Workbench track, W1 · Draft, 2026-12-31 · Claude Code v2.1.358_

---

There are several opinions about AI attribution in code commits, PR messages, and even the code content itself.

[Microsoft VS Code Copilot agent wrote "Co-authored-by:" on all commits.](https://www.windowscentral.com/software-apps/this-could-cost-people-their-jobs-vs-code-added-copilot-as-co-author-without-permission-or-notice)

[Hacker News commentary](https://news.ycombinator.com/item?id=49502101) debates both sides — ranging from a total ban, because "an agent is not an author," to making vibe coding easier to analyze with metrics, to moving to "AI-Assisted-by" (again, an agent is not an author).

[The Apache Software Foundation's Responsible AI Initiative](https://rai.apache.org/index.html) has a compendium of documentation to foster your legal and practical curiosity. Ultimately, [ASF/RAI defers to project owners to write AI guidance and attribution instructions for that project](https://rai.apache.org/best-practices.html).

These boil down to two actions you may want to take in your own project and work regarding AI attribution:

1. Total ban: remove AI attributions entirely from commits.
2. Enforcement (or consistency): use specific attribution text for every contribution.

Here's how to do both.

## The `commit-msg` Git Hook

A `commit-msg` hook is a script git runs after you write a commit message and before the commit is made. Git passes it the path of the message file; the hook can rewrite that file, and git commits whatever the file holds when the hook exits.[^githooks] That makes it the one place every commit passes through, whichever agent wrote it: Claude Code, Copilot, Codex, Antigravity, or a human at the keyboard.

Both actions share one module, `agent_trailers.py`. It finds the attribution trailers and decides which of them name an agent:

```python
# agent_trailers.py (excerpt)

ATTRIBUTION_TRAILER = re.compile(
    r"^(?P<key>co-authored-by|ai-assisted-by|assisted-by)[ \t]*:[ \t]*(?P<identity>.*?)[ \t]*$",
    re.IGNORECASE,
)

# Addresses only an agent uses. Checked first: the most reliable signal.
AGENT_EMAIL = re.compile(
    r"<(?:noreply@anthropic\.com|antigravity@google\.com|"
    r"[^>]*\[bot\]@users\.noreply\.github\.com)>",
    re.IGNORECASE,
)

# The `Agent:model` form the Linux kernel and OpenSSL ask for, e.g. Claude:claude-opus-5-5.
AGENT_MODEL_PAIR = re.compile(r"^[A-Za-z][\w .-]*:[\w.-]+$")

# Product names no person carries.
PRODUCT_NAME = re.compile(
    r"\b(?:anthropic|copilot|codex|chatgpt|openai|gemini|antigravity|windsurf|codeium|"
    r"aider|cline|roo ?code|tabnine|amazon q|codewhisperer|opencode)\b",
    re.IGNORECASE,
)

# Agent names that are also people's names (Claude Shannon, Devin Jones, Jules Verne).
# They count only alone or followed by a model or product word, never by a surname.
SHARED_NAME = re.compile(
    r"^(?:claude|devin|jules|cursor|junie|goose|amp)"
    r"(?:[ \t]+(?:code|agent|ai|bot|opus|sonnet|haiku|fable|\d[\w.]*))*$",
    re.IGNORECASE,
)

def names_an_agent(identity: str) -> bool:
    name_part = identity.split("<", 1)[0].strip()
    return bool(
        AGENT_EMAIL.search(identity)
        or AGENT_MODEL_PAIR.match(name_part)
        or PRODUCT_NAME.search(name_part)
        or SHARED_NAME.match(name_part)
    )
```

Telling an agent from a person is the hard part. Claude, Devin, and Jules are agent names and also people's names, so a plain list of names would strip Claude Shannon from the record. `Claude`, `Claude Code`, and `Claude Opus 5` count as agents; `Claude Shannon` doesn't. A real co-author such as `Co-Authored-By: Jane Doe <jane@google.com>` passes untouched: it's a legitimate record.

The module also reads only what git reads as trailers: the message's last paragraph, and only when every line in it is a trailer. A body line that quotes `Co-authored-by: Copilot` while explaining a change stays where it is, and so do git's `#` comment lines:

```python
# agent_trailers.py (excerpt)

def _rewrite_trailer_block(message: str, rewrite: Callable[[str], Optional[str]]) -> str:
    lines = message.split("\n")
    block = _trailer_block(lines)
    if block is None:
        return message
    start, end = block
    kept = [new for new in map(rewrite, lines[start:end]) if new is not None]
    before = lines[:start]
    if not kept:
        before = _without_trailing_blanks(before)
    return "\n".join(before + kept + lines[end:])
```

## Total Ban: Remove All Attributions

`commit-msg-remove` deletes every `Co-Authored-By`, `Assisted-by`, and `AI-Assisted-by` line that names an agent:

```python
# agent_trailers.py (excerpt)

def remove_agent_trailers(message: str) -> str:
    """The message without any Co-Authored-By or Assisted-by trailer naming an agent."""
    return _rewrite_trailer_block(message, _drop_if_agent)

def _drop_if_agent(line: str) -> Optional[str]:
    trailer = ATTRIBUTION_TRAILER.match(line)
    if trailer and names_an_agent(trailer["identity"]):
        return None
    return line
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

## Enforcement (Consistency): Specific Text for All Attributions

`commit-msg-assisted-by` keeps the attribution and changes its meaning. An agent's `Co-Authored-By` becomes `Assisted-by`, the convention Fedora, OpenSSL, and the Linux kernel recommend, and the identity the agent wrote is kept as it was:[^assisted]

```python
# agent_trailers.py (excerpt)

def agent_co_authors_to_assisted_by(message: str) -> str:
    """The message with each agent's Co-Authored-By rewritten as Assisted-by, same identity."""
    return _rewrite_trailer_block(message, _assisted_by_if_agent_co_author)

def _assisted_by_if_agent_co_author(line: str) -> str:
    trailer = ATTRIBUTION_TRAILER.match(line)
    is_co_author = trailer and trailer["key"].lower() == "co-authored-by"
    if is_co_author and names_an_agent(trailer["identity"]):
        return f"Assisted-by: {trailer['identity']}"
    return line
```

The hook file matches the ban's, calling `agent_co_authors_to_assisted_by` instead. The same message from above is committed as:

```
Test commit

Assisted-by: Copilot <copilot@github.com>
Co-Authored-By: Jane Doe <jane@example.com>
```

This normalizes agent-assist attributions, though it doesn't enforce them. A commit with no agent trailer at all passes unchanged, because the hook has no way to know whether an agent was involved in the production of the code change.

## Install and Test

Copy `agent_trailers.py` and one of the two hooks into `.git/hooks/`, rename the hook to `commit-msg`, and make it executable. For every repo on a machine, put them in one folder and point `git config --global core.hooksPath` at it.

The full files and their tests are at [github.com/pjfitzgibbons/ms-security-docs](https://github.com/pjfitzgibbons/ms-security-docs/tree/cacm-viewpoint-v1/blog/assets/w1/commit-msg). The suite is standard-library `unittest`, one command, no installs:

```
python3 test_agent_trailers.py
```

Thirteen tests: which identities name an agent and which are human (Claude Shannon and Jules Verne included), that quoted trailers in the body and git's comment lines are left alone, each action on its own, and both hooks run the way git runs them, with a message file in and the rewritten file out.

## Why Claude Settings or CLAUDE.md Instructions Aren't Quite Good Enough

Claude Code has an `attribution` setting. `"attribution": false` turns off the commit trailer, the pull request text, and the session link; `attribution.commit` can carry your own text, such as an `Assisted-by` line.[^docs] A `CLAUDE.md` rule about attribution now takes precedence over that setting. Both change what the model is told. Neither checks what the model writes, because model output is probabilistic: an instruction raises the probability of the behaviour, yet cannot set P=1. The setting is still worth having; it means the hook rarely has anything to do.

The `commit-msg` hook is the check, and it covers every agent, not only Claude. While testing it, the test commit itself was refused: this repo also runs a Claude Code `PreToolUse` hook that blocks Claude attribution before the commit command runs. A `PreToolUse` hook stops the command inside Claude Code; the `commit-msg` hook fixes the message for everyone else.[^pretooluse]

## There Are Edge Cases

- The agent list is a list. A new agent name passes until someone adds it.
- `git commit --no-verify` skips the hook. Commits made on GitHub itself, such as web edits and squash merges, never run a local hook. A server-side check closes that gap: a CI job on pull requests, or a ruleset that rejects a commit-message pattern where your GitHub plan offers one.[^rulesets]
- `Assisted-by` carries whatever identity the agent wrote. The hook doesn't add a model version the agent left out.

[^githooks]: Git documentation: [githooks, commit-msg](https://git-scm.com/docs/githooks#_commit_msg).

[^assisted]: [Fedora's AI-Assisted Contributions Policy](https://docs.fedoraproject.org/ca/council/policy/ai-contribution-policy/), [OpenSSL's AI policy](https://openssl-library.org/policies/general/ai-policy/), and the Linux kernel's [rules for AI coding assistants](https://docs.kernel.org/process/coding-assistants.html). Apache's draft guidance reserves `Co-authored-by:` for humans: [rai.apache.org](https://rai.apache.org/authored-by-tags.html).

[^docs]: Claude Code documentation: the [`attribution` setting](https://code.claude.com/docs/en/settings-reference#attribution), where `false` requires v2.1.281 or later and the older `includeCoAuthoredBy` key is listed as deprecated.

[^pretooluse]: The `PreToolUse` hook, its test suite, and a notebook that runs both: [gist](https://gist.github.com/pjfitzgibbons/d391cbad417897d95afba7bae7cd906a). Claude Code documentation: [hooks](https://code.claude.com/docs/en/hooks).

[^rulesets]: GitHub documentation: [creating rulesets for a repository](https://docs.github.com/en/enterprise-cloud@latest/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository).
