"""Builds index.html (component library) and dashboard.html from the snippets below.

Each component example is written once: the page shows it live and, under
"Show HTML", the same markup as copy-ready code. Run:  python3 tools/build_pages.py
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- icons
ICON = {
    'chevron': '<svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M5 7.5l5 5 5-5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'close': '<svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M5 5l10 10M15 5L5 15" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    'alert': '<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8" fill="currentColor"/><path d="M10 5.5v5.5" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><circle cx="10" cy="14" r="1.1" fill="#fff"/></svg>',
    'info': '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><circle cx="10" cy="10" r="8" fill="currentColor"/><path d="M10 9v5" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><circle cx="10" cy="6.2" r="1.1" fill="#fff"/></svg>',
    'panel': '<svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><rect x="3" y="3" width="14" height="14" rx="2" stroke="currentColor" stroke-width="1.4"/><path d="M8 3v14" stroke="currentColor" stroke-width="1.4"/></svg>',
}


def dedent(s: str) -> str:
    lines = s.strip('\n').splitlines()
    pad = min((len(l) - len(l.lstrip()) for l in lines if l.strip()), default=0)
    return '\n'.join(l[pad:] for l in lines)


def example(markup: str, demo_class: str = '') -> str:
    markup = dedent(markup)
    code = html.escape(markup)
    return (
        f'<div class="docs-example"><div class="docs-example__demo {demo_class}">\n{markup}\n</div>'
        f'<details><summary>Show HTML</summary><pre><code>{code}</code></pre></details></div>'
    )


def section(id_: str, title: str, intro: str, body: str) -> str:
    return f'<section class="docs-section" id="{id_}"><h2>{title}</h2><p>{intro}</p>\n{body}\n</section>'


# ---------------------------------------------------------------- shared shell pieces
UTILITIES = [('Bolt Stress Calculations', 'util-bolt-stress.html'), ('Tube Stress Calculations', 'util-tube-stress.html'),
             ('Hub Stress Calculations', 'util-hub-stress.html'), ('Axial Stiffness Calculations', 'util-axial-stiffness.html')]


def header(product='HP - Wizard', active='Dashboard', current_util=None):
    """Top bar. Utilities is a no-script dropdown (<details>) listing the calculation tools."""
    def link(n, href):
        return f'<li><a class="cap-header__link" href="{href}"{" aria-current=\"page\"" if n == active else ""}>{n}</a></li>'
    util_items = ''.join(f'<li><a class="cap-menu__item" href="{h}"{" aria-current=\"true\"" if t == current_util else ""}>{t}</a></li>' for t, h in UTILITIES)
    util = (f'<li><details class="cap-header__menu cap-dropdown"><summary class="cap-header__link"{" aria-current=\"page\"" if active == "Utilities" else ""}>Utilities '
            + ICON['chevron'].replace('<svg', '<svg width="16" height="16"') + f'</summary><ul class="cap-menu cap-menu--down" aria-label="Utilities">{util_items}</ul></details></li>')
    items = link('Dashboard', 'dashboard.html') + util + link('Supervisor', '#') + link('Help Desk', '#')
    return f'''<header class="cap-header">
  <a class="cap-header__brand" href="#">
    <!-- Replace with the official white Regal Rexnord logo: <img class="cap-header__logo" src="…" alt="Regal Rexnord"> -->
    <span class="cap-header__wordmark">Regal Rexnord</span>
  </a>
  <span class="cap-header__divider" aria-hidden="true"></span>
  <span class="cap-header__product">{product}</span>
  <nav class="cap-header__nav" aria-label="Main">
    <ul>{items}</ul>
  </nav>
  <div class="cap-header__end">
    <button class="cap-header__user" type="button" aria-haspopup="menu">
      <span><span class="cap-header__user-name">Bharathi Pamarthi</span><span class="cap-header__user-role">Admin</span></span>
      {ICON['chevron'].replace('<svg', '<svg width="18" height="18"')}
    </button>
  </div>
</header>'''


TOOLBAR = '''<div class="cap-toolbar" role="toolbar" aria-label="File actions">
  <a class="cap-btn cap-btn--tertiary" href="start-wizard.html">New</a>
  <button class="cap-btn cap-btn--tertiary" type="button">Open</button>
  <span class="cap-toolbar__sep" role="separator" aria-orientation="vertical"></span>
  <button class="cap-btn cap-btn--tertiary" type="button" disabled>AutoCAD Link</button>
  <button class="cap-btn cap-btn--tertiary" type="button" disabled>Summary</button>
  <button class="cap-btn cap-btn--tertiary" type="button" disabled>Coupling Builder</button>
  <button class="cap-btn cap-btn--tertiary" type="button" disabled>API 671 Datasheet</button>
</div>'''

FOOTER = '''<footer class="cap-footer">
  <span>Copyright © 2026 Regal Rexnord Corporation, All Rights Reserved.</span>
  <ul><li><a href="#">Privacy</a></li><li><a href="#">Terms of Use</a></li></ul>
</footer>'''


def project_panel(collapsed=False, tone='', id_='project-toggle'):
    data = [
        ('Customer', [('Customer Name', 'ABC000000')]),
        ('Project', [('Project Name', 'HP - Project'), ('Customer Order No.', '#0011'), ('Reference Number', '#9087654231'),
                     ('CP Number', '#9087654231'), ('Quote Number', '#9087654231'), ('Order Quantity', '56')]),
        ('Equipment', [('Driving Equipment', 'AB56'), ('Driven Equipment', 'CD56'), ('Assembly Dwg. No.', 'EF56')]),
    ]
    sections = '\n'.join(
        f'  <section class="cap-project__section">\n    <h3 class="cap-project__section-title">{t}</h3>\n    <dl>\n'
        + '\n'.join(f'      <div class="cap-project__row"><dt>{l}</dt><dd>{v}</dd></div>' for l, v in rows)
        + '\n    </dl>\n  </section>'
        for t, rows in data
    )
    # CSS-only collapse: a visually hidden checkbox (checked = expanded) drives the panel
    # through :has(); the icon and the title are both its labels, so the whole collapsed
    # strip is clickable. Developers can swap it for a button + .cap-project--collapsed.
    cls = 'cap-project' + (f' cap-project--{tone}' if tone else '')
    return f'''<aside class="{cls}" aria-label="Project Information">
  <div class="cap-project__head">
    <h2 class="cap-project__title"><label for="{id_}">Project Information</label></h2>
    <label class="cap-project__toggle" title="Show or hide Project Information"><input class="cap-project__state" type="checkbox" id="{id_}"{'' if collapsed else ' checked'} aria-label="Show Project Information">{ICON['panel']}</label>
  </div>
{sections}
</aside>'''


def rail(active=None, disabled=False, desc=None):
    items = ['Size', 'DBSE', 'Bore', 'Hub / Rigid', 'Adapter', 'Sleeve', 'Spacer', 'Disc Pack', 'Conn. Flange', 'Shroud', 'Hardware', 'GA Notes', 'BOM']
    lis = '\n'.join(
        f'    <li><button class="cap-rail__item" type="button"{" aria-current=\"page\"" if i == active else ""}{" disabled" if disabled else ""}>{i}</button></li>'
        for i in items
    )
    d = f'\n    <p class="cap-rail__desc">{desc}</p>' if desc else ''
    return f'''<nav class="cap-rail" aria-label="Modifications">
  <div class="cap-rail__head">
    <h2 class="cap-rail__title">Modifications</h2>{d}
  </div>
  <ul>
{lis}
  </ul>
</nav>'''



def save_menu(open_=False) -> str:
    """Save ▾ dropdown (Save / Save As). A native <details>, so it opens and closes with
    mouse and keyboard without script. Opens upwards from the footer."""
    return (f'<details class="cap-menu-anchor cap-dropdown"{" open" if open_ else ""}>\n'
            f'      <summary class="cap-btn">Save {ICON["chevron"]}</summary>\n'
            '      <ul class="cap-menu" aria-label="Save options">\n'
            '        <li><button class="cap-menu__item" type="button">Save</button></li>\n'
            '        <li><button class="cap-menu__item" type="button">Save As</button></li>\n'
            '      </ul>\n    </details>')

EMPTY = '''<section class="cap-empty" aria-labelledby="empty-title">
  <h1 class="cap-empty__title" id="empty-title">No active design</h1>
  <p class="cap-empty__text">Choose a wizard to start a new coupling design, or open a saved CDF file.</p>
  <div class="cap-empty__actions">
    <a class="cap-btn cap-btn--lg" href="start-wizard.html">Start HP Wizard</a>
    <button class="cap-btn cap-btn--secondary cap-btn--lg" type="button">Open CDF file</button>
  </div>
</section>'''


def field(id_, label, value, unit=None, extra_cls='', hint=None, error=None, disabled=False, required=False, label_w=170, numeric=True, placeholder=None):
    desc = []
    if error:
        desc.append(f'{id_}-error')
    if hint:
        desc.append(f'{id_}-hint')
    attrs = ''
    if numeric:
        attrs += ' inputmode="decimal"'
    if desc:
        attrs += f' aria-describedby="{" ".join(desc)}"'
    if error:
        attrs += ' aria-invalid="true"'
    if disabled:
        attrs += ' disabled'
    if required:
        attrs += ' required'
    if placeholder:
        attrs += f' placeholder="{placeholder}"'
    if extra_cls == 'readonly':
        attrs += ' readonly'
    ctl = f' cap-control--{extra_cls}' if extra_cls else ''
    u = f'\n      <span class="cap-control__unit" aria-hidden="true">{unit}</span>' if unit else ''
    req = '<span class="cap-field__req" aria-hidden="true">*</span>' if required else ''
    err = f'\n    <p class="cap-field__error" id="{id_}-error">{ICON["alert"]}<span>{error}</span></p>' if error else ''
    hnt = f'\n    <p class="cap-field__hint" id="{id_}-hint">{hint}</p>' if hint else ''
    unit_label = f' ({unit})' if unit and False else ''
    return f'''<div class="cap-field" style="--cap-label-width:{label_w}px">
  <label class="cap-field__label" for="{id_}">{req}{label}{unit_label}</label>
  <div class="cap-field__control">
    <div class="cap-control{ctl}">
      <input class="cap-control__input" id="{id_}" value="{value}"{attrs}>{u}
    </div>{err}{hnt}
  </div>
</div>'''


# ---------------------------------------------------------------- component library
def library() -> str:
    colors = [
        ('brand', '#02306B', 'Header, primary buttons, titles'),
        ('brand-hover', '#1E4E8C', 'Hover, wizard and dialog title bars'),
        ('brand-tint', '#EAF0F8', 'Selected rows, active rail item'),
        ('brand-green', '#62AE2C', 'Accent only, never text (2.8:1)'),
        ('brand-gray', '#5D6B7E', 'Units, hints, captions (5.4:1)'),
        ('surface', '#FFFFFF', 'Panels, forms, tables'),
        ('surface-page', '#F4F6F9', 'App background, disabled fields'),
        ('surface-sunken', '#EEF2F6', 'Calculated and read-only values'),
        ('surface-muted', '#F8FAFC', 'Dialog body'),
        ('line', '#C1C8D1', 'Dividers, panel borders'),
        ('line-strong', '#7A8698', 'Control borders (3.7:1)'),
        ('ink', '#1B2433', 'Values, body, titles (15.6:1)'),
        ('ink-label', '#59595A', 'Field labels (7.0:1)'),
        ('ink-disabled', '#9AA4B2', 'Disabled text'),
        ('focus', '#2A5EA8', 'Focus outline'),
        ('danger', '#B42318', 'Errors, failed checks (6.6:1)'),
        ('danger-soft', '#FDECEA', 'Error backgrounds'),
        ('warning', '#8A5300', 'Near a limit (6.3:1)'),
        ('warning-soft', '#FFF4DB', 'Warning backgrounds'),
        ('success', '#2E6B12', 'Passed checks, Excel (6.5:1)'),
        ('success-soft', '#EAF5E1', 'Pass backgrounds'),
    ]
    swatches = '\n'.join(
        f'<div class="docs-swatch"><div class="docs-swatch__chip" style="background:var(--cap-color-{n})"></div>'
        f'<div class="docs-swatch__meta"><b>{n}</b><code>--cap-color-{n} · {h}</code><span>{u}</span></div></div>'
        for n, h, u in colors
    )
    types = [
        ('page-title', 'Lexend 24/32 · 600', 'Operating Conditions'),
        ('section-title', 'Lexend 18/24 · 600', 'Max Continuous Conditions'),
        ('subsection-title', 'Lexend 14/20 · 600', 'Project Information'),
        ('label-title', 'Lexend 13/18 · 600', 'Spacer Tuning'),
        ('body', 'Arial 14/20', 'Choose a wizard to start a new coupling design.'),
        ('label', 'Arial 13/18', 'Operating Speed (RPM)'),
        ('value', 'Arial 13/18', '6303.000'),
        ('value-strong', 'Arial 16/24 · 700', '3004 RMS / 3004 RMS'),
        ('table-header', 'Arial 12/16 · 700 · caps', 'Required   Capacity'),
        ('caption', 'Arial 12/16', 'Min 0 · 3 decimals'),
        ('button', 'Arial 14/20 · 700', 'Auto selection'),
    ]
    type_rows = '\n'.join(
        f'<dt>.cap-text-{n}<br>{spec}</dt><dd class="cap-text-{n}">{s}</dd>' for n, spec, s in types
    )

    parts = []

    # ---------------- Foundations
    parts.append('<p class="docs-part" id="foundations">Foundations</p>')
    parts.append(section('colour', 'Colour', 'Every colour is a CSS custom property set in <code>scss/abstracts/_tokens.scss</code>. Text pairs meet WCAG AA (4.5:1). Use the variable, never the hex.', f'<div class="docs-grid" style="margin-top:12px">{swatches}</div>'))
    parts.append(section('type', 'Typography', 'Lexend for titles, Arial for everything else, tabular digits for numbers. Each Figma text style is a class (<code>.cap-text-…</code>) and a Sass mixin (<code>@include type(label)</code>).', f'<div class="docs-example"><div class="docs-example__demo"><dl class="docs-type">{type_rows}</dl></div></div>'))
    spacing = ''.join(f'<figure><div class="docs-scale__bar" style="width:{v}px;height:{v}px"></div>space-{k} · {v}px</figure>' for k, v in [('1', 4), ('2', 8), ('3', 12), ('4', 16), ('6', 24), ('8', 32)])
    radii = ''.join(f'<figure><div class="docs-scale__box" style="border-radius:{v}"></div>radius-{k} · {v}</figure>' for k, v in [('sm', '2px'), ('md', '4px'), ('lg', '8px')])
    parts.append(section('space', 'Spacing and radius', 'A 4px grid. Corners stay tight, like engineering drawings.', f'<div class="docs-example"><div class="docs-example__demo"><div class="docs-scale">{spacing}</div><div class="docs-scale" style="margin-top:20px">{radii}</div></div></div>'))

    # ---------------- Actions
    parts.append('<p class="docs-part" id="actions">Actions</p>')
    parts.append(section('button', 'Button', 'One primary button per footer, last on the right. Secondary for every other action, tertiary for toolbars and Help, Excel for exports only. Disable with the <code>disabled</code> attribute.', example('''
        <p class="docs-label">Variants</p>
        <div class="cap-row">
          <button class="cap-btn" type="button">Next</button>
          <button class="cap-btn cap-btn--secondary" type="button">Cancel</button>
          <button class="cap-btn cap-btn--tertiary" type="button">Help</button>
          <button class="cap-btn cap-btn--excel" type="button">Open Excel</button>
        </div>
        <p class="docs-label" style="margin-top:8px">Disabled</p>
        <div class="cap-row">
          <button class="cap-btn" type="button" disabled>Finish</button>
          <button class="cap-btn cap-btn--secondary" type="button" disabled>Back</button>
          <button class="cap-btn cap-btn--tertiary" type="button" disabled>AutoCAD Link</button>
          <button class="cap-btn cap-btn--excel" type="button" disabled>Open Excel</button>
        </div>
        <p class="docs-label" style="margin-top:8px">Sizes: sm 30px · default 32px · lg 40px</p>
        <div class="cap-row">
          <button class="cap-btn cap-btn--secondary cap-btn--sm" type="button">Select bolt</button>
          <button class="cap-btn" type="button">Auto selection</button>
          <button class="cap-btn cap-btn--lg" type="button">Start HP Wizard</button>
          <span style="display:inline-flex;padding:8px;border-radius:4px;background:var(--cap-color-brand-hover)">
            <button class="cap-icon-btn cap-icon-btn--on-brand" type="button" aria-label="Close">''' + ICON['close'] + '''</button>
          </span>
        </div>''')))
    parts.append(section('tabs', 'Tabs', 'Mark the current tab with <code>aria-selected="true"</code> and link it to its panel with <code>aria-controls</code>. Your script moves the selection and handles the arrow keys.', example('''
        <div class="cap-tabs" role="tablist" aria-label="Summary sections">
          <button class="cap-tabs__tab" role="tab" id="tab-input" aria-selected="false" aria-controls="panel-total" tabindex="-1">Input Summary</button>
          <button class="cap-tabs__tab" role="tab" id="tab-component" aria-selected="false" aria-controls="panel-total" tabindex="-1">Component Summary <span class="cap-tabs__badge">14</span></button>
          <button class="cap-tabs__tab" role="tab" id="tab-total" aria-selected="true" aria-controls="panel-total">Total Summary</button>
          <button class="cap-tabs__tab" role="tab" aria-selected="false" disabled>API 671</button>
        </div>
        <div class="cap-tabs__panel" role="tabpanel" id="panel-total" aria-labelledby="tab-total">
          <p>Total Weight 20.8 lb · Total Wr² 58 lb-in² · Lateral Critical Speed 24866 RPM</p>
        </div>''')))

    # ---------------- Forms
    parts.append('<p class="docs-part" id="forms">Forms</p>')
    parts.append(section('field', 'Field', 'Label on the left, right-aligned, like the VB6 forms. Give every field in a group the same <code>--cap-label-width</code>. Put the unit in the label or in the box, never both. Link hints and errors with <code>aria-describedby</code>.', example(
        '<div class="cap-stack" style="max-width:520px">\n' + field('ex-hp', 'Operating HP (hp)', '50', required=True, hint='Min 0 · 2 decimals') + '\n'
        + field('ex-rpm', 'Operating Speed (RPM)', '0', error='Enter a speed above 0 RPM.') + '\n'
        + '''<div class="cap-field cap-field--stacked" style="margin-top:4px">
  <label class="cap-field__label" for="ex-mat">Material</label>
  <div class="cap-field__control"><div class="cap-control cap-control--lg"><input class="cap-control__input" id="ex-mat" value="ES-101-MS-4340"></div></div>
</div>
</div>''')))
    parts.append(section('input', 'Text input', 'States are set by modifiers and attributes: <code>.cap-control--calculated</code> (CAP filled it in, still editable), <code>.cap-control--readonly</code> + <code>readonly</code>, <code>disabled</code>, <code>aria-invalid="true"</code>. Numbers right-align when the input has <code>inputmode="decimal"</code>.', example(
        '<div class="cap-stack" style="max-width:480px">\n'
        + field('st-1', 'Editable', '6303', label_w=200) + '\n'
        + field('st-2', 'With unit', '2.910', unit='in', label_w=200) + '\n'
        + field('st-3', 'Calculated (auto)', '24.000', unit='in', extra_cls='calculated', hint='Filled in by CAP. You can overwrite it.', label_w=200) + '\n'
        + field('st-4', 'Read-only', '0.375', unit='in', extra_cls='readonly', label_w=200) + '\n'
        + field('st-5', 'Disabled', '0.0', disabled=True, label_w=200) + '\n'
        + field('st-6', 'Error', '-1', unit='in', error='Enter 0 or more.', label_w=200) + '\n</div>')))
    parts.append(section('select', 'Select', 'A native <code>&lt;select&gt;</code> inside <code>.cap-control--select</code>: keyboard, type-ahead and long catalog lists work without script.', example('''
        <div class="cap-stack" style="max-width:460px">
          <div class="cap-field" style="--cap-label-width:140px">
            <label class="cap-field__label" for="sel-cat">Category</label>
            <div class="cap-field__control"><div class="cap-control cap-control--select">
              <select class="cap-control__input" id="sel-cat"><option>Agitators</option><option>Compressors</option><option>Pumps</option></select>
            </div></div>
          </div>
          <div class="cap-field" style="--cap-label-width:140px">
            <label class="cap-field__label" for="sel-app">Application</label>
            <div class="cap-field__control"><div class="cap-control cap-control--select">
              <select class="cap-control__input" id="sel-app"><option value="" selected disabled>Select</option><option>Pure Liquids</option></select>
            </div></div>
          </div>
          <div class="cap-field" style="--cap-label-width:140px">
            <label class="cap-field__label" for="sel-kd">KD41 size</label>
            <div class="cap-field__control"><div class="cap-control cap-control--select">
              <select class="cap-control__input" id="sel-kd" disabled><option>Select</option></select>
            </div></div>
          </div>
        </div>''')))
    parts.append(section('choice', 'Checkbox, radio and switch', 'Native inputs with <code>appearance: none</code>, so Space, arrow keys and forms work as usual. Group radios in a <code>&lt;fieldset&gt;</code> with a legend. Use the switch only for settings that apply at once.', example('''
        <div class="cap-cols">
          <div class="cap-stack">
            <label class="cap-check"><input class="cap-check__input" type="checkbox" checked> Automatic Cutoff</label>
            <label class="cap-check"><input class="cap-check__input" type="checkbox"> On Flange OD</label>
            <label class="cap-check"><input class="cap-check__input" type="checkbox" disabled> Use Shrouded Bolt Adapter (KD42)</label>
            <label class="cap-check cap-check--emphasis"><input class="cap-check__input" type="checkbox"> Spacer Tuning</label>
          </div>
          <fieldset class="cap-radio-group">
            <legend>Coupling Type</legend>
            <label class="cap-check"><input class="cap-radio__input" type="radio" name="ctype" checked> Close Coupled</label>
            <label class="cap-check"><input class="cap-radio__input" type="radio" name="ctype"> Spacer Type</label>
            <label class="cap-check"><input class="cap-radio__input" type="radio" name="ctype" disabled> Floating Shaft</label>
          </fieldset>
          <div class="cap-stack">
            <fieldset class="cap-radio-group cap-radio-group--inline">
              <legend class="cap-sr-only">End</legend>
              <label class="cap-check"><input class="cap-radio__input" type="radio" name="end" checked> Driving</label>
              <label class="cap-check"><input class="cap-radio__input" type="radio" name="end"> Driven</label>
            </fieldset>
            <label class="cap-check"><input class="cap-switch" type="checkbox" role="switch" checked> Show metric units</label>
            <label class="cap-check"><input class="cap-switch" type="checkbox" role="switch"> Rebuild on change</label>
            <label class="cap-check"><input class="cap-switch" type="checkbox" role="switch" disabled> Supervisor override</label>
          </div>
        </div>''')))
    parts.append(section('tolerance', 'Tolerance input', 'Nominal value with plus and minus tolerance (Flange Connections). The field label names the nominal box; the tolerance boxes carry their own <code>aria-label</code>.', example('''
        <div class="cap-field" style="--cap-label-width:170px">
          <label class="cap-field__label" for="tol-sleeve">Sleeve Flange Width</label>
          <div class="cap-field__control">
            <div class="cap-tolerance">
              <div class="cap-control cap-w-sm"><input class="cap-control__input" id="tol-sleeve" value="0.290" inputmode="decimal"><span class="cap-control__unit" aria-hidden="true">in</span></div>
              <span class="cap-tolerance__sign" aria-hidden="true">+</span>
              <div class="cap-control cap-w-xs"><input class="cap-control__input" aria-label="Plus tolerance" value="0.005" inputmode="decimal"></div>
              <span class="cap-tolerance__sign" aria-hidden="true">−</span>
              <div class="cap-control cap-w-xs"><input class="cap-control__input" aria-label="Minus tolerance" value="0.005" inputmode="decimal"></div>
            </div>
          </div>
        </div>''')))

    # ---------------- Data display
    parts.append('<p class="docs-part" id="data">Data display</p>')
    parts.append(section('readonly', 'Read-only values', 'Values the user can\'t edit are text in a <code>&lt;dl&gt;</code>, not disabled inputs, so they stay readable. An empty <code>&lt;dd&gt;</code> shows a dash.', example('''
        <dl class="cap-readonly-list" style="--cap-label-width:170px;max-width:420px">
          <div class="cap-readonly"><dt>Sleeve Weight (lb)</dt><dd>3.0</dd></div>
          <div class="cap-readonly"><dt>Sleeve Wr² (lb-in²)</dt><dd>12.4</dd></div>
          <div class="cap-readonly"><dt>Driving Hub Type</dt><dd></dd></div>
          <div class="cap-readonly"><dt>LCS/RPM Ratio</dt><dd class="cap-readonly--danger">0.0</dd></div>
          <div class="cap-readonly"><dt>Length of Protrusion (in)</dt><dd>0.079 <span title="Bolt length beyond the nut" style="color:var(--cap-color-brand)">''' + ICON['info'] + '''</span></dd></div>
        </dl>''')))
    parts.append(section('badge', 'Status badge', 'Put the meaning in words; colour alone isn\'t enough.', example('''
        <div class="cap-row">
          <span class="cap-badge cap-badge--success">✓ Min. DBSE OK</span>
          <span class="cap-badge cap-badge--warning">Near limit</span>
          <span class="cap-badge cap-badge--info">Auto</span>
          <span class="cap-badge cap-badge--error">Exceeds capacity</span>
          <span class="cap-badge">Draft</span>
        </div>''')))
    parts.append(section('group', 'Group panel', 'A <code>&lt;fieldset&gt;</code> with the title as its <code>&lt;legend&gt;</code>. A checkbox in the legend switches the group: unticked, the box greys out and its fields cannot be used; tick it and they switch on (no script). In the app, also toggle <code>disabled</code> on the fieldset so the fields leave the tab order and are not submitted.', example(
        '<div class="cap-cols">\n'
        + '<fieldset class="cap-group">\n  <legend class="cap-group__title">Normal Operating Conditions</legend>\n  <div class="cap-group__body">\n'
        + field('gp-hp', 'Operating HP (hp)', '50', label_w=150) + '\n' + field('gp-rpm', 'Operating Speed (RPM)', '500', label_w=150)
        + '\n  </div>\n</fieldset>\n'
        + '<fieldset class="cap-group">\n  <legend class="cap-group__title"><label><input class="cap-check__input" type="checkbox"> Max Continuous Conditions</label></legend>\n  <div class="cap-group__body">\n'
        + field('gp-mhp', 'Max. Cont. HP (hp)', '0', label_w=150) + '\n' + field('gp-mrpm', 'Max. Cont. Speed (RPM)', '0', label_w=150)
        + '\n  </div>\n</fieldset>\n'
        + '''<fieldset class="cap-group cap-group--panel">
  <legend class="cap-group__title">Calculated values</legend>
  <div class="cap-group__body">
    <dl class="cap-readonly-list" style="--cap-label-width:150px">
      <div class="cap-readonly"><dt>Spacer Weight (lb)</dt><dd>8.0</dd></div>
      <div class="cap-readonly"><dt>Spacer C of G (in)</dt><dd>10.09</dd></div>
    </dl>
  </div>
</fieldset>\n</div>''')))
    parts.append(section('table', 'Data table', 'Uppercase headers, 28px rows, tabular digits. Add <code>.cap-num</code> to numeric cells. Selection is <code>aria-selected="true"</code> on the row (blue tint, never red). <code>.is-danger</code> flags a problem row.', example('''
        <div class="cap-cols">
          <div class="cap-table-wrap">
            <table class="cap-table cap-table--selectable">
              <caption class="cap-table__caption">Bolt details</caption>
              <thead><tr><th scope="col">Part</th><th scope="col">Threads</th><th scope="col" class="cap-num">O.D.</th><th scope="col" class="cap-num">Grip</th><th scope="col" class="cap-num">Length</th></tr></thead>
              <tbody>
                <tr tabindex="-1"><td>WA83768</td><td>1/4-28</td><td class="cap-num">0.2495</td><td class="cap-num">0.25</td><td class="cap-num">0.735</td></tr>
                <tr tabindex="0" aria-selected="true"><td>WA82270</td><td>1/4-28</td><td class="cap-num">0.2495</td><td class="cap-num">0.475</td><td class="cap-num">1</td></tr>
                <tr tabindex="-1"><td>WA85968</td><td>1/4-28</td><td class="cap-num">0.2495</td><td class="cap-num">0.81</td><td class="cap-num">1.38</td></tr>
                <tr tabindex="-1"><td>WA85942</td><td>1/4-28</td><td class="cap-num">0.2495</td><td class="cap-num">0.865</td><td class="cap-num">1.43</td></tr>
              </tbody>
            </table>
          </div>
          <div class="cap-table-wrap">
            <table class="cap-table">
              <caption class="cap-table__caption">Required vs capacity</caption>
              <thead><tr><th scope="col">Parameter</th><th scope="col" class="cap-num">Required</th><th scope="col" class="cap-num">Capacity</th></tr></thead>
              <tbody>
                <tr><th scope="row">Max. Cont. Torque (in-lb)</th><td class="cap-num">9454</td><td class="cap-num">30000</td></tr>
                <tr class="is-danger"><th scope="row">Peak Torque Rating (in-lb)</th><td class="cap-num">38200</td><td class="cap-num">36000</td></tr>
              </tbody>
            </table>
          </div>
        </div>''')))

    # ---------------- App shell
    parts.append('<p class="docs-part" id="shell">App shell</p>')
    parts.append(section('header', 'Header', 'Blue bar with the logo, wizard name, main menu and the signed-in user. Mark the current menu item with <code>aria-current="page"</code>. Use the official white Regal Rexnord logo file; the text is a placeholder.', example(header(), 'docs-example__demo--flush')))
    parts.append(section('toolbar', 'Toolbar', 'File and output actions. Outputs stay disabled until a design exists.', example(TOOLBAR, 'docs-example__demo--flush')))
    parts.append(section('project', 'Project Information panel', 'Left panel with customer, project and equipment details. Click the panel icon (or the title when collapsed) to collapse and expand it; this works without script — a hidden checkbox, <code>.cap-project__state</code>, is checked when the panel is open. Leave out <code>checked</code> to start collapsed. With script you can instead toggle <code>.cap-project--collapsed</code>. <code>.cap-project--brand</code> gives the blue variation.', example(
        '<div style="display:flex;gap:8px;height:440px">\n' + project_panel(id_='doc-project-1') + '\n' + project_panel(tone='brand', id_='doc-project-2') + '\n' + project_panel(collapsed=True, id_='doc-project-3') + '\n</div>', 'docs-example__demo--page')))
    parts.append(section('rail', 'Modifications rail', 'Right-hand list of modification panels. The open one gets <code>aria-current="page"</code>; before a design exists every item is <code>disabled</code> with a note.', example(
        '<div style="display:flex;gap:8px">\n' + rail(active='Sleeve') + '\n' + rail(disabled=True, desc='Available after a wizard run') + '\n</div>', 'docs-example__demo--page')))
    parts.append(section('footer', 'Footer', 'Copyright line and legal links.', example(FOOTER, 'docs-example__demo--flush')))

    # ---------------- Patterns
    parts.append('<p class="docs-part" id="patterns">Patterns</p>')
    parts.append(section('wizard', 'Wizard step', 'One step: blue title bar with the step count, the step\'s groups, Save on the left and Cancel / Back / Next on the right. Keep the VB6 fields and order.', example(
        '''<section class="cap-wizard" aria-labelledby="wz-title">
  <header class="cap-wizard__header">
    <h2 class="cap-wizard__title" id="wz-title">Operating Conditions</h2>
    <span class="cap-wizard__step">Step 1 of 6</span>
  </header>
  <div class="cap-wizard__body">
    <div class="cap-wizard__cols">
      <div>
        <fieldset class="cap-group">
          <legend class="cap-group__title">Normal Operating Conditions</legend>
          <div class="cap-group__body">
''' + '\n'.join(field(i, l, v, label_w=170, extra_cls=c, hint=h) for i, l, v, c, h in [
            ('wz-hp', 'Operating HP (hp)', '50', '', None), ('wz-rpm', 'Operating Speed (RPM)', '500', '', None),
            ('wz-tq', 'Operating Torque (in-lb)', '6303', 'calculated', 'Calculated from HP and speed.')]) + '''
          </div>
        </fieldset>
      </div>
      <div>
        <fieldset class="cap-group">
          <legend class="cap-group__title"><label><input class="cap-check__input" type="checkbox"> Max Continuous Conditions</label></legend>
          <div class="cap-group__body">
''' + '\n'.join(field(i, l, '0', label_w=170) for i, l in [('wz-mhp', 'Max. Cont. HP (hp)'), ('wz-mrpm', 'Max. Cont. Speed (RPM)')]) + '''
          </div>
        </fieldset>
      </div>
    </div>
  </div>
  <footer class="cap-wizard__footer">
    <button class="cap-btn" type="button">Save</button>
    <div class="cap-wizard__footer-end">
      <button class="cap-btn cap-btn--secondary" type="button">Cancel</button>
      <button class="cap-btn cap-btn--secondary" type="button" disabled>Back</button>
      <button class="cap-btn" type="button">Next</button>
    </div>
  </footer>
</section>''', 'docs-example__demo--page')))
    parts.append(section('dialog', 'Dialog', 'Modification panels and utilities use the native <code>&lt;dialog&gt;</code>: call <code>showModal()</code> to open it and you get focus trapping, Esc to close and an inert page behind. <code>.cap-dialog--inline</code> shows it in place for mock-ups like this one.', example(
        '''<dialog class="cap-dialog cap-dialog--md cap-dialog--inline" open aria-labelledby="dlg-sleeve">
  <header class="cap-dialog__header">
    <h2 class="cap-dialog__title" id="dlg-sleeve">Sleeve Details</h2>
    <button class="cap-icon-btn cap-icon-btn--on-brand" type="button" aria-label="Close">''' + ICON['close'] + '''</button>
  </header>
  <div class="cap-dialog__body">
    <fieldset class="cap-group cap-group--panel">
      <legend class="cap-sr-only">End</legend>
      <div class="cap-radio-group cap-radio-group--inline">
        <label class="cap-check"><input class="cap-radio__input" type="radio" name="dlg-end" checked> Driving</label>
        <label class="cap-check"><input class="cap-radio__input" type="radio" name="dlg-end"> Driven</label>
      </div>
    </fieldset>
    <fieldset class="cap-group cap-group--panel">
      <legend class="cap-group__title">Sleeve</legend>
      <div class="cap-group__body">
''' + field('dlg-f2f', 'Flange to Flange', '3.425', unit='in', label_w=150).replace('<div class="cap-control">', '<div class="cap-control cap-w-md">') + '''
        <dl class="cap-readonly-list" style="--cap-label-width:150px">
          <div class="cap-readonly"><dt>Sleeve Weight (lb)</dt><dd>3.0</dd></div>
          <div class="cap-readonly"><dt>Sleeve C of G (in)</dt><dd>1.79</dd></div>
        </dl>
        <p class="cap-text-caption cap-muted">C of G is measured from the left flange face.</p>
      </div>
    </fieldset>
  </div>
  <footer class="cap-dialog__footer">
    <button class="cap-btn cap-btn--tertiary" type="button">Help</button>
    <div class="cap-dialog__footer-end">
      <button class="cap-btn cap-btn--secondary" type="button">Cancel</button>
      <button class="cap-btn" type="button">OK</button>
    </div>
  </footer>
</dialog>''', 'docs-example__demo--page')))
    parts.append(section('empty', 'Empty state', 'Shown on the dashboard when no design is open.', example(EMPTY, 'docs-example__demo--page')))

    nav = '''
      <h2>Foundations</h2><ul><li><a href="#colour">Colour</a></li><li><a href="#type">Typography</a></li><li><a href="#space">Spacing and radius</a></li></ul>
      <h2>Actions</h2><ul><li><a href="#button">Button</a></li><li><a href="#tabs">Tabs</a></li></ul>
      <h2>Forms</h2><ul><li><a href="#field">Field</a></li><li><a href="#input">Text input</a></li><li><a href="#select">Select</a></li><li><a href="#choice">Checkbox, radio, switch</a></li><li><a href="#tolerance">Tolerance input</a></li></ul>
      <h2>Data display</h2><ul><li><a href="#readonly">Read-only values</a></li><li><a href="#badge">Status badge</a></li><li><a href="#group">Group panel</a></li><li><a href="#table">Data table</a></li></ul>
      <h2>App shell</h2><ul><li><a href="#header">Header</a></li><li><a href="#toolbar">Toolbar</a></li><li><a href="#project">Project Information</a></li><li><a href="#rail">Modifications rail</a></li><li><a href="#footer">Footer</a></li></ul>
      <h2>Patterns</h2><ul><li><a href="#wizard">Wizard step</a></li><li><a href="#dialog">Dialog</a></li><li><a href="#empty">Empty state</a></li></ul>
      <h2>Screens</h2><ul><li><a href="dashboard.html">Dashboard</a></li><li><a href="start-wizard.html">Start HP Wizard (popup)</a></li><li><a href="wizard-operating-conditions.html">1 · Operating Conditions</a></li><li><a href="wizard-style-selection.html">2 · Style Selection</a></li><li><a href="wizard-driving-bore.html">3 · Driving Bore</a></li><li><a href="wizard-driven-bore.html">3 · Driven Bore</a></li><li><a href="wizard-shaft-separation.html">4 · Shaft Separation</a></li><li><a href="wizard-size-selection.html">5 · Size Selection</a></li><li><a href="wizard-additional-information.html">6 · Additional Information</a></li><li><a href="design-ready.html">Design ready</a></li></ul>
      <h2>Modifications</h2><ul><li><a href="mod-hub-rigid-driving.html">Hub/Rigid Details</a></li><li><a href="mod-disc-pack.html">Disc Pack Information</a></li><li><a href="mod-spacer.html">Spacer Information</a></li><li><a href="mod-hardware-driving.html">Hardware Information</a></li><li><a href="mod-adapter-driving.html">Adapter Details</a></li><li><a href="mod-ga-notes.html">GA Drawing Notes</a></li><li><a href="mod-flange-driving.html">Flange Connections</a></li><li><a href="mod-bom.html">Bill of Materials</a></li><li><a href="summary-report.html">CAP Summary Report</a></li></ul>
      <h2>Utilities</h2><ul><li><a href="util-bolt-stress.html">Bolt Stress Calculations</a></li><li><a href="util-tube-stress.html">Tube Stress Calculations</a></li><li><a href="util-hub-stress.html">Hub Stress Calculations</a></li><li><a href="util-axial-stiffness.html">Axial Stiffness Calculations</a></li></ul>
      <h2>Driving Bore popups</h2><ul><li><a href="bore-customer-bores.html">Customer Defined Bores</a></li><li><a href="bore-options.html">Hub/Rigid Bore Options</a></li><li><a href="bore-metric-shaft.html">Metric Shaft</a></li><li><a href="bore-metric-shaft-driving.html">Metric Shaft (one end)</a></li><li><a href="bore-agma-metric.html">AGMA Metric message</a></li><li><a href="bore-save-menu.html">Save menu</a></li></ul>
      <div class="docs-nav__cta"><a class="cap-btn cap-btn--secondary cap-btn--block" href="dashboard.html">Open the Dashboard</a></div>'''

    intro = '''<header class="docs-intro">
        <h1>CAP Design System</h1>
        <p>HTML and CSS for the CAP coupling app (Kop-Flex HP), matched to the Figma components on the Main Flow page of RRX Mockup. Link <code>dist/css/cap.css</code>, copy the HTML under each example, and style screens only with these classes and the <code>--cap-…</code> variables. Interactive behaviour (tabs, dialogs, row selection, collapsing the panel) is left to your script: the CSS reacts to the ARIA attributes it sets.</p>
        <div class="docs-intro__meta"><span class="cap-badge cap-badge--info">HTML5 + CSS</span><span class="cap-badge">SCSS source</span><span class="cap-badge">No JavaScript required</span><span class="cap-badge cap-badge--success">WCAG AA text contrast</span></div>
        <ol class="docs-rules">
          <li>Wrap every input in a <code>.cap-field</code> with a real <code>&lt;label for&gt;</code>.</li>
          <li>Show values the user can't change as read-only text, not disabled inputs.</li>
          <li>One primary button per footer, last on the right.</li>
          <li>Selection is blue tint; red is only for problems.</li>
          <li>Keep the VB6 fields, order and decimal places.</li>
        </ol>
      </header>'''

    return nav, intro + '\n' + '\n'.join(parts)


def page(title: str, head_extra: str, body: str) -> str:
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&amp;display=swap">
  <link rel="stylesheet" href="dist/css/cap.css">
{head_extra}</head>
<body>
{body}
</body>
</html>
'''


def build():
    nav, main = library()
    index_body = f'''<div class="docs">
  <nav class="docs-nav" aria-label="Design system">
    <div class="docs-nav__brand">CAP Design System</div>
    <p class="docs-nav__sub">Regal Rexnord · Kop-Flex HP</p>{nav}
  </nav>
  <main class="docs-main">
      {main}
  </main>
</div>'''
    (ROOT / 'index.html').write_text(page('CAP HTML Design System', '  <link rel="stylesheet" href="assets/docs.css">\n', index_body))

    dash_body = f'''<div class="dash-scroll">
<div class="cap-app">
{header()}
{TOOLBAR}
<div class="cap-app__body">
{project_panel()}
<main class="cap-app__main">
  <div class="cap-app__center">
{EMPTY}
  </div>
</main>
</div>
{FOOTER}
</div>
</div>'''
    style = '  <style>html, body {{ height: 100%; }} .dash-scroll {{ height: 100%; overflow: auto; }} .dash-scroll > .cap-app {{ min-width: 1024px; }}</style>\n'.replace('{{', '{').replace('}}', '}')
    (ROOT / 'dashboard.html').write_text(page('CAP Dashboard', style, dash_body))
    from start_wizard import STYLE as SW_STYLE, popup
    (ROOT / 'start-wizard.html').write_text(page('Start HP Wizard · CAP', style + SW_STYLE, dash_body + popup()))
    print('built index.html, dashboard.html and start-wizard.html')
    from wizard_pages import build_wizard
    build_wizard(ROOT)


if __name__ == '__main__':
    build()
