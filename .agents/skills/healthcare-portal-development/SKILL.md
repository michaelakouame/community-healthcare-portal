---
name: healthcare-portal-development
description: End-to-end fullstack development guidance for the Community Healthcare Appointment and Health Camp Management Portal — Django backend, MongoDB database, HTML/CSS/JS frontend, Docker deployment.
license: MIT
metadata:
  version: "1.0.0"
  custom: true
  source: project-custom
---

# Healthcare Portal Development

## Purpose
Coordinate end-to-end development of the Community Healthcare Appointment and Health Camp Management Portal. Integrates Django backend, MongoDB database, HTML/CSS/JavaScript frontend, and Docker/Docker Compose deployment into a cohesive fullstack application.

## Activation Instructions
Activate when starting or coordinating fullstack feature work across the portal — spanning backend API, database schema, frontend UI, and deployment config. Trigger terms: "healthcare portal", "fullstack", "django mongodb app", "appointment portal", "end-to-end feature".

## Technical Standards
- Stack: Django 4.x/5.x + Python 3.11+ + MongoDB + HTML/CSS/JS (+ Tailwind CSS)
- API: Django REST Framework for JSON endpoints consumed by frontend
- Templates: Django templates for server-rendered pages where appropriate
- Static files: WhiteNoise or collectstatic for CSS/JS/assets
- Containerization: Dockerfile + docker-compose.yml (Django, MongoDB, optional Redis)
- Environment: .env for secrets (DB URI, SECRET_KEY, DEBUG)
- Version control: Git with feature branches and pull requests
- Testing: pytest + Django TestCase + Playwright E2E

## Development Workflow
1. Activate skill and confirm requirements/spec (spec-driven-development skill)
2. Break work into thin, verifiable slices (incremental-implementation skill)
3. Set up Django project + MongoDB connection (django-mongodb-architecture skill)
4. Implement backend models + DRF API endpoints (django-expert, api-designer skills)
5. Implement frontend pages + components (premium-healthcare-ui skill)
6. Write tests for backend (pytest) and frontend (Playwright)
7. Containerize with Docker/Docker Compose (docker-expert, docker-compose-patterns skills)
8. Run verification before completion (verification-before-completion skill)
9. Code review via pull request (requesting-code-review skill)

## Quality Requirements
- All API endpoints have tests (unit + integration)
- Critical user flows have E2E coverage (booking an appointment, registering for camp)
- Docker Compose spins up full stack with `docker compose up`
- Environment variables documented in .env.example
- Accessibility audit passes on all patient-facing pages
- Security review passes for auth, input validation, OWASP Top 10

## Relevant Tools
- django-expert skill
- python-pro skill
- mongodb-schema-design skill
- mongodb-query-optimizer skill
- premium-healthcare-ui skill
- frontend-ui-engineering skill
- api-designer skill
- test-master skill
- playwright-expert skill
- docker-expert skill
- docker-compose-patterns skill
- secure-code-guardian skill
- git-workflow-and-versioning skill

## Completion Criteria
- Fullstack feature works end-to-end (backend API + frontend UI + MongoDB)
- Tests pass (pytest + Playwright)
- Docker Compose builds and runs without host dependencies
- Code reviewed and merged via pull request
- Documentation updated (ADRs, API docs)
