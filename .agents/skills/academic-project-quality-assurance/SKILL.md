---
name: academic-project-quality-assurance
description: Quality assurance for the academic healthcare portal project — covers test coverage, code review, accessibility audit, security review, performance check, and final quality gate before submission.
license: MIT
metadata:
  version: "1.0.0"
  custom: true
  source: project-custom
---

# Academic Project Quality Assurance

## Purpose
Run a comprehensive quality assurance gate for the Community Healthcare Portal academic project before submission. Covers test coverage, code review, accessibility audit, security review, performance check, documentation completeness, and final verification.

## Activation Instructions
Activate before declaring the project complete or before submission. Trigger terms: "qa", "quality assurance", "quality gate", "final review", "test coverage", "accessibility audit", "security review", "pre-submission", "verification".

## Technical Standards
- Testing: pytest (Django unit/integration), Playwright (E2E), target coverage ≥ 80%
- Code review: every file reviewed via pull request; no self-merge on main
- Accessibility: WCAG 2.1 AA audit on all patient-facing pages (axe-core / devtools)
- Security: OWASP Top 10 review, dependency audit, secrets scan, input validation check
- Performance: page load times, query optimization, Core Web Vitals check
- Documentation: README, API docs, ADRs, report (.docx), presentation (.pptx) all present
- Deployment: Docker Compose builds and runs full stack
- Version control: clean main branch, tagged release, changelog

## Development Workflow
1. Activate skill and run full test suite (pytest + Playwright); confirm all pass
2. Check test coverage report; add tests where below threshold
3. Run code review on all open/merged pull requests; resolve comments
4. Run accessibility audit; fix WCAG 2.1 AA violations
5. Run security review (OWASP, dependency audit, secrets scan); remediate findings
6. Check performance (page load, slow queries); optimize as needed
7. Verify documentation completeness (README, ADRs, report, presentation)
8. Verify Docker Compose deployment works end-to-end
9. Tag final release, update changelog, confirm main branch clean
10. Sign off quality gate with integration agent

## Quality Requirements
- All backend + frontend tests pass
- Test coverage ≥ 80% on critical paths (appointments, camps, auth)
- No critical or high severity security findings
- Accessibility audit passes WCAG 2.1 AA
- Page loads under 3 seconds on key routes
- Documentation complete and professionally formatted
- Docker Compose `up` and `down` work cleanly
- Release tagged with changelog

## Relevant Tools
- test-master skill
- code-review-and-quality skill
- accessibility-engineering skill
- security-reviewer skill
- performance-optimization skill
- documentation-and-adrs skill
- verification-before-completion skill
- docker-compose-patterns skill
- shipping-and-launch skill

## Completion Criteria
- Full test suite green with adequate coverage
- Code review completed on all changes
- Accessibility and security reviews passed
- Performance acceptable on key routes
- All documentation present and formatted
- Deployment verified via Docker Compose
- Final release tagged and changelog updated
- Quality gate signed off by integration agent
