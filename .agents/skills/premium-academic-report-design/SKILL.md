---
name: premium-academic-report-design
description: Premium academic project report design using the docx skill — covers cover page, table of contents, diagrams, tables, headers, footers, page numbers, and professional formatting for the healthcare portal report.
license: MIT
metadata:
  version: "1.0.0"
  custom: true
  source: project-custom
---

# Premium Academic Report Design

## Purpose
Create a premium academic project report for the Community Healthcare Appointment and Health Camp Management Portal using the docx skill. Produces a professionally formatted Word document with cover page, table of contents, diagrams, tables, headers, footers, page numbers, and academic structure.

## Activation Instructions
Activate when generating the academic project report (.docx). Trigger terms: "academic report", "project report", "docx", "word document", "cover page", "table of contents", "thesis report", "capstone report".

## Technical Standards
- Format: Microsoft Word .docx
- Structure: cover page, abstract, table of contents, list of figures/tables, chapters, references, appendices
- Cover page: project title, team name (THE A-TEAM), course/institution, date, student names
- Table of contents: auto-generated, field-updatable
- Headers/footers: document title in header, page numbers in footer (centered, "Page X of Y")
- Typography: professional academic font (e.g., Calibri or Times New Roman), consistent heading styles
- Diagrams: embedded architecture diagrams, ER diagrams, UML diagrams (Mermaid rendered to image)
- Tables: formatted with header row shading, borders, aligned data
- Citations: numbered or author-year referencing style

## Development Workflow
1. Activate skill and gather report content (chapters, findings, screenshots, diagrams)
2. Create cover page with project title, team, institution, date
3. Add auto-generated table of contents
4. Write chapters: introduction, requirements, system design, implementation, testing, conclusion
5. Embed diagrams (system architecture, database schema, UI wireframes, flowcharts)
6. Add formatted tables (requirements matrix, test cases, comparison tables)
7. Configure headers (document title) and footers (page numbers)
8. Add references and appendices (source code excerpts, API documentation)
9. Export/validate .docx opens correctly; verify TOC and page numbers render

## Quality Requirements
- Cover page complete with all required fields
- Table of contents lists all chapters/sections with correct page numbers
- Headers and footers present on all pages (page numbers "Page X of Y")
- At least 3 diagrams embedded and captioned
- At least 3 formatted tables embedded and captioned
- Professional, consistent typography and spacing throughout
- Document opens without corruption in Word and LibreOffice

## Relevant Tools
- docx skill
- documentation-and-adrs skill
- code-documenter skill
- premium-healthcare-ui skill (for screenshot references)
- application-screenshot-documentation skill

## Completion Criteria
- .docx report generated with cover page, TOC, diagrams, tables, headers, footers, page numbers
- All chapters present and professionally formatted
- TOC page numbers accurate
- File validates and opens in Word/LibreOffice
- Report reviewed by Technical Documentation Specialist
