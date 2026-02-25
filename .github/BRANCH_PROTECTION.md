# Branch Protection Rollout

This runbook defines the minimum branch protection/ruleset configuration for early OSS governance.

## Target Branches

- `main` (required)
- Optionally apply the same rule set to release branches.

## Required Settings

1. Require pull requests before merging.
2. Require at least 1 approval.
3. Require review from Code Owners.
4. Require required status checks to pass.

Recommended required checks:

- CI workflow status (continuous integration)
- Any additional test or security workflows enabled for the repository

## CODEOWNERS Integration

- Ensure `.github/CODEOWNERS` exists and includes:
  - `* @taso-ventures/oss-maintainers`

## Notes

- This repository uses a hybrid rollout:
  - Governance files are committed first.
  - Admins enforce settings in GitHub branch protection/rulesets immediately after merge.
