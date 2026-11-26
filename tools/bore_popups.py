"""Popups opened from Dashboard_design 3_3 (Driving Bore) in Figma, as CSS-only pages.

Each page shows the Driving Bore screen with the popup open on top (.cap-overlay).
Close, Cancel and OK link back to wizard-driving-bore.html.

  Cust. Bores   → Customer Group - popup (Customer Defined Bores)        bore-customer-bores.html
  Options       → Hub/Rigid Bore Options - popup                         bore-options.html
  Metric Shaft  → Metric Shaft (Driving/ Driven/ Both Ends Identical)    bore-metric-shaft.html
                  Metric Shaft (Driving) - popup (one-end variant)       bore-metric-shaft-driving.html
  AGMA Metric   → Coupling Automation Program - popup (message)          bore-agma-metric.html
  Save ▾        → Dropdown_Flow (Save / Save as menu)                    bore-save-menu.html
"""
from build_pages import ICON
from wizard_pages import bore

BACK = 'wizard-driving-bore.html'


def dialog(id_, title, body, footer, size='md', alert=False):
    role = ' role="alertdialog"' if alert else ''
    desc = f' aria-describedby="{id_}-text"' if alert else ''
    return f'''
<div class="cap-overlay">
<dialog class="cap-dialog cap-dialog--{size} cap-dialog--inline{" cap-dialog--alert" if alert else ""}" open aria-modal="true" aria-labelledby="{id_}-title"{role}{desc}>
  <header class="cap-dialog__header">
    <h2 class="cap-dialog__title" id="{id_}-title">{title}</h2>
    <a class="cap-icon-btn cap-icon-btn--on-brand" href="{BACK}" aria-label="Close">{ICON['close']}</a>
  </header>
  <div class="cap-dialog__body">
{body}
  </div>
  <footer class="cap-dialog__footer">
    <div class="cap-dialog__footer-end">
{footer}
    </div>
  </footer>
</dialog>
</div>'''


def btn(label, primary=False, href=BACK, width=90):
    cls = 'cap-btn' if primary else 'cap-btn cap-btn--secondary'
    return f'      <a class="{cls}" href="{href}" style="min-width:{width}px">{label}</a>'


def select(id_, label, options, placeholder='Select', disabled=False, hidden_label=False):
    opts = f'<option value="" selected disabled>{placeholder}</option>' + ''.join(f'<option>{o}</option>' for o in options)
    aria = f' aria-label="{label}"' if hidden_label else ''
    return (f'<div class="cap-control cap-control--select"><select class="cap-control__input" id="{id_}"{aria}'
            f'{" disabled" if disabled else ""}>{opts}</select></div>')


def num(id_, value='', placeholder='', disabled=False, aria='', box=''):
    v = f' value="{value}"' if value != '' else ''
    p = f' placeholder="{placeholder}"' if placeholder else ''
    a = f' aria-label="{aria}"' if aria else ''
    b = f' {box}' if box else ''
    return f'<div class="cap-control{b}"><input class="cap-control__input" id="{id_}" inputmode="decimal"{v}{p}{a}{" disabled" if disabled else ""}></div>'


def ro_list(rows, cls='', label_w=None):
    items = '\n'.join(f'      <div class="cap-readonly"><dt>{l}</dt><dd>{v}</dd></div>' for l, v in rows)
    style = f' style="--cap-label-width:{label_w}px"' if label_w else ''
    return f'    <dl class="cap-readonly-list cap-readonly-list--rows {cls}"{style}>\n{items}\n    </dl>'


# ---------------------------------------------------------------- Customer Defined Bores
def customer_bores():
    top = f'''    <div style="display:grid;grid-template-columns:240px 200px 1fr;gap:8px;align-items:end">
      <div class="cap-field cap-field--stacked">
        <label class="cap-field__label" for="cb-group" style="color:var(--cap-color-ink);font-weight:700">Customer Group</label>
        <div class="cap-field__control">{select('cb-group', 'Customer Group', ['Acme Power Gen', 'Northwind Compressors'])}</div>
      </div>
      <div class="cap-field cap-field--stacked">
        <label class="cap-field__label" for="cb-shaft" style="color:var(--cap-color-ink);font-weight:700">Shaft Size</label>
        <div class="cap-field__control">{select('cb-shaft', 'Shaft Size', ['1.750', '2.000', '2.250'])}</div>
      </div>
      <fieldset style="display:flex;flex-direction:column;gap:6px">
        <legend class="cap-text-label" style="margin-bottom:6px;font-weight:700">Bore Selection</legend>
        <div class="cap-row" style="gap:12px;flex-wrap:nowrap">
          <label class="cap-check"><input class="cap-radio__input" type="radio" name="cb-end" value="driving" checked> Driving</label>
          <label class="cap-check"><input class="cap-radio__input" type="radio" name="cb-end" value="driven"> Driven</label>
          <button class="cap-btn" type="button" style="min-width:90px">Apply</button>
        </div>
      </fieldset>
    </div>'''
    dims = ro_list([(l, '1.7484') for l in ['Shaft (in)', 'Large Bore (in)', 'Small Bore (in)', 'Taper Rate (in/ft)', 'Hub Length (in)',
                                            'Hub Body O.D.', 'Nut Width (in)', 'Nut Diameter (in)']])
    oring = lambda n: (f'    <h3 class="cap-readonly-title">O’Ring #{n}</h3>\n'
                       + ro_list([('Diameter (in)', ''), ('Width (in)', '0.176'), ('Location', '0.188')]))
    keyway = ('    <div class="cap-subpanel" style="padding:4px 8px;grid-column:1 / -1;justify-self:center;width:230px">\n'
              + ro_list([('Keyway Width (in)', '0.000'), ('Bore/Key Depth (in)', '-1.174'), ('Keyway Radius', '0.000'), ('Number Keys', '0')])
              + '\n    </div>')
    puller = ('    <h3 class="cap-readonly-title">Puller Holes</h3>\n'
              + ro_list([('Thread', '1.903'), ('Diameter B.C', '0.176'), ('Depth', '0.188')]))
    groove = ('    <h3 class="cap-readonly-title cap-readonly-title--brand">Hub Face Groove</h3>\n'
              + ro_list([('Diameter (in)', '2.000'), ('Radius (in)', '0.060')]))
    panel = f'''    <section class="cap-dialog__panel" aria-label="Bore details for the selected customer bore">
      <div style="display:grid;grid-template-columns:180px 1fr;gap:8px 48px;align-items:start">
        <div>
{dims}
        </div>
        <div style="display:grid;grid-template-columns:170px 170px;gap:8px 64px">
          <div>
{oring(1)}
          </div>
          <div>
{oring(2)}
          </div>
{keyway}
          <div>
{puller}
          </div>
          <div>
{groove}
          </div>
        </div>
      </div>
    </section>'''
    return bore('Driving', dialog('cb', 'Customer Defined Bores', top + '\n' + panel,
                                  btn('Cancel') + '\n' + btn('Submit', primary=True)),
                title='Customer Defined Bores · Driving Bore')


# ---------------------------------------------------------------- Hub/Rigid Bore Options
def bore_options():
    oring = f'''    <section class="cap-dialog__panel" aria-label="O-rings">
      <div class="cap-grid-form" style="--cap-label-width:80px">
        <span></span>
        <label class="cap-check"><input class="cap-check__input" type="checkbox" id="bo-o1"> O’Ring #1 Large End</label>
        <label class="cap-check"><input class="cap-check__input" type="checkbox" id="bo-o2"> O’Ring #2 Small End</label>
        <label class="cap-grid-form__label" for="bo-o1-dia">Diameter</label>{num('bo-o1-dia', '0.000')}{num('bo-o2-dia', '0', disabled=True, aria='O’Ring #2 diameter')}
        <label class="cap-grid-form__label" for="bo-o1-width">Width</label>{num('bo-o1-width', '0.000')}{num('bo-o2-width', '0', disabled=True, aria='O’Ring #2 width')}
        <label class="cap-grid-form__label" for="bo-o1-loc">Location</label>{num('bo-o1-loc', '0.000')}{num('bo-o2-loc', '0', disabled=True, aria='O’Ring #2 location')}
      </div>
    </section>'''
    length = f'''    <section class="cap-dialog__panel" style="display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center" aria-labelledby="bo-len-title">
      <h3 class="cap-text-body" id="bo-len-title" style="font-weight:400">Hub/Rigid Bore Length Tolerance</h3>
      <div class="cap-tolerance" style="gap:10px">
        <span class="cap-tolerance__sign" aria-hidden="true" style="font-size:calc(20px - var(--cap-font-step, 0px))">+</span>
        {num('bo-len-plus', '0', aria='Plus tolerance', box='cap-w-short')}
        <span class="cap-tolerance__sign" aria-hidden="true" style="font-size:calc(20px - var(--cap-font-step, 0px))">−</span>
        {num('bo-len-minus', '0', aria='Minus tolerance', box='cap-w-short')}
      </div>
      <p class="cap-text-label-title" style="color:var(--cap-color-brand);text-transform:uppercase;letter-spacing:0.02em">Fit length adjustment for slip torque</p>
      <label class="cap-text-body" for="bo-grooves">Combined length of all non-cap grooves and reliefs (in)</label>
      {num('bo-grooves', '0.000', box='cap-w-short')}
    </section>'''
    face = f'''    <fieldset class="cap-dialog__panel" style="margin:0">
      <legend class="cap-sr-only">Face groove</legend>
      <label class="cap-check" style="margin-bottom:10px"><input class="cap-check__input" type="checkbox" id="bo-face"> Face Groove</label>
      <div class="cap-grid-form" style="--cap-label-width:120px;--cap-cols:1">
        <label class="cap-grid-form__label" for="bo-face-dia">Diameter (in)</label>{num('bo-face-dia', '0.000')}
        <label class="cap-grid-form__label" for="bo-face-rad">Radius (in)</label>{num('bo-face-rad', '0.000')}
      </div>
    </fieldset>'''
    figure = '''    <figure class="cap-dialog__panel" style="margin:0;display:flex;justify-content:center">
      <img src="assets/img/oring-groove-detail.svg" alt="O-ring groove detail: face groove radius, face groove diameter, O-ring location, width and diameter." style="width:100%;max-width:330px;height:auto">
    </figure>'''
    body = f'    <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;align-items:start">\n{oring}\n{length}\n{face}\n{figure}\n    </div>'
    return bore('Driving', dialog('bo', 'Hub/Rigid Bore Options', body, btn('Close', primary=True)),
                title='Hub/Rigid Bore Options · Driving Bore')


# ---------------------------------------------------------------- Metric Shaft
def metric_shaft(full=True):
    zone = select('ms-zone', 'Shaft tolerance zone', ['g', 'h', 'j', 'k', 'm', 'n', 'p'], placeholder='Zone', hidden_label=True)
    grade = select('ms-grade', 'Shaft tolerance grade', ['5', '6', '7'], placeholder='Grade', hidden_label=True)
    rows = f'''      <div class="cap-grid-form" style="--cap-label-width:190px;--cap-cols:3">
        <label class="cap-grid-form__label" for="ms-dia-mm">Shaft Diameter (mm)</label>{num('ms-dia-mm', placeholder='0.000')}{zone}{grade}
        <span></span><span class="cap-col-head">Max.</span><span class="cap-col-head">Min.</span><span></span>
        <label class="cap-grid-form__label" for="ms-tol-max">Tolerance (mm)</label>{num('ms-tol-max', placeholder='0.000')}{num('ms-tol-min', '0', disabled=True, aria='Tolerance minimum (mm)')}<span></span>'''
    if full:
        rows += f'''
        <label class="cap-grid-form__label" for="ms-dia-in">Shaft Diameter (in)</label>{num('ms-dia-in', placeholder='0.0000')}{num('ms-dia-in-min', '0', disabled=True, aria='Shaft diameter minimum (in)')}<span></span>
        <label class="cap-grid-form__label" for="ms-bore-tol">Bore Tolerance (in)</label>{num('ms-bore-tol', placeholder='0.0000')}<span></span><span></span>
        <span class="cap-grid-form__label">Bore Diameter (in)</span><span class="cap-grid-form__value cap-center" style="text-align:center">6.6978</span><span class="cap-grid-form__value" style="text-align:center">—</span><span></span>
        <span class="cap-grid-form__label">Resulting Fit (in)</span><span class="cap-grid-form__value" style="text-align:center">-0.0074</span><span class="cap-grid-form__value" style="text-align:center">-0.0034</span><span class="cap-grid-form__note">Negative is interference</span>
        <span class="cap-grid-form__label">Resulting Interference Rate (in/in)</span><span class="cap-grid-form__value" style="text-align:center">0.0011</span><span class="cap-grid-form__value" style="text-align:center">0.0005</span><span></span>'''
    else:
        rows += '''
        <span class="cap-grid-form__label">Shaft Diameter (in)</span><span class="cap-grid-form__value" style="text-align:center">6.6978</span><span class="cap-grid-form__value" style="text-align:center">—</span><span></span>'''
    rows += '\n      </div>'
    body = f'    <section class="cap-dialog__panel" aria-label="Metric shaft">\n{rows}\n    </section>'
    footer = btn('Cancel') + '\n' + f'      <button class="cap-btn cap-btn--secondary" type="button" style="min-width:90px">Clear</button>' + '\n' + btn('OK', primary=True)
    name = 'Metric Shaft (Driving / Driven / Both Ends Identical)' if full else 'Metric Shaft (Driving)'
    return bore('Driving', dialog('ms', name, body, footer),
                title=f'{"Metric Shaft" if full else "Metric Shaft (Driving)"} · Driving Bore')


# ---------------------------------------------------------------- AGMA Metric message
def agma_metric():
    body = '    <p class="cap-dialog__text" id="am-text">Please enter shaft diameter (mm) in the Metric Shaft form first.</p>'
    return bore('Driving', dialog('am', 'Coupling Automation Program', body, btn('OK', primary=True, href='bore-metric-shaft.html'),
                                  size='xs', alert=True),
                title='Coupling Automation Program · Driving Bore')


def build_popups(root):
    pages = {
        'bore-customer-bores.html': customer_bores(),
        'bore-options.html': bore_options(),
        'bore-metric-shaft.html': metric_shaft(True),
        'bore-metric-shaft-driving.html': metric_shaft(False),
        'bore-agma-metric.html': agma_metric(),
        'bore-save-menu.html': bore('Driving', save_menu=True, title='Save menu · Driving Bore'),
    }
    for name, html in pages.items():
        (root / name).write_text(html)
    print(f'built {len(pages)} Driving Bore popup pages')
