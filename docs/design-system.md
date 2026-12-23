# Design System

## Visual direction

The interface uses a restrained research-oriented visual language: deep navy for trust and hierarchy, blue for primary actions, neutral surfaces for reading, and limited semantic colors for status.

## Foundations

- Typeface: Vazirmatn with Tahoma fallback.
- Direction: Persian RTL at document level.
- Base palette: navy `#102B50`, primary blue `#3569BD`, page `#F4F7FB`, surface `#FFFFFF`, text `#17243B`.
- Border: `#E5EBF3`; muted text: `#78869A`.
- Spacing, radii, focus and elevation tokens: `src/assets/styles/tokens.css`.
- Global components and responsive behavior: `src/assets/styles/main.css`.

## Component conventions

- Use existing shared button, card, status, and form classes before adding one-off styles.
- Keep visible focus indicators and meaningful accessible labels.
- Use semantic HTML for sections, headings, lists, and status messages.
- Respect `prefers-reduced-motion`.
- Avoid color-only status communication; pair status colors with readable labels.
- Keep layouts usable at 320px width and above.
- Persian content and evidence excerpts must retain RTL direction and right alignment; isolate LTR values such as URLs, identifiers, and code snippets only where needed.

## Dashboard

- Hero: primary entry point and short explanation of the product.
- Overview: four account metrics computed across all paginated API results.
- Workflow: three connected steps in right-to-left order (upload, analyze, review), without decorative numeric labels.
- Recent activity: five latest analysis records with their actual API statuses.

## Analysis report

- Five-section navigation remains stable for existing stored reports.
- Evidence is displayed as right-aligned source excerpts, with page references only when available.
- Author-stated and model-inferred limitations use separate labels.
- Report metadata identifies scope, detail level, input size, and prompt version.
- Existing browser preferences control evidence visibility and page-number display.

## Theming

The application supports light and dark themes. Shared tokens should be added to `tokens.css`; component-specific exceptions should remain local to the relevant page stylesheet.
