---
name: dockerized-django-deployment
description: Docker and Docker Compose deployment guidance for the Django + MongoDB healthcare portal — covers Dockerfile, compose.yaml, .dockerignore, environment variables, health checks, and multi-service orchestration.
license: MIT
metadata:
  version: "1.0.0"
  custom: true
  source: project-custom
---

# Dockerized Django Deployment

## Purpose
Containerize and deploy the Community Healthcare Portal using Docker and Docker Compose. Covers Django application container, MongoDB service, networking, volumes, environment configuration, health checks, and local development orchestration.

## Activation Instructions
Activate when setting up containerization, writing Dockerfiles, configuring docker-compose.yml, or deploying the portal locally. Trigger terms: "docker", "docker compose", "containerize", "django docker", "compose up", "dockerfile", "health check", "container orchestration".

## Technical Standards
- Services: Django (web), MongoDB (database), optional Redis (cache/celery broker)
- Dockerfile: multi-stage not required for dev; non-root user, .dockerignore, pinned Python base image
- docker-compose.yml: service definitions, depends_on, health checks, volumes, networks, env_file
- Environment: .env for SECRET_KEY, MONGODB_URI, DEBUG, ALLOWED_HOSTS; .env.example committed
- Volumes: MongoDB data volume for persistence; Django code volume for live reload in dev
- Networks: internal network between Django and MongoDB (not exposed to host)
- Ports: Django 8000, MongoDB 27017 (bound to localhost or internal only)
- Health checks: Django `/health/` endpoint, MongoDB ping command

## Development Workflow
1. Activate skill and write Dockerfile for Django (python:3.11-slim base, non-root user)
2. Write .dockerignore (exclude node_modules, .git, __pycache__, .env, venv)
3. Write docker-compose.yml with Django + MongoDB services
4. Add health checks to both services
5. Create .env.example with required variables (no real secrets)
6. Add wait-for-it / health check retry so Django starts after MongoDB
7. Test `docker compose up` builds and runs full stack
8. Test `docker compose down` and volume cleanup
9. Document commands in README (docker-compose skill)

## Quality Requirements
- `docker compose up -d` starts full stack without host-level Python/MongoDB
- Django connects to MongoDB via service name (not localhost) on internal network
- MongoDB data persists across container restarts via named volume
- No secrets committed to git (.env in .gitignore, .env.example committed)
- Health checks pass for both services
- Non-root user runs the Django container
- `docker compose down -v` cleanly removes containers and volumes

## Relevant Tools
- docker-expert skill
- docker-compose-patterns skill
- docker-project-foundations skill
- docker-docs skill
- django-expert skill
- mongodb-connection skill
- verification-before-completion skill

## Completion Criteria
- Dockerfile builds Django image successfully
- docker-compose.yml orchestrates Django + MongoDB
- Full stack accessible via `docker compose up`
- Environment variables loaded from .env
- Health checks pass
- Deployment documented in README
