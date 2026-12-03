import os, django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "healthcare_portal.settings")
django.setup()
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8000"
OUT = "/Users/umbaconsultingengineers/Downloads/community-healthcare-portal/screenshots"
SESSION_COOKIE_VALUE = "qipf8ut38nu2hpc1f4h0hj1l8it6qpe0"  # from curl login as admin@healthcare.demo

PAGES = [
    (f"{BASE}/", "text=Dashboard", "01_dashboard.png"),
    (f"{BASE}/doctors/", "text=Doctors", "02_doctors.png"),
    (f"{BASE}/patients/", "text=Patients", "03_patients.png"),
    (f"{BASE}/appointments/", "text=Appointments", "04_appointments.png"),
    (f"{BASE}/camps/", "text=Health Camps", "05_camps.png"),
    (f"{BASE}/appointments/book/", "text=Book Appointment", "06_book_appointment.png"),
    (f"{BASE}/reports/", "text=Reports", "07_reports.png"),
    (f"{BASE}/notifications/", "text=Notifications", "08_notifications.png"),
]

def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        # Inject session cookie so we're authenticated as the patient
        context.add_cookies([{
            "name": "healthcare_session",
            "value": SESSION_COOKIE_VALUE,
            "domain": "127.0.0.1",
            "path": "/",
            "httpOnly": True,
            "secure": False,
            "sameSite": "Lax",
        }])
        page = context.new_page()

        def cap(url, selector, fname):
            page.goto(url)
            try:
                page.wait_for_selector(selector, timeout=10000)
            except Exception:
                print(f"  Warning: selector '{selector}' not found on {url}")
            page.wait_for_timeout(800)
            page.screenshot(path=os.path.join(OUT, fname), full_page=True)
            print("Saved:", fname, "|", page.url)

        for url, selector, fname in PAGES:
            cap(url, selector, fname)

        # Detail pages (capture real detail views via direct URLs)
        page.goto(f"{BASE}/doctors/6b11b3a26c080917649d0d95/")
        page.wait_for_timeout(1200)
        page.screenshot(path=os.path.join(OUT, "09_doctor_detail.png"), full_page=True)
        print("Saved: 09_doctor_detail.png |", page.url)

        page.goto(f"{BASE}/patients/6b11b3a26c080917649d0d90/")
        page.wait_for_timeout(1200)
        page.screenshot(path=os.path.join(OUT, "10_patient_detail.png"), full_page=True)
        print("Saved: 10_patient_detail.png |", page.url)

        page.goto(f"{BASE}/camps/6b11b3a26c080917649d0daa/")
        page.wait_for_timeout(1200)
        page.screenshot(path=os.path.join(OUT, "11_camp_detail.png"), full_page=True)
        print("Saved: 11_camp_detail.png |", page.url)

        browser.close()
    print("Done:", OUT)

if __name__ == "__main__":
    main()
