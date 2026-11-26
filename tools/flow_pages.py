"""HP Wizard steps 4–6, the finished design and its modification panels (Figma, RRX Mockup › Main Flow):

  Dashboard_design 3_4  →  wizard-shaft-separation.html        Step 4 of 6
  Dashboard_design 3_5  →  wizard-size-selection.html          Step 5 of 6
  Dashboard_design 3_6  →  wizard-additional-information.html  Step 6 of 6 (Finish)
  Dashboard_design 3_7  →  design-ready.html                   design created, modifications available
  Dashboard_design 3_8  →  mod-hub-rigid-driving.html / mod-hub-rigid-driven.html
  Dashboard_design 3_9  →  mod-disc-pack.html
  Dashboard_design 3_10 →  mod-spacer.html
  Dashboard_design 3_12 →  mod-hardware-driving.html / mod-hardware-driven.html
  Damco › Adapter Details  →  mod-adapter-driving.html / mod-adapter-driven.html
  Damco › GA Drawing Notes →  mod-ga-notes.html
  Damco › Flange Connections → mod-flange-driving.html / mod-flange-driven.html
  Damco › BOM               →  mod-bom.html
  Page 3 › CAP Summary Report (3 tabs) → summary-report.html (page, opened from toolbar › Summary)
"""
from build_pages import FOOTER, ICON, save_menu
from wizard_pages import MODS, fld, group, screen, wizard

DESIGN = 'design-ready.html'

# Modification pages that exist; the rest of the rail stays plain buttons until they're built.
MOD_PAGES = {'Hub / Rigid': 'mod-hub-rigid-driving.html', 'Disc Pack': 'mod-disc-pack.html', 'Spacer': 'mod-spacer.html',
             'Hardware': 'mod-hardware-driving.html', 'Adapter': 'mod-adapter-driving.html', 'GA Notes': 'mod-ga-notes.html',
             'Conn. Flange': 'mod-flange-driving.html', 'BOM': 'mod-bom.html'}


def toolbar_live() -> str:
    """Toolbar once a design exists: every output is available."""
    return '''<div class="cap-toolbar" role="toolbar" aria-label="File actions">
  <a class="cap-btn cap-btn--tertiary" href="start-wizard.html">New</a>
  <button class="cap-btn cap-btn--tertiary" type="button">Open</button>
  <button class="cap-btn cap-btn--tertiary" type="button">Save</button>
  <button class="cap-btn cap-btn--tertiary" type="button">Save As</button>
  <span class="cap-toolbar__sep" role="separator" aria-orientation="vertical"></span>
  <button class="cap-btn cap-btn--tertiary" type="button">AutoCAD Link</button>
  <a class="cap-btn cap-btn--tertiary" href="summary-report.html">Summary</a>
  <button class="cap-btn cap-btn--tertiary" type="button">Coupling Builder</button>
  <button class="cap-btn cap-btn--tertiary" type="button">API 671 Datasheet</button>
</div>'''


def rail_design(current: str) -> str:
    """Rail after Finish: modifications are available; Sleeve doesn't apply to this coupling."""
    rows = []
    for m in ['Project'] + MODS:
        cur = ' aria-current="page"' if m == current else ''
        if m == 'Project':
            rows.append(f'    <li><a class="cap-rail__item" href="{DESIGN}"{cur}>Project</a></li>')
        elif m == 'Sleeve':
            rows.append('    <li><button class="cap-rail__item" type="button" disabled title="Not used on this coupling">Sleeve</button></li>')
        elif m in MOD_PAGES:
            rows.append(f'    <li><a class="cap-rail__item" href="{MOD_PAGES[m]}"{cur}>{m}</a></li>')
        else:
            rows.append(f'    <li><button class="cap-rail__item" type="button">{m}</button></li>')
    return '<nav class="cap-rail" aria-label="Modifications">\n  <ul>\n' + '\n'.join(rows) + '\n  </ul>\n</nav>'


def panel(title: str, body: str, footer: str, width: int = 950, footer_start: str = '') -> str:
    """Modification panel shown in the workspace (card without a step count)."""
    return f'''<section class="cap-wizard cap-wizard--fit" style="max-width:{width}px" aria-labelledby="panel-title">
  <header class="cap-wizard__header">
    <h1 class="cap-wizard__title" id="panel-title">{title}</h1>
  </header>
  <div class="cap-wizard__body">
{body}
  </div>
  <footer class="cap-wizard__footer">{footer_start}
    <div class="cap-wizard__footer-end">
{footer}
    </div>
  </footer>
</section>'''


def link_btn(label, href=DESIGN, primary=False):
    cls = 'cap-btn' if primary else 'cap-btn cap-btn--secondary'
    return f'      <a class="{cls}" href="{href}">{label}</a>'


def mod_screen(title, current, main):
    return screen(title, main, rail=rail_design(current), toolbar=toolbar_live())


# ---------------------------------------------------------------- 3_4 Shaft Separation
def shaft_separation() -> str:
    green = 'var(--cap-color-brand-green)'
    art = f'''    <svg class="cap-diagram__art" viewBox="0 0 904 392" preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false">
      <defs>
        <linearGradient id="steel" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stop-color="#5D6B7E"/><stop offset=".35" stop-color="#A9B2BE"/><stop offset=".6" stop-color="#7A8698"/><stop offset="1" stop-color="#3D4756"/>
        </linearGradient>
      </defs>
      <g stroke="#1B2433" stroke-width="2">
        <path d="M42 210 H180 V347 H42 C30 330 30 310 42 296 C30 280 30 240 42 210 Z" fill="url(#steel)"/>
        <ellipse cx="50" cy="248" rx="10" ry="36" fill="#fff"/>
        <rect x="180" y="238" width="16" height="82" rx="3" fill="url(#steel)"/>
        <rect x="196" y="232" width="17" height="94" rx="4" fill="url(#steel)"/>
        <path d="M862 210 H725 V347 H862 C874 330 874 310 862 296 C874 280 874 240 862 210 Z" fill="url(#steel)"/>
        <ellipse cx="854" cy="248" rx="10" ry="36" fill="#fff"/>
        <rect x="709" y="238" width="16" height="82" rx="3" fill="url(#steel)"/>
        <rect x="692" y="232" width="17" height="94" rx="4" fill="url(#steel)"/>
      </g>
      <path d="M10 278 H894" stroke="#B42318" stroke-width="2" stroke-dasharray="22 6 4 6"/>
      <g stroke="{green}" stroke-width="2" fill="none">
        <path d="M180 48 V208 M725 48 V208"/>
        <path d="M180 56 H402 M502 56 H725"/>
        <path d="M213 124 V232 M692 124 V232"/>
        <path d="M213 131 H402 M502 131 H692"/>
        <path d="M113 131 H180 M725 131 H790"/>
      </g>
    </svg>'''

    W, H = 904, 392   # drawing size; boxes are placed in % so the drawing can scale with the card
    def box(id_, label, x, y):
        return (f'    <div class="cap-diagram__field" style="left:{x / W * 100:.2f}%;top:{(y + 14) / H * 100:.2f}%;width:{100 / W * 100:.2f}%;transform:translateY(-50%)"><div class="cap-control">'
                f'<input class="cap-control__input" id="{id_}" inputmode="decimal" value="0.000" aria-label="{label}"></div></div>')

    body = f'''<p class="cap-sr-only">Enter the shaft separation dimensions. Each box sits on the dimension it sets on the drawing.</p>
<div style="padding:8px 0">
  <div class="cap-diagram cap-diagram--fluid" style="--cap-diagram-ratio:904/392;max-width:904px;margin:0 auto">
{art}
{box('ss-c', 'Overall shaft separation, C (in)', 402, 41)}
{box('ss-b', 'Distance between shaft ends, B (in)', 402, 116)}
{box('ss-a', 'Driving end dimension, A (in)', 13, 116)}
{box('ss-d', 'Driven end dimension, D (in)', 790, 116)}
  </div>
</div>
<div style="display:flex;justify-content:center;padding-bottom:8px">
{fld('ss-thermal', 'Axial Thermal Growth (in)', '0.000', box='cap-w-short', lw=180)}
</div>'''
    return screen('Shaft Separation · HP Wizard', wizard(4, body))


# ---------------------------------------------------------------- 3_5 Size Selection
def size_selection() -> str:
    rows = [
        ('1.744', '2.000', 'Hub / Rigid Bore (in)', '1.744', '2.000'),
        ('9454', '30000', 'Max. Cont. Torque (in-lb)', '9454', '30000'),
        ('8382', '36000', 'Peak Torque Rating (in-lb)', '8382', '36000'),
        ('9454', '48000', 'Max. Transient/Momentary Torque (in-lb)', '9454', '48000'),
        ('500', '30800', 'Maximum Speed (RPM)', '500', '30800'),
        ('0.050', '0.070', 'Maximum Axial Displacement (in)', '0.050', '0.070'),
        ('0.20', '0.20', 'Maximum Misalignment (deg)', '0.20', '0.20'),
    ]
    trs = '\n'.join(
        f'        <tr><td class="cap-center">{a}</td><td class="cap-center">{b}</td>'
        f'<th scope="row" class="cap-center cap-table__divider" style="color:var(--cap-color-ink)">{p}</th>'
        f'<td class="cap-center cap-table__divider">{c}</td><td class="cap-center">{d}</td></tr>'
        for a, b, p, c, d in rows
    )
    table = f'''<div class="cap-table-wrap">
  <table class="cap-table">
    <caption class="cap-table__caption cap-table__caption--hidden">Required against capacity for each end</caption>
    <thead>
      <tr class="cap-table__band"><th colspan="2" scope="colgroup">Driving</th><th class="cap-table__blank cap-table__divider" rowspan="2" scope="col" style="text-align:center;vertical-align:bottom;padding-bottom:6px">Parameter</th><th colspan="2" scope="colgroup" class="cap-table__divider">Driven</th></tr>
      <tr><th scope="col" class="cap-center">Required</th><th scope="col" class="cap-center">Capacity</th><th scope="col" class="cap-center cap-table__divider">Required</th><th scope="col" class="cap-center">Capacity</th></tr>
    </thead>
    <tbody>
{trs}
    </tbody>
    <tfoot>
      <tr><td colspan="5" class="cap-center">Min. DBSE Check <span class="cap-badge cap-badge--success" style="height:20px;margin-left:8px">✓ OK</span></td></tr>
      <tr><td colspan="5" class="cap-center">LCS Ratio <span style="margin-left:12px">49.8</span></td></tr>
    </tfoot>
  </table>
</div>'''

    def end_panel(end):
        key = end.lower()
        opts = [('HPD1.0', '3 Bolts', '153', False), ('', '4 Bolts', '154', False), ('', '5 Bolts', '355', False), ('HPD2.0', '4 Bolts', '3004', True)]
        cells = []
        for i, (series, bolts, size, on) in enumerate(opts):
            sid = f'{key}-size-{i}'
            cells.append(
                f'      <span class="cap-text-label" style="font-weight:700">{series}</span>\n'
                f'      <label class="cap-check"><input class="cap-radio__input" type="radio" name="{key}-option" value="{i}"{" checked" if on else ""}> {bolts}</label>\n'
                f'      <div class="cap-control cap-control--select"><select class="cap-control__input" id="{sid}" aria-label="{end} size, {series or "HPD1.0"} {bolts}">'
                f'<option selected>{size}</option></select></div>'
            )
        return f'''  <fieldset class="cap-group cap-group--panel" style="flex:0 0 330px">
    <legend class="cap-group__title">{end}</legend>
    <div class="cap-group__body">
    <div style="display:grid;grid-template-columns:80px 90px 100px;gap:6px 12px;align-items:center">
      <span class="cap-col-head" style="text-align:left">Series</span><span class="cap-col-head" style="text-align:left">Bolts</span><span class="cap-col-head" style="text-align:left">Size</span>
{chr(10).join(cells)}
    </div>
    </div>
  </fieldset>'''

    body = f'''{table}
<div class="cap-row" style="align-items:stretch;gap:8px;margin-top:8px">
{end_panel('Driving')}
{end_panel('Driven')}
  <div style="display:flex;flex-direction:column;justify-content:space-between;gap:12px;flex:1">
    <p class="cap-note" style="flex-direction:column;align-items:flex-start;gap:4px">Current sizes: <strong style="font-size:calc(16px - var(--cap-font-step, 0px))">3004 RMS / 3004 RMS</strong></p>
    <div><button class="cap-btn cap-btn--secondary" type="button">Auto selection</button></div>
  </div>
</div>'''
    return screen('Size Selection · HP Wizard', wizard(5, body))


# ---------------------------------------------------------------- 3_6 Additional Information
def additional_information() -> str:
    body = f'''<div class="cap-stack" style="max-width:390px">
  <label class="cap-check"><input class="cap-check__input" type="checkbox" id="ai-dp-shroud"> Disc Pack Shroud</label>
  <label class="cap-check"><input class="cap-check__input" type="checkbox" id="ai-shroud"> Shroud</label>
  <label class="cap-check"><input class="cap-check__input" type="checkbox" id="ai-antiwindage"> Anti-windage Disc Pack</label>
  <fieldset class="cap-group">
    <legend class="cap-group__title"><span class="cap-text-subsection-title">Spacer Tuning</span><label><span class="cap-sr-only">Spacer Tuning</span><input class="cap-switch" type="checkbox" role="switch" id="ai-tuning"></label></legend>
    <div class="cap-group__body">
{fld('ai-stiffness', 'Desired Coupling Stiffness (×10⁶ lb-in/rad)', '0.0', box='cap-w-short', lw=246)}
      <div class="cap-field" style="--cap-label-width:246px">
        <label class="cap-field__label" for="ai-material">Spacer Material</label>
        <div class="cap-field__control"><div class="cap-control cap-control--select cap-w-short"><select class="cap-control__input" id="ai-material"><option value="" selected disabled>Select</option><option>ES-101-MS-4340</option></select></div></div>
      </div>
    </div>
  </fieldset>
</div>'''
    return screen('Additional Information · HP Wizard', wizard(6, body))


# ---------------------------------------------------------------- 3_7 Design ready
def design_ready() -> str:
    main = '''<div class="cap-app__center">
  <p class="cap-text-body cap-muted" style="text-align:center;max-width:420px">Design complete. Choose a modification on the right to adjust it, or create an output from the toolbar.</p>
</div>'''
    return mod_screen('Design ready · HP Wizard', 'Project', main)


# ---------------------------------------------------------------- 3_8 Hub/Rigid Details
HATCH = '''<defs><pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
        <rect width="10" height="10" fill="#DCE8D6"/><path d="M0 0V10" stroke="#6E9A6A" stroke-width="1.4"/></pattern></defs>'''


def hub_rigid(end: str) -> str:
    other = 'Driven' if end == 'Driving' else 'Driving'
    here = f'mod-hub-rigid-{end.lower()}.html'
    there = f'mod-hub-rigid-{other.lower()}.html'
    if end == 'Driving':
        shape = '<path d="M25 175 H495 Q510 175 520 165 L537 150 V72 H570 V143 H581 V158 H570 L502 228 V273 H75 V258 H50 V265 H25 Z" fill="url(#hatch)" stroke="#1B2433" stroke-width="3" stroke-linejoin="round"/>'
        desc = 'Hub section, driving end: long body with the flange at the right.'
    else:
        shape = ('<path d="M121 218 H244 Q250 218 250 210 V16 H320 V210 Q320 218 328 218 H455 V230 H495 V328 H121 Z" fill="url(#hatch)" stroke="#1B2433" stroke-width="3" stroke-linejoin="round"/>'
                 '<path d="M437 255 H495 V293 H437 L425 281 V267 Z" fill="#fff" stroke="#1B2433" stroke-width="2"/>'
                 '<rect x="437" y="255" width="58" height="38" fill="none" stroke="#B42318" stroke-width="2.5"/>')
        desc = 'Hub section, driven end: flange at the left with a tapped hole in the body.'

    switch = f'''  <nav class="cap-dialog__panel" aria-label="End" style="display:flex;gap:24px;padding:8px 12px">
    <a class="cap-check" href="mod-hub-rigid-driving.html"{' aria-current="page"' if end == 'Driving' else ''}><span class="cap-radio__input{' is-checked' if end == 'Driving' else ''}" aria-hidden="true"></span> Driving</a>
    <a class="cap-check" href="mod-hub-rigid-driven.html"{' aria-current="page"' if end == 'Driven' else ''}><span class="cap-radio__input{' is-checked' if end == 'Driven' else ''}" aria-hidden="true"></span> Driven</a>
  </nav>'''
    lw = 186
    left = f'''<div class="cap-stack" style="gap:10px">
{switch}
  <div class="cap-dialog__panel cap-stack" style="gap:6px">
{fld('hr-body-dia', 'Body Diameter (in)', '0.000', box='cap-w-short', lw=lw)}
{fld('hr-flange-loc', 'Flange Location (in)', '0.000', box='cap-w-short', lw=lw)}
{fld('hr-body-rad', 'Body Radius (in)', '0.000', box='cap-w-short', lw=lw)}
{fld('hr-cbore-depth', 'C’Bore Depth (in)', '0.000', state='disabled', box='cap-w-short', lw=lw)}
{fld('hr-cbore-dia', 'C’Bore Diameter (in)', '0.000', state='disabled', box='cap-w-short', lw=lw)}
    <dl class="cap-readonly-list" style="--cap-label-width:{lw}px"><div class="cap-readonly"><dt>Flat Diameter (in)</dt><dd>1.7484</dd></div></dl>
{group('Tapered Flange', [fld('hr-angle-dia', 'Flange Angle Dia. (in)', '0.000', box='cap-w-short', lw=lw - 14), fld('hr-angle-out', 'Flange Outside Angle (deg)', '0.0', box='cap-w-short', lw=lw - 14), fld('hr-angle-in', 'Flange Inside Angle (deg)', '0.0', box='cap-w-short', lw=lw - 14)], switch_id='hr-tapered', on=False)}
{group('Hub Pilot', [fld('hr-pilot-dia', 'Pilot Diameter (in)', '0.000', box='cap-w-short', lw=lw - 14), fld('hr-pilot-depth', 'Pilot Depth (in)', '0.000', box='cap-w-short', lw=lw - 14)], switch_id='hr-pilot', on=False)}
  </div>
  <div class="cap-row" style="gap:8px;flex-wrap:nowrap">
    <button class="cap-btn cap-btn--secondary" type="button">Select material</button>
    <div class="cap-control" style="flex:1"><input class="cap-control__input" id="hr-material" aria-label="Material" value="ES-101-MS-4340"></div>
  </div>
</div>'''
    right = f'''<div class="cap-stack" style="gap:12px">
  <figure class="cap-diagram cap-diagram--framed" style="margin:0;height:350px">
    <svg viewBox="0 0 600 350" width="600" height="350" role="img" aria-label="{desc}" style="max-width:100%;height:auto">
      {HATCH}
      {shape}
    </svg>
  </figure>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;align-items:start">
    <section class="cap-dialog__panel cap-stack" style="gap:8px" aria-label="Hub ratios and mass properties">
      <div class="cap-row" style="justify-content:center;gap:12px"><button class="cap-btn cap-btn--secondary" type="button">1.4 Ratio</button><button class="cap-btn cap-btn--secondary" type="button">1.5 Ratio</button></div>
      <dl class="cap-readonly-list cap-readonly-list--rows">
        <div class="cap-readonly"><dt>Body O.D. to Bore Ratio</dt><dd>1.40</dd></div>
        <div class="cap-readonly"><dt>Hub / Rigid Weight (lb)</dt><dd>33.7</dd></div>
        <div class="cap-readonly"><dt>Hub / Rigid Wr² (lb-in²)</dt><dd>331.9</dd></div>
        <div class="cap-readonly"><dt>Hub / Rigid C of G (in)</dt><dd>331.9</dd></div>
      </dl>
    </section>
    <fieldset class="cap-dialog__panel cap-stack" style="gap:8px;margin:0">
      <legend class="cap-sr-only">Puller holes</legend>
      <div class="cap-row" style="gap:20px">
        <label class="cap-check"><input class="cap-check__input" type="checkbox" id="hr-puller"> Puller Holes</label>
        <label class="cap-check"><input class="cap-check__input" type="checkbox" id="hr-fine"> Fine List</label>
      </div>
      <div class="cap-field" style="--cap-label-width:90px">
        <label class="cap-field__label" for="hr-threads">Threads</label>
        <div class="cap-field__control"><div class="cap-control cap-control--select"><select class="cap-control__input" id="hr-threads"><option value="" selected disabled>Select</option><option>#10-24</option><option>1/4-20</option><option>5/16-18</option></select></div></div>
      </div>
{fld('hr-ph-dia', 'Diameter (in)', '0.000', box='', lw=90)}
      <div class="cap-field" style="--cap-label-width:90px">
        <span class="cap-field__label" style="justify-content:flex-start"><button class="cap-icon-btn" type="button" aria-label="Look up puller hole size">
          <svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="9" cy="9" r="5.5" stroke="currentColor" stroke-width="1.6"/><path d="M13 13l4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>
          <label for="hr-ph-num" style="margin-left:auto">Number</label></span>
        <div class="cap-field__control"><div class="cap-control"><input class="cap-control__input" id="hr-ph-num" inputmode="numeric" value="0"></div></div>
      </div>
    </fieldset>
  </div>
</div>'''
    extras = ('<div class="cap-stack" style="gap:8px;margin-top:8px">\n'
              '  <label class="cap-check"><input class="cap-check__input" type="checkbox" id="hr-windage"> Windage Bump</label>\n'
              '  <p class="cap-text-caption cap-muted" style="margin:0">* Includes pilot width on MP style.<br>'
              '** C of G is referenced from the back face of the rigid / hub (at the large bore end).<br>'
              '*** MED does not include the disc pack or flange hardware.</p>\n</div>')
    body = f'<div style="display:grid;grid-template-columns:340px minmax(0,1fr);gap:8px;align-items:start">\n{left}\n{right}\n</div>\n{extras}'
    return mod_screen(f'Hub/Rigid Details ({end}) · HP Wizard', 'Hub / Rigid',
                      panel('Hub/Rigid Details', body, link_btn('Cancel') + '\n' + link_btn('OK', primary=True),
                            footer_start='\n    ' + save_menu()))


# ---------------------------------------------------------------- 3_9 Disc Pack Information
def disc_pack() -> str:
    rows = [('Disc Pack Part #', '1155085'), ('Bushing Part #', '1155082'), ('Washer Part #', '1154138'), ('Hardened Washer Part #', '1154137'),
            ('Main Bolt Part #', '1156428'), ('Main Nut Part #', '1140841'), ('Tightening Torque (ft-lb)', '9.7'), ('Bolt Size', '1/4-28 NF'),
            ('Bolt Length (in)', '1.38'), ('DP Assembly Weight (lb)', '0.8'), ('DP Assembly Wr² (lb-in²)', '3.1'),
            ('DP Torsional Stiffness (in-lb/rad)', '5.0'), ('DP Bending Stiffness (in-lb/deg)', '580')]
    trs = '\n'.join(f'        <tr><th scope="row" class="cap-num" style="color:var(--cap-color-ink)">{l}</th><td class="cap-center cap-table__divider">{v}</td><td class="cap-center cap-table__divider">{v}</td></tr>' for l, v in rows)
    body = f'''<div class="cap-table-wrap" style="max-width:700px;margin:0 auto">
  <table class="cap-table">
    <caption class="cap-table__caption cap-table__caption--hidden">Disc pack parts and properties for each end</caption>
    <colgroup><col style="width:40%"><col style="width:30%"><col style="width:30%"></colgroup>
    <thead>
      <tr class="cap-table__band"><th class="cap-table__blank" rowspan="2" scope="col" style="vertical-align:bottom;padding-bottom:6px;text-align:center;color:var(--cap-color-ink)">Parameter</th><th scope="col" class="cap-table__divider">Driving</th><th scope="col" class="cap-table__divider">Driven</th></tr>
      <tr><th scope="col" class="cap-center cap-table__divider" style="color:var(--cap-color-ink)">3004 RMS</th><th scope="col" class="cap-center cap-table__divider" style="color:var(--cap-color-ink)">3004 RMS</th></tr>
    </thead>
    <tbody>
{trs}
    </tbody>
  </table>
</div>'''
    return mod_screen('Disc Pack Information · HP Wizard', 'Disc Pack',
                      panel('Disc Pack Information', body, link_btn('OK', primary=True), width=800))


# ---------------------------------------------------------------- 3_10 Spacer Information
def spacer() -> str:
    lw = 150
    geom = f'''<fieldset class="cap-group cap-group--panel">
  <legend class="cap-group__title">Spacer geometry</legend>
  <div class="cap-group__body">
{fld('sp-tube-od', 'Tube OD (in)', '', box='cap-w-field', lw=lw, placeholder='Enter value')}
{fld('sp-tube-id', 'Tube ID (in)', '', box='cap-w-field', lw=lw, placeholder='Enter value')}
{fld('sp-drv-rad', 'Driving Flange Rad (in)', '', box='cap-w-field', lw=lw, placeholder='Enter value')}
{fld('sp-dvn-rad', 'Driven Flange Rad (in)', '', box='cap-w-field', lw=lw, placeholder='Enter value')}
    <label class="cap-check" style="margin-left:{lw + 8}px"><input class="cap-check__input" type="checkbox" id="sp-datum" checked> Datum Band</label>
{group('On Flange OD', [fld('sp-loc', 'Location (in)', '', box='cap-w-field', lw=lw - 26, placeholder='Enter value'), fld('sp-width', 'Width (in)', '', box='cap-w-field', lw=lw - 26, placeholder='Enter value')], switch_id='sp-on-od', on=False, cls='cap-group--sub')}
{group('Balance Band', [fld('sp-bb-dia', 'Diameter (in)', '', box='cap-w-field', lw=lw - 26, placeholder='Enter value'), fld('sp-bb-width', 'Width (in)', '', box='cap-w-field', lw=lw - 26, placeholder='Enter value')], switch_id='sp-balance', on=False, cls='cap-group--sub')}
    <div class="cap-row" style="gap:8px;flex-wrap:nowrap">
      <button class="cap-btn cap-btn--secondary" type="button">Select material</button>
      <div class="cap-control" style="flex:1"><input class="cap-control__input" id="sp-material" aria-label="Material" value="ES-101-MS-4340"></div>
    </div>
  </div>
</fieldset>'''
    calc_rows = [('Spacer Flange to Flange (in)', '20.186'), ('Flange OD, Driving (in)', '4.330'), ('Flange Width, Driving (in)', '0.290'),
                 ('Flange OD, Driven (in)', '4.330'), ('Flange Width, Driven (in)', '0.290'), ('Buckling Stress (psi)', '167000'),
                 ('Shear Stress at Max. Momentary Torque (psi)', '34000'), ('Normal Shear Fatigue SF', '7.4'), ('Spacer Weight (lb)', '8.0'),
                 ('Balance Band Weight (lb)', '0.7'), ('Spacer Wr² (lb-in²)', '17.6'), ('Spacer C of G (in)', '10.09')]
    calc = ('<div class="cap-stack" style="gap:10px">\n<section class="cap-group" aria-labelledby="sp-calc-title">\n'
            '  <h2 class="cap-group__title" id="sp-calc-title" style="float:none">Calculated values</h2>\n'
            '  <dl class="cap-readonly-list" style="--cap-label-width:270px">\n'
            + '\n'.join(f'    <div class="cap-readonly"><dt>{l}</dt><dd>{v}</dd></div>' for l, v in calc_rows)
            + '\n  </dl>\n  <p class="cap-text-caption cap-muted" style="margin-top:8px">C of G is measured from the driving flange face.</p>\n</section>\n'
            '<label class="cap-check"><input class="cap-check__input" type="checkbox" id="sp-field-holes"> Field Balance Holes</label>\n</div>')
    def tuned(id_, label, value, unit=None, lw=240):
        u = f'<span class="cap-control__unit" aria-hidden="true">{unit}</span>' if unit else ''
        lab = f'{label} ({unit})' if unit else label
        return (f'<div class="cap-field" style="--cap-label-width:{lw}px"><label class="cap-field__label" for="{id_}">{label}</label>'
                f'<div class="cap-field__control"><div class="cap-control"><input class="cap-control__input" id="{id_}" inputmode="decimal" value="{value}"'
                f'{" aria-label=" + chr(34) + lab + chr(34) if unit else ""}>{u}</div></div></div>')
    tuning = f'''<fieldset class="cap-group cap-group--sub" style="margin-top:8px">
  <legend class="cap-group__title"><label><input class="cap-check__input" type="checkbox" id="sp-tuning"> Spacer Tuning</label></legend>
  <div class="cap-group__body" style="gap:8px">
    <div style="display:grid;grid-template-columns:auto 140px auto auto;justify-content:start;gap:8px;align-items:center">
      <label class="cap-field__label" for="sp-stiffness" style="justify-content:flex-start">Desired Coupling Stiffness (×10⁶ in-lb/rad)</label>
      <div class="cap-control"><input class="cap-control__input" id="sp-stiffness" inputmode="decimal" value="0.0"></div>
      <button class="cap-btn cap-btn--secondary" type="button">Tune spacer</button>
      <button class="cap-btn cap-btn--secondary" type="button">Accept</button>
    </div>
    <div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px;align-items:start">
      <div class="cap-stack" style="gap:8px">
        <dl class="cap-readonly-list cap-subpanel cap-subpanel--plain" style="--cap-label-width:190px;margin:0">
          <div class="cap-readonly"><dt>Max Stiffness</dt><dd style="justify-content:flex-end"></dd></div>
          <div class="cap-readonly"><dt>Min Stiffness</dt><dd style="justify-content:flex-end"></dd></div>
        </dl>
        <dl class="cap-readonly-list cap-subpanel cap-subpanel--plain" style="--cap-label-width:190px;margin:0">
          <div class="cap-readonly"><dt>Current Coupling Stiffness</dt><dd style="justify-content:flex-end"></dd></div>
          <div class="cap-readonly"><dt>Current Spacer Stiffness</dt><dd style="justify-content:flex-end"></dd></div>
        </dl>
      </div>
      <div class="cap-stack" style="gap:6px">
{tuned('sp-t-od', 'Tuned OD (in)', '0.000')}
{tuned('sp-t-id', 'Tuned ID (in)', '0.000')}
{tuned('sp-t-shear', 'Tuned Shear Stress @ Momentary (psi)', '0')}
{tuned('sp-t-buckling', 'Tuned Buckling Ratio', '0')}
{tuned('sp-t-lcs', 'LCS/Speed', '0.0')}
      </div>
    </div>
  </div>
</fieldset>'''
    body = f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px;align-items:start">\n{geom}\n{calc}\n</div>\n{tuning}'
    return mod_screen('Spacer Information · HP Wizard', 'Spacer',
                      panel('Spacer Information', body, link_btn('Close', primary=True), width=900))


# ---------------------------------------------------------------- 3_12 Hardware Information
HARDWARE = [
    [('Washer', [('Part #', '1154138'), ('Inside Dia. (in)', '0.374'), ('Outside Dia. (in)', '0.605'), ('Width (in)', '0.115'),
                 ('Radius (in)', '0.020'), ('Effective Dia. (in)', '0.530')]),
     ('Shim', [('Part #', '1155083'), ('Pack Thick. (in)', '0.040'), ('Outside Dia. (in)', '4.310'), ('Bolt Circle (in)', '3.7300'),
               ('Inside Dia. (in)', '2.948'), ('Hole Dia. (in)', '0.2800')])],
    [('Bushing', [('Part #', '1155082'), ('Inside Dia. (in)', '0.250'), ('Body Dia. (in)', '0.434'), ('Length (in)', '0.682'),
                  ('Flange Dia. (in)', '0.605'), ('Effective Dia. (in)', '0.530'), ('Flange Width (in)', '0.115'), ('Chamfer Dia. (in)', '0.280'),
                  ('Flange Radius (in)', '0.020'), ('Body Radius (in)', '0.010'), ('Undercut Depth (in)', '0.004'), ('Nose Dia. (in)', '0.375'),
                  ('Nose Width (in)', '0.277')])],
    [('Main Bolt', [('Part #', '1156428'), ('Head Type', 'Shear'), ('Threads', '1/4-28'), ('Length (in)', '1.380'),
                    ('Grip Length (in)', '0.810'), ('Weight (lb)', '0.02')]),
     ('Main Nut', [('Part #', '1140841'), ('Type', 'Geomet 12'), ('Threads', '1/4-28'), ('Weight (lb)', '0.00')])],
    [('Connecting Bolt', [('Part #', 'WA82270'), ('Head Type', '12 Point'), ('Threads', '1/4-28'), ('Length (in)', '1.000'),
                          ('Grip Length (in)', '0.475'), ('Weight (lb)', '0.02')]),
     ('Connecting Nut', [('Part #', '1140849'), ('Type', 'Geomet Hex'), ('Threads', '1/4-28'), ('Weight (lb)', '0.01')])],
]


def hardware(end: str) -> str:
    def block(title, rows):
        slug = title.lower().replace(' ', '-')
        items = '\n'.join(f'      <div class="cap-readonly"><dt>{l}</dt><dd>{v}</dd></div>' for l, v in rows)
        return (f'  <section aria-labelledby="hw-{slug}">\n'
                f'    <h2 class="cap-readonly-title cap-readonly-title--brand" id="hw-{slug}">{title}</h2>\n'
                f'    <dl class="cap-readonly-list cap-readonly-list--rows" style="--cap-label-width:130px">\n{items}\n    </dl>\n  </section>')
    cols = '\n'.join('<div class="cap-stack" style="gap:8px">\n' + '\n'.join(block(t, r) for t, r in col) + '\n</div>' for col in HARDWARE)
    radio = lambda e: (f'    <a class="cap-check" href="mod-hardware-{e.lower()}.html"{' aria-current="page"' if e == end else ''}>'
                       f'<span class="cap-radio__input{' is-checked' if e == end else ''}" aria-hidden="true"></span> {e} End</a>')
    body = f'''<nav class="cap-dialog__panel" aria-label="End" style="display:flex;gap:24px;padding:8px 12px;margin-bottom:12px">
{radio('Driving')}
{radio('Driven')}
</nav>
<div class="cap-dialog__panel" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px 32px;align-items:start">
{cols}
</div>
<p class="cap-text-caption cap-muted" style="margin-top:8px">All values are read-only. Switch between Driving End and Driven End to see each side.</p>'''
    return mod_screen(f'Hardware Information ({end}) · HP Wizard', 'Hardware',
                      panel('Hardware Information', body, link_btn('Close', primary=True), width=1100))


# ---------------------------------------------------------------- Adapter Details (Damco page)
def end_switch(prefix: str, end: str, suffix: str = '') -> str:
    """Driving / Driven link-radios: each end is its own page."""
    def one(e):
        cur = e == end
        return (f'    <a class="cap-check" href="{prefix}-{e.lower()}.html"{' aria-current="page"' if cur else ''}>'
                f'<span class="cap-radio__input{' is-checked' if cur else ''}" aria-hidden="true"></span> {e}{suffix}</a>')
    return f'  <nav class="cap-dialog__panel" aria-label="End" style="display:flex;gap:24px;padding:10px 12px">\n{one("Driving")}\n{one("Driven")}\n  </nav>'


def adapter(end: str) -> str:
    flip = ' transform="translate(300 0) scale(-1 1)"' if end == 'Driven' else ''
    left = f'''<div class="cap-stack" style="gap:12px">
{end_switch('mod-adapter', end)}
  <div class="cap-dialog__panel cap-stack" style="gap:10px">
{fld('ad-f2f', 'Flange to Flange (in)', '3.425', box='cap-w-field', lw=150)}
    <label class="cap-check" style="margin-left:158px"><input class="cap-check__input" type="checkbox" id="ad-field-holes" checked> Field Balance Holes</label>
    <div class="cap-row" style="gap:8px;flex-wrap:nowrap">
      <button class="cap-btn cap-btn--secondary" type="button">Select material</button>
      <div class="cap-control" style="flex:1"><input class="cap-control__input" id="ad-material" aria-label="Material" value="ES-101-MS-4340"></div>
    </div>
  </div>
  <section class="cap-dialog__panel" aria-label="Adapter mass properties">
    <dl class="cap-readonly-list" style="--cap-label-width:180px">
      <div class="cap-readonly"><dt>Adapter Weight (lb)</dt><dd>3.0</dd></div>
      <div class="cap-readonly"><dt>Adapter Wr² (lb-in²)</dt><dd>12.4</dd></div>
      <div class="cap-readonly"><dt>Adapter C of G (in)</dt><dd>1.79</dd></div>
    </dl>
    <p class="cap-text-caption cap-muted" style="margin-top:10px">* C of G is referenced from the driving flange face.<br>** MED does not include the disc pack or flange hardware.</p>
  </section>
</div>'''
    right = f'''<figure class="cap-diagram cap-diagram--framed" style="margin:0;min-height:350px;background:var(--cap-color-surface);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px">
  <svg viewBox="0 0 300 160" width="300" height="160" role="img" aria-label="Adapter cross-section, {end.lower()} end">
    <g{flip}>
      <path d="M2 28H86L100 54L104 120H270L278 114V64H298V132H42V36H2V28ZM42 56H64V110H42V56ZM278 80H298V98H278V80Z" fill-rule="evenodd" fill="#EAF0F8" stroke="#1B2433" stroke-width="1.5"/>
    </g>
    <path d="M0 149.5H300" stroke="#B42318" stroke-dasharray="12 4 2 4"/>
  </svg>
  <figcaption class="cap-text-caption cap-muted">Adapter cross-section · {end} end</figcaption>
</figure>'''
    body = f'<div style="display:grid;grid-template-columns:350px minmax(0,1fr);gap:8px;align-items:start">\n{left}\n{right}\n</div>'
    save = '\n    ' + save_menu()
    return mod_screen(f'Adapter Details ({end}) · HP Wizard', 'Adapter',
                      panel('Adapter Details', body, link_btn('OK', primary=True), width=800, footer_start=save))


# ---------------------------------------------------------------- GA Drawing Notes (Damco page)
GA_NOTES = ['Disc Pack Hardware Note', 'Design Standard Note', 'Balance Note', 'CG Note', 'Thermal Growth Note',
            'Field Balance Note', 'Customer Bore Spec Note', 'Customer Design Spec Note', 'Anti-Windage Disc Note',
            'Bending Moment Note', 'Corrosion Protection Note', 'Custom Note', 'Custom Note', 'Custom Note']
GA_ON = {1, 2, 3, 4, 5, 9}


def ga_notes() -> str:
    rows = '\n'.join(
        f'      <li class="cap-row" style="gap:12px;flex-wrap:nowrap">'
        f'<button class="cap-btn cap-btn--secondary cap-btn--index" type="button" aria-label="Open note {i}: {n}">{i}</button>'
        f'<label class="cap-check"><input class="cap-check__input" type="checkbox" id="ga-note-{i}"{" checked" if i in GA_ON else ""}> {n}</label></li>'
        for i, n in enumerate(GA_NOTES, 1))
    notes = f'''<fieldset class="cap-dialog__panel" style="margin:0">
  <legend class="cap-readonly-title cap-readonly-title--brand" style="float:left;width:100%;margin-bottom:10px">Drawing Notes</legend>
  <ul class="cap-stack" style="gap:6px;list-style:none;margin:0;padding:0;clear:both">
{rows}
  </ul>
</fieldset>'''
    def radios(name, title, opts, checked):
        items = '\n'.join(f'    <label class="cap-check"><input class="cap-radio__input" type="radio" name="{name}" value="{i}"{" checked" if i == checked else ""}> {o}</label>'
                          for i, o in enumerate(opts))
        return (f'<fieldset class="cap-dialog__panel cap-stack" style="gap:10px;margin:0">\n'
                f'  <legend class="cap-readonly-title cap-readonly-title--brand" style="float:left;width:100%;margin-bottom:0">{title}</legend>\n{items}\n</fieldset>')
    right = f'''<div class="cap-stack" style="gap:14px">
{radios('ga-balance', 'Balance Setting', ['Component Balance', 'Component Balance and Assembly Check', 'Component Balance and Assembly Balance'], 1)}
<div class="cap-row" style="gap:20px;padding:0 12px;flex-wrap:nowrap;white-space:nowrap">
  <label class="cap-check"><input class="cap-check__input" type="checkbox" id="ga-repeat"> With Repeatability</label>
  <label class="cap-check"><input class="cap-check__input" type="checkbox" id="ga-residual"> With Residual Unbalance</label>
</div>
{radios('ga-standard', 'Design Standard', ['API 671, 4th edition', 'API 671, 3rd edition', 'Non-API'], 0)}
<label class="cap-check" style="padding:0 12px"><input class="cap-check__input" type="checkbox" id="ga-lock"> Lock GA Notes</label>
</div>'''
    body = f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:8px;align-items:start">\n{notes}\n{right}\n</div>'
    footer = ('      <button class="cap-btn cap-btn--secondary" type="button">View Notes</button>\n' + link_btn('Close', primary=True))
    return mod_screen('GA Drawing Notes · HP Wizard', 'GA Notes', panel('GA Drawing Notes', body, footer, width=800))


# ---------------------------------------------------------------- Flange Connections (Damco page)
BOLTS = [('WA83768', '0.25', '0.735'), ('WA82270', '0.475', '1'), ('WA85968', '0.81', '1.38'), ('WA85942', '0.865', '1.43'),
         ('WA85943', '0.9', '1.48'), ('WA83910', '1', '1.5'), ('WA85010', '1', '1.75')]


def flange(end: str) -> str:
    lw = 165
    def tol(id_, label, nominal, plus, minus):
        return f'''<div class="cap-field" style="--cap-label-width:{lw}px">
  <label class="cap-field__label" for="{id_}">{label}</label>
  <div class="cap-field__control">
    <div class="cap-tolerance">
      <div class="cap-control" style="width:72px"><input class="cap-control__input" id="{id_}" value="{nominal}" inputmode="decimal" aria-describedby="fc-tol-note"></div>
      <span class="cap-tolerance__sign" aria-hidden="true">+</span>
      <div class="cap-control" style="width:66px"><input class="cap-control__input" aria-label="{label} plus tolerance" value="{plus}" inputmode="decimal"></div>
      <span class="cap-tolerance__sign" aria-hidden="true">−</span>
      <div class="cap-control" style="width:66px"><input class="cap-control__input" aria-label="{label} minus tolerance" value="{minus}" inputmode="decimal"></div>
    </div>
  </div>
</div>'''
    geom = f'''<section class="cap-dialog__panel cap-stack" style="gap:8px" aria-labelledby="fc-geom">
  <h2 class="cap-readonly-title cap-readonly-title--brand" id="fc-geom">Flange Geometry</h2>
{fld('fc-od', 'Flange O.D. (in)', '4.330', box='', lw=lw)}
{fld('fc-pilot', 'Male Pilot Dia. (in)', '2.9470', box='', lw=lw)}
{tol('fc-sleeve-w', 'Sleeve Flange Width (in)', '0.290', '0.005', '0.005')}
{tol('fc-spacer-w', 'Spacer Flange Width (in)', '0.290', '0.005', '0.005')}
{fld('fc-shim', 'Total Shim Thickness (in)', '0.0400', box='', lw=lw)}
{fld('fc-bcd', 'Bolt Circle Diameter (in)', '3.7300', box='', lw=lw)}
{fld('fc-bolts', 'Number of Bolts', '8', box='', lw=lw)}
  <p class="cap-text-caption cap-muted" id="fc-tol-note">Tolerance (+ / −) applies to the sleeve and spacer flange widths.</p>
</section>'''
    info = ('<button class="cap-icon-btn" type="button" style="width:22px;height:22px;border-radius:50%;margin-left:8px;font:700 calc(12px - var(--cap-font-step, 0px))/1 Arial" '
            'aria-label="About length of protrusion" title="How far the bolt end extends past the nut face.">i</button>')
    hw_rows = [('Bolt Part #', 'WA82270'), ('Nut Part #', '1140849'), ('Shim Part #', '1155083'), ('Bolt Threads', '1/4-28'),
               ('Bolt Grip Length (in)', '0.475'), ('Bolt Length (in)', '1.000'), ('Length of Protrusion (in)', '0.079' + info),
               ('Length of Recession (in)', '0.014'), ('Number of Threads Protruding', '2.21')]
    hw = ('<section class="cap-dialog__panel" aria-labelledby="fc-hw">\n  <h2 class="cap-readonly-title cap-readonly-title--brand" id="fc-hw">Selected Hardware</h2>\n'
          '  <dl class="cap-readonly-list" style="--cap-label-width:200px">\n'
          + '\n'.join(f'    <div class="cap-readonly"><dt>{l}</dt><dd style="display:flex;align-items:center">{v}</dd></div>' for l, v in hw_rows)
          + '\n  </dl>\n</section>')
    left = f'<div class="cap-stack" style="gap:12px">\n{end_switch("mod-flange", end)}\n{geom}\n{hw}\n</div>'

    def radio_set(name, title, opts, checked, cols=1):
        items = '\n'.join(f'    <label class="cap-check"><input class="cap-radio__input" type="radio" name="{name}" value="{i}"{" checked" if o == checked else ""}> {o}</label>'
                          for i, o in enumerate(opts))
        return (f'<fieldset class="cap-dialog__panel" style="margin:0">\n'
                f'  <legend class="cap-readonly-title cap-readonly-title--brand" style="float:left;width:100%;margin-bottom:8px">{title}</legend>\n'
                f'  <div class="cap-radio-grid" style="clear:both;display:grid;grid-template-columns:repeat({cols},auto);gap:8px 24px;justify-content:start">\n{items}\n  </div>\n</fieldset>')
    types = ('<div style="display:grid;grid-template-columns:200px minmax(0,1fr);gap:12px;align-items:stretch">\n'
             + radio_set('fc-bolt-type', 'Bolt Type', ['12 Point Bolt', 'Hex Head Bolt', 'Hi-Shear Bolt'], '12 Point Bolt') + '\n'
             + radio_set('fc-nut-type', 'Nut Type', ['12 Point Nut', 'Geomet 12 Point Nut', 'Hex Nut', 'Geomet Hex Nut'], 'Geomet Hex Nut', cols=2)
             + '\n</div>')
    def sel(id_, label, opts, cur, lw_):
        o = ''.join(f'<option{" selected" if x == cur else ""}>{x}</option>' for x in opts)
        return (f'<div class="cap-field" style="--cap-label-width:{lw_}px"><label class="cap-field__label" for="{id_}">{label}</label>'
                f'<div class="cap-field__control"><div class="cap-control cap-control--select"><select class="cap-control__input" id="{id_}">{o}</select></div></div></div>')
    size = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">\n'
            + sel('fc-size', 'Bolt/Nut Size', ['#10', '1/4', '5/16', '3/8'], '1/4', 80) + '\n'
            + sel('fc-thread', 'Thread Type', ['Coarse', 'Fine'], 'Fine', 80) + '\n</div>')
    bolt_rows = '\n'.join(
        f'        <tr tabindex="{0 if p == "WA82270" else -1}"{" aria-selected=\"true\"" if p == "WA82270" else ""}><th scope="row">{p}</th><td>1/4-28</td><td class="cap-num">0.2495</td><td class="cap-num">{g}</td><td class="cap-num">{l}</td></tr>'
        for p, g, l in BOLTS)
    bolts = f'''<section class="cap-dialog__panel cap-stack" style="gap:10px" aria-labelledby="fc-bolt-title">
  <div class="cap-row" style="justify-content:space-between;align-items:center;flex-wrap:nowrap">
    <h2 class="cap-readonly-title cap-readonly-title--brand" id="fc-bolt-title" style="margin:0">Bolt details</h2>
    <button class="cap-btn cap-btn--secondary" type="button">Select bolt</button>
  </div>
  <div class="cap-table-wrap">
    <table class="cap-table cap-table--selectable">
      <caption class="cap-table__caption cap-table__caption--hidden">Bolts that fit the selected size and thread; the selected bolt is highlighted</caption>
      <thead><tr><th scope="col">Part #</th><th scope="col">Threads</th><th scope="col" class="cap-num">O.D. (in)</th><th scope="col" class="cap-num">Grip (in)</th><th scope="col" class="cap-num">Length (in)</th></tr></thead>
      <tbody>
{bolt_rows}
      </tbody>
    </table>
  </div>
</section>'''
    nuts = '''<section class="cap-dialog__panel cap-stack" style="gap:10px" aria-labelledby="fc-nut-title">
  <div class="cap-row" style="justify-content:space-between;align-items:center;flex-wrap:nowrap">
    <h2 class="cap-readonly-title cap-readonly-title--brand" id="fc-nut-title" style="margin:0">Nut details</h2>
    <button class="cap-btn cap-btn--secondary" type="button">Select nut</button>
  </div>
  <div class="cap-table-wrap">
    <table class="cap-table cap-table--selectable">
      <caption class="cap-table__caption cap-table__caption--hidden">Nuts that fit the selected size and thread</caption>
      <thead><tr><th scope="col">Part #</th><th scope="col">Threads</th><th scope="col" class="cap-num">Height (in)</th></tr></thead>
      <tbody>
        <tr tabindex="0" aria-selected="true"><th scope="row">1140849</th><td>1/4-28</td><td class="cap-num">0.226</td></tr>
      </tbody>
    </table>
  </div>
</section>'''
    right = f'<div class="cap-stack" style="gap:12px">\n{types}\n{size}\n{bolts}\n{nuts}\n</div>'
    body = f'<div class="fc-cols" style="display:grid;grid-template-columns:430px minmax(0,1fr);gap:8px;align-items:start">\n{left}\n{right}\n</div>'
    save = '\n    ' + save_menu()
    return mod_screen(f'Flange Connections ({end}) · HP Wizard', 'Conn. Flange',
                      panel('Flange Connections', body, link_btn('Cancel') + '\n' + link_btn('OK', primary=True), width=1040, footer_start=save))


# ---------------------------------------------------------------- Bill of Materials (Damco page)
BOM = [('2', '—', 'HUB', 'AISI 4340 HT'), ('2', 'TBD', 'SLEEVE', 'AISI 4340 HT'), ('1', '—', 'SPACER', 'AISI 4340 HT'),
       ('2', '1155085', 'DISC PACK KIT', '301 STAINLESS STL'), ('18', 'WA82270', '1/4-28 NF × 1.00 CAPS', 'ALLOY STEEL'),
       ('18', '1140849', '1/4-28 NF LOCKNUT', 'STEEL'), ('2', '1155083', '0.040 SHIM PACK', 'STEEL')]
DRAWINGS = [('1153332', 'SHIM PACK'), ('1152452', 'DISC PACK, A/W'), ('1152454', 'ASSEMBLY DWG'),
            ('1152347', 'FINAL M/C DWG'), ('ES-160-BL', 'BALANCE SPEC')]


def bom() -> str:
    def tr(cells, selected, first_num=False):
        sel = ' aria-selected="true"' if selected else ''
        return f'        <tr tabindex="{0 if selected else -1}"{sel}>' + ''.join(cells) + '</tr>'
    bom_rows = '\n'.join(tr([f'<td class="cap-num">{q}</td>', f'<th scope="row">{p}</th>', f'<td>{d}</td>', f'<td>{m}</td>', f'<td class="cap-num">{i}</td>'], i == 2)
                         for i, (q, p, d, m) in enumerate(BOM, 1))
    dwg_rows = '\n'.join(tr([f'<th scope="row">{n}</th>', f'<td>{d}</td>'], n == '1152452') for n, d in DRAWINGS)
    table = f'''<section class="cap-dialog__panel cap-stack" style="gap:10px" aria-labelledby="bom-title">
  <h2 class="cap-readonly-title cap-readonly-title--brand" id="bom-title">Bill of Materials</h2>
  <div class="cap-table-wrap">
    <table class="cap-table cap-table--selectable">
      <caption class="cap-table__caption cap-table__caption--hidden">Bill of materials; the selected item is highlighted and shown below</caption>
      <colgroup><col style="width:56px"><col style="width:96px"><col><col style="width:160px"><col style="width:56px"></colgroup>
      <thead><tr><th scope="col" class="cap-num">Qty</th><th scope="col">Part No.</th><th scope="col">Description</th><th scope="col">Material</th><th scope="col" class="cap-num">No.</th></tr></thead>
      <tbody>
{bom_rows}
      </tbody>
    </table>
  </div>
</section>'''
    lw = 80
    item = f'''<section class="cap-dialog__panel cap-stack" style="gap:8px" aria-labelledby="bom-item-title">
  <h2 class="cap-readonly-title cap-readonly-title--brand" id="bom-item-title">Selected item</h2>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px 24px">
{fld('bom-qty', 'Quantity', '2', box='', lw=lw)}
{fld('bom-desc', 'Part Desc.', 'SLEEVE', box='', lw=lw, numeric=False)}
{fld('bom-part', 'Part No.', 'TBD', box='', lw=lw, numeric=False)}
{fld('bom-material', 'Material', 'AISI 4340 HT', box='', lw=lw, numeric=False)}
  </div>
  <div class="cap-row" style="justify-content:space-between;flex-wrap:nowrap">
    <label class="cap-check"><input class="cap-check__input" type="checkbox" id="bom-extra" checked> Include extra 10% of connecting flange hardware</label>
    <button class="cap-btn cap-btn--secondary" type="button" disabled>Add item</button>
  </div>
</section>'''
    left = f'<div class="cap-stack" style="gap:12px">\n{table}\n{item}\n</div>'
    drawings = f'''<section class="cap-dialog__panel cap-stack" style="gap:10px" aria-labelledby="bom-dwg-title">
  <h2 class="cap-readonly-title cap-readonly-title--brand" id="bom-dwg-title">Production Drawings</h2>
  <div class="cap-table-wrap">
    <table class="cap-table cap-table--selectable">
      <caption class="cap-table__caption cap-table__caption--hidden">Production drawings; the selected drawing is shown below</caption>
      <colgroup><col style="width:120px"><col></colgroup>
      <thead><tr><th scope="col">Drawing No.</th><th scope="col">Description</th></tr></thead>
      <tbody>
{dwg_rows}
      </tbody>
    </table>
  </div>
{fld('bom-dwg-no', 'Drawing No.', '1152452', box='', lw=100, numeric=False)}
{fld('bom-dwg-desc', 'Description', 'DISC PACK, A/W', box='', lw=100, numeric=False)}
</section>'''
    asm = f'''<section class="cap-dialog__panel cap-stack" style="gap:10px" aria-label="Assembly">
{fld('bom-assembly', 'Assembly No.', 'DWG12', box='', lw=100, numeric=False)}
  <label class="cap-check"><input class="cap-check__input" type="checkbox" id="bom-locked"> Locked BOM</label>
</section>'''
    right = f'<div class="cap-stack" style="gap:12px">\n{drawings}\n{asm}\n</div>'
    body = f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:8px;align-items:start">\n{left}\n{right}\n</div>'
    save = '\n    ' + save_menu()
    return mod_screen('Bill of Materials · HP Wizard', 'BOM',
                      panel('Bill of Materials', body, link_btn('OK', primary=True), width=1000, footer_start=save))


# ---------------------------------------------------------------- CAP Summary Report (Page 3)
def summary_report() -> str:
    def ro(rows, lw=230):
        return (f'    <dl class="cap-readonly-list cap-readonly-list--rows" style="--cap-label-width:{lw}px">\n'
                + '\n'.join(f'      <div class="cap-readonly"><dt>{l}</dt><dd>{v}</dd></div>' for l, v in rows) + '\n    </dl>')

    def table(caption, head, rows, first_left=True):
        th = ''.join(f'<th scope="col"{" class=\"cap-num\"" if i else ""}>{h}</th>' for i, h in enumerate(head))
        trs = '\n'.join('          <tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td class="cap-num">{c}</td>' for c in r[1:]) + '</tr>' for r in rows)
        return (f'    <div class="cap-table-wrap">\n      <table class="cap-table">\n        <caption class="cap-table__caption cap-table__caption--hidden">{caption}</caption>\n'
                f'        <thead><tr>{th}</tr></thead>\n        <tbody>\n{trs}\n        </tbody>\n      </table>\n    </div>')

    def box(title, inner, id_):
        return (f'<section class="cap-dialog__panel cap-stack" style="gap:10px" aria-labelledby="{id_}">\n'
                f'  <h3 class="cap-readonly-title cap-readonly-title--brand" id="{id_}">{title}</h3>\n{inner}\n</section>')

    # Input Summary
    op = [('Size and Type', '3004 RMS – 3004 RMS'), ('Operating Power (hp)', '50'), ('Operating Speed (RPM)', '500'), ('Operating Torque (in-lb)', '6303'),
          ('Max. Cont. Power (hp)', '0'), ('Max. Cont. Speed (RPM)', '0'), ('Max. Cont. Torque (in-lb)', '6303'), ('Minimum Speed (RPM)', '0'),
          ('Maximum Speed (RPM)', '0'), ('Trip Speed (RPM)', '0'), ('Req. Axial Misalignment (in)', '0.050'),
          ('Req. Angular Misalignment (deg)', '0.200'), ('Min. Service Factor Required', '1.50')]
    bores = [('Large Bore Diameter (in)', '1.7440', '1.7440'), ('Small Bore Diameter (in)', '1.7440', '1.7440'), ('Taper Rate (in/ft)', '0.000', '0.000'),
             ('Bore Length (in)', '1.813', '1.813'), ('Body O.D. (in)', '2.800', '2.800'), ('Nut Height (in)', '0.375', '0.375'),
             ('Nut Diameter (in)', '2.188', '2.188'), ('Number of Keyways', '1', '1'), ('Keyway Height (in)', '0.150', '0.150'), ('Keyway Width (in)', '0.551', '0.551')]
    p_input = ('<div style="display:grid;grid-template-columns:380px minmax(0,1fr);gap:8px;align-items:start">\n'
               + box('Operating conditions', ro(op, 210), 'sr-op') + '\n'
               + box('Bore details', table('Bore details for each end', ['', 'Driving', 'Driven'], bores), 'sr-bore') + '\n</div>')
    # Component Summary
    comps = [('Driving Hub', '2.73', '5.46', '12.40E6', '1.00', '1.38'), ('Driving Sleeve', '3.66', '14.95', '2.57E6', '2.20', '1.44'),
             ('Spacer', '8.00', '17.64', '1.24E6', '10.09', '—'), ('Driven Sleeve', '3.66', '14.95', '2.57E6', '2.20', '26.07'),
             ('Driven Hub', '2.73', '5.46', '12.40E6', '1.00', '1.38')]
    notes = ('    <p class="cap-text-caption cap-muted">* CG with respect to the part or section.<br>'
             '** CG needed to calculate the coupling CG from the shaft end.<br>'
             '– Fixed diaphragm component is provided for CG calculations only.</p>')
    p_comp = box('Component summary', table('Weight, inertia, stiffness and centre of gravity for each component',
                                            ['Component', 'Weight (lb)', 'WR² (lb-in²)', 'Torsional K (in-lb/rad)', 'Component CG* (in)', 'Assembly CG** (in)'], comps) + '\n' + notes, 'sr-comp')
    # Total Summary
    totals = [('Total Weight (lb)', '20.8'), ('Total Wr² (lb-in²)', '58'), ('Total K (in-lb/rad)', '0.57E+06'), ('Disc Pack Span (in)', '27.514'),
              ('Lateral Critical Speed (RPM)', '24866'), ('Max. Cont. Spacer Stress (psi)', '—'), ('Spacer Flange to Flange (in)', '20.186')]
    by_end = [('Weight (lb)', '10.4', '10.4'), ('C of G (in)', '1.66', '1.66'), ('Angular Stiffness (in-lb/deg)', '580', '580'),
              ('Axial Capacity (in)', '0.070', '0.070'), ('Std. Shim Thickness (in)', '0.040', '0.040'), ('Floating Weight (lb)', '7.7', '7.7')]
    axial = [('0.070', '100', '240', '7490'), ('0.035', '50', '84', '5300'), ('0.007', '10', '14', '4380'), ('0.000', '0', '0', '4340')]
    p_total = ('<div class="cap-stack" style="gap:8px">\n<div style="display:grid;grid-template-columns:380px minmax(0,1fr);gap:8px;align-items:start">\n'
               + box('Coupling totals', ro(totals, 210), 'sr-tot') + '\n'
               + box('By end', table('Totals for each end', ['', 'Driving', 'Driven'], by_end), 'sr-end') + '\n</div>\n'
               + box('Axial misalignment', table('Axial force and resonant frequency at each misalignment',
                                                 ['Axial Misalignment (in)', 'Percent (%)', 'Axial Force (lb)', 'Axial Res. Freq. (CPM)'], axial), 'sr-axial') + '\n</div>')
    tabs = [('input', 'Input Summary', p_input), ('component', 'Component Summary', p_comp), ('total', 'Total Summary', p_total)]
    labels = '\n'.join(f'      <label class="cap-tabs__tab"><input class="cap-tabs__radio" type="radio" name="sr-tab" id="sr-tab-{k}" value="{k}"{" checked" if i == 0 else ""}> {t}</label>'
                       for i, (k, t, _) in enumerate(tabs))
    panels = '\n'.join(f'    <section class="cap-tabs__panel" aria-label="{t}">\n{body}\n    </section>' for k, t, body in tabs)
    body = f'''<div class="cap-tabset">
  <div class="cap-tabs" role="radiogroup" aria-label="Report sections">
{labels}
  </div>
{panels}
</div>'''
    start = ('\n    <button class="cap-btn cap-btn--excel" type="button">Open Excel</button>'
             '\n    <fieldset class="cap-row" style="gap:8px;margin:0 0 0 24px;border:0;padding:0;flex-wrap:nowrap">'
             '\n      <legend class="cap-text-label cap-muted" style="float:left;margin-right:8px">Units</legend>'
             '\n      <label class="cap-check"><input class="cap-radio__input" type="radio" name="sr-units" value="english" checked> English</label>'
             '\n      <label class="cap-check"><input class="cap-radio__input" type="radio" name="sr-units" value="metric"> Metric</label>'
             '\n    </fieldset>')
    return mod_screen('CAP Summary Report · HP Wizard', 'Project',
                      panel('CAP Summary Report', body, link_btn('Close', primary=True), width=1000, footer_start=start))


def build_flow(root):
    pages = {
        'wizard-shaft-separation.html': shaft_separation(),
        'wizard-size-selection.html': size_selection(),
        'wizard-additional-information.html': additional_information(),
        'design-ready.html': design_ready(),
        'mod-hub-rigid-driving.html': hub_rigid('Driving'),
        'mod-hub-rigid-driven.html': hub_rigid('Driven'),
        'mod-disc-pack.html': disc_pack(),
        'mod-spacer.html': spacer(),
        'mod-hardware-driving.html': hardware('Driving'),
        'mod-hardware-driven.html': hardware('Driven'),
        'mod-adapter-driving.html': adapter('Driving'),
        'mod-adapter-driven.html': adapter('Driven'),
        'mod-ga-notes.html': ga_notes(),
        'mod-flange-driving.html': flange('Driving'),
        'mod-flange-driven.html': flange('Driven'),
        'mod-bom.html': bom(),
        'summary-report.html': summary_report(),
    }
    for name, html in pages.items():
        (root / name).write_text(html)
    print(f'built {len(pages)} flow pages')
    from util_pages import build_utils
    build_utils(root)
