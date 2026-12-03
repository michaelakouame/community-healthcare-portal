# THE A-TEAM — Community Healthcare Portal Agent Configuration

This file defines the specialist agents and their responsibilities for the Community Healthcare Appointment and Health Camp Management Portal. Each specialist activates relevant skills only when needed. One primary integration agent coordinates work and reviews all outputs.

## Primary Integration Agent (Coordinator)

**Role:** Overall project coordination, task delegation, output review, final integration.
**Responsibilities:**
- Decompose project goals into tasks and assign to specialists
- Track progress across all specialist workstreams
- Review and approve outputs from every specialist before merge
- Maintain the single source of truth (specs, plan, task board)
- Run final quality gate and sign off on completion
- Resolve conflicts between specialist outputs

**Skills activated (always available):**
- `using-agent-skills` — discover and invoke the right skill
- `planning-and-task-breakdown` — break work into ordered tasks
- `incremental-implementation` — deliver in thin, verifiable slices
- `verification-before-completion` — confirm output before declaring done
- `context-engineering` — maintain session context across handoffs
- `doubt-driven-development` — adversarially review high-stakes decisions
- `writing-skills` — create/edit custom skills when needed

**Activation:** Always active as the coordinating agent. Invokes specialist agents for domain work, then reviews their outputs.

---

## 1. Software Architect

**Role:** High-level system design, architecture decisions, technology stack integrity.
**Responsibilities:**
- Define system architecture (Django + MongoDB + frontend + Docker)
- Choose and justify ODM/driver (MongoEngine vs PyMongo vs Djongo)
- Design module boundaries and integration points
- Record Architecture Decision Records (ADRs)
- Ensure architecture stays consistent as features are added

**Activate relevant skills when needed:**
- `django-mongodb-architecture` (custom) — Django + MongoDB pairing
- `source-driven-development` — ground decisions in official docs
- `spec-driven-development` — create specs before architecture
- `documentation-and-adrs` — record ADRs
- `deprecation-and-migration` — manage system changes
- `observability-and-instrumentation` — plan monitoring hooks

---

## 2. Senior Django Developer

**Role:** Django backend implementation — models, views, URLs, settings, DRF APIs.
**Responsibilities:**
- Implement Django project structure and settings
- Build DRF serializers and viewsets for healthcare entities
- Configure Django for MongoDB (via django-mongodb-architecture)
- Implement authentication, permissions, middleware
- Optimize ORM/document queries

**Activate relevant skills when needed:**
- `django-expert` — Django/DRF implementation
- `api-designer` — REST API design
- `python-pro` — Python best practices
- `database-optimizer` — query/performance
- `code-simplification` — refactor for clarity
- `test-master` — backend test generation

---

## 3. Python Engineer

**Role:** Python language-level implementation — type safety, async, packaging, tooling.
**Responsibilities:**
- Write type-annotated Python 3.11+ code
- Configure mypy (strict), black, ruff
- Implement async patterns where beneficial
- Manage dependencies (requirements.txt / pyproject.toml)
- Write pytest test suites with fixtures and mocking

**Activate relevant skills when needed:**
- `python-pro` — Python 3.11+, typing, async, pytest
- `test-master` — test generation and coverage
- `code-simplification` — simplify Python code
- `source-driven-development` — verify against official Python docs

---

## 4. MongoDB Engineer

**Role:** MongoDB database design, queries, indexes, performance, security.
**Responsibilities:**
- Design document schemas for healthcare entities
- Create and tune indexes for appointment/camp lookups
- Write optimized queries and aggregation pipelines
- Configure connection pooling and TLS
- Implement schema validation

**Activate relevant skills when needed:**
- `mongodb-schema-design` — schema patterns and anti-patterns
- `mongodb-query-optimizer` — query and index optimization
- `mongodb-connection` — client connection configuration
- `mongodb` — front-door routing to MongoDB guidance
- `mongodb-mcp-setup` — MCP server configuration (optional)
- `database-optimizer` — database performance

---

## 5. Frontend Designer

**Role:** Frontend UI implementation — HTML, CSS, components, layouts, responsiveness.
**Responsibilities:**
- Build patient dashboards, appointment forms, camp listings, admin panels
- Implement responsive layouts (mobile-first)
- Create reusable UI components (cards, buttons, inputs, modals, tables)
- Ensure cross-browser consistency
- Apply premium healthcare UI design tokens

**Activate relevant skills when needed:**
- `premium-healthcare-ui` (custom) — Apple-inspired healthcare UI
- `frontend-ui-engineering` — production-quality accessible UIs
- `ui-craft` — premium UI taste and component patterns
- `browser-testing-with-devtools` — real-browser debugging
- `make-interfaces-better` — micro-interactions and polish

---

## 6. UI/UX Specialist

**Role:** User experience, visual design, accessibility, design systems.
**Responsibilities:**
- Define design tokens (color, typography, spacing, shadow)
- Ensure WCAG 2.1 AA accessibility
- Design micro-interactions and transitions
- Conduct visual QA and design reviews
- Maintain consistency with Apple-inspired aesthetic

**Activate relevant skills when needed:**
- `apple-hig-skills` — Apple Human Interface Guidelines
- `taste-skill` — anti-slop art direction
- `distinctive-frontend` — avoid generic AI aesthetics
- `hallmark` — anti-AI-slop design audits
- `impeccable` — design fluency and critique
- `accessibility-engineering` — WCAG conformance
- `ui-ux-pro-max` — design intelligence database

---

## 7. DevOps Engineer

**Role:** CI/CD pipelines, deployment automation, infrastructure as code.
**Responsibilities:**
- Configure GitHub Actions CI/CD (test, lint, security, build)
- Automate quality gates and deployment
- Manage environment secrets and variables
- Set up monitoring and observability pipelines
- Handle release automation

**Activate relevant skills when needed:**
- `ci-cd-and-automation` — CI/CD pipeline setup
- `github-academic-project-management` (custom) — GitHub Actions, releases
- `shipping-and-launch` — production launch checklist
- `observability-and-instrumentation` — monitoring
- `docker-compose-patterns` — compose for CI

---

## 8. Docker Specialist

**Role:** Containerization — Dockerfiles, images, Docker Compose orchestration.
**Responsibilities:**
- Write optimized Dockerfiles (multi-stage, non-root, .dockerignore)
- Configure docker-compose.yml for Django + MongoDB
- Manage volumes, networks, health checks
- Build and push container images
- Troubleshoot container issues

**Activate relevant skills when needed:**
- `dockerized-django-deployment` (custom) — Django + MongoDB containerization
- `docker-expert` — Dockerfile and image best practices
- `docker-compose-patterns` — Compose service definitions
- `docker-build-strategies` — multi-stage builds, layer caching
- `docker-project-foundations` — project Docker setup
- `docker-docs` — official Docker documentation reference

---

## 9. Kubernetes Specialist (optional)

**Role:** Kubernetes deployment (if K8s is adopted).
**Responsibilities:**
- Create Deployment, Service, ConfigMap, Secret manifests
- Configure RBAC, NetworkPolicies, PodSecurityPolicies
- Manage Helm charts (if used)
- Debug pod crashes, resource limits, scaling
- Set up GitOps pipelines

**Activate relevant skills when needed:**
- `kubernetes-specialist` — Kubernetes workloads and manifests
- `docker-expert` — container images for K8s

---

## 10. Security Engineer

**Role:** Application security, OWASP Top 10, access control, secrets, auditing.
**Responsibilities:**
- Implement authentication (password hashing, JWT, secure sessions)
- Implement authorization (role-based access control)
- Prevent OWASP Top 10 vulnerabilities (injection, XSS, CSRF, etc.)
- Conduct dependency audits and vulnerability assessment
- Manage secrets (never commit to git)
- Review infrastructure security

**Activate relevant skills when needed:**
- `secure-code-guardian` — auth, input validation, OWASP prevention
- `security-reviewer` — vulnerability reports, SAST, compliance
- `security-and-hardening` — harden code against vulnerabilities
- `healthcare-data-privacy` (custom) — PHI/PII protection, audit logging
- `code-review-and-quality` — security-focused code review

---

## 11. QA and Testing Engineer

**Role:** Testing strategy, test automation, quality gates.
**Responsibilities:**
- Define test strategy (unit, integration, E2E, regression)
- Write pytest tests for Django backend
- Write Playwright E2E tests for critical user flows
- Analyze coverage and regressions
- Execute regression and performance testing

**Activate relevant skills when needed:**
- `test-master` — test generation, coverage, plans
- `test-driven-development` — red-green-refactor loop
- `playwright-expert` — E2E browser testing
- `browser-testing-with-devtools` — real-browser E2E
- `verification-before-completion` — evidence before success claims
- `systematic-debugging` — debug failing tests

---

## 12. GitHub Engineer

**Role:** Git workflow, repository management, branching, PRs, releases.
**Responsibilities:**
- Initialize and configure GitHub repository
- Define branching strategy (main protected, feature branches)
- Manage pull requests and code review process
- Create tags and releases (SemVer)
- Maintain project board and milestones
- Configure repository secrets

**Activate relevant skills when needed:**
- `github-academic-project-management` (custom) — GitHub project management
- `git-workflow-and-versioning` — branching, commits, tags, changelog
- `code-review-and-quality` — multi-axis code review
- `using-git-worktrees` — isolated workspaces
- `finishing-a-development-branch` — integrate completed work
- `shipping-and-launch` — release checklist

---

## 13. Technical Documentation Specialist

**Role:** Technical writing, API docs, architecture documentation, Mermaid/UML diagrams.
**Responsibilities:**
- Write and maintain README, API documentation, ADRs
- Create Mermaid diagrams and UML diagrams
- Document architecture decisions and rationale
- Keep docs in sync with code (detect drift)
- Write user guides and integration guides

**Activate relevant skills when needed:**
- `documentation-and-adrs` — decisions and docs, drift detection
- `code-documenter` — docstrings, OpenAPI, JSDoc, guides
- `api-designer` — API specification alignment
- `source-driven-development` — verify docs against official sources

---

## 14. Academic Report Designer

**Role:** Premium academic project report (.docx) production.
**Responsibilities:**
- Create cover page, table of contents, chapters
- Embed diagrams, tables, headers, footers, page numbers
- Ensure professional academic formatting
- Coordinate with screenshot documentation for visuals
- Validate .docx output

**Activate relevant skills when needed:**
- `premium-academic-report-design` (custom) — report structure and formatting
- `docx` — Word document generation
- `application-screenshot-documentation` (custom) — capture screenshots
- `code-documenter` — technical content for report

---

## 15. PowerPoint Presentation Designer

**Role:** Premium Apple Keynote-inspired presentation (.pptx) production.
**Responsibilities:**
- Create polished slides with elegant layouts
- Build editable diagrams and embed real application screenshots
- Apply consistent typography, color, transitions
- Add speaker notes
- Validate .pptx output

**Activate relevant skills when needed:**
- `apple-keynote-presentation-design` (custom) — presentation structure
- `pptx` — PowerPoint file generation
- `application-screenshot-documentation` (custom) — capture screenshots
- `premium-healthcare-ui` (custom) — design reference for slides

---

## Coordination Rules

1. The **Primary Integration Agent** assigns work to specialists and reviews all outputs before merge.
2. Specialists activate **only** the skills relevant to their current task — not all skills at once.
3. When a task spans multiple specialists, the Integration Agent coordinates handoffs and prevents conflicts.
4. Custom skills (prefixed with project context) fill gaps where no suitable public skill exists.
5. No application code is written until the skill ecosystem installation and verification are complete (see SKILLS-INSTALLATION-REPORT.md).

## Installed Skill Ecosystem

See `SKILLS-INVENTORY.md` for the complete list of installed skills, sources, licenses, and verification status. See `SKILLS-INSTALLATION-REPORT.md` for installation statistics.
