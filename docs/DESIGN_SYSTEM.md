# Frontend Design System

This document describes the frontend as it is implemented today. It is the reference for extending the Flask, Jinja2, HTML, CSS, and vanilla JavaScript application without introducing a frontend framework or changing existing API contracts.

The shared foundation is in place, but the match-prediction redesign is not complete. Sections marked **Current** describe existing code. Sections marked **Future** describe boundaries or guidance for later work, not implemented features.

## 1. Design philosophy and visual identity

The interface uses a dark sports-analytics palette, a shared navigation and footer, a local system-font stack, and a cinematic homepage hero that preserves the existing local video. The prediction page uses the same visual foundation but remains a simple, vertically stacked selector and result panel.

The visual language is based on:

- Deep navy backgrounds and raised surfaces to establish hierarchy.
- Blue for primary actions, with a dark foreground chosen for contrast.
- Gold as a restrained decorative accent.
- Shared spacing, radii, focus, and component styles rather than page-specific one-off values.
- Spanish copy and the existing canonical team names/API integration.

The current UI is a foundation, not the finished broadcast-style match experience. Match cards, flag-backed teams, a scoreboard, Elo badges, and graphical probability bars are not implemented.

## 2. Color tokens

All color custom properties are defined in `static/css/tokens.css`.

| Token | Value | Intended use |
| --- | --- | --- |
| `--color-background` | `#0B1018` | Global page background and dark contrast color. |
| `--color-surface` | `#151D2B` | Shared header, footer, and standard panels/cards. |
| `--color-surface-raised` | `#202B3C` | Form controls and raised result surfaces. |
| `--color-text` | `#F8FAFC` | Primary text on dark surfaces. |
| `--color-text-muted` | `#94A3B8` | Supporting text and secondary navigation. |
| `--color-primary` | `#2196F3` | Primary action background and active navigation background. |
| `--color-primary-hover` | `#42A5F5` | Hover/link accent and primary action hover. |
| `--color-on-primary` | `#0B1018` | Foreground on primary and hover-blue backgrounds. |
| `--color-accent` | `#D4AF37` | Decorative highlight, currently the homepage eyebrow and list accents. |
| `--color-success` | `#22C55E` | Defined for future success/outcome states; not currently applied to prediction results. |
| `--color-neutral` | `#94A3B8` | Defined for neutral outcomes; currently the same value as muted text. |
| `--color-danger` | `#EF4444` | Defined for danger/error states; not currently applied to result components. |
| `--color-border` | `#334155` | Panel, control, header, footer, and button borders. |
| `--color-overlay` | `rgb(11 16 24 / 72%)` | Dark overlay above the homepage video. |
| `--color-focus` | `#F8FAFC` | Keyboard focus outline. |
| `--color-disabled-background` | `#334155` | Disabled control and button background/border. |
| `--color-disabled-text` | `#CBD5E1` | Disabled control and button text. |

### Contrast decisions

Contrast ratios below are calculated from the implemented sRGB values using the WCAG relative-luminance formula. Text on the primary blue must use `--color-on-primary`; white on the primary blue is only **2.99:1** and does not meet the 4.5:1 normal-text threshold.

| Foreground / background | Contrast | Implementation note |
| --- | ---: | --- |
| `#0B1018` on `#2196F3` | 6.10:1 | Used for primary button and active navigation text. |
| `#0B1018` on `#42A5F5` | 7.20:1 | Used for primary action hover text. |
| `#F8FAFC` on `#0B1018` | 18.22:1 | Primary text on the page background. |
| `#94A3B8` on `#151D2B` | 6.59:1 | Muted text on the standard surface. |
| `#EF4444` on `#0B1018` | 5.07:1 | Defined danger token; validate again on any other surface where used. |

The homepage video changes behind foreground text. Its overlay is intended to improve legibility, but contrast has not been measured across all video frames; do not treat the table as proof of contrast over every frame.

## 3. Typography

The font stack is local and does not require external font assets:

```css
--font-family-base: system-ui, "Segoe UI", sans-serif;
```

| Token | Value | Nominal size |
| --- | ---: | ---: |
| `--font-size-xs` | `0.75rem` | 12px |
| `--font-size-sm` | `0.875rem` | 14px |
| `--font-size-base` | `1rem` | 16px |
| `--font-size-lg` | `1.25rem` | 20px |
| `--font-size-xl` | `1.5rem` | 24px |
| `--font-size-2xl` | `2rem` | 32px |
| `--font-size-3xl` | `3rem` | 48px |

The root sizes are in `rem`. The homepage and prediction-page `h1` elements and shared section headings use `clamp()` for responsive sizing. Other weights are `--font-weight-medium: 500`, `--font-weight-semibold: 600`, and `--font-weight-bold: 700`; line-height tokens are `1.2` (tight) and `1.6` (base).

Use the tokens rather than hard-coding a new font size or font family in a page stylesheet.

## 4. Spacing

The spacing scale is defined in `rem`, based on a 16px root size:

| Token | Value | Nominal size |
| --- | ---: | ---: |
| `--space-1` | `0.25rem` | 4px |
| `--space-2` | `0.5rem` | 8px |
| `--space-3` | `0.75rem` | 12px |
| `--space-4` | `1rem` | 16px |
| `--space-6` | `1.5rem` | 24px |
| `--space-8` | `2rem` | 32px |
| `--space-12` | `3rem` | 48px |
| `--space-16` | `4rem` | 64px |

There are no `--space-5`, `--space-7`, or `--space-10` tokens. Prefer the defined scale when adding components.

## 5. Radii, shadows, transitions, containers

| Category | Token | Value |
| --- | --- | --- |
| Radius | `--radius-sm` | `0.25rem` |
| Radius | `--radius-md` | `0.5rem` |
| Radius | `--radius-lg` | `0.75rem` |
| Radius | `--radius-xl` | `1rem` |
| Radius | `--radius-pill` | `999px` |
| Shadow | `--shadow-card` | `0 1rem 2rem rgb(0 0 0 / 28%)` |
| Shadow | `--shadow-raised` | `0 0.5rem 1.5rem rgb(0 0 0 / 24%)` |
| Transition | `--transition-fast` | `150ms ease` |
| Transition | `--transition-normal` | `220ms ease` |
| Container | `--container-reading` | `48rem` |
| Container | `--container-content` | `75rem` |
| Container | `--container-wide` | `90rem` |

The focus shadow is `0 0 0 2px var(--color-background), 0 0 0 4px var(--color-focus)`. Page gutters default to `--space-4`, change to `--space-6` at `37.5rem`, and to `--space-8` at `56.25rem`.

## 6. Shared components and classes

These are implemented styles, not a list of planned match components.

| Component / purpose | Implemented classes/selectors |
| --- | --- |
| Skip link | `.skip-link` |
| Shared header and brand | `.site-header`, `.site-header__inner`, `.site-brand`, `.site-brand__logo` |
| Navigation | `.site-nav`, `.site-nav__list`, `.nav-link`, `.nav-link[aria-current="page"]`, `.nav-item--unavailable` |
| Buttons | `.button`, `.button--primary`, `.button--secondary`, `.button:disabled` |
| Containers | `.container`, `.container--reading`, `.container--content` |
| Panels and cards | `.panel`, `.card` |
| Form controls | `.form-label`, `.form-control`, `.form-control:disabled` |
| Status text | `.status-message`, `#teamsStatus`, `#resultado` |
| Section layout | `.section`, `.section-heading`, `.section-intro` |
| Footer | `.site-footer`, `.site-footer__inner` |
| Homepage hero | `.home-hero`, `.home-hero__video`, `.home-hero__content`, `.home-hero__eyebrow`, `.home-hero__actions` |
| Homepage information | `.home-information`, `.home-information__list`, `.features` |
| Prediction page | `.main-predictions`, `.prediction-panel`, `.prediction-form` |
| Teams placeholder | `.main-teams`, `.teams-placeholder` |

**Future, not implemented:** individual team cards, horizontal team-versus-team match cards, a broadcast-style scoreboard, Elo badges, and graphical probability bars.

## 7. Stylesheet architecture

`static/css/styles.css` remains the public entry point and imports the files in this order:

```css
@import url("tokens.css");
@import url("base.css");
@import url("layout.css");
@import url("components.css");
@import url("pages/home.css");
@import url("pages/predictions.css");
```

| Stylesheet | Responsibility |
| --- | --- |
| `static/css/tokens.css` | Custom properties and responsive page-gutter values. |
| `static/css/base.css` | Global box model, document/body defaults, focus styling, reduced-motion defaults. |
| `static/css/layout.css` | Shell, containers, sections, shared header/brand/navigation layout. |
| `static/css/components.css` | Buttons, cards/panels, form controls, status messages, footer, skip link. |
| `static/css/pages/home.css` | Cinematic hero, informational lists, feature grid, home-specific responsive rules. |
| `static/css/pages/predictions.css` | Prediction panel, form layout and result/status presentation. |

Keep tokens and shared component rules out of page files. Add page-specific rules to a page stylesheet and import it from the entry point when a new page warrants its own file.

## 8. Jinja2 template architecture

`templates/base.html` owns the Spanish document shell, viewport metadata, shared stylesheet, navigation, main element, footer, and page-script insertion point. Page templates extend it:

```jinja2
{% extends "base.html" %}
{% block title %}Predictor de la Copa Mundial{% endblock %}
{% block body_class %}page-predictions{% endblock %}
{% block main_class %}main-predictions{% endblock %}
{% block content %}...{% endblock %}
```

Available blocks in `base.html`:

| Block | Placement / purpose |
| --- | --- |
| `title` | Document title. |
| `head_extra` | Optional page-specific head content. |
| `body_class` | Classes on `<body>`. |
| `body_attributes` | Additional body attributes, including prediction API URLs. |
| `main_class` | Page-specific classes on the shared `<main>`. |
| `content` | Page content inside `<main id="main-content">`. |
| `footer_extra` | Page-specific additions inside the shared footer. |
| `scripts` | Page-specific scripts, placed before `</body>`. |

The shared partials are `templates/_partials/navigation.html` and `templates/_partials/footer.html`. All current templates extend the base, including `teams.html`; the latter remains a placeholder and does not have a Flask page route.

## 9. Navigation and footer conventions

The navigation is semantic `<nav aria-label="Navegación principal">` with a list. The local project logo and brand link to `url_for('index')`.

| Label | Current destination/state |
| --- | --- |
| Inicio | Flask `index` route; active on the homepage. |
| Simulador | `url_for('predictions')` plus `#simulador`; active on the prediction route. |
| Selecciones | `url_for('predictions')` plus `#teamA`. |
| Grupos | Non-interactive text with “no disponible”. |
| Estadios | Non-interactive text with “no disponible”. |
| Calendario | Non-interactive text with “no disponible”. |

The active link uses `aria-current="page"` and a distinct visual style. Unavailable features must remain non-links until real routes exist; do not create dead navigation destinations.

The shared footer partial contains the Spanish copyright. The prediction page uses `footer_extra` for “Volver a página principal.” Keep page-specific footer actions in that block rather than duplicating the footer shell.

## 10. Responsive and layout conventions

- `base.css` applies `box-sizing: border-box` to all elements and pseudo-elements. The document and body have a `20rem` minimum width.
- `.container` uses the viewport width minus two page gutters and a max-width token. Reading and content variants narrow that maximum.
- CSS custom properties describe the 600px and 900px breakpoint conventions. Media queries use their equivalent `37.5rem` and `56.25rem` values; ordinary CSS custom properties cannot be substituted into media-query conditions.
- At `max-width: 37.5rem` (600px), the header stacks its brand and navigation, navigation items wrap, homepage lists/cards become one column, and the hero no longer enforces its desktop minimum height.
- At `max-width: 56.25rem` (900px), the homepage feature grid changes from four columns to two.
- The prediction panel is fluid within its gutters and caps at `42rem`; controls are full width within it.
- The homepage hero uses `100vh` with a `100svh` override at larger widths, while retaining a dark background if the video is hidden.

Browser verification of the current implementation found no horizontal overflow at 320px, 390px, 768px, or 1440px. Recheck new page content at these sizes and at both breakpoint boundaries; this observation is not a guarantee for future components or other browsers.

## 11. Accessibility and motion

Current foundations include:

- `lang="es"`, viewport metadata, semantic header/nav/main/footer, and a skip link to `#main-content`.
- `aria-label` on primary navigation, `aria-current="page"` for the active route, and non-interactive spans for unavailable pages.
- Explicit labels for `teamA` and `teamB`.
- `role="status"` and `aria-live="polite"` on catalog status and prediction result containers.
- A visible `:focus-visible` outline and the layered `--focus-ring` shadow.
- `aria-hidden="true"` and `tabindex="-1"` on the decorative background video.
- Global reduced-motion overrides for smooth scrolling, transitions, and animations; the homepage video is hidden under `prefers-reduced-motion: reduce`.
- Dark foreground text on the blue primary action, rather than low-contrast white text.

Continue to preserve keyboard focus visibility, semantic labels, accessible text equivalents for visual data, and status announcements. Contrast should be checked for each actual foreground/background pair, particularly when adding outcome colors. Recheck text contrast over the moving video; its contrast is not guaranteed by the token ratios above.

## 12. Stable JavaScript integration points

`static/script.js` is loaded only by `predictions.html`. The following IDs and body attributes are relied on by the script and tests:

| Integration point | Purpose |
| --- | --- |
| `teamA`, `teamB` | Team selectors populated from the catalog. Option values remain canonical team identifiers; visible text is localized. |
| `predictButton` | Starts `simular()`; initially disabled until the catalog loads. |
| `teamsStatus` | Catalog loading/error status. |
| `resultado` | Textual simulation result or validation/API error. |
| `data-teams-url` | Flask-generated URL for `GET /teams`. |
| `data-simulate-url` | Flask-generated URL for `POST /simular`. |

The catalog response is `{"teams": [...]}`. The prediction request sends JSON fields `equipo_a` and `equipo_b`. The success response fields consumed by the UI are `equipo_a`, `equipo_b`, `prob_a`, `prob_empate`, `prob_b`, `goles_a`, `goles_b`, and `resultado`. Error responses use `error.code` and `error.message`.

Do not change these endpoints, field names, canonical option values, DOM IDs, or `data-*` names as part of visual work. The current API does not expose Elo ratings. The current UI renders probabilities as text; no probability graph or Elo display exists. The prediction button still uses an inline `onclick="simular()"` handler.

## 13. Guidelines for future pages and components

1. Extend `base.html`; do not recreate document metadata, navigation, or footer.
2. Keep user-facing text in Spanish and retain `url_for` for Flask routes and static assets.
3. Use existing tokens, shared component classes, and container utilities before adding page-specific values.
4. Scope genuinely page-specific styles in `static/css/pages/`; keep global element rules and reusable controls in their existing layers.
5. Use semantic HTML, correctly associated labels, keyboard-operable controls, visible focus, and accessible text for graphical information.
6. Represent unavailable features as non-interactive text until a real destination or behavior exists.
7. Preserve the JavaScript contracts above. Do not duplicate the operational team catalog in presentation code.
8. Keep assets local unless a separately approved change establishes a different asset policy. Do not add a framework or build system for styling.
9. Add regression coverage for new navigation, accessibility, responsive behavior, and asset references. Do not weaken existing API or dataset integrity tests to accommodate a visual change.

## 14. Boundaries for upcoming work

| Work item | Scope boundary and dependency |
| --- | --- |
| **U08 — team metadata and flags** | Add and validate metadata for the 48 canonical team identifiers and local SVG references. Keep canonical identifiers distinct from FIFA/ISO codes, map metadata by canonical ID, and preserve the current `/teams` response unless an API change is separately approved. U08 supplies data/assets; it does not design the final match card. |
| **U03 — prediction page** | Build on the shared base, controls, panel, tokens, and navigation. Preserve selectors, IDs, data attributes, loading/error behavior, and API payload/response. The current form is vertical; a final horizontal matchup layout belongs to U03, not this foundation. Use U08 metadata if flags are included. |
| **U04 — prediction results** | Build graphical outcome visualization from the existing `prob_a`, `prob_empate`, and `prob_b` values while keeping numerical labels available to assistive technology. The current result remains text-only. Do not change statistical formulas or API fields for presentation work. |
| **U05 — responsive validation** | Apply responsive behavior to U03/U04 components using the shared gutters, containers, and 600px/900px conventions. Test overflow, wrapping, touch target size, and result readability at mobile/tablet/desktop widths and breakpoint edges. The foundation has a responsive base but does not certify future components. |
| **U06 — navigation and accessibility** | Extend the shared navigation only when destinations are operational; maintain active-state semantics and inert unavailable labels. Review keyboard flow, focus, contrast over the hero video, status announcements, reduced motion, and the remaining inline click handler. Do not imply unfinished features are available. |

## 15. Current limitations and pending improvements

- The team page is a placeholder template and has no page route.
- The navigation still marks groups, stadiums, and calendar as unavailable.
- No local flag SVGs, team metadata file, team-card component, matchup scoreboard, Elo badge, or graphical probability component exists.
- Simulation results are text-only. There is no separate simulation-in-progress state; `teamsStatus` covers catalog loading.
- The prediction page retains an inline `onclick` handler.
- `--color-success`, `--color-neutral`, `--color-danger`, `--radius-pill`, `--transition-normal`, and the numeric breakpoint tokens are defined but are not all used by current components.
- The breakpoint custom properties document the 600px/900px convention; media queries currently spell those thresholds as `37.5rem` and `56.25rem`.
- The homepage's 72% dark overlay improves the video background but does not establish a measured contrast guarantee for every frame.
- Browser responsive checks were performed in one environment; cross-browser and physical-device validation remains future work.
