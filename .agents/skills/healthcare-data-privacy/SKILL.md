---
name: healthcare-data-privacy
description: Healthcare data privacy and compliance engineering — covers PHI/PII protection, access controls, audit logging, encryption, retention, and privacy-by-design for the healthcare portal.
license: MIT
metadata:
  version: "1.0.0"
  custom: true
  source: project-custom
---

# Healthcare Data Privacy

## Purpose
Ensure healthcare data privacy and regulatory compliance for the Community Healthcare Portal. Covers protection of patient health information (PHI/PII), access controls, audit logging, encryption at rest/in transit, data retention, and privacy-by-design principles.

## Activation Instructions
Activate when handling patient data, implementing access controls, designing audit trails, or planning data retention. Trigger terms: "patient data", "phi", "pii", "privacy", "hipaa", "gdpr", "audit log", "access control", "encryption", "data retention", "consent".

## Technical Standards
- Data classification: PHI/PII identified and tagged (patient name, contact, medical history, appointments, camp registrations)
- Encryption: TLS 1.2+ in transit; MongoDB encryption at rest (Atlas / encrypted storage)
- Access control: role-based access (patient, provider, admin); least-privilege; field-level sensitivity
- Authentication: secure sessions, JWT with short expiry, password hashing (bcrypt/argon2)
- Audit logging: immutable log of who accessed/viewed/edited patient data, when, and why
- Data retention: defined retention periods; secure deletion/anonymization procedures
- Consent: explicit patient consent for data collection and sharing; consent records stored
- Breach: incident response plan and notification procedures documented

## Development Workflow
1. Activate skill and classify all data fields by sensitivity (public, internal, confidential, restricted/PHI)
2. Implement field-level access controls per role (patient/provider/admin)
3. Add audit logging middleware for all patient data reads/writes
4. Configure MongoDB encryption at rest and TLS for connections
5. Implement secure authentication (password hashing, JWT, session timeout)
6. Add consent capture and management for patient data
7. Define retention schedule and secure deletion/anonymization procedures
8. Conduct privacy review with security-and-hardening and secure-code-guardian skills
9. Document privacy decisions in ADR (documentation-and-adrs skill)

## Quality Requirements
- PHI never logged in plaintext application logs
- All patient data access audited (actor, action, timestamp, resource)
- Role-based authorization enforced on every endpoint accessing patient data
- Passwords hashed with bcrypt/argon2 (never plaintext)
- JWT tokens have short expiry and refresh rotation
- Consent recorded before collecting/sharing patient data
- Retention and deletion procedures documented and testable

## Relevant Tools
- secure-code-guardian skill
- security-and-hardening skill
- security-reviewer skill
- django-expert skill
- mongodb-schema-design skill
- documentation-and-adrs skill
- observability-and-instrumentation skill
- github-academic-project-management skill

## Completion Criteria
- Data classification matrix documented
- Access controls enforced per role across all patient endpoints
- Audit logging active and reviewed
- Encryption in transit (TLS) and at rest configured
- Authentication secured (hashing, JWT, session timeout)
- Consent capture implemented
- Retention/deletion procedures documented
- Privacy review completed and signed off
