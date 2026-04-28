# Implementation Tasks

## Task List

- []1. Set up CSS token system in dashboard.css
  - [x] 1.1 Create `static/dashboard.css` with the complete `:root` block containing all palette tokens (`--palette-black-900` through `--palette-border-200`)
  - [x] 1.2 Add all semantic surface tokens (`--color-bg`, `--color-surface-1/2/3`, `--color-border`, `--color-border-accent`) to `:root`
  - [x] 1.3 Add all semantic text tokens (`--color-text-primary`, `--color-text-muted`, `--color-text-dimmer`) to `:root`
  - [x] 1.4 Add all semantic accent tokens (`--color-accent`, `--color-accent-dim`, `--color-accent-faint`, `--color-secondary`, `--color-secondary-dim`) to `:root`
  - [x] 1.5 Add all semantic state tokens (`--color-warning`, `--color-warning-dim`, `--color-error`, `--color-error-dim`, `--color-info`) to `:root`
  - [x] 1.6 Add all glassmorphism tokens (`--glass-bg`, `--glass-bg-header`, `--glass-bg-card`, `--glass-bg-modal`, `--glass-bg-tooltip`, `--glass-border`, `--glass-border-hover`, `--glass-blur`, `--glass-blur-sm`, `--glass-blur-modal`) to `:root`
  - [x] 1.7 Add all typography tokens (`--font-mono`, `--font-display`, `--text-2xs` through `--text-2xl`, `--weight-regular` through `--weight-black`, `--tracking-*`, `--leading-*`) to `:root`
  - [x] 1.8 Add all spacing tokens (`--space-1` through `--space-16`) to `:root`
  - [x] 1.9 Add all border radius tokens (`--radius-none`, `--radius-sm`, `--radius-md`, `--radius-lg`, `--radius-full`) to `:root`
  - [x] 1.10 Add all z-index tokens (`--z-canvas`, `--z-panel`, `--z-panel-top`, `--z-tooltip`, `--z-toolbar`, `--z-modal`, `--z-toast`) to `:root`
  - [x] 1.11 Add all animation tokens (`--duration-instant` through `--duration-enter/exit`, `--ease-out`, `--ease-in`, `--ease-spring`, `--ease-linear`) to `:root`
  - [x] 1.12 Add layout tokens (`--toolbar-h: 48px`, `--panel-w: 320px`) and neuron visualization tokens (`--neuron-dark`, `--neuron-light`, `--conn-*`) to `:root`
  - [x] 1.13 Extract all CSS rules from the inline `<style>` block in `dashboard.html` into `dashboard.css`, converting all raw hex/px values to token references
  - [x] 1.14 Add `<link rel="stylesheet" href="{{ url_for('static', filename='dashboard.css') }}">` to the `<head>` of `dashboard.html`
  - [x] 1.15 Remove the inline `<style>` block from `dashboard.html`
  - [x] 1.16 Add global reset rules (`*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }`) and base `html, body` rules to `dashboard.css`
  - [x] 1.17 Add global thin scrollbar styling (`scrollbar-width: thin`, `scrollbar-color`, `::-webkit-scrollbar` rules) to `dashboard.css`

- [] 2. Apply glassmorphism to floating panels
  - [x] 2.1 Update `.side-panel` in `dashboard.css` with `background: var(--glass-bg)`, `backdrop-filter: blur(var(--glass-blur))`, `-webkit-backdrop-filter: blur(var(--glass-blur))`, `border: 1px solid var(--glass-border)`, and layered `box-shadow` (depth shadow + inner glow ring + top edge highlight)
  - [x] 2.2 Update `.side-panel` open/close transition to use `var(--duration-enter)` / `var(--ease-spring)` for enter and `var(--duration-exit)` / `var(--ease-in)` for exit
  - [x] 2.3 Add `.side-panel:focus-within` rule with elevated `border-color: var(--glass-border-hover)`, deeper `box-shadow`, and `z-index: var(--z-panel-top)`
  - [x] 2.4 Update `.panel-header` with `background: var(--glass-bg-header)`, `border-bottom: 1px solid var(--color-border)`, and token-based padding
  - [x] 2.5 Update `.panel-title` with `font-family: var(--font-display)`, `font-size: var(--text-2xs)`, `letter-spacing: var(--tracking-wider)`, `color: var(--color-text-muted)`
  - [x] 2.6 Update `.side-panel::after` resize grip with `border-color: var(--color-border-accent)` and opacity transition on panel hover
  - [x] 2.7 Update `.panel-close-btn` with token-based colors, `min-height: 28px`, `min-width: 28px`, and `:focus-visible` outline
  - [x] 2.8 Add `@supports not (backdrop-filter: blur(1px))` fallback block setting `.side-panel` to `background: var(--color-surface-1)` and `border-color: var(--color-border-accent)`

- [x] 3. Apply glassmorphism to toolbar
  - [x] 3.1 Update `#toolbar` with `background: var(--glass-bg-header)`, `backdrop-filter: blur(var(--glass-blur))`, `-webkit-backdrop-filter`, `border-bottom: 1px solid var(--glass-border)`, `box-shadow` (bottom glow + depth), and `z-index: var(--z-toolbar)`
  - [x] 3.2 Update `.brand-name` with `font-family: var(--font-display)`, `font-size: var(--text-md)`, `font-weight: var(--weight-black)`, `letter-spacing: var(--tracking-wider)`, `color: var(--color-accent)`, and `text-shadow: 0 0 12px rgba(0, 255, 255, 0.4)`
  - [x] 3.3 Update `.brand-sub` with `font-family: var(--font-mono)`, `font-size: var(--text-2xs)`, `color: var(--color-text-muted)`, `letter-spacing: var(--tracking-wide)`
  - [x] 3.4 Update `.toolbar-btn` with token-based `border-color`, `color`, `font-family`, `font-size`, `letter-spacing`, `min-height: 44px`, and spring transition on `border-color`, `color`, `background`, `box-shadow`
  - [x] 3.5 Update `.toolbar-btn:hover` with `border-color: var(--color-accent)`, `color: var(--color-accent)`, and `box-shadow: 0 0 8px rgba(0, 255, 255, 0.15)`
  - [x] 3.6 Update `.toolbar-btn.active` / `.btn-primary` with `background: var(--color-accent-faint)` and accent border/color tokens
  - [x] 3.7 Update `.toolbar-btn.btn-danger` with `border-color: var(--color-error)`, `color: var(--color-error)`, and hover background
  - [x] 3.8 Update `.training-progress-bar` with `background: linear-gradient(90deg, var(--color-accent-dim), var(--color-accent))`, `border-radius: var(--radius-full)`, `transition: width var(--duration-slow) var(--ease-linear)`, and `box-shadow` glow
  - [x] 3.9 Update `.status-dot` with `background: var(--color-accent)` (idle), `.busy` with `var(--color-warning)`, `.error` with `var(--color-error)`, and `border-radius: var(--radius-full)`
  - [x] 3.10 Update `.toolbar-sep` with `background: var(--color-border-accent)` token

- [x] 4. Apply glassmorphism to modals and tooltip
  - [x] 4.1 Update `.neuron-modal` and `.training-modal` scrim with `background: rgba(5, 9, 5, 0.6)`, `backdrop-filter: blur(4px)`, `-webkit-backdrop-filter: blur(4px)`, `z-index: var(--z-modal)`, and `transition: opacity var(--duration-normal) var(--ease-out)`
  - [x] 4.2 Update `.neuron-modal-content` and `.training-modal-content` with `background: var(--glass-bg-modal)`, `backdrop-filter: blur(var(--glass-blur-modal))`, `-webkit-backdrop-filter`, `border: 1px solid var(--glass-border)`, `border-radius: var(--radius-md)`, and layered `box-shadow`
  - [x] 4.3 Add modal content enter animation: `transform: scale(0.95)` default, `transform: scale(1)` when `.open`, with `transition: transform var(--duration-enter) var(--ease-spring), opacity var(--duration-enter) var(--ease-out)`
  - [x] 4.4 Update `.modal-title` with `font-family: var(--font-display)`, `font-size: var(--text-sm)`, `letter-spacing: var(--tracking-wider)`, `color: var(--color-secondary)`, `margin-bottom: var(--space-4)`
  - [x] 4.5 Update `.modal-close-btn` with token-based colors, `min-height: 28px`, `min-width: 28px`, hover `color: var(--color-error)`, and `:focus-visible` outline
  - [x] 4.6 Update `.nd-name-input` and training form inputs with `background: var(--color-surface-2)`, `border: 1px solid var(--color-border-accent)`, `color: var(--color-text-primary)`, `font-family: var(--font-mono)`, focus `border-color: var(--color-accent)` and focus `box-shadow`
  - [x] 4.7 Update `.viz-tooltip` with `background: var(--glass-bg-tooltip)`, `backdrop-filter: blur(var(--glass-blur-sm))`, `-webkit-backdrop-filter`, `border: 1px solid var(--glass-border)`, `border-radius: var(--radius-sm)`, `z-index: var(--z-tooltip)`, and `box-shadow`
  - [x] 4.8 Add `.viz-tooltip` to the `@supports not (backdrop-filter)` fallback block with `background: var(--color-surface-1)`

- [x] 5. Apply glass treatment to metric cards and log terminal
  - [x] 5.1 Update `.metric-card` with `background: var(--glass-bg-card)`, `backdrop-filter: blur(var(--glass-blur-sm))`, `-webkit-backdrop-filter`, `border: 1px solid var(--color-border)`, `border-radius: var(--radius-sm)`, `padding: var(--space-2) var(--space-3)`, and hover transition
  - [x] 5.2 Add `.metric-card:hover` with `border-color: var(--glass-border)` and `box-shadow: 0 2px 12px rgba(0, 0, 0, 0.4)`
  - [x] 5.3 Update `.metric-label` with `font-family: var(--font-mono)`, `font-size: var(--text-2xs)`, `font-weight: var(--weight-medium)`, `color: var(--color-text-muted)`, `letter-spacing: 1.5px`
  - [x] 5.4 Update `.metric-value` with `font-family: var(--font-mono)`, `font-size: 20px`, `font-weight: var(--weight-bold)`, `font-variant-numeric: tabular-nums`, `transition: color var(--duration-slow) var(--ease-out)`
  - [x] 5.5 Add `text-shadow` glow to `.metric-green` (`rgba(0, 255, 255, 0.3)`), `.metric-cyan` (`rgba(0, 255, 110, 0.3)`), `.metric-amber` (`rgba(255, 179, 0, 0.3)`), `.metric-purple` (`rgba(192, 132, 252, 0.3)`)
  - [x] 5.6 Update `.log-output` scanline pattern to `repeating-linear-gradient(0deg, transparent, transparent 19px, rgba(0, 255, 136, 0.015) 19px, rgba(0, 255, 136, 0.015) 20px)` and token-based scrollbar colors
  - [x] 5.7 Update `.log-line` with `font-family: var(--font-mono)`, `font-size: var(--text-xs)`, `line-height: var(--leading-normal)`, and `animation: logFadeIn var(--duration-fast) var(--ease-out)`
  - [x] 5.8 Add `@keyframes logFadeIn` with `from { opacity: 0; transform: translateX(-2px); }` to `to { opacity: 1; transform: translateX(0); }`
  - [x] 5.9 Update `.log-ts`, `.log-pfx` with token-based colors and font properties
  - [x] 5.10 Update all `.log-line.*` type color rules to use semantic tokens (`var(--color-text-primary)`, `var(--color-secondary)`, `var(--color-accent)`, `var(--color-warning)`, `var(--color-error)`, `var(--color-text-muted)`, `var(--color-border-accent)`)
  - [x] 5.11 Update `.log-input-bar` with `background: var(--glass-bg-header)`, `border-top: 1px solid var(--color-border)`, token-based padding and gap
  - [x] 5.12 Update `.log-prompt` with `color: var(--color-accent)`, `font-weight: var(--weight-bold)`, `font-family: var(--font-mono)`
  - [x] 5.13 Update `.log-input` with `color: var(--color-text-primary)`, `caret-color: var(--color-accent)`, `min-height: 44px`, placeholder `color: var(--color-text-muted)`
  - [x] 5.14 Update `.quick-btn` with `background: var(--color-surface-2)`, `border: 1px solid var(--color-border)`, `color: var(--color-text-muted)`, `font-family: var(--font-mono)`, `font-size: var(--text-2xs)`, hover accent colors, and `:focus-visible` outline
  - [x] 5.15 Update `.crash-box` with token-based colors (`var(--color-error)`) and spacing tokens
  - [x] 5.16 Add `.metric-card` to the `@supports not (backdrop-filter)` fallback block

- [x] 6. Apply token system to drawing panel and image panel
  - [x] 6.1 Update `.drawing-canvas` with `border: 2px solid var(--glass-border)`, `border-radius: var(--radius-sm)`, and `transition: border-color var(--duration-fast) var(--ease-out), box-shadow var(--duration-fast) var(--ease-out)`
  - [x] 6.2 Add `.drawing-canvas:hover, .drawing-canvas:focus` with `border-color: var(--color-accent-dim)` and `box-shadow: 0 0 12px rgba(0, 255, 255, 0.15)`
  - [x] 6.3 Update `.drawing-digit` with `font-family: var(--font-mono)`, `color: var(--color-secondary)`, `text-shadow: 0 0 12px rgba(0, 255, 110, 0.4)`, `transition: color var(--duration-slow) var(--ease-out)`
  - [x] 6.4 Update `.drawing-confidence` with `color: var(--color-warning)`, `font-family: var(--font-mono)`, `font-variant-numeric: tabular-nums`
  - [x] 6.5 Update `.digit-btn` with `background: var(--color-surface-2)`, `border: 1px solid var(--color-border-accent)`, `color: var(--color-text-muted)`, hover `border-color: var(--color-warning)`, hover `color: var(--color-warning)`, hover `background: rgba(255, 179, 0, 0.08)`, and `:focus-visible` outline using `var(--color-warning)`
  - [x] 6.6 Update `.img-mode-train` with `background: rgba(0, 255, 136, 0.12)`, `color: var(--color-accent)`, `border: 1px solid var(--color-accent-dim)`
  - [x] 6.7 Update `.img-mode-test` with `background: rgba(0, 229, 255, 0.10)`, `color: var(--color-secondary)`, `border: 1px solid var(--color-secondary-dim)`
  - [x] 6.8 Update `.img-mode-predict` with `background: rgba(255, 179, 0, 0.10)`, `color: var(--color-warning)`, `border: 1px solid var(--color-warning-dim)`
  - [x] 6.9 Update `.img-mode-idle` with `background: transparent`, `color: var(--color-text-muted)`, `border: 1px solid var(--color-border-accent)`
  - [x] 6.10 Update `.correction-label` with `color: var(--color-warning)`, `font-size: var(--text-2xs)`, `letter-spacing: var(--tracking-normal)`
  - [x] 6.11 Update `.img-mode-badge` base rule with `font-family: var(--font-mono)`, `font-size: var(--text-2xs)`, `font-weight: var(--weight-bold)`, `letter-spacing: var(--tracking-wide)`, `padding: 2px var(--space-2)`, `border-radius: var(--radius-sm)`

- [x] 7. Implement animation and transition system
  - [x] 7.1 Verify all `transition` declarations in `dashboard.css` only animate `transform`, `opacity`, `color`, `background-color`, `border-color`, or `box-shadow` — fix any violations
  - [x] 7.2 Verify all `transition-duration` and `animation-duration` values are `0ms` or within `[150ms, 400ms]` — fix any violations
  - [x] 7.3 Add `@keyframes blink` for status dot: `0%, 100% { opacity: 1; } 50% { opacity: 0.2; }`
  - [x] 7.4 Add progress bar glow pulse `@keyframes progressGlow` alternating `box-shadow` from `0 0 6px var(--color-accent)` to `0 0 12px var(--color-accent)` over 1s infinite ease-in-out
  - [x] 7.5 Apply `animation: progressGlow 1s ease-in-out alternate infinite` to `.training-progress-bar` when training is active (add `.training-progress-bar.active` rule)
  - [x] 7.6 Add `@media (prefers-reduced-motion: reduce)` block that sets `animation-duration: 0.01ms !important`, `animation-iteration-count: 1 !important`, `transition-duration: 0.01ms !important` on `*, *::before, *::after`
  - [x] 7.7 Within the reduced-motion block, add `transform: none !important` override for `.side-panel`, `.neuron-modal`, `.training-modal` so panel open/close is an instant opacity toggle

- [x] 8. Implement accessibility improvements
  - [x] 8.1 Add skip link `<a class="skip-link" href="#workspace">Skip to workspace</a>` as the first child of `<body>` in `dashboard.html`
  - [x] 8.2 Add `.skip-link` CSS rule with `position: absolute`, `top: -100%`, `left: var(--space-2)`, `background: var(--color-accent)`, `color: var(--color-bg)`, `font-family: var(--font-mono)`, `font-weight: var(--weight-bold)`, `padding: var(--space-2) var(--space-4)`, `border-radius: var(--radius-sm)`, `z-index: var(--z-toast)`, and `:focus { top: var(--space-2); }` transition
  - [x] 8.3 Add global `:focus-visible` rule: `outline: 2px solid var(--color-accent); outline-offset: 2px; border-radius: var(--radius-sm);`
  - [x] 8.4 Add `:focus:not(:focus-visible) { outline: none; }` to remove default outlines replaced by `:focus-visible`
  - [x] 8.5 Add `@media (forced-colors: active)` block with high-contrast overrides: `.side-panel`, `.neuron-modal-content`, `.training-modal-content` get `border: 2px solid ButtonText; background: Canvas;`; `.toolbar-btn` gets `border: 1px solid ButtonText; color: ButtonText;`; `.toolbar-btn:hover, .toolbar-btn.active` get `background: Highlight; color: HighlightText;`
  - [x] 8.6 Audit `dashboard.html` for any interactive elements missing `aria-label` — add missing labels to icon-only buttons, panel toggles, and form inputs
  - [x] 8.7 Verify `min-height: 44px` is applied to `.toolbar-btn`, `.log-input`, and `#btn-exec` in `dashboard.css`
  - [x] 8.8 Verify all panels have `aria-label` attributes and modals have `role="dialog"`, `aria-modal="true"`, `aria-labelledby` pointing to their title elements

- [x] 9. Add responsive breakpoints
  - [x] 9.1 Add `@media (max-width: 1023px)` block: set `.side-panel { width: 280px; }` and `#panel-log { width: 280px; }`
  - [x] 9.2 Add `@media (max-width: 767px)` block: set `#toolbar { overflow-x: auto; gap: var(--space-1); padding: 0 var(--space-2); }` and `.side-panel { width: calc(100vw - 32px); max-width: 360px; }`
  - [x] 9.3 Add `@media (max-width: 479px)` block: set `.brand-sub { display: none; }`, `.toolbar-sep { display: none; }`, `.side-panel { width: calc(100vw - 16px); left: 8px !important; right: 8px !important; }`

- [x] 10. Canvas visualization enhancements (JS)
  - [x] 10.1 Locate the neuron drawing function in `templates/dashboard.html` (inline `<script>`) or the linked JS file — identify where `shadowBlur` is set for activated neurons
  - [x] 10.2 Update the neuron glow: change `shadowBlur` from `8 * activation` to `12 * activation` for neurons with `activation > 0.5`
  - [x] 10.3 Add outer glow ring for highly activated neurons (`activation > 0.8`): draw a `strokeStyle: rgba(0, 255, 255, (activation - 0.8) * 0.6)` circle at `radius = neuronRadius + 5` with `lineWidth: 1`
  - [x] 10.4 Update connection line width scaling: implement three-bucket logic — `|weight| < 0.3 → lineWidth = 0.3`, `0.3 ≤ |weight| < 0.7 → lineWidth = 0.8`, `|weight| ≥ 0.7 → lineWidth = 1.4`
  - [x] 10.5 Update connection line alpha calculation to `Math.min(Math.max(Math.abs(weight) * 0.8, 0.05), 0.9)`
  - [x] 10.6 Add empty state rendering: when no activations are present, draw decorative grid lines at 40px spacing with `strokeStyle: rgba(0, 255, 136, 0.03)`, then render help text "Run a command to see neuron activations" in `var(--color-text-dimmer)` / 11px JetBrains Mono, and sub-text "kronos.io · 784→64→32→10" in `var(--color-border-accent)` / 10px JetBrains Mono
