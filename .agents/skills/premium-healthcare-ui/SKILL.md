---
name: premium-healthcare-ui
description: Apple-inspired premium UI design for the Community Healthcare Portal — covers SaaS dashboards, responsive layouts, typography, navigation, cards, forms, and micro-interactions.
license: MIT
metadata:
  version: "1.0.0"
  custom: true
  source: project-custom
---

# Premium Healthcare UI

## Purpose
Design and build exceptional, Apple-inspired SaaS interfaces for the Community Healthcare Appointment and Health Camp Management Portal. Produces sophisticated dashboards, responsive layouts, beautiful typography, professional navigation, elegant cards, polished forms, and refined micro-interactions that feel premium and trustworthy for a healthcare audience.

## Activation Instructions
Activate when designing or implementing frontend UI for the healthcare portal — especially patient dashboards, appointment booking flows, health camp scheduling, provider listings, and admin panels. Trigger terms: "premium ui", "apple-inspired", "dashboard", "responsive layout", "card", "form", "micro-interaction", "healthcare ui", "patient dashboard".

## Technical Standards
- Design language: Apple-inspired SaaS (clean whitespace, refined shadows, rounded corners, SF Pro-inspired typography, subtle motion)
- Layout system: Tailwind CSS responsive grid, mobile-first breakpoints
- Accessibility: WCAG 2.1 AA minimum (contrast, focus states, ARIA labels, keyboard navigation)
- Components: reusable, atomic design — buttons, inputs, cards, modals, navigation, data tables, badges, avatars
- State management: vanilla JavaScript / lightweight React-compatible patterns consistent with Django templates
- Performance: lazy loading, optimized images, minimal render-blocking CSS/JS, Core Web Vitals targets
- Browser support: Chrome, Safari, Firefox, Edge (evergreen)

## Development Workflow
1. Activate skill and review design brief (audience, pages, components needed)
2. Establish design tokens: color palette (healthcare teal/white/slate), typography scale, spacing, border-radius, shadow scale
3. Build wireframe/layout for each page (mobile-first, then desktop)
4. Implement components incrementally with the incremental-implementation skill
5. Apply micro-interactions (hover states, transitions, focus rings, page enters)
6. Audit accessibility with axe-core / browser devtools
7. Review against Apple HIG principles (clarity, deference, depth)
8. Handoff to QA for visual regression and cross-browser check

## Quality Requirements
- Every interactive component has :hover, :focus, :active states
- Color contrast ratio ≥ 4.5:1 for normal text, ≥ 3:1 for large text
- All form fields have associated labels and error announcements
- Keyboard navigable throughout (Tab order logical, skip links where needed)
- Responsive at 320px–1440px+ viewports without horizontal scroll
- No generic AI-default aesthetics (avoid centered hero + three-column card grid defaults)

## Relevant Tools
- frontend-design skill
- ui-craft skill
- make-interfaces-better skill
- apple-hig-skills skill
- tailwind-design-system skill (wshobson/agents)
- browser-testing-with-devtools skill
- accessibility-engineering skill

## Completion Criteria
- All portal pages render on mobile, tablet, desktop breakpoints
- Design tokens documented and consistently applied
- Accessibility audit passes WCAG 2.1 AA
- Micro-interactions present on all interactive elements
- Visual review sign-off from UI/UX Specialist
