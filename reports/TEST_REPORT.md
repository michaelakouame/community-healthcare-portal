# Test Report — Community Healthcare Appointment and Health Camp Management Portal

**Project:** Community Healthcare Appointment and Health Camp Management Portal
**Team:** THE A-TEAM
**Test Framework:** Django Test Framework (built-in) + Django test client
**Database under test:** MongoDB (ephemeral test database `healthcare_portal_test`)
**Date:** December 2026

---

## 1. Test Environment

| Component | Version / Detail |
|-----------|------------------|
| Python | 3.13.9 |
| Django | 6.1.3 |
| Database under test | MongoDB (test database) |
| Test runner | `python3 manage.py test` |
| Auth mechanism under test | Session-based custom auth (bcrypt password hashing) |

Run command:

```bash
cd backend
MONGODB_DB_NAME=healthcare_portal_test python3 manage.py test accounts patients doctors appointments camps dashboard reports -v 2
```

---

## 2. Test Results Summary

```
Creating test database for alias 'default'...
.....................
----------------------------------------------------------------------
Ran 21 tests in 19.970s

OK
Destroying test database for alias 'default'...
```

**Final result: 21 / 21 tests PASSED (100%).**

| Module | Tests | Passed | Failed | Skipped |
|--------|------:|-------:|-------:|--------:|
| accounts | 4 | 4 | 0 | 0 |
| patients | 3 | 3 | 0 | 0 |
| doctors | 3 | 3 | 0 | 0 |
| appointments | 3 | 3 | 0 | 0 |
| camps | 4 | 4 | 0 | 0 |
| dashboard | 1 | 1 | 0 | 0 |
| reports | 3 | 3 | 0 | 0 |
| **TOTAL** | **21** | **21** | **0** | **0** |

---

## 3. Detailed Test Cases

### 3.1 Authentication Module — `accounts`

| # | Test Case | Expected Result | Actual Result | Pass/Fail | Notes |
|---|-----------|-----------------|---------------|-----------|-------|
| 1 | Registration page loads (GET /accounts/register/) | HTTP 200, form rendered | HTTP 200, form rendered | PASS | — |
| 2 | Login page loads (GET /accounts/login/) | HTTP 200, form rendered | HTTP 200, form rendered | PASS | — |
| 3 | Patient registration → login flow end-to-end | New user created, login succeeds, session established, redirect to dashboard | HTTP 302 on register, login 302 → dashboard 200, "Welcome back" message shown | PASS | Verified in DB (`users` collection) |
| 4 | Login with invalid credentials | HTTP 302 back to login with error message | HTTP 302 back to login with error message | PASS | — |

### 3.2 Patient Module — `patients`

| # | Test Case | Expected Result | Actual Result | Pass/Fail | Notes |
|---|-----------|-----------------|---------------|-----------|-------|
| 1 | Patient list loads (GET /patients/) | HTTP 200 with patient records | HTTP 200 with patient records | PASS | — |
| 2 | Patient registration creates record | HTTP 302 → patient detail; record persisted with generated `patient_id` (e.g. `P00001`) | HTTP 302; record persisted | PASS | — |
| 3 | Patient detail loads by ID | HTTP 200, patient data rendered | HTTP 200, patient data rendered | PASS | — |

### 3.3 Doctor Module — `doctors`

| # | Test Case | Expected Result | Actual Result | Pass/Fail | Notes |
|---|-----------|-----------------|---------------|-----------|-------|
| 1 | Doctor list loads (GET /doctors/) | HTTP 200 with doctor records | HTTP 200 with doctor records | PASS | — |
| 2 | Doctor registration creates doctor | HTTP 302; doctor persisted with generated `doctor_id` (e.g. `D00001`) | HTTP 302; doctor persisted | PASS | — |
| 3 | Doctor detail loads by ID | HTTP 200, doctor data rendered | HTTP 200, doctor data rendered | PASS | — |

### 3.4 Appointment Module — `appointments`

| # | Test Case | Expected Result | Actual Result | Pass/Fail | Notes |
|---|-----------|-----------------|---------------|-----------|-------|
| 1 | Appointment booking creates appointment | HTTP 302 → appointment detail; record persisted | HTTP 302; record persisted | PASS | — |
| 2 | Double-booking prevention | Second booking for same doctor/date/time rejected; conflict count remains 1 | Conflict prevented; count stayed at 1 | PASS | — |
| 3 | Appointment cancellation updates status | Status changed to `cancelled` | Status changed to `cancelled` | PASS | — |

### 3.5 Health Camp Module — `camps`

| # | Test Case | Expected Result | Actual Result | Pass/Fail | Notes |
|---|-----------|-----------------|---------------|-----------|-------|
| 1 | Camp list loads (GET /camps/) | HTTP 200 with camp records | HTTP 200 with camp records | PASS | — |
| 2 | Health camp creation | HTTP 302; camp persisted with generated `camp_id` (e.g. `C00001`) | HTTP 302; camp persisted | PASS | — |
| 3 | Patient camp registration | HTTP 302; registration persisted | HTTP 302; registration persisted | PASS | — |
| 4 | Duplicate camp registration prevented | Duplicate registration rejected | Duplicate registration rejected | PASS | — |

### 3.6 Dashboard Module — `dashboard`

| # | Test Case | Expected Result | Actual Result | Pass/Fail | Notes |
|---|-----------|-----------------|---------------|-----------|-------|
| 1 | Dashboard home loads | HTTP 200, statistics context rendered | HTTP 200, statistics context rendered | PASS | — |

### 3.7 Reporting Module — `reports`

| # | Test Case | Expected Result | Actual Result | Pass/Fail | Notes |
|---|-----------|-----------------|---------------|-----------|-------|
| 1 | Reports list page loads | HTTP 200 with report types | HTTP 200 with report types | PASS | — |
| 2 | CSV report export | HTTP 200, CSV content-type, data rows present | HTTP 200, CSV content-type, data rows present | PASS | — |
| 3 | PDF report export | HTTP 200, PDF content-type (`%PDF` header), file size > 0 | HTTP 200, PDF generated | PASS | — |

---

## 4. End-to-End Verification (Live Server)

Beyond unit tests, the full application was exercised against a live server with seeded data:

| # | Flow | Expected | Actual | Result |
|---|------|----------|--------|--------|
| 1 | Login as patient → dashboard | 200, "Welcome back, Alice" | 200 | PASS |
| 2 | Patient → doctors list | 200 | 200 | PASS |
| 3 | Patient → doctors detail | 200 | 200 | PASS |
| 4 | Patient → patients detail (own record) | 200 | 200 | PASS |
| 5 | Patient → appointments book page | 200 (after template fix) | 200 | **FIXED** |
| 6 | Patient → reports page (role-restricted) | Redirect to home for patient role | Redirect to home | PASS (by design) |
| 7 | Camp detail page | 200 (after fix) | 200 | **FIXED** |
| 8 | Appointment detail page | 200 | 200 | PASS |

**Fixes applied during final QA pass:**
1. Malformed Django block tag (`{% block extra_css }` → `{% block extra_css %}`) caused HTTP 500 on the Book Appointment page — fixed.
2. Namespaced URL redirects (`dashboard:home`, `patients:patient_list`, etc.) resolved under the `/api/` prefix, bouncing protected pages to `/api/` — all page redirects corrected to plain page names.
3. Camp detail view unpacked `get_registrations()` result incorrectly (`ValueError: too many values to unpack`) — fixed to use list directly.

---

## 5. Known Limitations

1. **Authentication:** Custom session-based auth (no JWT); sessions stored client-side cookie.
2. **Authorization:** Role-based access enforced via decorator + middleware; some read endpoints restricted to staff roles (patients cannot view global reports — by design).
3. **Database:** MongoDB document store used directly via PyMongo (no Django ORM); schema-less with repository layer.
4. **PDF/CSV exports:** Report generation uses in-process libraries (reportlab for PDF, csv module for CSV).
5. **Test scope:** No automated E2E browser tests (Playwright) in the automated suite; UI flows verified manually + via Playwright screenshots.
6. **Real-time:** No WebSocket/SSE push for notifications; polling-based list refresh.
7. **Demo data:** All data fictitious (`@healthcare.demo` domains, Springfield location).

---

## 6. Conclusion

All 21 automated test cases passed, and the live end-to-end flows were verified after fixes. The backend test suite is green and the final QA pass resolved all blocking defects found during delivery checks.
