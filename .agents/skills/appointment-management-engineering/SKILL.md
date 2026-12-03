---
name: appointment-management-engineering
description: Engineering guidance for the appointment management module — patient booking, provider availability, time slots, confirmations, cancellations, reminders, and appointment history.
license: MIT
metadata:
  version: "1.0.0"
  custom: true
  source: project-custom
---

# Appointment Management Engineering

## Purpose
Design and implement the appointment management engine of the Community Healthcare Portal. Handles patient appointment booking, provider availability, time-slot management, confirmations, cancellations, rescheduling, reminders, and appointment history.

## Activation Instructions
Activate when implementing appointment booking flows, provider schedules, slot logic, or appointment state transitions. Trigger terms: "appointment", "booking", "schedule", "time slot", "provider availability", "cancel appointment", "reschedule", "confirm appointment".

## Technical Standards
- Entities: Appointment, Patient, Provider, TimeSlot, AppointmentStatus (pending/confirmed/cancelled/completed/no-show)
- MongoDB schema: Appointment document references patient + provider IDs; embedded slot details
- Indexes: appointment date + provider ID (compound), patient ID + date, status + date
- API: REST endpoints (POST /appointments, GET /appointments/:id, PATCH /appointments/:id, DELETE /appointments/:id)
- Concurrency: prevent double-booking via atomic slot reservation (findAndModify / transactions)
- Validation: future dates only, valid provider, slot within working hours, no overlapping appointments
- Notifications: email/SMS confirmation on book/cancel/reschedule (integrate with notification service)

## Development Workflow
1. Activate skill and define appointment data model (django-mongodb-architecture skill)
2. Implement time-slot generation logic (provider working hours + existing appointments)
3. Build booking endpoint with atomic slot reservation to prevent double-booking
4. Build cancellation/rescheduling with status transitions and slot release
5. Add validation rules (future date, provider active, patient limits)
6. Write unit tests for slot logic and state transitions
7. Write E2E tests for book → confirm → cancel flow (Playwright)
8. Integrate reminder notifications (scheduled task / Celery beat or cron)
9. Review with code-review-and-quality skill before merge

## Quality Requirements
- No double-booking: atomic reservation guarantees one appointment per slot
- All status transitions documented (pending→confirmed→completed/cancelled)
- Cancellation releases the slot back to availability
- Patients cannot book past appointments or overlapping slots
- Appointment history queryable per patient and per provider
- Error messages are user-friendly and specific

## Relevant Tools
- django-expert skill
- python-pro skill
- mongodb-schema-design skill
- mongodb-query-optimizer skill
- api-designer skill
- test-master skill
- playwright-expert skill
- secure-code-guardian skill
- systematic-debugging skill

## Completion Criteria
- Patients can book, view, cancel, and reschedule appointments
- Providers see their daily/weekly schedule with available slots
- Double-booking prevented at the database/write level
- Confirmation and cancellation notifications sent
- Unit + E2E tests pass
- Code reviewed and merged
