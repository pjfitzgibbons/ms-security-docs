#!/usr/bin/env bash
# Apply ADR 0004 (docs/adr/0004-github-repo-configuration.md) to the project's GitHub repos.
# Idempotent: every call sets state to the decided value, so re-run it after changing the ADR.
#
# usage: configure-repos.sh [--dry-run] [repo ...]
#   repo       name under pjfitzgibbons; default: every repo in PROJECT_REPOS
#   --dry-run  print each write instead of sending it
set -euo pipefail

OWNER=pjfitzgibbons
PROJECT_REPOS=(ms-security ms-security-docs contoso-base-infra contoso-patient-directory
  contoso-referral-intake contoso-caretasks)
TOPIC=contoso-health-partners
RULESET_NAME=main

REPO_SETTINGS='{
  "allow_squash_merge": true,
  "allow_merge_commit": false,
  "allow_rebase_merge": false,
  "squash_merge_commit_title": "PR_TITLE",
  "squash_merge_commit_message": "PR_BODY",
  "delete_branch_on_merge": true,
  "has_issues": false,
  "has_projects": false,
  "security_and_analysis": {
    "secret_scanning": {"status": "enabled"},
    "secret_scanning_push_protection": {"status": "enabled"}
  }
}'

RULESET='{
  "name": "'"$RULESET_NAME"'",
  "target": "branch",
  "enforcement": "active",
  "bypass_actors": [],
  "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
  "rules": [
    {"type": "deletion"},
    {"type": "non_fast_forward"},
    {"type": "pull_request", "parameters": {
      "required_approving_review_count": 0,
      "dismiss_stale_reviews_on_push": false,
      "require_code_owner_review": false,
      "require_last_push_approval": false,
      "required_review_thread_resolution": true
    }}
  ]
}'

dry_run=false

main() {
  if [[ "${1:-}" == --dry-run ]]; then dry_run=true; shift; fi
  local repos=("$@")
  [[ ${#repos[@]} -gt 0 ]] || repos=("${PROJECT_REPOS[@]}")

  for repo in "${repos[@]}"; do
    configure_repo "$OWNER/$repo"
  done
}

configure_repo() {
  local repo=$1
  if ! gh api "repos/$repo" --silent 2>/dev/null; then
    echo "skip $repo: not on GitHub yet"
    return
  fi
  echo "== $repo"
  require_default_branch_main "$repo"
  write PATCH "repos/$repo" "$REPO_SETTINGS"
  write PUT "repos/$repo/topics" "$(topics_with_project_topic "$repo")"
  upsert_ruleset "$repo"
}

require_default_branch_main() {
  local branch
  branch=$(gh api "repos/$1" --jq .default_branch)
  if [[ "$branch" != main ]]; then
    echo "error: $1 default branch is '$branch', ADR 0004 requires 'main'" >&2
    exit 1
  fi
}

# Topics are replaced wholesale by the API, so send the existing ones plus ours.
topics_with_project_topic() {
  gh api "repos/$1/topics" --jq "{names: (.names + [\"$TOPIC\"] | unique)}"
}

upsert_ruleset() {
  local repo=$1 id
  id=$(existing_ruleset_id "$repo")
  if [[ -n "$id" ]]; then
    write PUT "repos/$repo/rulesets/$id" "$RULESET"
  else
    write POST "repos/$repo/rulesets" "$RULESET"
  fi
}

existing_ruleset_id() {
  gh api "repos/$1/rulesets" --jq ".[] | select(.name == \"$RULESET_NAME\") | .id"
}

write() {
  local method=$1 path=$2 body=$3
  if $dry_run; then
    echo "  would $method $path"
    return
  fi
  gh api -X "$method" "$path" --input - --silent <<<"$body"
  echo "  $method $path"
}

main "$@"
