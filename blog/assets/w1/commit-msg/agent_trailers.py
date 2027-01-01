"""Find and rewrite AI-agent attribution trailers in a git commit message.

Shared by the two commit-msg hooks beside this file:
  commit-msg-remove       deletes every agent trailer
  commit-msg-assisted-by  turns an agent's Co-Authored-By into Assisted-by
A trailer naming a human is never touched, and neither is any line outside the
message's trailer block.
"""
import re
from typing import Callable, Optional

ATTRIBUTION_TRAILER = re.compile(
    r"^(?P<key>co-authored-by|ai-assisted-by|assisted-by)[ \t]*:[ \t]*(?P<identity>.*?)[ \t]*$",
    re.IGNORECASE,
)
ANY_TRAILER = re.compile(r"^[A-Za-z0-9-]+[ \t]*:[ \t]*\S")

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


def remove_agent_trailers(message: str) -> str:
    """The message without any Co-Authored-By or Assisted-by trailer naming an agent."""
    return _rewrite_trailer_block(message, _drop_if_agent)


def agent_co_authors_to_assisted_by(message: str) -> str:
    """The message with each agent's Co-Authored-By rewritten as Assisted-by, same identity."""
    return _rewrite_trailer_block(message, _assisted_by_if_agent_co_author)


def names_an_agent(identity: str) -> bool:
    name_part = identity.split("<", 1)[0].strip()
    return bool(
        AGENT_EMAIL.search(identity)
        or AGENT_MODEL_PAIR.match(name_part)
        or PRODUCT_NAME.search(name_part)
        or SHARED_NAME.match(name_part)
    )


def _drop_if_agent(line: str) -> Optional[str]:
    trailer = ATTRIBUTION_TRAILER.match(line)
    if trailer and names_an_agent(trailer["identity"]):
        return None
    return line


def _assisted_by_if_agent_co_author(line: str) -> str:
    trailer = ATTRIBUTION_TRAILER.match(line)
    is_co_author = trailer and trailer["key"].lower() == "co-authored-by"
    if is_co_author and names_an_agent(trailer["identity"]):
        return f"Assisted-by: {trailer['identity']}"
    return line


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


def _trailer_block(lines: list) -> Optional[tuple]:
    """(start, end) of the last paragraph when every line in it is a trailer, as git reads trailers.

    shortcut: git also accepts a block that is only 25% trailers when one is git-generated
    (Signed-off-by, cherry-picked-from); stricter here, so such a block is left untouched.
    """
    end = len(lines)
    while end > 0 and _is_blank_or_comment(lines[end - 1]):
        end -= 1
    start = end
    while start > 0 and not _is_blank_or_comment(lines[start - 1]):
        start -= 1
    paragraph = lines[start:end]
    is_body_only = start == 0
    if not paragraph or is_body_only or not all(ANY_TRAILER.match(line) for line in paragraph):
        return None
    return start, end


def _is_blank_or_comment(line: str) -> bool:
    return line.strip() == "" or line.startswith("#")


def _without_trailing_blanks(lines: list) -> list:
    while lines and lines[-1].strip() == "":
        lines = lines[:-1]
    return lines
