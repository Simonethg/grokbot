# Workflows · Web accessibility (ADA / WCAG 2.2 AA)

## 1. Plan the audit

1. I give the URL or design and the pages in scope.
2. Main bot lists the pages, modes (light and dark) and devices.
3. The audit is registered in the CRM as Draft, if a CRM is connected.

## 2. Automated checks

1. Automated checks runs axe-core with Playwright and Lighthouse on each page, in each mode and device.
2. It saves the results and screenshots as evidence.

## 3. Manual checks

1. Manual checks tests keyboard navigation and focus visibility.
2. It tests with the screen reader of my system and notes which one.
3. It checks zoom, reflow, contrast in both modes, forms and errors.

## 4. Report and fixes

1. Main bot merges findings, removes duplicates and maps each one to its WCAG 2.2 criterion.
2. Fixes and content proposes fixes in draft.
3. Status in the CRM: In review. I review and approve. Status: Approved, then Delivered.

## 5. Design review before building

1. I share the design or prototype.
2. The team checks colors in both modes, typography, focus states, target sizes, forms and headings.
3. It returns a list of changes before development.

## 6. Re-test

1. After fixes, repeat the checks of the fixed findings.
2. Mark each one as fixed, not fixed or partly fixed, with evidence.

## Optional routines

- Every month: automated check of the main pages, read-only, with a summary of new issues.

## Example requests

- "Audit [FILL: URL] against WCAG 2.2 AA, in light and dark mode."
- "Check if my menu works with the keyboard."
- "Write alt text for these images."
- "Review this design for accessibility before we build it."
