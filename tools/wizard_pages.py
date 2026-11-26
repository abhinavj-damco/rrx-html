"""HP Wizard screens from Figma (RRX Mockup › Main Flow):

  Dashboard_design 3_1  →  wizard-operating-conditions.html  (Step 1 of 6)
  Dashboard_design 3_2  →  wizard-style-selection.html       (Step 2 of 6)
  Dashboard_design 3_3  →  wizard-driving-bore.html          (Step 3 of 6)

Called from build_pages.py. Pure HTML + the cap.css classes; no JavaScript.
"""
from build_pages import save_menu as save_menu_html, FOOTER, ICON, TOOLBAR, header, page, project_panel

MODS = ['Size', 'DBSE', 'Bore', 'Hub / Rigid', 'Adapter', 'Sleeve', 'Spacer', 'Disc Pack', 'Conn. Flange', 'Shroud', 'Hardware', 'GA Notes', 'BOM']

# (title, page, step number shown). Driving and Driven Bore are both step 3, as in Figma.
STEPS = [
    ('Operating Conditions', 'wizard-operating-conditions.html', 1),
    ('Style Selection', 'wizard-style-selection.html', 2),
    ('Driving Bore', 'wizard-driving-bore.html', 3),
    ('Driven Bore', 'wizard-driven-bore.html', 3),
    ('Shaft Separation', 'wizard-shaft-separation.html', 4),
    ('Size Selection', 'wizard-size-selection.html', 5),
    ('Additional Information', 'wizard-additional-information.html', 6),
]
STEP_COUNT = 6
FINISH_PAGE = 'design-ready.html'


def rail_project() -> str:
    """Right rail while the wizard runs: Project is current, modifications wait for a finished design."""
    items = ['    <li><button class="cap-rail__item" type="button" aria-current="page">Project</button></li>']
    items += [f'    <li><button class="cap-rail__item" type="button" disabled>{m}</button></li>' for m in MODS]
    return '<nav class="cap-rail" aria-label="Modifications">\n  <ul>\n' + '\n'.join(items) + '\n  </ul>\n</nav>'


def fld(id_, label, value='0', state='', box='cap-w-field', lw=166, after='', placeholder='', numeric=True, describedby=''):
    """Inline field: right-aligned label, fixed-width box, optional element after the box."""
    attrs = ' inputmode="decimal"' if numeric else ''
    if state == 'disabled':
        attrs += ' disabled'
    if placeholder:
        attrs += f' placeholder="{placeholder}"'
    if describedby:
        attrs += f' aria-describedby="{describedby}"'
    val = f' value="{value}"' if value != '' else ''
    ctl = ' cap-control--calculated' if state == 'calculated' else ''
    row = ' cap-field__control--row' if after else ''
    return (
        f'<div class="cap-field" style="--cap-label-width:{lw}px">\n'
        f'  <label class="cap-field__label" for="{id_}">{label}</label>\n'
        f'  <div class="cap-field__control{row}">\n'
        f'    <div class="cap-control {box}{ctl}"><input class="cap-control__input" id="{id_}"{val}{attrs}></div>{after}\n'
        f'  </div>\n</div>'
    )


def group(title, fields, switch_id=None, on=True, cls=''):
    """Group box. With switch_id the title gets a checkbox: ticking it switches the fields on
    (CSS only, via :has() — see _group.scss). Without script the fieldset is never `disabled`."""
    dis = '' if (on or switch_id) else ' disabled'
    if switch_id:
        legend = (f'<legend class="cap-group__title"><label><input class="cap-check__input" type="checkbox" id="{switch_id}"'
                  f'{" checked" if on else ""}> {title}</label></legend>')
    else:
        legend = f'<legend class="cap-group__title">{title}</legend>'
    body = '\n'.join(fields)
    return f'<fieldset class="cap-group {cls}"{dis}>\n  {legend}\n  <div class="cap-group__body">\n{body}\n  </div>\n</fieldset>'


def wizard(step: int, body: str, wide=False, save_menu=False, back_href=None) -> str:
    title, _, number = STEPS[step]
    prev = STEPS[step - 1][1] if step > 0 else None
    nxt = STEPS[step + 1][1] if step + 1 < len(STEPS) else None
    back = (f'<a class="cap-btn cap-btn--secondary" href="{prev}">Back</a>' if prev
            else '<button class="cap-btn cap-btn--secondary" type="button" disabled>Back</button>')
    next_ = (f'<a class="cap-btn" href="{nxt}">Next</a>' if nxt
             else f'<a class="cap-btn" href="{FINISH_PAGE}">Finish</a>')
    save = save_menu_html(open_=save_menu)
    return f'''<section class="cap-wizard{" cap-wizard--wide" if wide else ""}" aria-labelledby="step-title">
  <header class="cap-wizard__header">
    <h1 class="cap-wizard__title" id="step-title">{title}</h1>
    <span class="cap-wizard__step">Step {number} of {STEP_COUNT}</span>
  </header>
  <div class="cap-wizard__body">
{body}
  </div>
  <footer class="cap-wizard__footer">
    {save}
    <div class="cap-wizard__footer-end">
      <a class="cap-btn cap-btn--secondary" href="dashboard.html">Cancel</a>
      {back}
      {next_}
    </div>
  </footer>
</section>'''


def screen(title: str, main: str, overlay: str = '', rail: str = '', toolbar: str = '', active: str = 'Dashboard', util: str = None) -> str:
    body = f'''<div class="dash-scroll">
<div class="cap-app">
{header(active=active, current_util=util)}
{toolbar or TOOLBAR}
<div class="cap-app__body">
{project_panel(collapsed=True)}
<main class="cap-app__main">
{main}
</main>
{rail or rail_project()}
</div>
{FOOTER}
</div>
</div>{overlay}'''
    style = ('  <style>html, body { height: 100%; } .dash-scroll { height: 100%; overflow: auto; } '
             '.dash-scroll > .cap-app { min-width: 1180px; }</style>\n')
    return page(title, style, body)


# ---------------------------------------------------------------- 3_1 Operating Conditions
def operating_conditions() -> str:
    left = '\n'.join([
        group('Normal Operating Conditions', [
            fld('oc-hp', 'Operating HP (hp)'),
            fld('oc-rpm', 'Operating Speed (RPM)'),
            fld('oc-torque', 'Operating Torque (in-lb)'),
        ]),
        group('Max Continuous Conditions', [
            fld('oc-mc-hp', 'Max. Cont. HP (hp)'),
            fld('oc-mc-rpm', 'Max. Cont. Speed (RPM)'),
            fld('oc-mc-torque', 'Max. Cont. Torque (in-lb)'),
        ], switch_id='oc-mc-on', on=False),
        group('Speed Data', [
            fld('oc-min', 'Min. Speed (RPM)'),
            fld('oc-max', 'Max. Speed (RPM)'),
            fld('oc-trip', 'Trip Speed (RPM)'),
        ], switch_id='oc-speed-on', on=False),
    ])
    right = '\n'.join([
        group('Selection Data', [
            fld('oc-axial', 'Axial Required (in)'),
            fld('oc-angular', 'Angular Required (deg)'),
            fld('oc-sf', 'Service Factor'),
            fld('oc-lcs', 'LCS Ratio (Min. 1.5)'),
        ]),
        group('Special Operating Conditions', [
            fld('oc-transient', 'Max. Transient Torque (in-lb)'),
        ], switch_id='oc-special-on', on=False),
    ])
    body = f'<div class="cap-wizard__cols cap-wizard__cols--fixed">\n<div>\n{left}\n</div>\n<div>\n{right}\n</div>\n</div>'
    return screen('Operating Conditions · HP Wizard', wizard(0, body))


# ---------------------------------------------------------------- 3_2 Style Selection
def style_selection() -> str:
    def column(end: str) -> str:
        key = end.lower()
        styles = ['RM Disc', 'RZ Disc', 'MS Disc', 'MP Disc']
        radios = '\n'.join(
            f'    <label class="cap-check"><input class="cap-radio__input" type="radio" name="{key}-style" value="{s}"> {s}</label>'
            for s in styles
        )
        radios += (f'\n    <label class="cap-check"><input class="cap-radio__input" type="radio" name="{key}-style" value="MS Diaphragm">'
                   ' <span>MS Diaphragm<span class="cap-check__hint">(On selection of Diaphragm Couplings)</span></span></label>')
        return f'''<div style="flex:0 0 280px">
  <div class="cap-section-head">
    <h2 class="cap-section-head__title" id="{key}-style-title">{end} Style</h2>
    <label class="cap-check"><input class="cap-switch" type="checkbox" role="switch" id="{key}-no-rigid"> Without Rigid</label>
  </div>
  <fieldset class="cap-group" aria-labelledby="{key}-style-title">
    <div class="cap-radio-group cap-radio-group--loose">
{radios}
    </div>
  </fieldset>
</div>'''
    body = f'<div class="cap-row" style="align-items:flex-start;gap:8px">\n{column("Driving")}\n{column("Driven")}\n</div>'
    return screen('Style Selection · HP Wizard', wizard(1, body))


# ---------------------------------------------------------------- 3_3 Driving Bore
def bore(end: str = 'Driving', overlay: str = '', save_menu: bool = False, title: str = '') -> str:
    step = 2 if end == 'Driving' else 3
    # Driven Bore: every keyway field is editable; Driving keeps the calculated ones locked.
    kd = ''        # keyway fields are editable on both bore steps
    kdis = False
    # Driven Bore: the keyway fields switch off while Keyed Shaft is ticked and on when it is unticked (CSS only).
    keyway_cls = 'bore-keyway'   # Driven Bore: keyway labels and inputs are always active
    keyed_on = ' checked'
    def tol(id_, label, nominal, plus, minus, disabled=False, lw=160):
        d = ' disabled' if disabled else ''
        return f'''<div class="cap-field" style="--cap-label-width:{lw}px">
  <label class="cap-field__label" for="{id_}">{label}</label>
  <div class="cap-field__control">
    <div class="cap-tolerance">
      <div class="cap-control cap-w-tol"><input class="cap-control__input" id="{id_}" value="{nominal}" inputmode="decimal"{d}></div>
      <span class="cap-tolerance__sign" aria-hidden="true">+</span>
      <div class="cap-control cap-w-tol"><input class="cap-control__input" aria-label="{label} plus tolerance" value="{plus}" inputmode="decimal"{d}></div>
      <span class="cap-tolerance__sign" aria-hidden="true">/ −</span>
      <div class="cap-control cap-w-tol"><input class="cap-control__input" aria-label="{label} minus tolerance" value="{minus}" inputmode="decimal"{d}></div>
    </div>
  </div>
</div>'''

    def hold(id_, label):
        return (f'\n    <label class="cap-check"><input class="cap-radio__input" type="radio" name="bore-hold" value="{id_}">'
                f'<span class="cap-sr-only">Hold {label}</span></label>')

    dims = [
        ('bore-shaft', 'Shaft Diameter (in)', True),
        ('bore-large', 'Large Bore Dia. (in)', True),
        ('bore-small', 'Small Bore Dia. (in)', False),
        ('bore-taper', 'Bore Taper (in/ft)', False),
        ('bore-length', 'Bore Length (in)', False),
        ('bore-nut-w', 'Nut Width (in)', False),
        ('bore-nut-d', 'Nut Diameter (in)', False),
    ]
    dim_fields = [
        '<p class="cap-col-head" aria-hidden="true" style="margin:0 0 -2px;padding-left:262px">Hold</p>'
    ] + [fld(i, l, '0.00', box='cap-w-short', lw=150, after=hold(i, l) if h else '') for i, l, h in dims]

    left = f'''<div class="cap-stack">
{group('Bore Type', ['''<div class="cap-radio-group cap-radio-group--inline" style="column-gap:14px;flex-wrap:nowrap;white-space:nowrap">
  <label class="cap-check"><input class="cap-radio__input" type="radio" name="bore-type" value="straight"> Straight</label>
  <label class="cap-check"><input class="cap-radio__input" type="radio" name="bore-type" value="tapered-keyed"> Tapered Keyed</label>
  <label class="cap-check"><input class="cap-radio__input" type="radio" name="bore-type" value="hydraulic"> Hydraulic</label>
</div>'''])}
<label class="cap-check"><input class="cap-check__input" type="checkbox" id="bore-both"> Both ends identical</label>
<fieldset class="cap-group">
  <legend class="cap-sr-only">Bore dimensions</legend>
  <div class="cap-group__body">
{chr(10).join(dim_fields)}
  </div>
</fieldset>
<div class="cap-stack" style="gap:6px;padding:0 12px">
{fld('bore-interference', 'Interference Rate', '0.00', box='cap-w-short', lw=150)}
{fld('bore-tolerance', 'Bore Tolerance (in)', '0.00', box='cap-w-short', lw=150)}
</div>
</div>'''

    # Driving Bore buttons open the Figma popups (separate pages, CSS only). AGMA Inch, BSM and DIN have none in Figma.
    popups = {'Cust. Bores': 'bore-customer-bores.html', 'Options': 'bore-options.html',
              'AGMA Metric': 'bore-agma-metric.html', 'Metric Shaft': 'bore-metric-shaft.html'} if end == 'Driving' else {}
    buttons = ''.join(
        (f'\n  <a class="cap-btn cap-btn--secondary cap-btn--sm" href="{popups[b]}" aria-haspopup="dialog">{b}</a>' if b in popups
         else f'\n  <button class="cap-btn cap-btn--secondary cap-btn--sm" type="button">{b}</button>')
        for b in ['Cust. Bores', 'Options', 'AGMA Inch', 'BSM', 'DIN', 'AGMA Metric', 'Metric Shaft']
    )
    right = f'''<div class="cap-stack">
<div class="cap-subpanel">
  <div class="cap-row" style="justify-content:space-between">
    <label class="cap-check"><input class="cap-check__input" type="checkbox" id="bore-keyed"{keyed_on}> Keyed Shaft?</label>
    {fld('bore-keys', 'Number of Keys', '0', state=kd, box='cap-w-short', lw=100)}
  </div>
  <label class="cap-check"><input class="cap-check__input" type="checkbox" id="bore-parallel"> Parallel to Bore?</label>
  <div class="cap-field" style="--cap-label-width:160px" aria-hidden="true"><span></span>
    <div class="cap-field__control cap-field__control--row"><span class="cap-col-head cap-w-tol" style="text-align:center">Nominal</span><span class="cap-col-head" style="margin-left:14px">Tolerances + / −</span></div>
  </div>
<div class="{keyway_cls}" style="display:flex;flex-direction:column;gap:8px">
{tol('bore-key-width', 'Width (in)', '0.000', '0.000', '0.000')}
{fld('bore-side-depth', 'Side Depth (in)', '-1.744', state=kd, box='cap-w-tol', lw=160)}
{fld('bore-theo-depth', 'Theoretical Depth (in)', '-1.744', state=kd, box='cap-w-tol', lw=160)}
{tol('bore-btm-key', 'Btm Bore to Top of Key (in)', '0.000', '0.000', '0.000', disabled=kdis)}
{tol('bore-radius', 'Radius (in)', '0.000', '0.000', '0.000', disabled=kdis)}
</div>
  <label class="cap-check"><input class="cap-check__input" type="checkbox" id="bore-balanced" checked> Keyway Depth Tolerance – Balanced Precision Class</label>
</div>
<div class="cap-row" style="gap:8px">{buttons}
</div>
{fld('bore-hub-protrusion', 'Hub Protrusion (in)', '', box='cap-w-short', lw=110, placeholder='Enter value')}
</div>'''

    body = f'''<div style="display:grid;grid-template-columns:320px minmax(0,1fr);gap:8px;align-items:start">
{left}
{right}
</div>
<p class="cap-note" style="margin-top:12px">Customer bore: <strong>DR003-345-001 (Shaft ≤ 7) Rev. 08</strong></p>'''
    save_href = 'wizard-driving-bore.html' if save_menu else ('bore-save-menu.html' if end == 'Driving' else None)
    return screen(title or f'{end} Bore · HP Wizard', wizard(step, body, wide=True, save_menu=save_menu, back_href=save_href), overlay)


def build_wizard(root):
    (root / 'wizard-operating-conditions.html').write_text(operating_conditions())
    (root / 'wizard-style-selection.html').write_text(style_selection())
    (root / 'wizard-driving-bore.html').write_text(bore('Driving'))
    (root / 'wizard-driven-bore.html').write_text(bore('Driven'))
    print('built 4 wizard pages')
    from bore_popups import build_popups
    build_popups(root)
    from flow_pages import build_flow
    build_flow(root)
