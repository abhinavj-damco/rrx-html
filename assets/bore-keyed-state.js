(() => {
  const keyed = document.getElementById('bore-keyed');
  if (!keyed) return;
  const wizard = keyed.closest('.cap-wizard');
  const page = location.pathname.split('/').pop();
  const end = page === 'wizard-driven-bore.html' ||
    (page !== 'wizard-driving-bore.html' && new URLSearchParams(location.search).get('end') === 'driven') ? 'driven' : 'driving';
  const storageKey = `cap-bore-settings-v1-${end}`;
  const controls = [...wizard.querySelectorAll('input, select, textarea')].filter(el => !el.closest('dialog'));
  const keyFor = el => el.id || (el.type === 'radio' ? `${el.name}:${el.value}` : el.getAttribute('aria-label'));
  const fields = keyed.closest('.cap-subpanel').querySelectorAll('[data-keyed-field]');
  const sync = () => fields.forEach(field => { field.disabled = !keyed.checked; });
  function restore() {
    try {
      const saved = JSON.parse(sessionStorage.getItem(storageKey) || '{}');
      controls.forEach(el => {
        const key = keyFor(el);
        if (!key || !Object.hasOwn(saved, key)) return;
        if (el.type === 'checkbox' || el.type === 'radio') {
          if (typeof saved[key] === 'boolean') el.checked = saved[key];
        } else if (typeof saved[key] === 'string') el.value = saved[key];
      });
    } catch (_) {}
    controls.forEach(el => window.capRoundNumericInput?.(el));
    sync();
  }
  function save() {
    controls.forEach(el => window.capRoundNumericInput?.(el));
    const saved = {};
    controls.forEach(el => {
      const key = keyFor(el);
      if (key) saved[key] = el.type === 'checkbox' || el.type === 'radio' ? el.checked : el.value;
    });
    try { sessionStorage.setItem(storageKey, JSON.stringify(saved)); } catch (_) {}
  }
  keyed.addEventListener('change', sync);
  wizard.addEventListener('blur', save, true);
  wizard.addEventListener('change', save);
  // Save programmatically updated values too before navigating to a popup.
  document.addEventListener('click', event => { if (event.target.closest('a[href]')) save(); }, true);
  window.addEventListener('pagehide', save);
  window.addEventListener('pageshow', restore);
  keyed.form?.addEventListener('reset', () => setTimeout(() => { sync(); save(); }, 0));
  restore();
})();
