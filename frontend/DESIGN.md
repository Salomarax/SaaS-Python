# Design System

> **Foundation**: Shadcn `base-lyra` preset · Base color `olive` · Preset ID `b2CQvmZ6m`
>
> This document **extends** the preset — it never overrides or contradicts it.
> All token values come from `app/globals.css`. Do NOT redefine them here.

---

## Overview

A precise, structured, and trust-oriented interface for a Chilean regulatory compliance SaaS platform.
The visual language communicates authority and clarity — dense data, zero ambiguity, sharp geometry.

**Design pillars:**

1. **Structured precision** — Sharp edges, clean borders, high information density.
2. **Trust through restraint** — Olive-neutral canvas with strategic indigo accents.
3. **Compliance-first hierarchy** — Status and progress are always the most visible elements.
4. **Responsive by default** — Mobile-ready for field audits; desktop-optimized for evaluation workflows.

---

## Preset Token Reference

All colors use OKLCH. The canonical source is `app/globals.css`.
Agents MUST use Tailwind utility classes that map to these tokens — never raw OKLCH values.

### Semantic Color Mapping

| Role                   | Light Token                              | Dark Token                               | Tailwind Class           |
| ---------------------- | ---------------------------------------- | ---------------------------------------- | ------------------------ |
| Page background        | `--background` (white)                   | `--background` (deep olive-black)        | `bg-background`          |
| Primary text           | `--foreground` (near-black, olive tint)  | `--foreground` (near-white, olive tint)  | `text-foreground`        |
| Interactive primary    | `--primary` (deep indigo)                | `--primary` (muted indigo)               | `bg-primary`             |
| Primary on-color       | `--primary-foreground` (near-white blue) | `--primary-foreground` (near-white blue) | `text-primary-foreground` |
| Cards / elevated       | `--card`                                 | `--card`                                 | `bg-card`                |
| Surfaces / muted areas | `--muted` (warm olive-gray)              | `--muted` (dark olive-gray)              | `bg-muted`               |
| Subdued text           | `--muted-foreground`                     | `--muted-foreground`                     | `text-muted-foreground`  |
| Borders                | `--border` (olive-tinted light gray)     | `--border` (white 10% opacity)           | `border-border`          |
| Destructive            | `--destructive`                          | `--destructive`                          | `text-destructive`       |

### Chart Colors (Compliance Dashboards)

The preset provides five chart colors in a teal-green gradient scale.
Use these for compliance metrics, normative progress, and multi-series charts.

| Token        | Tailwind Class    | Usage                            |
| ------------ | ----------------- | -------------------------------- |
| `--chart-1`  | `bg-chart-1`      | Highest value / best performance |
| `--chart-2`  | `bg-chart-2`      | Above average                    |
| `--chart-3`  | `bg-chart-3`      | Average / neutral                |
| `--chart-4`  | `bg-chart-4`      | Below average                    |
| `--chart-5`  | `bg-chart-5`      | Lowest value / critical          |

---

## Typography

### Font Stack

Already configured in `app/layout.tsx`. Do NOT add or change fonts.

| Role       | Font        | CSS Variable    | Usage                                              |
| ---------- | ----------- | --------------- | -------------------------------------------------- |
| Sans-serif | **Inter**   | `--font-sans`   | All headings, body text, UI labels, form inputs     |
| Monospace  | Geist Mono  | `--font-mono`   | RUT display, normative IDs, legal article numbers   |

### Type Scale

Use Tailwind's default size classes. Apply `font-sans` implicitly (set on `<html>`).

| Element            | Classes                                            | Notes                               |
| ------------------ | -------------------------------------------------- | ----------------------------------- |
| Page title (h1)    | `text-2xl font-semibold tracking-tight`            | One per page maximum                |
| Section title (h2) | `text-lg font-semibold`                            | Dashboard sections, form groups     |
| Subsection (h3)    | `text-base font-medium`                            | Card titles, table group headers    |
| Body               | `text-sm leading-relaxed`                          | Default for all content             |
| Caption / helper   | `text-xs text-muted-foreground`                    | Field hints, timestamps, metadata   |
| Legal IDs / RUT    | `text-sm font-mono tracking-wide`                  | Always monospace for scanability    |
| Badge / chip       | `text-xs font-medium`                              | Status labels, role badges          |

### Hierarchy Rule

Establish hierarchy through **font weight and size** — not color alone.
Reserve color differentiation for status semantics (see Compliance Patterns below).

---

## Geometry & Spacing

### Border Radius

The preset defines a base `--radius: 0.625rem` with computed scale.
However, **buttons use `rounded-none`** — this is the `base-lyra` signature.

| Element                | Radius Class    | Notes                                        |
| ---------------------- | --------------- | -------------------------------------------- |
| Buttons                | `rounded-none`  | **Mandatory** — sharp corners are the preset identity |
| Cards                  | `rounded-lg`    | Uses `--radius` (0.625rem)                   |
| Popovers / dropdowns   | `rounded-lg`    | Consistent with cards                        |
| Inputs                 | `rounded-none`  | Match button geometry                        |
| Badges / chips         | `rounded-sm`    | Subtle rounding only                         |
| Toasts / notifications | `rounded-lg`    | Consistent with cards                        |
| Avatars / user icons   | `rounded-full`  | Exception: always circular                   |
| Progress bars          | `rounded-sm`    | Thin, precision-oriented                     |

> **Rule**: Never mix `rounded-full` and `rounded-none` in the same interactive group.
> Avatars are the only exception because they represent people, not actions.

### Spacing Scale

Use Tailwind's default 4px grid system. Key rhythm values:

| Context                 | Spacing           | Notes                              |
| ----------------------- | ----------------- | ---------------------------------- |
| Page padding            | `p-6` (desktop)   | `p-4` on mobile                    |
| Card padding            | `p-4` to `p-6`    | Consistent within a view           |
| Between sections        | `gap-6` or `gap-8` | Clear visual separation           |
| Between related items   | `gap-3` or `gap-4` | Within a card or group            |
| Between form fields     | `gap-4`           | Uniform vertical rhythm            |
| Inline icon + text      | `gap-1.5`         | Tight coupling                     |

---

## Elevation & Borders

The preset uses **border-first elevation** — minimal shadows, strong borders.

| Pattern                  | Implementation                                          |
| ------------------------ | ------------------------------------------------------- |
| Card elevation           | `border border-border bg-card` — no shadow              |
| Active/selected card     | `border-primary` — primary border for emphasis           |
| Hover state (clickable)  | `hover:bg-muted` — background shift only                |
| Sidebar separation       | `border-r border-sidebar-border`                        |
| Table row separation     | `border-b border-border` — horizontal lines only        |
| Focus ring               | Handled by preset: `focus-visible:ring-1 focus-visible:ring-ring/50` |

> **Rule**: Do NOT add `shadow-*` classes for structural elevation.
> Shadows are reserved for temporary overlays (popovers, modals, command palette).

---

## Iconography

- **Library**: Phosphor Icons (`@phosphor-icons/react`)
- **Default weight**: Regular
- **Sizes**: Follow button context — `size-4` default, `size-3` for xs/sm, `size-5` for standalone
- **Color**: Inherits text color. Do NOT apply explicit color to icons unless they represent a semantic state

### Icon Usage by Feature

| Context                  | Suggested Icons (Phosphor)                          |
| ------------------------ | --------------------------------------------------- |
| Dashboard / metrics      | `ChartBar`, `TrendUp`, `Gauge`                      |
| Normativas / laws        | `Scales`, `BookOpen`, `FileText`                    |
| Compliance status        | `CheckCircle`, `XCircle`, `Warning`, `Clock`        |
| BCN import               | `CloudArrowDown`, `MagnifyingGlass`, `ArrowsClockwise` |
| User / roles             | `User`, `Shield`, `Lock`                            |
| Actions (CRUD)           | `Plus`, `PencilSimple`, `Trash`, `FloppyDisk`       |
| Navigation               | `List`, `CaretRight`, `House`, `SignOut`             |
| Evidence / attachments   | `Paperclip`, `Link`, `UploadSimple`                 |

---

## Component Patterns

All components MUST be installed via `pnpm dlx shadcn@latest add <component>`.
Custom components extend — never replace — the Shadcn primitives.

### Buttons

Already installed. Six variants from the preset:

| Variant       | Usage                                                   |
| ------------- | ------------------------------------------------------- |
| `default`     | Primary CTAs: "Guardar Cambios", "Importar Normativa"   |
| `outline`     | Secondary actions: "Cancelar", "Volver"                 |
| `secondary`   | Contextual actions: "Ver Detalle", filter toggles       |
| `ghost`       | Tertiary: icon-only actions, table row actions           |
| `destructive` | Deletion: "Eliminar Normativa" — always requires confirmation |
| `link`        | Inline navigation, text links within content             |

**Button sizing**:
- Default (`h-8`) for most actions
- `sm` (`h-7`) inside tables and dense layouts
- `lg` (`h-9`) for primary page-level CTAs only

### Cards

Use for: normative summaries, compliance metrics, evaluation groups.

```
Structure:
┌─────────────────────────────────────┐
│ [Icon] Title              [Status] │  ← CardHeader
│ Entity · Type · Date               │  ← CardDescription
├─────────────────────────────────────┤
│ Progress bar ████████░░░░ 72%      │  ← CardContent
│ 36/50 artículos cumplidos          │
├─────────────────────────────────────┤
│ [Ver Detalle]     [Eliminar]       │  ← CardFooter
└─────────────────────────────────────┘
```

### Tables (Data-Dense Views)

Used for: normative listings, article evaluations, user management.

- Use `border-b border-border` for row separation (no full grid)
- Header row: `bg-muted text-muted-foreground text-xs font-medium uppercase tracking-wider`
- Sortable columns: indicate with `CaretUpDown` icon
- Row hover: `hover:bg-muted/50`
- Dense mode for evaluation checklists: reduce row padding to `py-2 px-3`

### Forms

Used for: RUT login, manual normative creation, article evaluation, BCN search.

- Labels: `text-sm font-medium` above each input
- Helper text: `text-xs text-muted-foreground` below inputs
- Required field indicator: `*` character after label text, colored `text-destructive`
- Input groups: wrap in `<fieldset>` with `<legend>` for accessibility
- Inline validation: show below field in `text-xs text-destructive`

### Toast Notifications

Used for: save confirmations, import results, error alerts, connection failures.

| Type    | Style                                                           |
| ------- | --------------------------------------------------------------- |
| Success | Green accent (chart-2 tone), `CheckCircle` icon                 |
| Error   | Destructive color, `XCircle` icon                               |
| Warning | Amber/warm tone, `Warning` icon                                 |
| Info    | Primary color, `Info` icon                                      |

Toast placement: bottom-right on desktop, bottom-center on mobile.
Duration: 4 seconds for success/info, persistent until dismissed for errors.

---

## Compliance-Specific Patterns

These are domain-specific UI patterns that don't exist in Shadcn's catalog.
Build them as custom components using the preset tokens.

### Progress Indicators

Every normative has a compliance percentage (0–100%). Visualize with semantic color tiers:

| Tier            | Range    | Color Strategy                                  | Label          |
| --------------- | -------- | ----------------------------------------------- | -------------- |
| Critical        | 0 – 29%  | `bg-destructive/20 text-destructive`             | "Crítico"      |
| At risk         | 30 – 59% | Amber (extend palette: `oklch(0.75 0.15 70)`)   | "En riesgo"    |
| In progress     | 60 – 84% | `bg-chart-2/20 text-chart-2` (teal-green)        | "En progreso"  |
| Compliant       | 85 – 100%| `bg-chart-1/20 text-chart-1` (bright green)      | "Cumplido"     |

> **Implementation note**: Define the amber color as a single CSS variable `--color-warning` in `globals.css`
> inside the `@theme inline` block, using the preset's OKLCH format. This is an **extension**, not an override.

### Compliance Progress Bar

```
Component: <ComplianceBar percentage={72} />

Visual:
  ████████████████░░░░░░░  72%
  ← filled (chart-2) →← empty (muted) →

Structure:
- Container: h-2 bg-muted rounded-sm w-full
- Fill: dynamic width + color based on tier
- Label: text-xs font-mono outside the bar (right-aligned)
```

### Status Badges

For article evaluation states:

| State       | Style                                                  | Icon            |
| ----------- | ------------------------------------------------------ | --------------- |
| Cumple      | `bg-chart-1/15 text-chart-1 border border-chart-1/30`  | `CheckCircle`   |
| No cumple   | `bg-destructive/15 text-destructive border border-destructive/30` | `XCircle` |
| Pendiente   | `bg-muted text-muted-foreground border border-border`  | `Clock`         |

Badges use `rounded-sm`, `text-xs font-medium`, `px-2 py-0.5`.

### Evaluation Checklist Row

Each article in a normative evaluation follows this layout:

```
┌──────────────────────────────────────────────────────┐
│ [Toggle] Art. 12 — Título del artículo    [Cumple ✓] │
│                                                      │
│ Justificación: ________________________________      │
│                                                      │
│ Evidencia: [📎 documento.pdf]  [+ Agregar]           │
└──────────────────────────────────────────────────────┘
```

- Toggle: checkbox or switch for cumple/no cumple
- Article number: `font-mono text-sm`
- Justification: textarea, auto-expand
- Evidence: file chip with link, ghost button to add

### RUT Input

Custom input that normalizes Chilean RUT format in real-time:

- Display: `font-mono tracking-wider text-base` for readability
- Validation: real-time mathematical check with visual feedback
- Format: auto-insert dots and dash as user types (e.g., `12.345.678-5`)
- Error state: `border-destructive ring-1 ring-destructive/20`

---

## Layout Patterns

### Application Shell

```
┌─────────────────────────────────────────────────┐
│ Sidebar (collapsible)  │  Main Content          │
│                        │                        │
│ [Logo/Brand]           │  [Page Title]          │
│                        │                        │
│ Dashboard              │  ┌──────────────────┐  │
│ Normativas             │  │   Content Area   │  │
│ Importar BCN           │  │                  │  │
│ Feriados               │  │                  │  │
│                        │  └──────────────────┘  │
│ ─────────────          │                        │
│ [User] [Logout]        │                        │
└─────────────────────────────────────────────────┘
```

- Sidebar: use preset tokens (`bg-sidebar`, `text-sidebar-foreground`, etc.)
- Sidebar width: `w-64` expanded, `w-16` collapsed (icon-only)
- Main content: `flex-1` with `max-w-7xl mx-auto` for comfortable reading width
- On mobile: sidebar collapses to hamburguer overlay

### Page Layouts

| Page            | Layout                                                       |
| --------------- | ------------------------------------------------------------ |
| Login           | Centered card (`max-w-md mx-auto`), no sidebar              |
| Dashboard       | Sidebar + grid of metric cards (`grid-cols-1 md:grid-cols-2 lg:grid-cols-3`) |
| Normativa list  | Sidebar + full-width table                                   |
| Normativa detail| Sidebar + scrollable checklist with sticky header            |
| BCN import      | Sidebar + search panel + preview card                        |
| Feriados        | Sidebar + simple table or calendar view                      |

### Responsive Strategy

| Breakpoint | Behavior                                                 |
| ---------- | -------------------------------------------------------- |
| `< 640px`  | Sidebar hidden (overlay on toggle), single column, `p-4` |
| `640–1024` | Sidebar collapsed (icons only), two columns max          |
| `> 1024`   | Sidebar expanded, full layout                            |

---

## Dark Mode

Fully supported via `next-themes` + `ThemeProvider` (already configured).
Toggle: keyboard shortcut `d` (already implemented in `theme-provider.tsx`).

### Rules

1. **Never use raw color values** — always use token classes (`bg-background`, `text-foreground`, etc.)
2. **Test both modes** — every screen must be verified in light and dark
3. The preset handles all token switching automatically via `.dark` class
4. For custom compliance colors (warning/amber tier), define both `:root` and `.dark` variants

---

## Animation & Interaction

- **Library**: `tw-animate-css` (already installed)
- **Philosophy**: Purposeful, not decorative — animations communicate state changes

| Interaction         | Animation                                        |
| ------------------- | ------------------------------------------------ |
| Page transitions    | None (instant navigation for data-heavy app)     |
| Toast entry/exit    | Slide in from edge + fade                        |
| Dropdown / popover  | `animate-in fade-in-0 zoom-in-95` (Shadcn default) |
| Progress bar fill   | `transition-all duration-500 ease-out`           |
| Sidebar collapse    | `transition-[width] duration-200 ease-in-out`    |
| Button press        | `active:translate-y-px` (preset default)         |
| Skeleton loading    | `animate-pulse` for data placeholders            |

> **Rule**: Do NOT add decorative animations (bounce, wiggle, spin).
> This is a compliance platform — motion must be purposeful.

---

## Accessibility

- Minimum contrast ratio: **4.5:1** for all text (WCAG AA)
- All interactive elements must have visible focus indicators (preset handles this)
- Form inputs require associated `<label>` elements
- Destructive actions require a confirmation dialog — never single-click delete
- Role badges use both color AND text — never color alone to convey meaning
- Toast notifications include `role="alert"` for screen readers
- Tables use proper `<thead>`, `<th scope="col">`, and `aria-sort` for sortable columns
- Language attribute: `lang="es"` on `<html>`

---

## Do's and Don'ts

### Do

- ✅ Use `bg-primary` sparingly — only for the single most important CTA per view
- ✅ Use `border-border` for structural separation instead of shadows
- ✅ Display RUT and legal IDs in `font-mono` for scanability
- ✅ Show compliance percentage as both bar AND number (redundant encoding)
- ✅ Use `text-destructive` for non-compliance states and deletion affordances
- ✅ Install components via `pnpm dlx shadcn@latest add <component>`
- ✅ Keep interactive elements `rounded-none` to maintain the preset identity
- ✅ Use the `@base-ui/react` primitives that come with the preset

### Don't

- ❌ Override preset CSS variables in `globals.css` (extend only)
- ❌ Add `shadow-*` for card elevation — use borders
- ❌ Mix rounded and sharp corners in the same interaction group
- ❌ Use decorative animations on a compliance platform
- ❌ Display compliance status with color alone — always pair with text/icon
- ❌ Use Radix UI primitives — the preset uses `@base-ui/react`
- ❌ Use Lucide icons — the preset uses Phosphor Icons
- ❌ Add custom fonts — Inter and Geist Mono are already configured
- ❌ Create raw `<button>` elements — always use the `Button` component

---

## File & Component Conventions

| Concern                  | Path                                |
| ------------------------ | ----------------------------------- |
| Global tokens            | `app/globals.css`                   |
| Shadcn UI components     | `components/ui/*`                   |
| Custom domain components | `components/<feature>/*`            |
| Utility functions        | `lib/utils.ts` (`cn()` helper)      |
| Theme provider           | `components/theme-provider.tsx`     |
| Shadcn config            | `components.json`                   |
| Icon library             | `@phosphor-icons/react`             |
| Component variants       | CVA (`class-variance-authority`)    |

### Naming Conventions

- Components: PascalCase files (`ComplianceBar.tsx`, `StatusBadge.tsx`)
- Feature folders: kebab-case (`components/compliance-dashboard/`)
- Utilities: camelCase exports (`formatRut()`, `calculateCompliance()`)
