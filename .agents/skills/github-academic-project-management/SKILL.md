---
name: github-academic-project-management
description: GitHub project management for academic healthcare portal — covers repository setup, branching strategy, pull requests, code reviews, GitHub Actions CI/CD, releases, and project boards.
license: MIT
metadata:
  version: "1.0.0"
  custom: true
  source: project-custom
---

# GitHub Academic Project Management

## Purpose
Manage the Community Healthcare Portal project on GitHub using professional practices suitable for an academic project. Covers repository setup, branching strategy, pull requests, code reviews, GitHub Actions CI/CD, releases, tags, and project tracking.

## Activation Instructions
Activate when initializing the GitHub repo, creating branches, opening pull requests, configuring CI/CD, or managing releases. Trigger terms: "github", "pull request", "branch", "ci/cd", "github actions", "release", "tag", "project board", "code review".

## Technical Standards
- Repository: public/private GitHub repo with README, LICENSE (MIT), .gitignore (Python/Django), CONTRIBUTING.md
- Branching: main (protected), feature branches (`feature/...`), bugfix branches (`fix/...`), release branches
- Pull requests: required reviews, status checks pass, no self-merge on main
- CI/CD: GitHub Actions workflows (test on push/PR, lint, security audit, build Docker image)
- Versioning: semantic versioning (SemVer), Git tags for releases
- Issues: bug reports, feature requests, tasks with labels and milestones
- Project board: Kanban (To Do, In Progress, Review, Done) linked to milestones
- Secrets: GitHub repository secrets for DB URI, API keys (never in code)

## Development Workflow
1. Activate skill and initialize repository with standard academic structure
2. Create feature branch from main for each unit of work
3. Implement feature with tests; commit with conventional commit messages
4. Open pull request against main; request review from integration agent
5. CI runs tests/lint/security on PR; fix failures before merge
6. Reviewer approves; merge via squash or merge commit; delete feature branch
7. Tag releases with SemVer; create GitHub release with changelog
8. Track progress on project board linked to milestones
9. Archive completed milestones; review retrospectives

## Quality Requirements
- main branch protected (require PR review, status checks, no force push)
- Every feature has an associated issue and branch
- CI passes on every PR (tests, lint, security scan)
- No secrets in commit history (check with gitleaks / secret scanning)
- Conventional commit messages (feat:, fix:, docs:, chore:)
- Release tags follow SemVer
- Project board reflects current state of work

## Relevant Tools
- git-workflow-and-versioning skill
- ci-cd-and-automation skill
- code-review-and-quality skill
- test-master skill
- security-reviewer skill
- shipping-and-launch skill
- documentation-and-adrs skill

## Completion Criteria
- Repository initialized with README, LICENSE, .gitignore, CONTRIBUTING.md
- Branch protection rules enabled on main
- GitHub Actions CI workflow running tests on push/PR
- At least one pull request reviewed and merged
- Project board with To Do/In Progress/Review/Done columns
- Release tags and changelog for v1.0.0
- Secrets configured in GitHub repository settings
