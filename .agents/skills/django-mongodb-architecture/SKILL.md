---
name: django-mongodb-architecture
description: Architecture for combining Django backend with MongoDB document database — covers schema design, PyMongo/MongoEngine integration, Django ORM bridging, indexing, and data validation for the healthcare portal.
license: MIT
metadata:
  version: "1.0.0"
  custom: true
  source: project-custom
---

# Django + MongoDB Architecture

## Purpose
Design and implement the backend architecture that pairs Django (Python) with MongoDB as the primary document database for the Community Healthcare Portal. Covers schema design, driver/ODM selection (PyMongo / MongoEngine / Djongo), indexing strategy, data validation, and integration with Django REST Framework.

## Activation Instructions
Activate when designing backend data models, choosing the MongoDB Python driver/ODM, configuring Django settings for MongoDB, defining document schemas, or planning query/index strategy. Trigger terms: "django mongodb", "mongoengine", "pymongo", "document schema", "mongodb index", "django rest framework mongodb".

## Technical Standards
- Backend: Django 4.x/5.x, Python 3.11+
- Database: MongoDB (community or Atlas)
- ODM/Driver: MongoEngine (Django-native document models) or PyMongo (raw driver) — choose one consistently
- API layer: Django REST Framework with custom MongoDB serializers (since Django ORM assumes SQL)
- Schema validation: JSON Schema / MongoEngine field validation + Pydantic for request validation
- Indexing: create indexes on frequently queried fields (patient email, appointment date, camp ID, provider ID)
- Connection: connection pooling, timeouts, TLS for Atlas
- Migrations: document schema versioning (no Django `makemigrations` for MongoDB collections)

## Development Workflow
1. Activate skill and define data entities: Patient, Provider, Appointment, HealthCamp, CampRegistration, MedicalRecord, User
2. Choose ODM (MongoEngine recommended for Django integration) and add to settings
3. Design document schemas with embedded vs referenced relationships
4. Define indexes for query performance (compound indexes where needed)
5. Add schema validation rules (required fields, types, enums, date ranges)
6. Implement DRF serializers that map to/from MongoDB documents
7. Write connection config (MONGODB_URI, database name, pool settings)
8. Test queries and indexes with mongodb-query-optimizer skill
9. Document schema decisions in an ADR (documentation-and-adrs skill)

## Quality Requirements
- Every collection has a documented schema with validation rules
- Indexes exist on all fields used in filters/sorts/joins
- Connection strings never hardcoded (use environment variables / secrets management)
- Read/write operations handled with error handling and retries
- Data relationships (embedding vs referencing) justified by access patterns
- No raw SQL assumptions leaking into Django views (DRF serializers handle MongoDB docs)

## Relevant Tools
- mongodb-schema-design skill
- mongodb-query-optimizer skill
- mongodb-connection skill
- python-pro skill
- django-expert skill
- api-designer skill
- secure-code-guardian skill
- source-driven-development skill

## Completion Criteria
- Document schemas defined for all healthcare entities
- Indexes created and tested for appointment/camp lookups
- Django settings configured for MongoDB connection via env vars
- DRF API endpoints working against MongoDB collections
- Schema validation prevents invalid document inserts
- ADR recorded for ODM choice and schema design
