# Requirements Document

## Introduction

This document defines the requirements for the **UI Renewal** of kronos.io — a Neural Network Visualizer dashboard built on Flask with vanilla HTML/CSS/JS. The renewal is a pure CSS/HTML presentation layer upgrade that elevates the existing terminal/hacker aesthetic to a professional, polished glassmorphism dark-mode design without changing the Flask backend or JavaScript logic.

The three pillars of the renewal are:
1. **CSS Design Token System** — Replace all inline ad-hoc values with a complete `:root` CSS custom property system
2. **Glassmorphism Surface Language** — Panels, modals, tooltips, and cards get frosted-glass treatment with graceful degradation
3. **Accessibility & Interaction Quality** — WCAG AA contrast, visible focus rings, 44px touch targets, reduced-motion support, semantic HTML

---

## Glossary

- **Dashboard**: The kronos.io single-page application rendered by `templates/dashboard.html` and styled by `static/dashboard.css`
- **Token System**: The set of CSS custom properties defined on `:root` that serve as the single source of truth for all design values
- **Palette Token**: A raw color value defined in the `--palette-*` namespace; used only inside `:root`, never in component rules
- **Semantic Token**: A CSS custom property in the `--color-*`, `--glass-*`, `--font-*`, `--space-*`, `--radius-*`, `--z-*`, `--duration-*`, or `--ease-*` namespace that references a palette token or defines a design decision
- **Glass Surface**: A UI element styled with `backdrop-filter: blur()`, semi-transparent background, and border glow
- **Floating Panel**: A draggable, resizable `<aside>` element (`.side-panel`) that overlays the canvas workspace
- **Toolbar**: The fixed `<header id="toolbar">` bar at the top of the dashboard
- **Canvas Renderer**: The JavaScript code that draws the neural network visualization on `#viz-canvas`
- **WCAG AA**: Web Content Accessibility Guidelines 2.1 Level AA — requires ≥4.5:1 contrast for normal text, ≥3:1 for large text and UI components
- **Reduced Motion**: The `prefers-reduced-motion: reduce` CSS media query that signals the user prefers minimal animation
- **Graceful Degradation**: The `@supports not (backdrop-filter: blur(1px))` fallback that renders solid backgrounds when blur is unsupported

---

## Requirements

### Requirement 1: CSS Token System — Stylesheet Extraction

**User Story:** As a developer, I want all styles defined in a dedicated CSS file with a complete token system, so that I can restyle the entire dashboard by editing named variables rather than hunting for raw values.

#### Acceptance Criteria

1. THE Dashboard SHALL link `static/dashboard.css` via a `<link rel="stylesheet">` tag in `dashboard.html`
2. THE Dashboard SHALL remove the inline `<style>` block from `dashboard.html` after extracting all rules to `dashboard.css`
3. THE Dashboard SHALL define all palette color values as `--palette-*` CSS custom properties on `:root` in `dashboard.css`
4. THE Dashboard SHALL define semantic surface tokens (`--color-bg`, `--color-surface-1`, `--color-surface-2`, `--color-surface-3`, `--color-border`, `--color-border-accent`) on `:root`
5. THE Dashboard SHALL define semantic text tokens (`--color-text-primary`, `--color-text-muted`, `--color-text-dimmer`) on `:root`
6. THE Dashboard SHALL define semantic accent tokens (`--color-accent`, `--color-accent-dim`, `--color-accent-faint`, `--color-secondary`, `--color-secondary-dim`) on `:root`
7. THE Dashboard SHALL define semantic state tokens (`--color-warning`, `--color-warning-dim`, `--color-error`, `--color-error-dim`, `--color-info`) on `:root`
8. THE Dashboard SHALL define glassmorphism tokens (`--glass-bg`, `--glass-bg-header`, `--glass-bg-card`, `--glass-bg-modal`, `--glass-bg-tooltip`, `--glass-border`, `--glass-border-hover`, `--glass-blur`, `--glass-blur-sm`, `--glass-blur-modal`) on `:root`
9. THE Dashboard SHALL define typography tokens (`--font-mono`, `--font-display`, `--text-2xs` through `--text-2xl`, `--weight-regular` through `--weight-black`, `--tracking-*`, `--leading-*`) on `:root`
10. THE Dashboard SHALL define spacing tokens (`--space-1` through `--space-16`) on `:root` using an 8dp grid
11. THE Dashboard SHALL define border radius tokens (`--radius-none`, `--radius-sm`, `--radius-md`, `--radius-lg`, `--radius-full`) on `:root`
12. THE Dashboard SHALL define z-index tokens (`--z-canvas`, `--z-panel`, `--z-panel-top`, `--z-tooltip`, `--z-toolbar`, `--z-modal`, `--z-toast`) on `:root`
13. THE Dashboard SHALL define animation tokens (`--duration-instant` through `--duration-enter/exit`, `--ease-out`, `--ease-in`, `--ease-spring`, `--ease-linear`) on `:root`
14. THE Dashboard SHALL define neuron visualization tokens (`--neuron-dark`, `--neuron-light`, `--conn-positive`, `--conn-negative`, `--conn-neutral`, `--conn-default`) on `:root`

### Requirement 2: CSS Token System — Component Consistency

**User Story:** As a developer, I want all component style rules to reference only semantic tokens, so that a single token change propagates consistently across the entire UI.

#### Acceptance Criteria

1. WHEN a component style rule specifies a color value, THE Dashboard SHALL reference a `var(--color-*)`, `var(--glass-*)`, or `var(--conn-*)` token rather than a raw hex value
2. WHEN a component style rule specifies a spacing value (padding, margin, gap), THE Dashboard SHALL reference a `var(--space-*)` token rather than a raw pixel value
3. WHEN a component style rule specifies a z-index value, THE Dashboard SHALL reference a `var(--z-*)` token
4. WHEN a component style rule specifies an animation duration, THE Dashboard SHALL reference a `var(--duration-*)` token
5. WHEN a component style rule specifies an easing function, THE Dashboard SHALL reference a `var(--ease-*)` token
6. THE Dashboard SHALL NOT reference `var(--palette-*)` tokens in any component style rule outside of `:root`

### Requirement 3: Glassmorphism — Floating Panels

**User Story:** As a user, I want the floating panels to have a frosted-glass appearance, so that the dashboard feels polished and layered while maintaining the dark terminal aesthetic.

#### Acceptance Criteria

1. THE floating panels (`.side-panel`) SHALL use `background: var(--glass-bg)` (semi-transparent dark green)
2. THE floating panels SHALL apply `backdrop-filter: blur(var(--glass-blur))` and `-webkit-backdrop-filter: blur(var(--glass-blur))`
3. THE floating panels SHALL use `border: 1px solid var(--glass-border)` for the default border glow
4. THE floating panels SHALL use a layered `box-shadow` combining a depth shadow, inner glow ring, and top edge highlight
5. WHEN a panel receives keyboard focus within (`:focus-within`), THE panel SHALL elevate its border to `var(--glass-border-hover)` and increase box-shadow depth
6. WHEN a panel receives keyboard focus within, THE panel SHALL elevate its `z-index` to `var(--z-panel-top)`
7. THE panel header (`.panel-header`) SHALL use `background: var(--glass-bg-header)` which is more opaque than the panel body
8. WHEN a panel opens, THE panel SHALL animate from `opacity: 0, scale(0.96) translateY(-6px)` to `opacity: 1, scale(1) translateY(0)` over `var(--duration-enter)` with `var(--ease-spring)` easing
9. WHEN a panel closes, THE panel SHALL animate from `opacity: 1, scale(1) translateY(0)` to `opacity: 0, scale(0.96) translateY(-6px)` over `var(--duration-exit)` with `var(--ease-in)` easing
10. IF `backdrop-filter` is unsupported, THEN THE panels SHALL fall back to `background: var(--color-surface-1)` (solid opaque) via `@supports not (backdrop-filter: blur(1px))`

### Requirement 4: Glassmorphism — Toolbar

**User Story:** As a user, I want the toolbar to have a glass treatment that visually separates it from the canvas below, so that the navigation layer feels elevated and distinct.

#### Acceptance Criteria

1. THE toolbar (`#toolbar`) SHALL use `background: var(--glass-bg-header)` and `backdrop-filter: blur(var(--glass-blur))`
2. THE toolbar SHALL use `border-bottom: 1px solid var(--glass-border)` as a bottom edge glow
3. THE toolbar buttons (`.toolbar-btn`) SHALL have `min-height: 44px` to meet touch target requirements
4. WHEN a toolbar button is hovered, THE button SHALL transition `border-color`, `color`, and `box-shadow` over `var(--duration-fast)` with `var(--ease-out)` easing
5. THE brand name (`.brand-name`) SHALL display a `text-shadow` glow using `rgba(0, 255, 255, 0.4)`
6. WHEN the training progress bar is visible, THE progress bar SHALL display a gradient fill from `var(--color-accent-dim)` to `var(--color-accent)` with a glow `box-shadow`
7. THE status indicator dot SHALL use `var(--color-accent)` for idle, `var(--color-warning)` for busy, and `var(--color-error)` for error states

### Requirement 5: Glassmorphism — Modals and Tooltip

**User Story:** As a user, I want modals and tooltips to use the glass surface language, so that they feel consistent with the panel system and maintain visual depth.

#### Acceptance Criteria

1. THE modal content elements (`.neuron-modal-content`, `.training-modal-content`) SHALL use `background: var(--glass-bg-modal)` and `backdrop-filter: blur(var(--glass-blur-modal))`
2. THE modal content SHALL use a layered `box-shadow` with depth shadow, inner glow ring, and top edge highlight
3. THE modal scrim overlay (`.neuron-modal`, `.training-modal`) SHALL apply `backdrop-filter: blur(4px)` to blur the canvas behind the modal
4. WHEN a modal opens, THE modal content SHALL animate from `scale(0.95)` to `scale(1)` with `var(--ease-spring)` easing over `var(--duration-enter)`
5. WHEN a modal closes, THE modal content SHALL animate from `scale(1)` to `scale(0.97)` over `var(--duration-exit)` with `var(--ease-in)` easing
6. THE viz tooltip (`.viz-tooltip`) SHALL use `background: var(--glass-bg-tooltip)` and `backdrop-filter: blur(var(--glass-blur-sm))`
7. THE viz tooltip SHALL use `border: 1px solid var(--glass-border)` and a depth `box-shadow`
8. IF `backdrop-filter` is unsupported, THEN THE modal content and tooltip SHALL fall back to `background: var(--color-surface-1)` via the `@supports` fallback block

### Requirement 6: Glassmorphism — Metric Cards and Log Terminal

**User Story:** As a user, I want metric cards and the log terminal to use the glass surface language, so that the data panels feel cohesive with the rest of the dashboard.

#### Acceptance Criteria

1. THE metric cards (`.metric-card`) SHALL use `background: var(--glass-bg-card)` and `backdrop-filter: blur(var(--glass-blur-sm))`
2. WHEN a metric card is hovered, THE card SHALL display an elevated `box-shadow` and `border-color: var(--glass-border)`
3. THE metric value elements (`.metric-green`, `.metric-cyan`, `.metric-amber`, `.metric-purple`) SHALL each display a `text-shadow` glow matching their semantic color
4. THE log output area (`.log-output`) SHALL use a refined scanline background pattern via `repeating-linear-gradient`
5. THE log input bar (`.log-input-bar`) SHALL use `background: var(--glass-bg-header)`
6. THE quick command buttons (`.quick-btn`) SHALL use `var(--color-surface-2)` background and transition to `var(--color-accent)` border and color on hover
7. IF `backdrop-filter` is unsupported, THEN THE metric cards SHALL fall back to `background: var(--color-surface-1)` via the `@supports` fallback block

### Requirement 7: Glassmorphism — Drawing Panel and Image Panel

**User Story:** As a user, I want the drawing canvas and image panel to use token-based styling, so that they are visually consistent with the rest of the dashboard.

#### Acceptance Criteria

1. THE drawing canvas (`.drawing-canvas`) SHALL use `border: 2px solid var(--glass-border)` as its default border
2. WHEN the drawing canvas is hovered or focused, THE canvas SHALL transition to `border-color: var(--color-accent-dim)` and display a `box-shadow` glow
3. THE drawing digit result (`.drawing-digit`) SHALL display `text-shadow: 0 0 12px rgba(0, 255, 110, 0.4)` using `var(--color-secondary)`
4. THE digit correction buttons (`.digit-btn`) SHALL use `var(--color-warning)` border and color on hover
5. THE image mode badges (`.img-mode-train`, `.img-mode-test`, `.img-mode-predict`, `.img-mode-idle`) SHALL use semantic color tokens for background, color, and border in each variant
6. THE correction row label (`.correction-label`) SHALL use `var(--color-warning)` color

### Requirement 8: Animation and Transition System

**User Story:** As a user, I want all animations to feel smooth and purposeful, so that the UI communicates state changes clearly without feeling sluggish or distracting.

#### Acceptance Criteria

1. ALL CSS transition durations in `dashboard.css` SHALL be either `0ms` or within the range `150ms` to `400ms` inclusive
2. ALL CSS transitions SHALL only animate `transform`, `opacity`, `color`, `background-color`, `border-color`, or `box-shadow` — never `width`, `height`, `top`, `left`, `right`, `bottom`, `padding`, or `margin`
3. THE log line entry animation (`@keyframes logFadeIn`) SHALL animate from `opacity: 0, translateX(-2px)` to `opacity: 1, translateX(0)` over `var(--duration-fast)` (150ms)
4. THE progress bar glow pulse (`@keyframes`) SHALL alternate `box-shadow` between `0 0 6px` and `0 0 12px` using `var(--color-accent)` over 1s infinite
5. WHEN `prefers-reduced-motion: reduce` is active, THE Dashboard SHALL set all `animation-duration` and `transition-duration` to `0.01ms` and disable transform animations on panels and modals

### Requirement 9: Accessibility — Focus and Keyboard Navigation

**User Story:** As a keyboard user, I want all interactive elements to have visible focus indicators and accessible names, so that I can navigate and operate the dashboard without a mouse.

#### Acceptance Criteria

1. THE Dashboard SHALL include a skip link (`<a class="skip-link" href="#workspace">`) as the first focusable element in `dashboard.html`
2. WHEN the skip link receives focus, THE skip link SHALL become visible by transitioning from `top: -100%` to `top: var(--space-2)`
3. ALL interactive elements SHALL display a `:focus-visible` outline of `2px solid var(--color-accent)` with `outline-offset: 2px`
4. EVERY interactive element in the DOM SHALL have an accessible name via `aria-label`, `aria-labelledby`, visible text content, or an associated `<label>` element
5. THE modal dialogs SHALL trap keyboard focus (Tab/Shift+Tab) within the modal content while open
6. WHEN the Escape key is pressed while a modal is open, THE modal SHALL close
7. THE semantic HTML structure SHALL use `<header>`, `<main>`, `<aside>`, `<nav>`, `role="dialog"`, `role="log"`, and `role="application"` landmark roles

### Requirement 10: Accessibility — Contrast and Touch Targets

**User Story:** As a user with visual or motor impairments, I want sufficient color contrast and large enough touch targets, so that I can read and interact with the dashboard comfortably.

#### Acceptance Criteria

1. ALL primary text/background color pairs SHALL meet WCAG AA contrast ratio of ≥4.5:1
2. ALL UI component color pairs (borders, icons, status dots) SHALL meet WCAG AA contrast ratio of ≥3:1 against adjacent backgrounds
3. ALL primary interactive elements (`.toolbar-btn`, `.log-input`, `#btn-exec`) SHALL have `min-height: 44px`
4. WHEN `forced-colors: active` media query is active, THE Dashboard SHALL apply high-contrast overrides using system color keywords (`ButtonText`, `Canvas`, `Highlight`, `HighlightText`) for panels and buttons
5. THE log line types SHALL use both color AND prefix text to convey type information, not color alone
6. THE status indicator SHALL use both a colored dot AND a text label to convey status, not color alone

### Requirement 11: Canvas Visualization Enhancements

**User Story:** As a user, I want the neural network canvas to display richer visual feedback for neuron activations and connection weights, so that I can better understand the network's behavior at a glance.

#### Acceptance Criteria

1. WHEN a neuron has activation > 0.5, THE Canvas Renderer SHALL apply `shadowBlur` of `12 * activation` (increased from the previous `8 * activation`)
2. WHEN a neuron has activation > 0.8, THE Canvas Renderer SHALL draw an additional outer glow ring with `strokeStyle: rgba(0, 255, 255, (activation - 0.8) * 0.6)` at radius `neuronRadius + 5`
3. THE Canvas Renderer SHALL scale connection line width by weight magnitude: `0.0–0.3 → 0.3px`, `0.3–0.7 → 0.8px`, `0.7–1.0 → 1.4px`
4. THE Canvas Renderer SHALL set connection line alpha as `clamp(|weight| * 0.8, 0.05, 0.9)`
5. WHEN no neuron activations are present, THE Canvas Renderer SHALL render an empty state with help text ("Run a command to see neuron activations"), sub-text ("kronos.io · 784→64→32→10"), and decorative grid lines at 40px spacing with `strokeStyle: rgba(0, 255, 136, 0.03)`

### Requirement 12: Responsive Breakpoints

**User Story:** As a user on a smaller screen, I want the dashboard to adapt gracefully, so that panels and the toolbar remain usable even on non-standard display sizes.

#### Acceptance Criteria

1. WHEN viewport width is ≤ 1023px, THE Dashboard SHALL set `.side-panel` and `#panel-log` width to `280px`
2. WHEN viewport width is ≤ 767px, THE toolbar (`#toolbar`) SHALL scroll horizontally with `overflow-x: auto` and panels SHALL use `width: calc(100vw - 32px)` with `max-width: 360px`
3. WHEN viewport width is ≤ 479px, THE Dashboard SHALL hide `.brand-sub` and `.toolbar-sep` elements and set panels to `width: calc(100vw - 16px)` pinned to the viewport edges

### Requirement 13: Graceful Degradation

**User Story:** As a user on a browser that does not support `backdrop-filter`, I want the UI to remain fully readable and usable, so that the glassmorphism treatment does not break the dashboard.

#### Acceptance Criteria

1. THE Dashboard SHALL include an `@supports not (backdrop-filter: blur(1px))` block in `dashboard.css`
2. WITHIN the `@supports` fallback block, THE Dashboard SHALL set `.side-panel`, `.neuron-modal-content`, `.training-modal-content`, `.viz-tooltip`, and `.metric-card` to `background: var(--color-surface-1)` (solid opaque)
3. WITHIN the `@supports` fallback block, THE Dashboard SHALL set `.panel-header` to `background: var(--color-surface-2)`
4. WITHIN the `@supports` fallback block, THE Dashboard SHALL set border colors to `var(--color-border-accent)` for all glass surfaces
5. WHEN `backdrop-filter` is unsupported, THE text contrast ratio on all glass surfaces SHALL remain ≥4.5:1 using the solid fallback backgrounds

---

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system — essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: No Raw Hex Values in Component Rules

*For any* CSS rule in `dashboard.css` that is not inside the `:root` block, the rule's value declarations SHALL NOT contain a raw hex color value (matching `/#[0-9a-fA-F]{3,8}/`).

**Validates: Requirements 2.1, 2.6**

### Property 2: No Raw Spacing Pixels in Component Rules

*For any* CSS rule in `dashboard.css` that sets `padding`, `margin`, or `gap` outside of `:root`, the value SHALL reference a `var(--space-*)` token rather than a raw pixel value.

**Validates: Requirements 2.2**

### Property 3: Animation Duration Range

*For any* `transition-duration` or `animation-duration` value declared in `dashboard.css`, the value SHALL be either `0ms` or within the closed range `[150ms, 400ms]`.

**Validates: Requirements 8.1**

### Property 4: Transform/Opacity-Only Transitions

*For any* `transition` declaration in `dashboard.css`, the animated properties SHALL be limited to `transform`, `opacity`, `color`, `background-color`, `border-color`, and `box-shadow`.

**Validates: Requirements 8.2**

### Property 5: Accessible Name Coverage

*For any* interactive element in the rendered DOM (buttons, inputs, links, elements with interactive roles), the element SHALL have a non-empty accessible name derivable from `aria-label`, `aria-labelledby`, visible text content, or an associated `<label>`.

**Validates: Requirements 9.4**

### Property 6: WCAG AA Text Contrast

*For any* text element rendered in the Dashboard, the contrast ratio between the element's computed foreground color and its computed background color SHALL be ≥4.5:1.

**Validates: Requirements 10.1**

### Property 7: Primary Touch Target Height

*For any* primary interactive element (`.toolbar-btn`, `.log-input`, `#btn-exec`) rendered in the Dashboard, the element's `getBoundingClientRect().height` SHALL be ≥44px.

**Validates: Requirements 10.3**

### Property 8: Glassmorphism Fallback Readability

*For any* glass surface element (`.side-panel`, `.neuron-modal-content`, `.training-modal-content`, `.viz-tooltip`, `.metric-card`) when `backdrop-filter` is unsupported, the element's background SHALL be a solid opaque color and the text contrast ratio SHALL remain ≥4.5:1.

**Validates: Requirements 13.2, 13.5**

### Property 9: Metric Value Glow Consistency

*For any* metric value element with a semantic color class (`.metric-green`, `.metric-cyan`, `.metric-amber`, `.metric-purple`), the element SHALL have a `text-shadow` property whose color matches the element's `color` property.

**Validates: Requirements 6.3**

### Property 10: Connection Line Width Scaling

*For any* connection weight magnitude `w` in the Canvas Renderer, the rendered line width SHALL be `0.3` when `w < 0.3`, `0.8` when `0.3 ≤ w < 0.7`, and `1.4` when `w ≥ 0.7`.

**Validates: Requirements 11.3**

### Property 11: Neuron Glow Scaling

*For any* neuron activation value `a > 0.5`, the Canvas Renderer SHALL apply `shadowBlur = 12 * a`, and for any `a > 0.8` an additional outer glow ring SHALL be drawn.

**Validates: Requirements 11.1, 11.2**
