"""Utilities › calculation tools (Figma, RRX Mockup › Damco page):

  Bolt Stress Calculations     →  util-bolt-stress.html
  Tube Stress Calculations     →  util-tube-stress.html
  Hub Stress Calculations      →  util-hub-stress.html
  Axial Stiffness Calculations →  util-axial-stiffness.html

Opened from the header › Utilities dropdown. Same shell as the modification panels;
no rail item is current. Close returns to the dashboard.
"""
from build_pages import ICON, save_menu
from wizard_pages import fld, screen
from flow_pages import panel, rail_design, toolbar_live

CLOSE = 'dashboard.html'


def box(title, inner, id_, extra=''):
    return (f'<section class="cap-dialog__panel cap-stack" style="gap:8px{extra}" aria-labelledby="{id_}">\n'
            f'  <h2 class="cap-readonly-title cap-readonly-title--brand" id="{id_}">{title}</h2>\n{inner}\n</section>')


def f(id_, label, value='', lw=150, left=False, disabled=False):
    return fld(id_, label, value, box='', lw=lw, numeric=not left, state='disabled' if disabled else '')


def sel(id_, label, options, current=None, lw=150, hidden_label=False):
    opts = ('' if current else '<option value="" selected disabled>Select</option>') + ''.join(
        f'<option{" selected" if o == current else ""}>{o}</option>' for o in options)
    control = f'<div class="cap-control cap-control--select"><select class="cap-control__input" id="{id_}"{" aria-label=\"" + label + "\"" if hidden_label else ""}>{opts}</select></div>'
    if hidden_label:
        return control
    return (f'<div class="cap-field" style="--cap-label-width:{lw}px"><label class="cap-field__label" for="{id_}">{label}</label>'
            f'<div class="cap-field__control">{control}</div></div>')


def ro(rows, lw=200):
    return (f'  <dl class="cap-readonly-list" style="--cap-label-width:{lw}px">\n'
            + '\n'.join(f'    <div class="cap-readonly"><dt>{l}</dt><dd>{v}</dd></div>' for l, v in rows) + '\n  </dl>')


def radios(name, opts, checked, label=None):
    items = ''.join(f'<label class="cap-check"><input class="cap-radio__input" type="radio" name="{name}" value="{i}"{" checked" if o == checked else ""}> {o}</label>'
                    for i, o in enumerate(opts))
    if label:
        return (f'<fieldset class="cap-row" style="gap:16px;margin:0;border:0;padding:0;flex-wrap:nowrap">'
                f'<legend class="cap-sr-only">{label}</legend>{items}</fieldset>')
    return items


def textarea(id_, label, lw=150, rows=4, hide_label=False):
    lab = f'<label class="cap-field__label" for="{id_}" style="align-self:start;padding-top:6px">{label}</label>'
    return (f'<div class="cap-field" style="--cap-label-width:{lw}px;align-items:start">{lab}'
            f'<div class="cap-field__control"><div class="cap-control" style="height:auto"><textarea class="cap-control__input" id="{id_}" rows="{rows}" '
            f'placeholder="Up to 4 lines" style="padding:6px 8px;resize:vertical;font:inherit"></textarea></div></div></div>')


def coupling_box(prefix, size='254 MP – 254 MP', both=True, quote_label='Quote # / SO #'):
    inner = '\n'.join([
        f(f'{prefix}-quote', quote_label, lw=150, left=True),
        f(f'{prefix}-ga', 'GA #', lw=150, left=True),
        f(f'{prefix}-size', 'Coupling Size &amp; Type', size, lw=150, left=True),
        f'<div class="cap-row" style="gap:8px;justify-content:flex-end;flex-wrap:nowrap"><button class="cap-btn cap-btn--secondary cap-btn--sm" type="button">Load Driving</button>'
        f'<button class="cap-btn cap-btn--secondary cap-btn--sm" type="button">Load Driven</button></div>',
        f'<div class="cap-row" style="gap:16px;justify-content:flex-end;flex-wrap:wrap"><label class="cap-check"><input class="cap-check__input" type="checkbox" id="{prefix}-both"> Both Ends Identical?</label>'
        f'{radios(prefix + "-end", ["Driving", "Driven"], "Driving", "End")}</div>',
    ])
    return box('Coupling', inner, f'{prefix}-coupling')


def util_screen(title, body, width=900, footer_extra=''):
    start = '\n    ' + save_menu()
    footer = footer_extra + f'      <a class="cap-btn" href="{CLOSE}" style="min-width:90px">Close</a>'
    return screen(f'{title} · Utilities', panel(title, body, footer, width=width, footer_start=start),
                  rail=rail_design(None), toolbar=toolbar_live(), active='Utilities', util=title)


def cols(*parts, template='repeat(3,minmax(0,1fr))'):
    return (f'<div style="display:grid;grid-template-columns:{template};gap:8px;align-items:start">\n'
            + '\n'.join(f'<div class="cap-stack" style="gap:8px">\n{p}\n</div>' for p in parts) + '\n</div>')


# ---------------------------------------------------------------- Bolt Stress
def bolt_stress():
    col1 = coupling_box('bs') + '\n' + box('Bolt Type', '\n'.join([
        sel('bs-bolt-type', 'Bolt Type', ['Generic', 'Grade 5', 'Grade 8', 'ASTM A193 B7'], 'Generic', 140),
        f('bs-tensile', 'Tensile Strength (psi)', '180,000', 140), f('bs-yield', 'Yield Strength (psi)', '162,000', 140),
        f('bs-proof', 'Proof Strength (psi)', '144,000', 140),
        '<div class="cap-row" style="justify-content:flex-end"><button class="cap-btn" type="button">Calculate</button></div>']), 'bs-type')
    col2 = box('Bolt data', '\n'.join([
        sel('bs-dia', 'Bolt Diameter (in)', ['#10', '1/4', '5/16', '3/8', '7/16', '1/2'], '#10', 150),
        f('bs-count', 'Number of Bolts'), f('bs-tpi', 'Threads Per Inch', '32', disabled=True),
        f('bs-tight', 'Tightening Torque (ft-lb)'), f('bs-ctorque', 'Coupling Torque (in-lb)')]), 'bs-bolt') + '\n' + box('Flange data', '\n'.join([
        f('bs-bc', 'Bolt Circle (in)'), f('bs-od', 'Flange OD (in)'), f('bs-id', 'Flange ID (in)'),
        f('bs-ffc', 'Flange Friction Coeff'), f('bs-btc', 'Bolt Torque Coeff')]), 'bs-flange')
    thread = box('Thread Type', f'<div>{radios("bs-thread", ["Unified Fine", "Unified Coarse"], "Unified Fine", "Thread type")}</div>', 'bs-thread-t')
    shear = box('Shear Plane', f'<div>{radios("bs-shear", ["Across Body", "Across Threads"], "Across Body", "Shear plane")}</div>', 'bs-shear-t')
    helpbox = box('Help', '<p class="cap-text-body cap-muted" style="min-height:96px;padding:8px;border:1px solid var(--cap-color-line);border-radius:4px">Select a field to see what it means and how it is used.</p>', 'bs-help')
    dash = '—'
    def friction(t, k):
        return box(t, ro([('Shear Stress (psi)', dash), ('Von Mises Stress (psi)', dash), ('Coupling Torque to Yield Bolts (in-lb)', dash),
                          ('Service Factor', dash), ('Factor of Safety', dash)], 200), k)
    results = box('Results', '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px 24px">'
                  + ro([('% of Bolt Proof Load', dash), ('Flange Friction Torque (in-lb)', dash)], 240)
                  + ro([('Tensile Stress @ Flange (psi)', dash), ('% of Torque Carried By Bolts', dash)], 240) + '</div>\n'
                  + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">' + friction('With Flange Friction', 'bs-with') + friction('Without Flange Friction', 'bs-without') + '</div>', 'bs-results')
    comment = box('Comment', textarea('bs-comment', 'Comment', 0, hide_label=True).replace('--cap-label-width:0px', '--cap-label-width:0px;grid-template-columns:0 1fr').replace('>Comment</label>', '><span class="cap-sr-only">Comment</span></label>'), 'bs-comment-t')
    body = cols(col1 + '\n' + thread + '\n' + shear, col2 + '\n' + helpbox, template='1fr 1fr') + '\n' + results + '\n' + comment
    return util_screen('Bolt Stress Calculations', f'<div class="cap-stack" style="gap:8px">\n{body}\n</div>', width=1000)


# ---------------------------------------------------------------- Tube Stress
def tube_stress():
    project = box('Project', '\n'.join([
        '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px 24px">'
        + f('ts-so', 'SO #', lw=150, left=True) + f('ts-quote', 'Quote #', lw=150, left=True)
        + f('ts-ga', 'GA #', lw=150, left=True) + f('ts-size', 'Coupling Size &amp; Type', lw=150, left=True) + '</div>',
        '<div style="margin-left:158px"><button class="cap-btn cap-btn--secondary" type="button">Load Spacer</button></div>',
        textarea('ts-comment', 'Comment (up to 4 lines)', 150)]), 'ts-project')
    tube = box('Tube dimensions', '\n'.join([f('ts-od', 'Outside Dia. (in)', '0.0000', 190), f('ts-idia', 'Inside Dia. (in)', '0.0000', 190),
                                             f('ts-wall', 'Wall Thick. (in)', '0.0000', 190), f('ts-len', 'Length (in)', '0.000', 190),
                                             f('ts-torque', 'Max. Momentary Torque (in-lb)', '0', 190)]), 'ts-tube')
    mat = box('Material', '\n'.join([
        '<div class="cap-row" style="gap:8px;flex-wrap:nowrap"><button class="cap-btn cap-btn--secondary" type="button" style="min-width:182px">Select material</button>'
        '<div class="cap-control" style="flex:1"><input class="cap-control__input" id="ts-material" aria-label="Material"></div></div>',
        f('ts-yield', 'Yield Strength (psi)', '0', 190), f('ts-density', 'Material Density (lb/in³)', '0.000', 190),
        f('ts-poisson', "Poisson's Ratio", '0.000', 190), f('ts-young', "Young's Modulus (psi)", '0', 190)]), 'ts-mat')
    dash = '—'
    results = box('Results', '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px 24px">'
                  + ro([('Buckling Stress (psi)', dash), ('Shear Stress (psi)', dash), ('Weight (lb)', dash), ('Twist (deg)', dash)], 240)
                  + ro([('FOS – Buckling Stress', dash), ('FOS – Shear Stress', dash), ('Outside Dia. to Wall Ratio', dash), ('Lateral Critical Speed (RPM)', dash)], 240)
                  + '</div>', 'ts-results')
    two = '<label class="cap-check" style="padding:0 12px"><input class="cap-check__input" type="checkbox" id="ts-two"> Tube Two</label>'
    body = project + '\n' + cols(tube, mat, template='1fr 1fr') + '\n' + results + '\n' + two
    return util_screen('Tube Stress Calculations', f'<div class="cap-stack" style="gap:8px">\n{body}\n</div>')


# ---------------------------------------------------------------- Hub Stress
def hub_stress():
    op = box('Operating &amp; bore data', '\n'.join(f(i, l, v, 190) for i, l, v in [
        ('hs-mcos', 'MCOS (RPM)', '15000'), ('hs-normal', 'Normal Torque (in-lb)', '6303'), ('hs-trans', 'Max. Transient Torque (in-lb)', '9454'),
        ('hs-sections', 'Number of Hub Sections', '1'), ('hs-large', 'Large Bore Diameter (in)', '4.9870'), ('hs-small', 'Small Bore Diameter (in)', '4.7670'),
        ('hs-int', 'Min. Design Int. Rate (in/in)', '0.00250'), ('hs-pull', 'Hub Pull Up Tolerance (in)', '0.010'), ('hs-taper', 'Taper Rate (in/ft)', '0.500')]), 'hs-op')
    mat = box('Material', '\n'.join([
        '<div class="cap-row" style="gap:8px;flex-wrap:nowrap"><button class="cap-btn cap-btn--secondary" type="button" style="min-width:182px">Select material</button>'
        '<div class="cap-control" style="flex:1"><input class="cap-control__input" id="hs-material" aria-label="Material" value="ES-024-MS"></div></div>',
        f('hs-modulus', 'Modulus of Elasticity (psi)', '30000000', 190), f('hs-yield', 'Yield Strength (psi)', '100000', 190),
        f('hs-friction', 'Coefficient of Friction', '0.150', 190)]), 'hs-mat')
    def sec_row(n, od, ln, dis):
        d = ' disabled' if dis else ''
        lab = f'<span class="cap-text-label"{" style=\"color:var(--cap-color-ink-disabled)\"" if dis else ""} id="hs-sec{n}">Hub Section {n}</span>'
        return (lab + f'<div class="cap-control"><input class="cap-control__input" inputmode="decimal" value="{od}" aria-labelledby="hs-sec{n} hs-col-od"{d}></div>'
                f'<div class="cap-control"><input class="cap-control__input" inputmode="decimal" value="{ln}" aria-labelledby="hs-sec{n} hs-col-len"{d}></div>')
    sections = box('Hub sections', '<div style="display:grid;grid-template-columns:140px 1fr 1fr;gap:6px 8px;align-items:center">'
                   '<span></span><span class="cap-col-head" id="hs-col-od" style="text-align:right">O.D. (in)</span><span class="cap-col-head" id="hs-col-len" style="text-align:right">Length (in)</span>'
                   + sec_row(1, '6.980', '4.502', False) + sec_row(2, '0.000', '0.000', True) + sec_row(3, '0.000', '0.000', True)
                   + '</div><p class="cap-text-caption cap-muted">Sections 2 and 3 open when Number of Hub Sections is 2 or 3.</p>', 'hs-sec')
    left = '\n'.join([coupling_box('hs'), op, mat, sections])
    res = box('Results', ro([('Static Design Interference (in)', '0.0125 / 0.0129'), ('Dynamic Design Interference (in)', '0.0095 / 0.0099'),
                             ('Min. Design Dynamic Torque Capacity (in-lb)', '378,000'), ('Hub Pressure Required to Mount / Dismount (psi)', '22,300'),
                             ('Max. Allowable Assembly Pressure (psi)', '25,600')], 230)
              + '\n  <h3 class="cap-readonly-title" style="margin-top:6px">Dynamic torque capacity service factors</h3>\n'
              + ro([('On Normal Torque', '59.98'), ('On Max. Transient Torque', '39.98')], 230)
              + '''
  <div class="cap-table-wrap">
    <table class="cap-table">
      <caption class="cap-table__caption cap-table__caption--hidden">Hub stress, actual against allowable</caption>
      <thead><tr><th scope="col">Hub stress (psi)</th><th scope="col" class="cap-num">Actual</th><th scope="col" class="cap-num">Allowable</th></tr></thead>
      <tbody>
        <tr><th scope="row">While Mounting / Dismounting</th><td class="cap-num">78,300</td><td class="cap-num">90,000</td></tr>
        <tr class="is-danger"><th scope="row">While Rotating (w/ Interference)</th><td class="cap-num"><strong>74,500</strong></td><td class="cap-num">70,000</td></tr>
      </tbody>
    </table>
  </div>''', 'hs-res')
    actions = ('<div class="cap-row" style="justify-content:space-between"><button class="cap-btn" type="button">Calculate</button>'
               '<button class="cap-btn cap-btn--secondary" type="button">Additional Info</button></div>')
    warn = ('<div class="cap-note cap-note--danger" role="alert" style="display:block"><strong style="color:inherit;font-family:inherit">Warning</strong>'
            '<ol style="margin:4px 0 0 18px;padding:0"><li>Difference between required and allowable mounting pressure is less than 5,000 psi.</li>'
            '<li>Hub stress exceeds allowable stress.</li></ol></div>')
    comment = box('Comment', textarea('hs-comment', '<span class="cap-sr-only">Comment</span>', 0).replace('--cap-label-width:0px', '--cap-label-width:0px;grid-template-columns:0 1fr'), 'hs-comment-t')
    right = '\n'.join([res, actions, warn, comment])
    body = cols(left, right, template='minmax(0,1fr) minmax(0,1fr)')
    return util_screen('Hub Stress Calculations', body)


# ---------------------------------------------------------------- Axial Stiffness
def axial_stiffness():
    lw = 150
    project = box('Project', f('as-ga', 'GA #', lw=100, left=True) + '\n' + textarea('as-comment', 'Comments', 100), 'as-project')
    def pair(id_, label, options, dis=False):
        if dis:
            return (f'<div class="cap-field" style="--cap-label-width:{lw}px"><span class="cap-field__label">{label}</span><div class="cap-field__control" style="display:grid;grid-template-columns:1fr 1fr;gap:8px">'
                    f'<div class="cap-control"><input class="cap-control__input" aria-label="{label}, driving" disabled></div>'
                    f'<div class="cap-control"><input class="cap-control__input" aria-label="{label}, driven" disabled></div></div></div>')
        return (f'<div class="cap-field" style="--cap-label-width:{lw}px"><span class="cap-field__label">{label}</span><div class="cap-field__control" style="display:grid;grid-template-columns:1fr 1fr;gap:8px">'
                + sel(f'{id_}-dr', f'{label}, driving', options, hidden_label=True) + sel(f'{id_}-dn', f'{label}, driven', options, hidden_label=True) + '</div></div>')
    coupling = box('Coupling', '\n'.join([
        f'<div class="cap-field" style="--cap-label-width:{lw}px"><span class="cap-field__label">Coupling Design</span><div class="cap-field__control">{radios("as-design", ["Standard", "Special"], "Standard", "Coupling design")}</div></div>',
        f'<div class="cap-field" style="--cap-label-width:{lw}px" aria-hidden="true"><span></span><div class="cap-field__control" style="display:grid;grid-template-columns:1fr 1fr;gap:8px"><span class="cap-col-head">Driving</span><span class="cap-col-head">Driven</span></div></div>',
        pair('as-line', 'Product Line', ['Kop-Flex', 'Ameridrives']), pair('as-type', 'Coupling Type', ['RMS', 'RZ', 'MS', 'MP']),
        pair('as-size', 'Coupling Size', ['153', '154', '355', '3004']),
        fld('as-cap', 'Max. Cont. Axial Cap. of Coupling (in)', '', state='disabled', box='', lw=lw),
        pair('as-cap-end', 'Max. Cont. Axial Cap., per End (in)', [], dis=True)]), 'as-coupling')
    params = box('Parameters', f('as-weight', 'Floating Weight (lb)', '0.0', lw) + '\n' + f('as-interval', 'Interval (in)', '0.005', lw), 'as-params')
    actions = ('<div class="cap-row" style="justify-content:flex-end;gap:8px"><button class="cap-btn cap-btn--secondary" type="button">Load Coupling</button>'
               '<button class="cap-btn" type="button">Calculate</button></div>')
    dash = '—'
    stiff_rows = '\n'.join(f'        <tr><td class="cap-num">{dash}</td><td class="cap-num">{dash}</td><td class="cap-num">{dash}</td><td class="cap-num">{dash}</td></tr>' for _ in range(4))
    stiff = box('Stiffness results', f'''  <div class="cap-table-wrap">
    <table class="cap-table">
      <caption class="cap-table__caption cap-table__caption--hidden">Force, stiffness and axial natural frequency at each deflection step</caption>
      <thead><tr><th scope="col" class="cap-num">Deflection (in)</th><th scope="col" class="cap-num">Force (lb)</th><th scope="col" class="cap-num">Stiffness (lb/in)</th><th scope="col" class="cap-num">ANF (cpm)</th></tr></thead>
      <tbody>
{stiff_rows}
      </tbody>
    </table>
  </div>
  <p class="cap-text-caption cap-muted">Fills after Calculate: one row per interval step.</p>''', 'as-stiff')
    ax_rows = '\n'.join(f'        <tr><td class="cap-num">{dash}</td><th scope="row" class="cap-num">{p}</th><td class="cap-num">{dash}</td><td class="cap-num">{dash}</td></tr>' for p in ['100', '50', '10', '0'])
    axial = box('Axial displacement', f'''  <div class="cap-table-wrap">
    <table class="cap-table">
      <caption class="cap-table__caption cap-table__caption--hidden">Force and axial natural frequency at 100, 50, 10 and 0 percent of continuous axial capacity</caption>
      <thead><tr><th scope="col" class="cap-num">± Axial Displ. (in)</th><th scope="col" class="cap-num">% of Cont.</th><th scope="col" class="cap-num">Force (lb)</th><th scope="col" class="cap-num">ANF (cpm)</th></tr></thead>
      <tbody>
{ax_rows}
      </tbody>
    </table>
  </div>''', 'as-axial')
    body = cols('\n'.join([project, coupling, params, actions]), stiff + '\n' + axial, template='minmax(0,1fr) minmax(0,1fr)')
    return util_screen('Axial Stiffness Calculations', body)


def build_utils(root):
    pages = {'util-bolt-stress.html': bolt_stress(), 'util-tube-stress.html': tube_stress(),
             'util-hub-stress.html': hub_stress(), 'util-axial-stiffness.html': axial_stiffness()}
    for n, h in pages.items():
        (root / n).write_text(h)
    print(f'built {len(pages)} utility pages')
