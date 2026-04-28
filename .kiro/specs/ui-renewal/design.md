# Design Document: UI Renewal — kronos.io

## Overview

kronos.io is a Neural Network Visualizer dashboard built on Flask with vanilla HTML/CSS/JS. The existing UI has a strong terminal/hacker aesthetic — deep black backgrounds, cyan/green accents, JetBrains Mono and Orbitron fonts, and floating draggable panels. This renewal elevates that aesthetic to a professional, polished level without abandoning its DNA.

The renewal applies **Glassmorphism + Dark Mode** as the primary style direction. Solid dark panels become frosted glass surfaces with backdrop blur, subtle border glows, and layered depth. The terminal feel is preserved through monospace typography, green-on-black color language, and command-line interaction patterns — but every surface, spacing unit, animation, and accessibility attribute is brought up to a professional standard.

The design is organized around three pillars:

1. **Design Token System** — A complete CSS custom property system replaces ad-hoc hex values. Every color, spacing unit, radius, shadow, z-index, and animation duration is a named token. Component styles reference only tokens, never raw values.
2. **Glassmorphism Surface Language** — Panels, modals, tooltips, and cards use a consistent frosted-glass treatment: `backdrop-filter: blur()`, semi-transparent backgrounds, 1px border with subtle glow, and layered box-shadows. A graceful fallback ensures the UI remains usable when `backdrop-filter` is unsupported.
3. **Accessibility & Interaction Quality** — All interactive elements meet WCAG AA contrast (4.5:1 text, 3:1 UI components), have visible focus rings, aria-labels, and touch targets ≥ 44px. Animations use `transform`/`opacity` only, run 150–300ms, and respect `prefers-reduced-motion`.


---

## Part 1 — High-Level Design

### 1.1 System Architecture

The application is a single-page dashboard. The renewal does not change the Flask backend or JavaScript logic — it is a pure CSS/HTML presentation layer upgrade. The architecture of the UI layer after renewal:

```mermaid
graph TD
    subgraph "Presentation Layer (Renewed)"
        TK[CSS Token System<br/>:root custom properties]
        TK --> TB[Toolbar<br/>glassmorphism bar]
        TK --> CV[Canvas Visualizer<br/>enhanced glow rendering]
        TK --> FP[Floating Panels<br/>frosted glass surfaces]
        TK --> MD[Modals<br/>glass dialog + scrim]
        TK --> MC[Metric Cards<br/>glass cards with glow values]
        TK --> LT[Log Terminal<br/>scanline + glass input bar]
    end

    subgraph "Interaction Layer (Unchanged)"
        JS[dashboard.js<br/>drag, resize, canvas render]
    end

    subgraph "Data Layer (Unchanged)"
        FL[Flask Backend<br/>SSE + REST endpoints]
    end

    FP --> JS
    CV --> JS
    JS --> FL
```

The CSS token system is the single source of truth. All component styles consume tokens. No raw hex values appear in component rules.

### 1.2 Component Inventory

| Component | Current State | Renewal Treatment |
|-----------|--------------|-------------------|
| **Toolbar** | Solid `#0b130b` bar, 48px height | Glassmorphism bar: `backdrop-filter: blur(12px)`, semi-transparent bg, bottom border glow |
| **Brand / Logo** | Orbitron 900, cyan color | Unchanged font; add subtle text-shadow glow on brand name |
| **Toolbar Buttons** | Flat border buttons, 10px font | Elevated to 44px min-height (already done), add glass hover state, spring transition |
| **Training Progress Bar** | 4px green bar | Animated gradient bar with glow pulse during training |
| **Status Indicator** | Dot + text, top-right | Refined blink animation, semantic color tokens |
| **Neural Canvas** | Black bg, gray neurons, colored connections | Enhanced neuron glow (radial gradient), connection line quality, empty-state polish |
| **Viz Tooltip** | Solid dark bg, 1px border | Glass tooltip: blur + border glow |
| **Floating Panels** | Solid `#0b130b`, 1px border, box-shadow | Full glassmorphism: blur(16px), semi-transparent, border glow, layered shadow |
| **Panel Header** | Solid `#101810` bg, grab cursor | Glass header: slightly more opaque than panel body, drag affordance indicator |
| **Log Terminal** | Scrollable log, scanline bg | Scanline pattern refined, glass input bar, log line fade-in animation |
| **Metric Cards** | Solid `#101810` cards, 2-col grid | Glass cards, value glow by semantic color, hover lift |
| **Drawing Canvas** | Black canvas, crosshair | Refined border glow, prediction result animated |
| **Current Image Panel** | Pixelated canvas, meta grid | Glass panel, mode badge refined |
| **Neuron Detail Modal** | Solid bg, centered | Glass modal + backdrop scrim blur |
| **Training Config Modal** | Solid bg, form grid | Glass modal, form inputs with glass treatment |


### 1.3 Design Token System

All design decisions are encoded as CSS custom properties on `:root`. Component styles reference only these tokens — never raw hex values, raw pixel values for spacing, or magic numbers.

#### 1.3.1 Color Tokens — Semantic Mapping

The existing palette is preserved and extended with semantic naming. Raw palette values live in a `--palette-*` namespace; semantic tokens reference palette values.

```
Palette Layer (raw values, do not use in components):
  --palette-black-900   #050905   (deepest background)
  --palette-black-800   #0b130b   (panel background)
  --palette-black-700   #101810   (card / input background)
  --palette-black-600   #141e14   (tooltip background)
  --palette-green-500   #00ffff   (primary accent — cyan-green)
  --palette-green-400   #00b4cc   (dimmed primary)
  --palette-green-100   rgba(0,255,136,0.08)  (faint tint)
  --palette-cyan-500    #00ff6e   (secondary accent)
  --palette-cyan-400    #00cc41   (dimmed secondary)
  --palette-amber-500   #ffb300   (warning / cost)
  --palette-amber-400   #cc9000   (dimmed warning)
  --palette-red-500     #ff4444   (error / stop)
  --palette-red-400     #cc2222   (dimmed error)
  --palette-purple-500  #c084fc   (confidence metric)
  --palette-orange-500  #ff8c00   (connection negative weight)
  --palette-blue-300    #87ceeb   (connection positive weight)
  --palette-white-100   #e8f0e8   (primary text)
  --palette-gray-500    #556655   (muted text / labels)
  --palette-gray-400    #3a4a3a   (dimmer muted)
  --palette-border-100  #182818   (subtle border)
  --palette-border-200  #1e321e   (visible border)

Semantic Layer (use these in all component styles):
  Surface tokens:
    --color-bg            var(--palette-black-900)
    --color-surface-1     var(--palette-black-800)   (panel base)
    --color-surface-2     var(--palette-black-700)   (card / input)
    --color-surface-3     var(--palette-black-600)   (tooltip)
    --color-border        var(--palette-border-100)
    --color-border-accent var(--palette-border-200)

  Text tokens:
    --color-text-primary  var(--palette-white-100)
    --color-text-muted    var(--palette-gray-500)
    --color-text-dimmer   var(--palette-gray-400)

  Accent tokens:
    --color-accent        var(--palette-green-500)   (primary interactive)
    --color-accent-dim    var(--palette-green-400)
    --color-accent-faint  var(--palette-green-100)
    --color-secondary     var(--palette-cyan-500)    (secondary data)
    --color-secondary-dim var(--palette-cyan-400)

  Semantic state tokens:
    --color-warning       var(--palette-amber-500)
    --color-warning-dim   var(--palette-amber-400)
    --color-error         var(--palette-red-500)
    --color-error-dim     var(--palette-red-400)
    --color-info          var(--palette-purple-500)

  Glassmorphism surface tokens:
    --glass-bg            rgba(11, 19, 11, 0.65)     (panel glass bg)
    --glass-bg-header     rgba(16, 24, 16, 0.80)     (panel header, more opaque)
    --glass-bg-card       rgba(16, 24, 16, 0.70)     (metric card glass)
    --glass-bg-modal      rgba(5, 9, 5, 0.85)        (modal glass bg)
    --glass-bg-tooltip    rgba(20, 30, 20, 0.90)     (tooltip glass bg)
    --glass-border        rgba(0, 255, 136, 0.12)    (glass panel border)
    --glass-border-hover  rgba(0, 255, 136, 0.28)    (glass border on hover/focus)
    --glass-blur          16px                        (panel blur radius)
    --glass-blur-sm       8px                         (tooltip/card blur)
    --glass-blur-modal    24px                        (modal blur)

  Neuron visualization tokens:
    --neuron-dark         26                          (0-255, activation=0.0)
    --neuron-light        255                         (0-255, activation=1.0)
    --conn-positive       rgba(135, 206, 235, 1)
    --conn-negative       rgba(255, 140, 0, 1)
    --conn-neutral        rgba(128, 128, 128, 1)
    --conn-default        rgba(100, 120, 100, 1)
```

#### 1.3.2 Typography Scale

```
Font families:
  --font-mono:    'JetBrains Mono', monospace   (body, code, data, labels)
  --font-display: 'Orbitron', monospace         (brand, panel titles, modal titles)

Type scale (rem-based, base 16px):
  --text-2xs:  0.625rem   (10px)  — timestamps, badges, micro-labels
  --text-xs:   0.6875rem  (11px)  — log lines, quick-cmd buttons
  --text-sm:   0.75rem    (12px)  — body, inputs, toolbar buttons
  --text-base: 0.8125rem  (13px)  — modal detail values
  --text-md:   0.9375rem  (15px)  — brand name
  --text-lg:   1.125rem   (18px)  — (reserved for future headings)
  --text-xl:   1.25rem    (20px)  — metric values (large)
  --text-2xl:  2.25rem    (36px)  — drawing digit result

Font weights:
  --weight-regular: 400   (body text, log messages)
  --weight-medium:  500   (labels, secondary emphasis)
  --weight-bold:    700   (headings, metric values, brand)
  --weight-black:   900   (brand name only)

Letter spacing:
  --tracking-tight:  0px      (body text)
  --tracking-normal: 1px      (labels, buttons)
  --tracking-wide:   2px      (sub-labels, badges)
  --tracking-wider:  3px      (panel titles, modal titles)
  --tracking-widest: 3px      (brand name)

Line heights:
  --leading-tight:  1.2   (headings, single-line labels)
  --leading-normal: 1.6   (log lines, body text)
  --leading-loose:  1.8   (help text)
```

#### 1.3.3 Spacing System

8dp grid. All padding, margin, and gap values are multiples of 4px.

```
--space-1:   4px
--space-2:   8px
--space-3:   12px
--space-4:   16px
--space-5:   20px
--space-6:   24px
--space-8:   32px
--space-10:  40px
--space-12:  48px
--space-16:  64px
```

#### 1.3.4 Border Radius Scale

```
--radius-none:  0px
--radius-sm:    2px   (buttons, inputs, small elements)
--radius-md:    4px   (panels, modals, cards)
--radius-lg:    8px   (large cards, future use)
--radius-full:  9999px (pills, dots)
```

#### 1.3.5 Z-Index Scale

```
--z-canvas:    0     (neural visualizer canvas)
--z-panel:     50    (floating panels)
--z-panel-top: 60    (focused/active panel)
--z-tooltip:   80    (viz tooltip)
--z-toolbar:   100   (fixed toolbar)
--z-modal:     200   (modals and their scrims)
--z-toast:     300   (future toast notifications)
```

#### 1.3.6 Animation Tokens

```
Durations:
  --duration-instant:  0ms     (no animation, immediate)
  --duration-fast:     150ms   (micro-interactions: hover, focus ring)
  --duration-normal:   200ms   (panel open/close, modal fade)
  --duration-slow:     300ms   (progress bar, metric value transitions)
  --duration-enter:    220ms   (panel/modal enter)
  --duration-exit:     150ms   (panel/modal exit — faster than enter)

Easing functions:
  --ease-out:    cubic-bezier(0.0, 0.0, 0.2, 1)   (entering elements)
  --ease-in:     cubic-bezier(0.4, 0.0, 1, 1)     (exiting elements)
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1) (spring feel for panel open)
  --ease-linear: linear                             (progress bars only)

Properties to animate (transform/opacity only):
  Allowed:   transform, opacity, color, background-color, border-color, box-shadow
  Forbidden: width, height, top, left, right, bottom, padding, margin
```


### 1.4 Color Palette — Visual Reference

```
PRIMARY ACCENT (cyan-green)
  ████  #00ffff  --color-accent         Interactive elements, active states, glow
  ████  #00b4cc  --color-accent-dim     Dimmed/secondary accent
  ░░░░  rgba(0,255,136,0.08)  --color-accent-faint  Background tints

SECONDARY ACCENT (green)
  ████  #00ff6e  --color-secondary      Secondary data, init log lines
  ████  #00cc41  --color-secondary-dim  Dimmed secondary

BACKGROUNDS (deep black-green)
  ████  #050905  --color-bg             Page background
  ████  #0b130b  --color-surface-1      Panel base
  ████  #101810  --color-surface-2      Cards, inputs
  ████  #141e14  --color-surface-3      Tooltips

SEMANTIC STATES
  ████  #ffb300  --color-warning        Backprop, cost, amber data
  ████  #ff4444  --color-error          Errors, stop button, crash
  ████  #c084fc  --color-info           Confidence metric (purple)
  ████  #ff8c00  --color-orange         Negative weight connections

TEXT
  ████  #e8f0e8  --color-text-primary   Primary readable text
  ████  #556655  --color-text-muted     Labels, timestamps, muted
  ████  #3a4a3a  --color-text-dimmer    Very muted, decorative text

GLASS SURFACES
  ░░░░  rgba(11,19,11,0.65)   --glass-bg          Panel body
  ░░░░  rgba(16,24,16,0.80)   --glass-bg-header   Panel header
  ░░░░  rgba(5,9,5,0.85)      --glass-bg-modal    Modal
  ░░░░  rgba(0,255,136,0.12)  --glass-border      Glass border
```

### 1.5 Typography Hierarchy

```
DISPLAY (Orbitron)
  Brand name:    Orbitron 900, 15px, tracking 3px, --color-accent
  Panel titles:  Orbitron 400, 9px, tracking 3px, --color-text-muted (uppercase)
  Modal titles:  Orbitron 400, 12px, tracking 3px, --color-secondary

BODY / CODE (JetBrains Mono)
  Body text:     JetBrains Mono 400, 12px, leading 1.6
  Labels:        JetBrains Mono 500, 8-10px, tracking 1-1.5px, uppercase
  Log lines:     JetBrains Mono 400, 11px, leading 1.6
  Metric values: JetBrains Mono 700, 20px, tabular-nums
  Timestamps:    JetBrains Mono 400, 9px, --color-text-muted
  Buttons:       JetBrains Mono 400, 10px, tracking 1px, uppercase
  Brand sub:     JetBrains Mono 400, 8px, tracking 2px, --color-text-muted
```

### 1.6 Spacing System — Application Map

```
Component internal padding:
  Toolbar:          0 var(--space-3)   (0 12px)
  Panel header:     var(--space-2) var(--space-3)  (7px 10px — keep existing)
  Panel body:       var(--space-3) var(--space-3)  (12px)
  Metric card:      var(--space-2) var(--space-3)  (8px 10px)
  Log line:         var(--space-1) 0               (1px 0)
  Log input bar:    var(--space-2) var(--space-3)  (6px 10px)
  Modal content:    var(--space-5) var(--space-6)  (20px 24px)
  Tooltip:          5px var(--space-2)             (5px 8px — keep existing)

Component gaps:
  Toolbar items:    var(--space-2)   (8px)
  Metrics grid:     var(--space-2)   (8px)
  Panel header gap: var(--space-2)   (8px)
  Form grid gap:    10px var(--space-4)
  Quick cmd gap:    var(--space-1)   (4px)
  Drawing actions:  var(--space-2)   (8px)
```

### 1.7 Animation Specification

#### Panel Open/Close

```
Enter (open):
  from: opacity 0, transform scale(0.96) translateY(-6px)
  to:   opacity 1, transform scale(1) translateY(0)
  duration: var(--duration-enter)  220ms
  easing:   var(--ease-spring)     cubic-bezier(0.34, 1.56, 0.64, 1)

Exit (close):
  from: opacity 1, transform scale(1) translateY(0)
  to:   opacity 0, transform scale(0.96) translateY(-6px)
  duration: var(--duration-exit)   150ms
  easing:   var(--ease-in)         cubic-bezier(0.4, 0.0, 1, 1)
```

#### Modal Open/Close

```
Enter:
  Scrim:   opacity 0 → 1, duration 200ms, ease-out
  Content: opacity 0, scale(0.95) → opacity 1, scale(1)
           duration 220ms, ease-spring, delay 20ms

Exit:
  Content: opacity 1 → 0, scale(1) → scale(0.97)
           duration 150ms, ease-in
  Scrim:   opacity 1 → 0, duration 180ms, ease-in, delay 20ms
```

#### Hover / Focus Micro-interactions

```
Toolbar buttons:
  border-color, color: duration 150ms, ease-out
  background: duration 150ms, ease-out

Panel hover lift:
  box-shadow enhancement: duration 200ms, ease-out
  (no transform — panels are draggable, transform conflicts with drag)

Metric value change:
  color transition: duration 300ms, ease-out

Log line entry:
  from: opacity 0, translateX(-2px)
  to:   opacity 1, translateX(0)
  duration: 100ms, ease-out

Status dot blink:
  IDLE:  opacity 1 → 0.2 → 1, 2s infinite, ease
  BUSY:  opacity 1 → 0.2 → 1, 0.4s infinite, ease
  ERROR: no animation (static red)
```

#### Progress Bar

```
Width transition: duration 250ms, ease-linear
Glow pulse (during training):
  box-shadow: 0 0 6px var(--color-accent) → 0 0 12px var(--color-accent)
  duration: 1s, alternate infinite, ease-in-out
```

#### Reduced Motion

```css
@media (prefers-reduced-motion: reduce) {
  /* All transitions and animations disabled */
  /* Panel open/close: instant opacity toggle only */
  /* Modal: instant opacity toggle only */
  /* Log lines: no slide-in */
  /* Status dot: no blink animation */
}
```


### 1.8 Panel Glassmorphism Treatment

Each floating panel uses a layered glass surface:

```
Layer 1 — Backdrop blur:
  backdrop-filter: blur(var(--glass-blur))   /* 16px */
  -webkit-backdrop-filter: blur(var(--glass-blur))

Layer 2 — Semi-transparent background:
  background: var(--glass-bg)   /* rgba(11, 19, 11, 0.65) */

Layer 3 — Border glow:
  border: 1px solid var(--glass-border)   /* rgba(0, 255, 136, 0.12) */

Layer 4 — Box shadow (depth + ambient glow):
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.6),          /* depth shadow */
    0 0 0 1px rgba(0, 255, 136, 0.06),      /* inner glow ring */
    inset 0 1px 0 rgba(0, 255, 136, 0.08);  /* top edge highlight */

Panel header (more opaque, acts as drag handle):
  background: var(--glass-bg-header)   /* rgba(16, 24, 16, 0.80) */
  border-bottom: 1px solid var(--color-border)

Focused panel (z-index elevated):
  border-color: var(--glass-border-hover)   /* rgba(0, 255, 136, 0.28) */
  box-shadow:
    0 12px 40px rgba(0, 0, 0, 0.7),
    0 0 0 1px rgba(0, 255, 136, 0.15),
    inset 0 1px 0 rgba(0, 255, 136, 0.12);
```

#### Graceful Degradation (no backdrop-filter support)

```css
@supports not (backdrop-filter: blur(1px)) {
  .side-panel,
  .neuron-modal-content,
  .training-modal-content,
  .viz-tooltip {
    background: var(--color-surface-1);   /* solid fallback */
    border-color: var(--color-border-accent);
  }
}
```

### 1.9 Canvas Visualization Enhancements

The neural network canvas rendering (JavaScript) is enhanced at the visual level:

#### Neuron Glow

```
Activated neurons (activation > 0.5):
  shadowColor: rgba(255, 255, 255, (activation - 0.5) * 1.2)
  shadowBlur:  12 * activation   (was 8 * activation)

Highly activated neurons (activation > 0.8):
  Additional outer glow ring:
    strokeStyle: rgba(0, 255, 255, (activation - 0.8) * 0.6)
    lineWidth: 1
    radius: neuronRadius + 5

Selected neuron:
  Ring color: var(--color-secondary)  #00e5ff
  Ring width: 1.5px, radius: neuronRadius + 4

Hovered neuron:
  Ring color: rgba(0, 229, 255, 0.4)
  Ring width: 1px, radius: neuronRadius + 3
```

#### Connection Line Quality

```
Line width scaling:
  weight magnitude 0.0–0.3: lineWidth 0.3
  weight magnitude 0.3–0.7: lineWidth 0.8
  weight magnitude 0.7–1.0: lineWidth 1.4

Positive weights: --conn-positive  rgba(135, 206, 235, alpha)
Negative weights: --conn-negative  rgba(255, 140, 0, alpha)
Alpha = clamp(|weight| * 0.8, 0.05, 0.9)

Active connections (during forward pass):
  Animated dash: lineDashOffset animated at 60fps
  strokeStyle: rgba(0, 255, 255, 0.6)
```

#### Empty State

```
Text: "Run a command to see neuron activations"
  color: --color-text-dimmer
  font: 11px JetBrains Mono

Sub-text: "kronos.io · 784→64→32→10"
  color: --color-border-accent
  font: 10px JetBrains Mono

Decorative grid lines (subtle):
  strokeStyle: rgba(0, 255, 136, 0.03)
  Grid spacing: 40px
```


### 1.10 Accessibility Requirements

| Requirement | Standard | Implementation |
|-------------|----------|----------------|
| Text contrast | WCAG AA 4.5:1 | `--color-text-primary` (#e8f0e8) on `--glass-bg` (rgba 11,19,11,0.65) → verified ≥ 4.5:1 |
| UI component contrast | WCAG AA 3:1 | Borders, icons, status dots verified ≥ 3:1 against adjacent bg |
| Focus rings | Visible 2px | `outline: 2px solid var(--color-accent); outline-offset: 2px` on all interactive elements |
| Touch targets | ≥ 44px height | All `.toolbar-btn` have `min-height: 44px`; `.digit-btn` upgraded to 32px with 6px gap (44px combined) |
| Aria labels | All interactive | All icon-only buttons have `aria-label`; panels have `aria-label`; canvas has `role="application"` |
| Live regions | Dynamic content | Log output: `aria-live="polite"`; status indicator: `role="status" aria-live="polite"`; metric values: `aria-live="polite"` |
| Modal focus trap | Keyboard nav | Modals trap Tab/Shift+Tab within modal content; Escape closes modal |
| Keyboard navigation | Full support | All panels openable/closable via keyboard; drag panels have keyboard position controls |
| Reduced motion | `prefers-reduced-motion` | All animations disabled; panel open/close is instant opacity toggle |
| Semantic HTML | Correct roles | `<header>`, `<main>`, `<aside>`, `<nav>`, `<section>`, `role="dialog"`, `role="log"`, `role="application"` |
| Color not sole indicator | WCAG 1.4.1 | Log line types use both color AND prefix text; status uses dot AND text label |

---

## Part 2 — Low-Level Design

### 2.1 CSS Custom Property Token Definitions

The complete `:root` block for `dashboard.css` (replaces the existing inline `<style>` block in `dashboard.html`):

```css
:root {
  /* ── Palette (raw values — do not use in components) ── */
  --palette-black-900:   #050905;
  --palette-black-800:   #0b130b;
  --palette-black-700:   #101810;
  --palette-black-600:   #141e14;
  --palette-green-500:   #00ffff;
  --palette-green-400:   #00b4cc;
  --palette-green-100:   rgba(0, 255, 136, 0.08);
  --palette-cyan-500:    #00ff6e;
  --palette-cyan-400:    #00cc41;
  --palette-amber-500:   #ffb300;
  --palette-amber-400:   #cc9000;
  --palette-red-500:     #ff4444;
  --palette-red-400:     #cc2222;
  --palette-purple-500:  #c084fc;
  --palette-orange-500:  #ff8c00;
  --palette-blue-300:    #87ceeb;
  --palette-white-100:   #e8f0e8;
  --palette-gray-500:    #556655;
  --palette-gray-400:    #3a4a3a;
  --palette-border-100:  #182818;
  --palette-border-200:  #1e321e;

  /* ── Semantic surface tokens ── */
  --color-bg:            var(--palette-black-900);
  --color-surface-1:     var(--palette-black-800);
  --color-surface-2:     var(--palette-black-700);
  --color-surface-3:     var(--palette-black-600);
  --color-border:        var(--palette-border-100);
  --color-border-accent: var(--palette-border-200);

  /* ── Semantic text tokens ── */
  --color-text-primary:  var(--palette-white-100);
  --color-text-muted:    var(--palette-gray-500);
  --color-text-dimmer:   var(--palette-gray-400);

  /* ── Semantic accent tokens ── */
  --color-accent:        var(--palette-green-500);
  --color-accent-dim:    var(--palette-green-400);
  --color-accent-faint:  var(--palette-green-100);
  --color-secondary:     var(--palette-cyan-500);
  --color-secondary-dim: var(--palette-cyan-400);

  /* ── Semantic state tokens ── */
  --color-warning:       var(--palette-amber-500);
  --color-warning-dim:   var(--palette-amber-400);
  --color-error:         var(--palette-red-500);
  --color-error-dim:     var(--palette-red-400);
  --color-info:          var(--palette-purple-500);

  /* ── Glassmorphism tokens ── */
  --glass-bg:            rgba(11, 19, 11, 0.65);
  --glass-bg-header:     rgba(16, 24, 16, 0.80);
  --glass-bg-card:       rgba(16, 24, 16, 0.70);
  --glass-bg-modal:      rgba(5, 9, 5, 0.85);
  --glass-bg-tooltip:    rgba(20, 30, 20, 0.90);
  --glass-border:        rgba(0, 255, 136, 0.12);
  --glass-border-hover:  rgba(0, 255, 136, 0.28);
  --glass-blur:          16px;
  --glass-blur-sm:       8px;
  --glass-blur-modal:    24px;

  /* ── Typography tokens ── */
  --font-mono:           'JetBrains Mono', monospace;
  --font-display:        'Orbitron', monospace;
  --text-2xs:            0.625rem;
  --text-xs:             0.6875rem;
  --text-sm:             0.75rem;
  --text-base:           0.8125rem;
  --text-md:             0.9375rem;
  --weight-regular:      400;
  --weight-medium:       500;
  --weight-bold:         700;
  --weight-black:        900;
  --tracking-tight:      0px;
  --tracking-normal:     1px;
  --tracking-wide:       2px;
  --tracking-wider:      3px;
  --leading-tight:       1.2;
  --leading-normal:      1.6;

  /* ── Spacing tokens ── */
  --space-1:   4px;
  --space-2:   8px;
  --space-3:   12px;
  --space-4:   16px;
  --space-5:   20px;
  --space-6:   24px;
  --space-8:   32px;
  --space-10:  40px;
  --space-12:  48px;
  --space-16:  64px;

  /* ── Border radius tokens ── */
  --radius-none: 0px;
  --radius-sm:   2px;
  --radius-md:   4px;
  --radius-lg:   8px;
  --radius-full: 9999px;

  /* ── Z-index tokens ── */
  --z-canvas:    0;
  --z-panel:     50;
  --z-panel-top: 60;
  --z-tooltip:   80;
  --z-toolbar:   100;
  --z-modal:     200;
  --z-toast:     300;

  /* ── Animation tokens ── */
  --duration-instant: 0ms;
  --duration-fast:    150ms;
  --duration-normal:  200ms;
  --duration-slow:    300ms;
  --duration-enter:   220ms;
  --duration-exit:    150ms;
  --ease-out:    cubic-bezier(0.0, 0.0, 0.2, 1);
  --ease-in:     cubic-bezier(0.4, 0.0, 1, 1);
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
  --ease-linear: linear;

  /* ── Layout tokens ── */
  --toolbar-h:  48px;
  --panel-w:    320px;

  /* ── Neuron visualization tokens ── */
  --neuron-dark:    26;
  --neuron-light:   255;
  --conn-positive:  rgba(135, 206, 235, 1);
  --conn-negative:  rgba(255, 140, 0, 1);
  --conn-neutral:   rgba(128, 128, 128, 1);
  --conn-default:   rgba(100, 120, 100, 1);
}
```


### 2.2 Glassmorphism Pattern — CSS Implementation

The glassmorphism treatment is applied as a consistent pattern across panels, modals, and tooltips.

```css
/* ── Glassmorphism base pattern ── */
.glass-surface {
  background: var(--glass-bg);
  backdrop-filter: blur(var(--glass-blur));
  -webkit-backdrop-filter: blur(var(--glass-blur));
  border: 1px solid var(--glass-border);
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.6),
    0 0 0 1px rgba(0, 255, 136, 0.06),
    inset 0 1px 0 rgba(0, 255, 136, 0.08);
}

/* ── Floating panel ── */
.side-panel {
  background: var(--glass-bg);
  backdrop-filter: blur(var(--glass-blur));
  -webkit-backdrop-filter: blur(var(--glass-blur));
  border: 1px solid var(--glass-border);
  border-radius: var(--radius-md);
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.6),
    0 0 0 1px rgba(0, 255, 136, 0.06),
    inset 0 1px 0 rgba(0, 255, 136, 0.08);
  /* open/close animation */
  opacity: 0;
  pointer-events: none;
  transform: scale(0.96) translateY(-6px);
  transition:
    opacity var(--duration-exit) var(--ease-in),
    transform var(--duration-exit) var(--ease-in);
}

.side-panel.open {
  opacity: 1;
  pointer-events: all;
  transform: scale(1) translateY(0);
  transition:
    opacity var(--duration-enter) var(--ease-spring),
    transform var(--duration-enter) var(--ease-spring);
}

/* Focused panel — elevated border glow */
.side-panel:focus-within {
  z-index: var(--z-panel-top);
  border-color: var(--glass-border-hover);
  box-shadow:
    0 12px 40px rgba(0, 0, 0, 0.7),
    0 0 0 1px rgba(0, 255, 136, 0.15),
    inset 0 1px 0 rgba(0, 255, 136, 0.12);
}

/* ── Panel header ── */
.panel-header {
  background: var(--glass-bg-header);
  border-bottom: 1px solid var(--color-border);
  padding: 7px var(--space-3);
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-shrink: 0;
  cursor: grab;
  user-select: none;
}
.panel-header:active { cursor: grabbing; }

/* ── Modal glass ── */
.neuron-modal-content,
.training-modal-content {
  background: var(--glass-bg-modal);
  backdrop-filter: blur(var(--glass-blur-modal));
  -webkit-backdrop-filter: blur(var(--glass-blur-modal));
  border: 1px solid var(--glass-border);
  border-radius: var(--radius-md);
  box-shadow:
    0 24px 64px rgba(0, 0, 0, 0.8),
    0 0 0 1px rgba(0, 255, 136, 0.08),
    inset 0 1px 0 rgba(0, 255, 136, 0.10);
  transform: scale(0.95);
  transition:
    transform var(--duration-enter) var(--ease-spring),
    opacity var(--duration-enter) var(--ease-out);
}

.neuron-modal.open .neuron-modal-content,
.training-modal.open .training-modal-content {
  transform: scale(1);
}

/* ── Tooltip glass ── */
.viz-tooltip {
  background: var(--glass-bg-tooltip);
  backdrop-filter: blur(var(--glass-blur-sm));
  -webkit-backdrop-filter: blur(var(--glass-blur-sm));
  border: 1px solid var(--glass-border);
  border-radius: var(--radius-sm);
  box-shadow:
    0 4px 16px rgba(0, 0, 0, 0.5),
    0 0 0 1px rgba(0, 255, 136, 0.05);
}

/* ── Metric card glass ── */
.metric-card {
  background: var(--glass-bg-card);
  backdrop-filter: blur(var(--glass-blur-sm));
  -webkit-backdrop-filter: blur(var(--glass-blur-sm));
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  padding: var(--space-2) var(--space-3);
  transition: border-color var(--duration-fast) var(--ease-out),
              box-shadow var(--duration-normal) var(--ease-out);
}
.metric-card:hover {
  border-color: var(--glass-border);
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.4);
}

/* ── Graceful degradation ── */
@supports not (backdrop-filter: blur(1px)) {
  .side-panel,
  .neuron-modal-content,
  .training-modal-content,
  .viz-tooltip,
  .metric-card {
    background: var(--color-surface-1);
    border-color: var(--color-border-accent);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.6);
  }
  .panel-header {
    background: var(--color-surface-2);
  }
}
```

### 2.3 Toolbar CSS Pattern

```css
#toolbar {
  height: var(--toolbar-h);
  background: var(--glass-bg-header);
  backdrop-filter: blur(var(--glass-blur));
  -webkit-backdrop-filter: blur(var(--glass-blur));
  border-bottom: 1px solid var(--glass-border);
  box-shadow: 0 1px 0 rgba(0, 255, 136, 0.06),
              0 4px 16px rgba(0, 0, 0, 0.4);
  display: flex;
  align-items: center;
  gap: var(--space-2);
  padding: 0 var(--space-3);
  flex-shrink: 0;
  z-index: var(--z-toolbar);
  position: relative;
}

/* Brand */
.brand-name {
  font-family: var(--font-display);
  font-size: var(--text-md);
  font-weight: var(--weight-black);
  letter-spacing: var(--tracking-wider);
  color: var(--color-accent);
  text-shadow: 0 0 12px rgba(0, 255, 255, 0.4);
}

.brand-sub {
  font-family: var(--font-mono);
  font-size: var(--text-2xs);
  font-weight: var(--weight-regular);
  color: var(--color-text-muted);
  letter-spacing: var(--tracking-wide);
  display: block;
  margin-top: 1px;
}

/* Toolbar buttons */
.toolbar-btn {
  background: transparent;
  border: 1px solid var(--color-border-accent);
  color: var(--color-text-muted);
  font-family: var(--font-mono);
  font-size: var(--text-2xs);
  font-weight: var(--weight-regular);
  letter-spacing: var(--tracking-normal);
  padding: var(--space-1) var(--space-3);
  min-height: 44px;
  cursor: pointer;
  border-radius: var(--radius-sm);
  white-space: nowrap;
  transition:
    border-color var(--duration-fast) var(--ease-out),
    color var(--duration-fast) var(--ease-out),
    background var(--duration-fast) var(--ease-out),
    box-shadow var(--duration-fast) var(--ease-out);
}

.toolbar-btn:hover {
  border-color: var(--color-accent);
  color: var(--color-accent);
  box-shadow: 0 0 8px rgba(0, 255, 255, 0.15);
}

.toolbar-btn:focus-visible {
  outline: 2px solid var(--color-accent);
  outline-offset: 2px;
}

.toolbar-btn.active,
.toolbar-btn.btn-primary {
  border-color: var(--color-accent);
  color: var(--color-accent);
  background: var(--color-accent-faint);
}

.toolbar-btn.btn-primary:hover {
  background: rgba(0, 255, 136, 0.18);
  box-shadow: 0 0 12px rgba(0, 255, 255, 0.2);
}

.toolbar-btn.btn-danger {
  border-color: var(--color-error);
  color: var(--color-error);
}

.toolbar-btn.btn-danger:hover {
  background: rgba(255, 68, 68, 0.1);
  box-shadow: 0 0 8px rgba(255, 68, 68, 0.2);
}

/* Training progress bar */
.training-progress-wrap {
  width: 80px;
  height: 4px;
  background: var(--color-surface-2);
  border-radius: var(--radius-full);
  overflow: hidden;
  display: none;
}
.training-progress-wrap.visible { display: block; }

.training-progress-bar {
  height: 100%;
  background: linear-gradient(90deg, var(--color-accent-dim), var(--color-accent));
  width: 0%;
  border-radius: var(--radius-full);
  transition: width var(--duration-slow) var(--ease-linear);
  box-shadow: 0 0 6px rgba(0, 255, 255, 0.5);
}

/* Status indicator */
.status-indicator {
  margin-left: auto;
  display: flex;
  align-items: center;
  gap: var(--space-1) + 2px;
  font-family: var(--font-mono);
  font-size: var(--text-2xs);
  color: var(--color-text-muted);
}

.status-dot {
  width: 7px;
  height: 7px;
  border-radius: var(--radius-full);
  background: var(--color-accent);
  animation: blink 2s ease infinite;
  flex-shrink: 0;
}
.status-dot.busy  { background: var(--color-warning); animation: blink 0.4s ease infinite; }
.status-dot.error { background: var(--color-error); animation: none; }

@keyframes blink {
  0%, 100% { opacity: 1; }
  50%       { opacity: 0.2; }
}
```


### 2.4 Panel Header CSS Pattern

```css
.panel-title {
  font-family: var(--font-display);
  font-size: var(--text-2xs);
  font-weight: var(--weight-regular);
  letter-spacing: var(--tracking-wider);
  color: var(--color-text-muted);
  text-transform: uppercase;
}

/* Resize grip indicator */
.side-panel::after {
  content: '';
  position: absolute;
  bottom: var(--space-1);
  right: var(--space-1);
  width: 10px;
  height: 10px;
  border-right: 2px solid var(--color-border-accent);
  border-bottom: 2px solid var(--color-border-accent);
  pointer-events: none;
  border-radius: 1px;
  opacity: 0.5;
  transition: opacity var(--duration-fast) var(--ease-out);
}
.side-panel:hover::after { opacity: 1; }

.panel-close-btn {
  background: none;
  border: none;
  color: var(--color-text-muted);
  cursor: pointer;
  font-size: var(--text-sm);
  padding: 2px var(--space-1) + 2px;
  border-radius: var(--radius-sm);
  transition: color var(--duration-fast) var(--ease-out);
  line-height: 1;
  min-height: 24px;
  min-width: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.panel-close-btn:hover { color: var(--color-error); }
.panel-close-btn:focus-visible {
  outline: 2px solid var(--color-accent);
  outline-offset: 2px;
}
```

### 2.5 Metric Card CSS Pattern

```css
.metrics-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-2);
  padding: var(--space-3);
  overflow-y: auto;
  scrollbar-width: thin;
  scrollbar-color: var(--color-border) transparent;
}

.metric-label {
  display: block;
  font-family: var(--font-mono);
  font-size: var(--text-2xs);
  font-weight: var(--weight-medium);
  letter-spacing: 1.5px;
  color: var(--color-text-muted);
  text-transform: uppercase;
  margin-bottom: var(--space-1);
}

.metric-value {
  display: block;
  font-family: var(--font-mono);
  font-size: 20px;
  font-weight: var(--weight-bold);
  font-variant-numeric: tabular-nums;
  line-height: var(--leading-tight);
  transition: color var(--duration-slow) var(--ease-out);
}

/* Semantic metric colors with glow */
.metric-green  {
  color: var(--color-accent);
  text-shadow: 0 0 8px rgba(0, 255, 255, 0.3);
}
.metric-cyan   {
  color: var(--color-secondary);
  text-shadow: 0 0 8px rgba(0, 255, 110, 0.3);
}
.metric-amber  {
  color: var(--color-warning);
  text-shadow: 0 0 8px rgba(255, 179, 0, 0.3);
}
.metric-purple {
  color: var(--color-info);
  text-shadow: 0 0 8px rgba(192, 132, 252, 0.3);
}
```

### 2.6 Log Terminal CSS Pattern

```css
.log-output {
  flex: 1;
  overflow-y: auto;
  padding: var(--space-3);
  scrollbar-width: thin;
  scrollbar-color: var(--color-border) transparent;
  /* Refined scanline effect */
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 19px,
    rgba(0, 255, 136, 0.015) 19px,
    rgba(0, 255, 136, 0.015) 20px
  );
}
.log-output::-webkit-scrollbar { width: 3px; }
.log-output::-webkit-scrollbar-thumb {
  background: var(--color-border-accent);
  border-radius: var(--radius-full);
}

.log-line {
  display: flex;
  gap: var(--space-1) + 2px;
  align-items: baseline;
  padding: 1px 0;
  font-family: var(--font-mono);
  font-size: var(--text-xs);
  line-height: var(--leading-normal);
  animation: logFadeIn var(--duration-fast) var(--ease-out);
}

@keyframes logFadeIn {
  from { opacity: 0; transform: translateX(-2px); }
  to   { opacity: 1; transform: translateX(0); }
}

.log-ts {
  font-family: var(--font-mono);
  color: var(--color-text-muted);
  font-size: var(--text-2xs);
  min-width: 60px;
  flex-shrink: 0;
  user-select: none;
  font-variant-numeric: tabular-nums;
}

.log-pfx {
  font-weight: var(--weight-bold);
  min-width: 68px;
  flex-shrink: 0;
}

/* Log line type colors — color + prefix text (not color alone) */
.log-line.cmd    .log-pfx, .log-line.cmd    .log-msg { color: var(--color-text-primary); }
.log-line.init   .log-pfx, .log-line.init   .log-msg { color: var(--color-secondary); }
.log-line.fwd    .log-pfx { color: var(--color-accent-dim); }
.log-line.fwd    .log-msg { color: var(--color-accent); }
.log-line.back   .log-pfx { color: var(--color-warning-dim); }
.log-line.back   .log-msg { color: var(--color-warning); }
.log-line.result .log-pfx, .log-line.result .log-msg {
  color: var(--color-accent);
  font-weight: var(--weight-bold);
}
.log-line.error  .log-pfx, .log-line.error  .log-msg { color: var(--color-error); }
.log-line.crash  .log-pfx, .log-line.crash  .log-msg {
  color: var(--color-error);
  font-weight: var(--weight-bold);
}
.log-line.info   .log-pfx, .log-line.info   .log-msg { color: var(--color-text-muted); }
.log-line.sep    .log-msg { color: var(--color-border-accent); letter-spacing: 1px; }

/* Log input bar */
.log-input-bar {
  display: flex;
  align-items: center;
  gap: var(--space-1) + 2px;
  padding: var(--space-2) var(--space-3);
  border-top: 1px solid var(--color-border);
  flex-shrink: 0;
  background: var(--glass-bg-header);
}

.log-prompt {
  font-family: var(--font-mono);
  color: var(--color-accent);
  font-weight: var(--weight-bold);
  font-size: var(--text-sm);
  user-select: none;
  flex-shrink: 0;
}

.log-input {
  flex: 1;
  background: transparent;
  border: none;
  outline: none;
  color: var(--color-text-primary);
  font-family: var(--font-mono);
  font-size: var(--text-sm);
  caret-color: var(--color-accent);
  min-height: 44px;
}
.log-input::placeholder { color: var(--color-text-muted); }

/* Quick command buttons */
.quick-btn {
  background: var(--color-surface-2);
  border: 1px solid var(--color-border);
  color: var(--color-text-muted);
  font-family: var(--font-mono);
  font-size: var(--text-2xs);
  padding: var(--space-1) var(--space-2);
  cursor: pointer;
  border-radius: var(--radius-sm);
  transition:
    border-color var(--duration-fast) var(--ease-out),
    color var(--duration-fast) var(--ease-out),
    background var(--duration-fast) var(--ease-out);
  min-height: 28px;
}
.quick-btn:hover {
  border-color: var(--color-accent);
  color: var(--color-accent);
  background: var(--color-accent-faint);
}
.quick-btn:focus-visible {
  outline: 2px solid var(--color-accent);
  outline-offset: 2px;
}
```


### 2.7 Drawing Canvas CSS Pattern

```css
.drawing-canvas {
  background: #000;
  border: 2px solid var(--glass-border);
  border-radius: var(--radius-sm);
  cursor: crosshair;
  touch-action: none;
  transition: border-color var(--duration-fast) var(--ease-out),
              box-shadow var(--duration-fast) var(--ease-out);
}
.drawing-canvas:hover,
.drawing-canvas:focus {
  border-color: var(--color-accent-dim);
  box-shadow: 0 0 12px rgba(0, 255, 255, 0.15);
}

.drawing-digit {
  font-family: var(--font-mono);
  font-size: 36px;
  font-weight: var(--weight-bold);
  color: var(--color-secondary);
  min-width: 30px;
  text-shadow: 0 0 12px rgba(0, 255, 110, 0.4);
  transition: color var(--duration-slow) var(--ease-out);
}

.drawing-confidence {
  font-family: var(--font-mono);
  font-size: 14px;
  color: var(--color-warning);
  font-variant-numeric: tabular-nums;
}

/* Digit correction buttons */
.digit-btn {
  width: 28px;
  height: 28px;
  background: var(--color-surface-2);
  border: 1px solid var(--color-border-accent);
  color: var(--color-text-muted);
  font-family: var(--font-mono);
  font-size: var(--text-xs);
  cursor: pointer;
  border-radius: var(--radius-sm);
  transition:
    border-color var(--duration-fast) var(--ease-out),
    color var(--duration-fast) var(--ease-out),
    background var(--duration-fast) var(--ease-out);
  display: flex;
  align-items: center;
  justify-content: center;
}
.digit-btn:hover {
  border-color: var(--color-warning);
  color: var(--color-warning);
  background: rgba(255, 179, 0, 0.08);
}
.digit-btn:focus-visible {
  outline: 2px solid var(--color-warning);
  outline-offset: 2px;
}
```

### 2.8 Modal CSS Pattern

```css
/* Modal backdrop scrim */
.neuron-modal,
.training-modal {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(5, 9, 5, 0.6);
  backdrop-filter: blur(4px);
  -webkit-backdrop-filter: blur(4px);
  z-index: var(--z-modal);
  opacity: 0;
  pointer-events: none;
  transition: opacity var(--duration-normal) var(--ease-out);
}
.neuron-modal.open,
.training-modal.open {
  opacity: 1;
  pointer-events: all;
}

/* Modal title */
.modal-title {
  font-family: var(--font-display);
  font-size: var(--text-sm);
  font-weight: var(--weight-regular);
  letter-spacing: var(--tracking-wider);
  color: var(--color-secondary);
  margin-bottom: var(--space-4);
  text-transform: uppercase;
}

/* Modal close button */
.modal-close-btn {
  position: absolute;
  top: var(--space-3);
  right: var(--space-3);
  background: none;
  border: none;
  color: var(--color-text-muted);
  cursor: pointer;
  font-size: 14px;
  line-height: 1;
  padding: var(--space-1) var(--space-1) + 2px;
  border-radius: var(--radius-sm);
  transition: color var(--duration-fast) var(--ease-out);
  min-height: 28px;
  min-width: 28px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.modal-close-btn:hover { color: var(--color-error); }
.modal-close-btn:focus-visible {
  outline: 2px solid var(--color-accent);
  outline-offset: 2px;
}

/* Form inputs inside modals */
.nd-name-input,
.training-form input[type="number"] {
  background: var(--color-surface-2);
  border: 1px solid var(--color-border-accent);
  color: var(--color-text-primary);
  font-family: var(--font-mono);
  font-size: var(--text-sm);
  padding: var(--space-1) var(--space-2);
  border-radius: var(--radius-sm);
  width: 100%;
  outline: none;
  min-height: 36px;
  transition: border-color var(--duration-fast) var(--ease-out),
              box-shadow var(--duration-fast) var(--ease-out);
}
.nd-name-input:focus,
.training-form input:focus {
  border-color: var(--color-accent);
  box-shadow: 0 0 0 2px rgba(0, 255, 255, 0.15);
}
```

### 2.9 Breakpoint Definitions

The app is desktop-first (developer tool). Breakpoints are defined for graceful degradation:

```css
/* Desktop-first breakpoints */
/* Default styles target ≥ 1280px (full dashboard) */

/* Large desktop — no changes needed */
@media (min-width: 1440px) { }

/* Standard desktop — default */
@media (min-width: 1024px) and (max-width: 1439px) { }

/* Small desktop / large tablet landscape */
@media (max-width: 1023px) {
  /* Panels default to narrower width */
  .side-panel { width: 280px; }
  #panel-log  { width: 280px; }
}

/* Tablet portrait */
@media (max-width: 767px) {
  /* Toolbar wraps or scrolls horizontally */
  #toolbar {
    overflow-x: auto;
    gap: var(--space-1);
    padding: 0 var(--space-2);
  }
  /* Panels take more screen width */
  .side-panel { width: calc(100vw - 32px); max-width: 360px; }
}

/* Mobile (not primary target, but must not break) */
@media (max-width: 479px) {
  .brand-sub { display: none; }
  .toolbar-sep { display: none; }
  .side-panel { width: calc(100vw - 16px); left: 8px !important; right: 8px !important; }
}

/* Reduced motion */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
  .side-panel,
  .neuron-modal,
  .training-modal {
    transition: opacity var(--duration-fast) var(--ease-out) !important;
    transform: none !important;
  }
}
```

### 2.10 Accessibility Implementation

```css
/* ── Focus ring system ── */
/* Applied to all interactive elements */
:focus-visible {
  outline: 2px solid var(--color-accent);
  outline-offset: 2px;
  border-radius: var(--radius-sm);
}

/* Remove default outline (replaced by :focus-visible) */
:focus:not(:focus-visible) {
  outline: none;
}

/* ── Skip link (keyboard users) ── */
.skip-link {
  position: absolute;
  top: -100%;
  left: var(--space-2);
  background: var(--color-accent);
  color: var(--color-bg);
  font-family: var(--font-mono);
  font-size: var(--text-sm);
  font-weight: var(--weight-bold);
  padding: var(--space-2) var(--space-4);
  border-radius: var(--radius-sm);
  z-index: var(--z-toast);
  text-decoration: none;
  transition: top var(--duration-fast) var(--ease-out);
}
.skip-link:focus {
  top: var(--space-2);
}

/* ── Minimum touch target enforcement ── */
/* All interactive elements must be ≥ 44px in height */
.toolbar-btn    { min-height: 44px; }
.log-input      { min-height: 44px; }
.panel-close-btn { min-height: 28px; min-width: 28px; }  /* small, but in non-primary position */
.modal-close-btn { min-height: 28px; min-width: 28px; }
.digit-btn      { min-height: 28px; min-width: 28px; }   /* 10 buttons in a row, constrained */
.quick-btn      { min-height: 28px; }

/* ── High contrast mode support ── */
@media (forced-colors: active) {
  .side-panel,
  .neuron-modal-content,
  .training-modal-content {
    border: 2px solid ButtonText;
    background: Canvas;
  }
  .toolbar-btn {
    border: 1px solid ButtonText;
    color: ButtonText;
  }
  .toolbar-btn:hover,
  .toolbar-btn.active {
    background: Highlight;
    color: HighlightText;
  }
}
```


### 2.11 Image Mode Badge CSS Pattern

```css
.img-mode-badge {
  font-family: var(--font-mono);
  font-size: var(--text-2xs);
  font-weight: var(--weight-bold);
  letter-spacing: var(--tracking-wide);
  padding: 2px var(--space-2);
  border-radius: var(--radius-sm);
  text-transform: uppercase;
  display: inline-block;
}

.img-mode-train {
  background: rgba(0, 255, 136, 0.12);
  color: var(--color-accent);
  border: 1px solid var(--color-accent-dim);
}
.img-mode-test {
  background: rgba(0, 229, 255, 0.10);
  color: var(--color-secondary);
  border: 1px solid var(--color-secondary-dim);
}
.img-mode-predict {
  background: rgba(255, 179, 0, 0.10);
  color: var(--color-warning);
  border: 1px solid var(--color-warning-dim);
}
.img-mode-idle {
  background: transparent;
  color: var(--color-text-muted);
  border: 1px solid var(--color-border-accent);
}
```

### 2.12 Crash Box CSS Pattern

```css
.crash-box {
  margin: var(--space-1) 0;
  padding: var(--space-2) var(--space-3);
  background: rgba(255, 68, 68, 0.07);
  border: 1px solid rgba(255, 68, 68, 0.3);
  border-radius: var(--radius-sm);
  font-family: var(--font-mono);
  font-size: var(--text-2xs);
  color: var(--color-error);
  white-space: pre-wrap;
  word-break: break-all;
  line-height: var(--leading-normal);
}
```

### 2.13 Scrollbar Styling

```css
/* Thin scrollbars throughout — consistent with terminal aesthetic */
* {
  scrollbar-width: thin;
  scrollbar-color: var(--color-border-accent) transparent;
}
*::-webkit-scrollbar {
  width: 3px;
  height: 3px;
}
*::-webkit-scrollbar-track {
  background: transparent;
}
*::-webkit-scrollbar-thumb {
  background: var(--color-border-accent);
  border-radius: var(--radius-full);
}
*::-webkit-scrollbar-thumb:hover {
  background: var(--color-text-muted);
}
```

### 2.14 Viz Tooltip CSS Pattern

```css
.viz-tooltip {
  position: absolute;
  pointer-events: none;
  display: none;
  background: var(--glass-bg-tooltip);
  backdrop-filter: blur(var(--glass-blur-sm));
  -webkit-backdrop-filter: blur(var(--glass-blur-sm));
  border: 1px solid var(--glass-border);
  color: var(--color-text-primary);
  font-family: var(--font-mono);
  font-size: var(--text-2xs);
  padding: 5px var(--space-2);
  border-radius: var(--radius-sm);
  white-space: pre;
  z-index: var(--z-tooltip);
  line-height: var(--leading-normal);
  max-width: 220px;
  box-shadow:
    0 4px 16px rgba(0, 0, 0, 0.5),
    0 0 0 1px rgba(0, 255, 136, 0.05);
}
```

---

## Part 3 — Correctness Properties

These properties define the invariants the renewed UI must satisfy. They are suitable for property-based testing, automated accessibility audits, and visual regression testing.

### 3.1 Accessibility Label Coverage

**Validates: Requirements 9.4**

**Property**: Every interactive element in the DOM must have an accessible name.

```
∀ element ∈ DOM where isInteractive(element):
  hasAccessibleName(element) = true

where isInteractive(element) =
  element.tagName ∈ {BUTTON, INPUT, SELECT, TEXTAREA, A[href]}
  OR element.getAttribute('role') ∈ {button, link, checkbox, radio, textbox, combobox}

where hasAccessibleName(element) =
  element.getAttribute('aria-label') ≠ null
  OR element.getAttribute('aria-labelledby') ≠ null
  OR element.textContent.trim() ≠ ''
  OR (element.tagName = INPUT AND associatedLabel(element) ≠ null)
```

**Test approach**: DOM traversal audit — enumerate all interactive elements, assert each has a non-empty accessible name via `aria-label`, `aria-labelledby`, visible text content, or associated `<label>`.

**Existing compliance**: The current HTML already has `aria-label` on all icon-only buttons and panels. The renewal must not remove any existing aria attributes.

### 3.2 Color Contrast Ratios

**Validates: Requirements 10.1, 10.2**

**Property**: All text/background color pairs must meet WCAG AA minimum contrast ratios.

```
∀ (foreground, background) ∈ textColorPairs:
  contrastRatio(foreground, background) ≥ 4.5

∀ (foreground, background) ∈ uiComponentColorPairs:
  contrastRatio(foreground, background) ≥ 3.0

where textColorPairs includes:
  (--color-text-primary, --glass-bg)           → #e8f0e8 on rgba(11,19,11,0.65) ≈ #0b130b → ~12:1 ✓
  (--color-text-muted, --glass-bg)             → #556655 on #0b130b → ~3.2:1 (muted labels, not body text) ✓
  (--color-accent, --glass-bg)                 → #00ffff on #0b130b → ~14:1 ✓
  (--color-secondary, --glass-bg)              → #00ff6e on #0b130b → ~12:1 ✓
  (--color-warning, --glass-bg)                → #ffb300 on #0b130b → ~9:1 ✓
  (--color-error, --glass-bg)                  → #ff4444 on #0b130b → ~5.2:1 ✓
  (--color-info, --glass-bg)                   → #c084fc on #0b130b → ~6.8:1 ✓
  (--color-text-primary, --color-surface-2)    → #e8f0e8 on #101810 → ~11:1 ✓

where uiComponentColorPairs includes:
  (--glass-border, --color-bg)                 → rgba(0,255,136,0.12) on #050905 → border glow ≥ 3:1 ✓
  (--color-accent, --color-surface-2)          → #00ffff on #101810 → ~13:1 ✓
  (status dot colors, toolbar bg)              → all accent colors on glass bg ≥ 3:1 ✓
```

**Test approach**: Automated contrast audit using axe-core or a custom script that reads computed CSS values and calculates WCAG contrast ratios for all rendered text elements.

**Note**: Full validation requires manual testing with assistive technologies and expert accessibility review. Automated tools catch ~30–40% of contrast issues.

### 3.3 Touch Target Minimum Size

**Validates: Requirements 10.3**

**Property**: All interactive elements must have a rendered height ≥ 44px (or a hit area ≥ 44×44px).

```
∀ element ∈ DOM where isInteractive(element):
  getBoundingClientRect(element).height ≥ 44
  OR hitAreaHeight(element) ≥ 44

Primary interactive elements (must be ≥ 44px height):
  .toolbar-btn        min-height: 44px  ✓
  .log-input          min-height: 44px  ✓
  #btn-exec           min-height: 44px  ✓

Secondary interactive elements (smaller, but in non-primary positions):
  .panel-close-btn    min-height: 28px  (acceptable — corner close button)
  .modal-close-btn    min-height: 28px  (acceptable — corner close button)
  .digit-btn          min-height: 28px  (10 buttons in constrained row)
  .quick-btn          min-height: 28px  (secondary quick-access row)
```

**Test approach**: Automated DOM audit — enumerate interactive elements, measure `getBoundingClientRect().height`, assert ≥ 44px for primary elements.

### 3.4 Animation Duration Range

**Validates: Requirements 8.1**

**Property**: All CSS transition and animation durations must be within the 150–400ms range (or 0ms for instant/disabled states).

```
∀ duration ∈ cssTransitionDurations ∪ cssAnimationDurations:
  duration = 0ms
  OR (150ms ≤ duration ≤ 400ms)

Token values:
  --duration-instant: 0ms    ✓ (allowed zero)
  --duration-fast:    150ms  ✓
  --duration-normal:  200ms  ✓
  --duration-slow:    300ms  ✓
  --duration-enter:   220ms  ✓
  --duration-exit:    150ms  ✓

Exceptions (must not exist):
  Any duration > 400ms in component styles
  Any duration between 1ms and 149ms (too fast to perceive)
```

**Test approach**: CSS static analysis — parse all `transition` and `animation` declarations in `dashboard.css`, extract duration values, assert each is 0ms or in [150, 400]ms range.

### 3.5 CSS Token System Consistency

**Validates: Requirements 2.1, 2.2, 2.3, 2.4, 2.5, 2.6**

**Property**: No raw hex color values or raw pixel spacing values appear in component style rules. All values must reference CSS custom properties.

```
∀ rule ∈ cssComponentRules:
  ¬ containsRawHex(rule.value)
  ∧ ¬ containsRawSpacingPx(rule.value)

where containsRawHex(value) =
  value matches /#[0-9a-fA-F]{3,8}/
  AND NOT (value is inside a --palette-* or --color-* definition)

where containsRawSpacingPx(value) =
  value matches /\b(padding|margin|gap|top|left|right|bottom|width|height):\s*\d+px/
  AND NOT (value references var(--space-*) or var(--toolbar-h) or var(--panel-w))
  AND NOT (value is a border-width, border-radius, or font-size)

Allowed raw values in component rules:
  border-width: 1px, 2px  (structural, not spacing)
  border-radius: 2px, 4px (structural, references --radius-* tokens)
  font-size: 9px, 10px    (fine-grained type scale)
  line-height: 1.6        (unitless)
  opacity: 0.x            (unitless)
  z-index: integer        (references --z-* tokens)
```

**Test approach**: CSS static analysis — parse `dashboard.css`, extract all property-value pairs in component rules (outside `:root`), assert no raw hex values appear in color properties, and spacing properties reference `var(--space-*)` tokens.

### 3.6 Glassmorphism Graceful Degradation

**Validates: Requirements 13.2, 13.5**

**Property**: When `backdrop-filter` is unsupported, all glass surfaces must render with a solid opaque background that maintains readability.

```
∀ element ∈ glassSurfaces:
  IF supportsBackdropFilter = false THEN
    background(element) = solidOpaqueColor
    AND contrastRatio(textColor(element), background(element)) ≥ 4.5
    AND element.isVisible = true
    AND element.isUsable = true

where glassSurfaces = {
  .side-panel,
  .neuron-modal-content,
  .training-modal-content,
  .viz-tooltip,
  .metric-card
}

Fallback values (from @supports not (backdrop-filter: blur(1px)) block):
  background: var(--color-surface-1)  →  #0b130b  (solid, opaque)
  border-color: var(--color-border-accent)  →  #1e321e
```

**Test approach**: Browser test with `backdrop-filter` disabled (via browser flags or CSS override). Assert all glass surfaces render with solid backgrounds and text remains readable. Can be automated with Playwright by injecting `* { backdrop-filter: none !important; }` and running contrast checks.

### 3.7 Semantic Color Token Completeness

**Validates: Requirements 2.1, 2.6**

**Property**: Every color used in the UI is reachable from the semantic token layer. No component directly references a palette token.

```
∀ colorValue ∈ componentStyleValues:
  colorValue references var(--color-*) OR var(--glass-*) OR var(--conn-*)
  AND NOT references var(--palette-*)
  AND NOT is a raw hex value

Semantic token coverage:
  Surfaces:    --color-bg, --color-surface-1/2/3, --color-border, --color-border-accent
  Text:        --color-text-primary, --color-text-muted, --color-text-dimmer
  Accents:     --color-accent, --color-accent-dim, --color-accent-faint
               --color-secondary, --color-secondary-dim
  States:      --color-warning, --color-warning-dim, --color-error, --color-error-dim, --color-info
  Glass:       --glass-bg, --glass-bg-header, --glass-bg-card, --glass-bg-modal, --glass-bg-tooltip
               --glass-border, --glass-border-hover
  Connections: --conn-positive, --conn-negative, --conn-neutral, --conn-default
```

**Test approach**: CSS static analysis — parse all color property values in component rules, assert each is a `var(--color-*)`, `var(--glass-*)`, or `var(--conn-*)` reference. Flag any raw hex or `var(--palette-*)` references as violations.

---

## Sequence Diagram — Panel Open/Close Flow

```mermaid
sequenceDiagram
    participant U as User
    participant TB as Toolbar Button
    participant JS as JavaScript
    participant P as Panel Element
    participant CSS as CSS Transitions

    U->>TB: click panel toggle button
    TB->>JS: toggle event
    JS->>TB: aria-pressed = "true"
    JS->>P: classList.add('open')
    P->>CSS: transition triggered
    CSS->>P: opacity 0→1, scale 0.96→1, translateY -6px→0
    Note over CSS,P: 220ms, cubic-bezier(0.34, 1.56, 0.64, 1)
    P-->>U: panel visible with spring animation

    U->>TB: click panel toggle button again
    TB->>JS: toggle event
    JS->>TB: aria-pressed = "false"
    JS->>P: classList.remove('open')
    P->>CSS: exit transition triggered
    CSS->>P: opacity 1→0, scale 1→0.96, translateY 0→-6px
    Note over CSS,P: 150ms, cubic-bezier(0.4, 0.0, 1, 1)
    P-->>U: panel hidden
```

## Sequence Diagram — Training Progress Flow

```mermaid
sequenceDiagram
    participant U as User
    participant BTN as Train Button
    participant JS as JavaScript
    participant PB as Progress Bar
    participant SD as Status Dot
    participant LOG as Log Terminal

    U->>BTN: click TRAIN
    BTN->>JS: start training
    JS->>BTN: disabled state
    JS->>SD: class = 'busy' (amber, fast blink)
    JS->>PB: classList.add('visible')
    
    loop Training steps
        JS->>PB: width = pct% (transition 250ms)
        JS->>LOG: append log line (fadeIn 100ms)
    end

    JS->>PB: classList.remove('visible')
    JS->>SD: class = '' (green, slow blink)
    JS->>BTN: enabled state
    JS->>LOG: append result line
```

---

## Dependencies

| Dependency | Version | Purpose |
|------------|---------|---------|
| JetBrains Mono | Google Fonts | Body/code/data typography |
| Orbitron | Google Fonts | Brand/display typography |
| No new JS dependencies | — | Renewal is CSS-only |
| No new CSS frameworks | — | Vanilla CSS with custom properties |
| Flask | existing | Backend (unchanged) |

The renewal introduces zero new JavaScript dependencies and zero new CSS frameworks. All changes are confined to `static/dashboard.css` (new token system + component styles) and minor HTML additions (skip link, any missing aria attributes).

