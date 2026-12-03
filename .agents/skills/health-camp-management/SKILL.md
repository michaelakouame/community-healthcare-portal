---
name: health-camp-management
description: Engineering guidance for the health camp management module — camp creation, scheduling, registration, capacity, attendance, location, and medical team assignment.
license: MIT
metadata:
  version: "1.0.0"
  custom: true
  source: project-custom
---

# Health Camp Management

## Purpose
Design and implement the health camp management module of the Community Healthcare Portal. Handles health camp creation, scheduling, participant registration, capacity management, attendance tracking, location details, and medical team assignment.

## Activation Instructions
Activate when implementing health camp creation, registration flows, capacity/attendance tracking, or camp listings. Trigger terms: "health camp", "camp registration", "camp scheduling", "capacity", "attendance", "medical camp", "community camp".

## Technical Standards
- Entities: HealthCamp, CampRegistration, CampSchedule, MedicalTeam, CampLocation, AttendanceRecord
- MongoDB schema: HealthCamp document with embedded schedule/location or referenced MedicalTeam
- Indexes: camp date + location (compound), status + date, registration camp ID + patient ID
- Capacity: max participants per camp, waitlist when full, auto-release on cancellation
- API: REST endpoints (camps list, camp detail, register, cancel registration, mark attendance)
- Registration rules: future dates only, capacity not exceeded, one registration per patient per camp slot
- Attendance: check-in/check-out recording, medical team assignment per camp

## Development Workflow
1. Activate skill and define camp data model (django-mongodb-architecture skill)
2. Implement camp creation with date, time, location, capacity, medical team
3. Build public camp listing (filter by date, location, available slots)
4. Build registration endpoint with capacity check and waitlist logic
5. Build attendance tracking (check-in/check-out per registrant)
6. Write unit tests for capacity and registration logic
7. Write E2E tests for register → attend flow (Playwright)
8. Integrate camp reminders to registered participants
9. Review with code-review-and-quality skill before merge

## Quality Requirements
- Capacity never exceeded (atomic increment with conditional update)
- Waitlist handled fairly (first-come, first-served)
- Registrations only for future camps
- One active registration per patient per camp
- Attendance records linked to registration and camp
- Camp details (location, date, team) displayed accurately

## Relevant Tools
- django-expert skill
- python-pro skill
- mongodb-schema-design skill
- mongodb-query-optimizer skill
- api-designer skill
- test-master skill
- playwright-expert skill
- secure-code-guardian skill
- verification-before-completion skill

## Completion Criteria
- Admins can create, edit, publish health camps
- Patients can register for camps and receive confirmation
- Capacity enforced with waitlist when full
- Attendance check-in/check-out recorded
- Unit + E2E tests pass
- Code reviewed and merged
