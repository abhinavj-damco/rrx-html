# CAP Design System — HTML5 + CSS

Plain HTML and CSS for the CAP coupling app (Regal Rexnord · Kop-Flex HP). Colours, type and component specs match the Figma file **RRX Mockup › Main Flow** (CAP Tokens collection and the Form Component, button, Status, Tab_menu, Read Only, header, toolbar, rail, footer, wizard and popup components). No framework and no JavaScript: link one CSS file and copy the HTML.

```
cap-html/
├── index.html              Component library: every component and state, with copy-ready HTML
├── dashboard.html          Dashboard_design 3 — no active design
├── start-wizard.html       Start HP Wizard popup — Select Coupling Type & Brand
├── wizard-operating-conditions.html   Dashboard_design 3_1 — HP Wizard step 1
├── wizard-style-selection.html        Dashboard_design 3_2 — step 2
├── wizard-driving-bore.html           Dashboard_design 3_3 — step 3
├── wizard-driven-bore.html            Dashboard_design 3_3 (Driven) — step 3
├── wizard-shaft-separation.html       Dashboard_design 3_4 — step 4
├── wizard-size-selection.html         Dashboard_design 3_5 — step 5
├── wizard-additional-information.html Dashboard_design 3_6 — step 6 (Finish)
├── design-ready.html                  Dashboard_design 3_7 — design created
├── mod-hub-rigid-driving.html         Dashboard_design 3_8 — Hub/Rigid Details (+ mod-hub-rigid-driven.html)
├── mod-disc-pack.html                 Dashboard_design 3_9 — Disc Pack Information
├── mod-spacer.html                    Dashboard_design 3_10 — Spacer Information
├── mod-hardware-driving.html          Dashboard_design 3_12 — Hardware Information (+ mod-hardware-driven.html)
├── mod-adapter-driving.html           Damco › Adapter Details (+ mod-adapter-driven.html)
├── mod-ga-notes.html                  Damco › GA Drawing Notes
├── mod-flange-driving.html            Damco › Flange Connections (+ mod-flange-driven.html)
├── mod-bom.html                       Damco › Bill of Materials
├── util-bolt-stress.html              Utilities › Bolt Stress Calculations
├── util-tube-stress.html              Utilities › Tube Stress Calculations
├── util-hub-stress.html               Utilities › Hub Stress Calculations
├── util-axial-stiffness.html          Utilities › Axial Stiffness Calculations
├── summary-report.html                CAP Summary Report page (Input / Component / Total Summary tabs) — toolbar › Summary
├── bore-*.html             Popups opened from Driving Bore (Cust. Bores, Options, Metric Shaft,
│                           AGMA Metric message, Save menu), shown over the step
├── assets/img/             oring-groove-detail.svg (Hub/Rigid Bore Options drawing)
│                           coupling/ product photos and brand logos exported from Figma
├── dist/css/cap.css        Compiled CSS (link this)
├── dist/css/cap.min.css    Minified
├── scss/                   Source
│   ├── abstracts/          _tokens.scss (all values) · _functions.scss · _mixins.scss
│   ├── base/               :root variables · reset · text-style classes · utilities
│   ├── components/         button · tabs · field · control (input, select) · choice (checkbox, radio, switch)
│   │                       tolerance · readonly · badge · group · table · dialog · empty-state
│   │                       note · section-head · subpanel · grid-form · menu · diagram
│   └── layout/             header · toolbar · project-panel · rail · footer · shell · wizard
├── assets/docs.css         Styles for index.html only
└── tools/                  build_pages.py + wizard_pages.py regenerate all pages from one set of snippets
```

## Use it

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap">
<link rel="stylesheet" href="dist/css/cap.css">
```

Open `index.html` in a browser, find the component, click **Show HTML** and copy the markup. Works the same in ASP.NET Razor views, static pages or any front-end framework.

## Change it

```bash
npm install
npm run build    # scss → dist/css/cap.css + cap.min.css
npm run watch    # rebuild on save
python3 tools/build_pages.py   # only if you edit the example pages
```

All values live in `scss/abstracts/_tokens.scss`. They are emitted as CSS custom properties (`--cap-color-brand`, `--cap-space-4`, `--cap-radius-md` …), so you can also re-theme at runtime — for a later brand (Falk, Zurn…) override the variables under a class on `<html>`.

In your own SCSS: `@use 'scss/abstracts' as *;` gives `color(brand)`, `space(4)`, `radius(md)`, `@include type(label)` and `@include focus-ring`.

## Naming

BEM with a `cap-` prefix: block `.cap-btn`, element `.cap-dialog__header`, modifier `.cap-btn--secondary`.

States come from HTML attributes, so a script only has to set the attribute:

| State | Attribute | Components |
| --- | --- | --- |
| Disabled | `disabled` | buttons, inputs, selects, checkboxes, rail items, `<fieldset>` groups |
| Error | `aria-invalid="true"` on the input | text input, select |
| Selected tab | `aria-selected="true"` | `.cap-tabs__tab` |
| Selected row | `aria-selected="true"` on `<tr>` | `.cap-table` |
| Current page / panel | `aria-current="page"` | header links, rail items |
| Collapsed panel | untick the hidden `.cap-project__state` checkbox (no script needed), or add `.cap-project--collapsed` from script | Project Information |
| Open dialog | `dialog.showModal()` | `.cap-dialog` |

## Text size by screen

Every font size is `calc(<size> - var(--cap-font-step))`. `--cap-font-step` is `0px` by default and `1px` on screens 1366px wide or narrower, or 768px tall or shorter (`scss/base/_root.scss`), so all text is 1px smaller on small laptops: 12px → 11px minimum, 13px labels → 12px, 14px body → 13px. In windows 600px tall or less the step is `2px` (10px minimum). Change the media query or the step there to tune it.

## Utilities

The header's **Utilities** item is a no-script dropdown (`<details class="cap-header__menu">`) that opens the four calculation tools. Each tool uses the panel layout with Save ▾ and Close (back to the dashboard).

## Label colons

Field and value labels end with a colon ("Operating HP (hp):"). It is added by CSS (`scss/base/_label-colon.scss`, `::after`), so the HTML label text stays clean for screen readers and data binding. Checkbox / radio labels, section titles, column heads and table headers have no colon.

## Accessibility

- Tabs that work without script (`.cap-tabset`): each tab is a label around a hidden radio, so click, Tab and the arrow keys switch panels. Used by the CAP Summary Report.

- The Save ▾ button in wizard and panel footers is a native `<details class="cap-dropdown">` with Save and Save As, so it opens with a click, Enter or Space and needs no script. `bore-save-menu.html` shows it open.

- Project Information collapses and expands on every page with no script: the panel icon (and the title when collapsed) is a label for a hidden checkbox, so mouse, Tab + Space and screen readers ("Show Project Information") all work.

- Every control has a visible 2px focus outline (`--cap-color-focus`).
- Checkboxes, radios and the switch are native inputs, so keyboard and forms work.
- Labels use `<label for>`; hints and errors are linked with `aria-describedby`.
- Groups are `<fieldset>`/`<legend>`; read-only values are `<dl>` text, not disabled inputs.
- Text colours meet WCAG AA (4.5:1). Brand green is never used for text.

## Where this differs from Figma

- Disabled primary button is grey (Figma keeps the blue fill).
- Checkbox has a disabled state (missing in the Figma set).
- Footer links are dark (white on white in Figma).
- Dialog titles use Lexend (Lato in Figma), keeping to the two brand fonts.
- Selected table rows use the blue tint (VB6 used red); red is kept for problems.
- The header shows "Regal Rexnord" as text until the official white logo file is added.
- Numbers in inputs are right-aligned (Figma shows them left-aligned) so columns of values line up.

## Screens

The pages are linked as a click-through: Start HP Wizard (or New) → Select Coupling Type & Brand popup → Submit → Operating Conditions → Style Selection → Driving Bore → Driven Bore → Shaft Separation → Size Selection → Additional Information → Finish → Design ready. On Design ready the toolbar outputs and the Modifications rail are live; Hub / Rigid, Adapter, Disc Pack, Spacer, Conn. Flange, Hardware, GA Notes and BOM open their panels (Hub/Rigid, Adapter, Conn. Flange and Hardware switch between Driving and Driven), and Cancel / OK / Close return to Design ready. Wizard Cancel returns to the dashboard. Ticking a group title (Max Continuous Conditions, Speed Data, Special Operating Conditions, Tapered Flange, Hub Pilot, Spacer Tuning…) switches its fields on with CSS only (`:has()`), so the prototype works without script. Keyboard Tab can still reach the greyed fields, so in the app the script should also toggle `disabled` on the `<fieldset>`.

## Driving Bore popups

| Button on Driving Bore | Figma popup | Page |
| --- | --- | --- |
| Cust. Bores | Customer Group - popup (Customer Defined Bores) | `bore-customer-bores.html` |
| Options | Hub/Rigid Bore Options - popup | `bore-options.html` |
| Metric Shaft | Metric Shaft (Driving/ Driven/ Both Ends Identical) | `bore-metric-shaft.html` |
| (one-end variant) | Metric Shaft (Driving) - popup | `bore-metric-shaft-driving.html` |
| AGMA Metric | Coupling Automation Program - popup | `bore-agma-metric.html` |
| Save ▾ | Dropdown_Flow | `bore-save-menu.html` |

AGMA Inch, BSM and DIN have no popup in Figma yet. Each popup page shows the step behind a static overlay (`.cap-overlay`); in the app, open the same `<dialog class="cap-dialog">` markup with `showModal()` and drop the overlay wrapper. Close, Cancel and OK link back to the step.

## Start HP Wizard popup

`start-wizard.html` covers the three Figma states of "Select Coupling Type & Brand" in one page. The type and brand cards are native radios (`.cap-choice-card`), the unit is a segmented radio (`.cap-segmented`), and a small page style uses `:has()` to show the brands for the chosen type, show the Unit step, and enable Submit once a brand is picked — no script. Cancel and Close return to the dashboard; Submit opens Operating Conditions. In the app, toggle `hidden` on the brand sets and `disabled` on Submit instead.

The Figma subtitle ("Give your search a name…") was carried over from the Save Search popup; the page uses "Select the coupling type, then choose a brand to start the wizard."
