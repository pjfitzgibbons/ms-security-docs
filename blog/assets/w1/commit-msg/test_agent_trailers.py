"""Tests for agent_trailers.py and both commit-msg hooks. Run: python3 test_agent_trailers.py"""
import subprocess
import tempfile
import unittest
from pathlib import Path

from agent_trailers import agent_co_authors_to_assisted_by, names_an_agent, remove_agent_trailers

HERE = Path(__file__).resolve().parent

HUMAN = "Co-Authored-By: Jane Doe <jane@google.com>"
SUBJECT = "Add retry to the upload client\n\nRetries twice on a 503.\n\n"


class NamesAnAgent(unittest.TestCase):
    def test_agents(self):
        for identity in [
            "Claude Opus 5 <noreply@anthropic.com>",
            "Claude:claude-opus-5-5",
            "Copilot <copilot@github.com>",
            "Google Antigravity",
            "Antigravity <antigravity@google.com>",
            "OpenAI Codex <codex@openai.com>",
            "Cursor Agent <cursoragent@cursor.com>",
            "Claude",
            "Claude Code",
            "Devin AI",
            "AI <noreply@anthropic.com>",
            "dependabot <49699333+dependabot[bot]@users.noreply.github.com>",
        ]:
            with self.subTest(identity=identity):
                self.assertTrue(names_an_agent(identity))

    def test_humans(self):
        for identity in [
            "Jane Doe <jane@google.com>",
            "Sam Altmann <sam@openai.com>",
            "Claudette Smith <claudette@example.com>",
            "Ampere Jones <ampere@example.com>",
            "Claude Shannon <claude@example.com>",
            "Devin Jones <devin@example.com>",
            "Jules Verne <jules@example.com>",
        ]:
            with self.subTest(identity=identity):
                self.assertFalse(names_an_agent(identity))


class RemoveAgentTrailers(unittest.TestCase):
    def test_removes_every_agent_trailer_and_keeps_the_human(self):
        message = (
            SUBJECT
            + "Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>\n"
            + "assisted-by: Copilot\n"
            + HUMAN + "\n"
        )
        self.assertEqual(remove_agent_trailers(message), SUBJECT + HUMAN + "\n")

    def test_removes_the_trailer_paragraph_when_only_agents(self):
        message = SUBJECT + "Co-Authored-By: Claude <noreply@anthropic.com>\nAI-Assisted-by: Gemini\n"
        self.assertEqual(remove_agent_trailers(message), "Add retry to the upload client\n\nRetries twice on a 503.\n")

    def test_leaves_a_message_without_trailers_alone(self):
        self.assertEqual(remove_agent_trailers("Fix typo\n"), "Fix typo\n")

    def test_a_quoted_trailer_in_the_body_is_not_a_trailer(self):
        message = "Document the Copilot default\n\nVS Code added this line:\nCo-authored-by: Copilot\nto every commit.\n"
        self.assertEqual(remove_agent_trailers(message), message)

    def test_subject_alone_is_not_a_trailer_block(self):
        message = "Co-authored-by: Copilot\n"
        self.assertEqual(remove_agent_trailers(message), message)

    def test_keeps_git_comment_lines(self):
        message = SUBJECT + "Co-Authored-By: Claude <noreply@anthropic.com>\n\n# Please enter the commit message.\n"
        self.assertEqual(
            remove_agent_trailers(message),
            "Add retry to the upload client\n\nRetries twice on a 503.\n\n# Please enter the commit message.\n",
        )

    def test_body_that_mentions_claude_is_not_a_trailer(self):
        message = "Explain why Claude Co-Authored-By lines are refused\n"
        self.assertEqual(remove_agent_trailers(message), message)


class AgentCoAuthorsToAssistedBy(unittest.TestCase):
    def test_rewrites_the_key_and_keeps_the_identity(self):
        message = SUBJECT + "Co-authored-by: Claude Opus 5 <noreply@anthropic.com>\n"
        self.assertEqual(
            agent_co_authors_to_assisted_by(message),
            SUBJECT + "Assisted-by: Claude Opus 5 <noreply@anthropic.com>\n",
        )

    def test_leaves_human_co_authors_and_existing_assisted_by(self):
        message = SUBJECT + HUMAN + "\nAssisted-by: Claude:claude-opus-5-5\n"
        self.assertEqual(agent_co_authors_to_assisted_by(message), message)


class HooksAsGitRunsThem(unittest.TestCase):
    def run_hook(self, hook: str, message: str) -> str:
        with tempfile.NamedTemporaryFile("w+", suffix=".txt", delete=False) as file:
            file.write(message)
        subprocess.run(["python3", str(HERE / hook), file.name], check=True)
        return Path(file.name).read_text()

    def test_remove_hook(self):
        message = SUBJECT + "Co-Authored-By: Claude <noreply@anthropic.com>\n" + HUMAN + "\n"
        self.assertEqual(self.run_hook("commit-msg-remove", message), SUBJECT + HUMAN + "\n")

    def test_assisted_by_hook(self):
        message = SUBJECT + "Co-Authored-By: Copilot <copilot@github.com>\n"
        self.assertEqual(
            self.run_hook("commit-msg-assisted-by", message),
            SUBJECT + "Assisted-by: Copilot <copilot@github.com>\n",
        )


if __name__ == "__main__":
    unittest.main()
