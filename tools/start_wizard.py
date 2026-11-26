"""Start HP Wizard popup (Figma, RRX Mockup › Main Flow › "Save Search - popup" ×3,
titled "Select Coupling Type & Brand"): one page, start-wizard.html, over the dashboard.

The three Figma states (nothing chosen / Disc Coupling / Diaphragm Coupling) are one
page here: the cards are native radios and :has() shows the matching brand set and
enables Submit, so it works without script. In the app, the same markup can be driven
by script (toggle `hidden` on the brand sets and `disabled` on Submit).
"""
from build_pages import ICON

IMG = 'assets/img/coupling/'
TYPES = [('disc', 'Disc Coupling', 'disc-kop-flex.png'),
         ('diaphragm', 'Diaphragm Coupling', 'diaphragm-kop-flex.png')]
BRANDS = {
    'disc': [('kop-flex', 'Kop-Flex', 'disc-kop-flex.png'),
             ('bibby-turboflex', 'Bibby Turboflex', 'disc-bibby-turboflex.png'),
             ('euroflex', 'Euroflex', 'disc-euroflex.png')],
    'diaphragm': [('kop-flex', 'Kop-Flex', 'diaphragm-kop-flex.png'),
                  ('ameridrives', 'Ameridrives', 'diaphragm-ameridrives.png')],
}
CLOSE = 'dashboard.html'
START = 'wizard-operating-conditions.html'

# Page logic that a script would normally do: show the brands for the chosen type,
# show the unit step once a type is chosen, and enable Submit once a brand is chosen.
STYLE = '''  <style>
    .sw-brands, .sw-unit { display: none; }
    #sw:has(#sw-type-disc:checked) .sw-brands--disc,
    #sw:has(#sw-type-diaphragm:checked) .sw-brands--diaphragm,
    #sw:has([name="sw-type"]:checked) .sw-unit { display: block; }
    #sw:not(:has(#sw-type-disc:checked [name="sw-disc-brand"]:checked)) .sw-submit { }
    #sw:not(:has(#sw-type-disc:checked)):not(:has(#sw-type-diaphragm:checked)) .sw-submit,
    #sw:has(#sw-type-disc:checked):not(:has([name="sw-disc-brand"]:checked)) .sw-submit,
    #sw:has(#sw-type-diaphragm:checked):not(:has([name="sw-diaphragm-brand"]:checked)) .sw-submit {
      border-color: var(--cap-color-line); background: var(--cap-color-line); color: var(--cap-color-ink-disabled); pointer-events: none;
    }
  </style>
'''


def card(name, value, id_, media, inner, alt=''):
    return (f'        <label class="cap-choice-card">\n'
            f'          <input class="cap-choice-card__input" type="radio" name="{name}" value="{value}" id="{id_}">\n'
            f'          <span class="cap-choice-card__media"><img src="{IMG}{media}" alt="{alt}" loading="lazy"></span>\n'
            f'{inner}\n'
            f'        </label>')


def popup() -> str:
    types = '\n'.join(card('sw-type', v, f'sw-type-{v}', img, f'          <span class="cap-choice-card__title">{t}</span>')
                      for v, t, img in TYPES)
    brand_sets = []
    for t, brands in BRANDS.items():
        label = 'Disc' if t == 'disc' else 'Diaphragm'
        cards = '\n'.join(card(f'sw-{t}-brand', b, f'sw-{t}-{b}', img,
                               f'          <img class="cap-choice-card__logo" src="{IMG}logo-{b}.png" alt="{name}">\n'
                               f'          <span class="cap-choice-card__text">{label} couplings</span>')
                          for b, name, img in brands)
        brand_sets.append(f'''    <fieldset class="sw-brands sw-brands--{t}">
      <legend class="cap-step-head"><span class="cap-step-head__num" aria-hidden="true">2</span> Select {label} Coupling Brand</legend>
      <div class="cap-choice-cards">
{cards}
      </div>
    </fieldset>''')
    brands = '\n'.join(brand_sets)
    return f'''
<div class="cap-overlay">
<dialog class="cap-dialog cap-dialog--inline cap-dialog--light" id="sw" style="width:800px" open aria-modal="true" aria-labelledby="sw-title" aria-describedby="sw-sub">
  <header class="cap-dialog__header">
    <div>
      <h2 class="cap-dialog__title" id="sw-title">Select Coupling Type &amp; Brand</h2>
      <p class="cap-dialog__subtitle" id="sw-sub">Select the coupling type, then choose a brand to start the wizard.</p>
    </div>
    <a class="cap-icon-btn" href="{CLOSE}" aria-label="Close" style="width:32px;height:32px">{ICON['close']}</a>
  </header>
  <div class="cap-dialog__body" style="max-height:calc(100vh - 160px)">
    <fieldset>
      <legend class="cap-step-head"><span class="cap-step-head__num" aria-hidden="true">1</span> Select Coupling Type</legend>
      <div class="cap-choice-cards">
{types}
      </div>
    </fieldset>
{brands}
    <fieldset class="sw-unit">
      <legend class="cap-step-head"><span class="cap-step-head__num" aria-hidden="true">3</span> Select Unit</legend>
      <div class="cap-segmented">
        <label><input type="radio" name="sw-unit" value="inch" checked><span>Inch</span></label>
        <label><input type="radio" name="sw-unit" value="metric"><span>Metric</span></label>
      </div>
    </fieldset>
  </div>
  <footer class="cap-dialog__footer">
    <div class="cap-dialog__footer-end">
      <a class="cap-btn cap-btn--secondary" href="{CLOSE}" style="min-width:90px">Cancel</a>
      <a class="cap-btn sw-submit" href="{START}" style="min-width:90px">Submit</a>
    </div>
  </footer>
</dialog>
</div>'''
