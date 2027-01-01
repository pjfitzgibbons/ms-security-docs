# ADR 0004 — GitHub repository configuration

**Status:** proposed 2026-12-28

## Context

The project's repos are public on GitHub under `pjfitzgibbons`: the umbrella `ms-security`, this
docs repo, `contoso-base-infra`, and one repo per app. Until now each was left on GitHub's defaults:
no branch protection, every merge method allowed, issues enabled. Nothing stopped a direct push or a
force-push to `main`.

In a regulated context the change record is a control (workspace `CLAUDE.md`, *Hard rules*). Every
change to `main` should therefore be a reviewable unit with its author on it. The configuration has
to be one standard applied the same way to every repo, including repos created later.

## Decision

Every repo gets the configuration below. `tools/github/configure-repos.sh` applies it. The script is
idempotent, so after a change to this ADR it is re-run against every repo.

| Setting | Value | Why |
|---|---|---|
| Branches | `main` only; no `develop` | One author and no second environment, so a promotion branch adds a step that guards nothing. Act tags in the umbrella repo mark releases |
| Default branch | `main` | GitHub's default; the script fails if a repo differs |
| Ruleset `main` on the default branch | Pull request required; force-push blocked; deletion blocked; no bypass | Every change to `main` arrives as a PR, and history cannot be rewritten |
| Required approvals | 0 | GitHub does not let an author approve their own PR. With one author, a required approval would block every merge |
| Review threads | Must be resolved before merge | A review comment cannot be merged past unanswered |
| Linear history | Not required | Branches take `main` in as a merge commit (the `rebase-main` workflow), which a linear-history rule would reject |
| Merge method | Squash only. The commit title is the PR title and the commit body is the PR body | One commit on `main` per PR, carrying the description the PR was reviewed under |
| Branch on merge | Deleted | Merged branches do not pile up |
| Issues, Projects | Disabled | Tracking is Jira `MSS` (ADR 0003). An open Issues tab invites reports into a tracker nobody reads |
| Secret scanning, push protection | Enabled | Backs the *never commit secrets* hard rule: GitHub rejects a push that contains a known secret format |
| Topic `contoso-health-partners` | Added, keeping existing topics | Discovery across repos (`PLAN.md`, *Repo naming*) |

## Alternatives considered

- **`develop` + `main` (git-flow).** It earns its keep with a release cadence and an environment per
  branch. This project has neither.
- **A required approval with an admin bypass.** The bypass would be used on every PR, so the rule
  would record nothing.

## Consequences

- No one pushes to `main`, Peter included. Each umbrella submodule bump is a PR.
- A new repo receives its first commit by direct push *before* the script runs. After that, `main`
  accepts only PRs.
- Issues already open on GitHub are hidden, not deleted. Re-enabling Issues brings them back.

## Not decided here

- Required status checks. No repo has CI yet. They get added to the ruleset when the first workflow
  exists.
- Signed commits.
