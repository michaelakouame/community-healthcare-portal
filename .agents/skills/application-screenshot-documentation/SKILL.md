---
name: application-screenshot-documentation
description: Capturing and documenting real application screenshots for the healthcare portal — covers screenshot capture, annotation, organization, and embedding in reports and presentations.
license: MIT
metadata:
  version: "1.0.0"
  custom: true
  source: project-custom
---

# Application Screenshot Documentation

## Purpose
Capture, organize, and document real application screenshots of the Community Healthcare Portal for use in the academic report (.docx) and presentation (.pptx). Ensures screenshots are high-quality, annotated where needed, and properly captioned.

## Activation Instructions
Activate when capturing screenshots of the running portal (patient dashboard, appointment booking, camp registration, admin panel) for documentation. Trigger terms: "screenshot", "screen capture", "ui screenshot", "documentation image", "annotate screenshot", "embed screenshot".

## Technical Standards
- Resolution: minimum 1920x1080, captured at native display resolution
- Format: PNG (lossless) for diagrams/UI; JPG acceptable for photos
- Content: real running application UI (not mockups or placeholders)
- Annotation: subtle callouts, arrows, labels where needed (color-consistent)
- Organization: screenshots/ folder with descriptive names (e.g., patient-dashboard.png, appointment-booking.png)
- Captions: descriptive caption below each screenshot in documents
- Consistency: same browser, zoom level, theme across all screenshots
- Privacy: no real patient data visible (use dummy/test data only)

## Development Workflow
1. Activate skill and identify screenshots needed (dashboard, booking, camp registration, admin, forms)
2. Run the portal locally (Docker Compose or dev server) with dummy data
3. Capture each screen at consistent window size and zoom
4. Annotate key elements (callouts, arrows) with consistent style
5. Save to screenshots/ with descriptive filenames
6. Embed screenshots into .docx report (docx skill) and .pptx presentation (pptx skill)
7. Add descriptive captions below each screenshot
8. Review screenshots for clarity, privacy (no real data), and visual quality

## Quality Requirements
- All screenshots show real running application (not placeholders)
- Minimum 1920x1080 resolution, crisp and legible
- No real patient/PII data visible (dummy data only)
- Consistent styling (browser, zoom, theme) across set
- Annotations clear and tasteful, not cluttering
- Descriptive captions accompany each screenshot in documents
- Screenshots organized in screenshots/ directory

## Relevant Tools
- browser-testing-with-devtools skill
- premium-healthcare-ui skill
- docx skill
- pptx skill
- premium-academic-report-design skill
- apple-keynote-presentation-design skill

## Completion Criteria
- All required screenshots captured (dashboard, booking, camp, admin, forms)
- Screenshots stored in screenshots/ with descriptive names
- Screenshots embedded in report and presentation with captions
- No real patient data in any screenshot
- Screenshot set reviewed for quality and consistency
