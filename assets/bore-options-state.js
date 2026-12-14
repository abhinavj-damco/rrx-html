(() => {
  const dialog = document.querySelector('dialog[aria-labelledby="bo-title"]');
  if (!dialog) return;
  const end = new URLSearchParams(location.search).get('end') === 'driven' ? 'driven' : 'driving';
  const storageKey = `cap-bore-options-v1-${end}`;
  const controls = [...dialog.querySelectorAll('input[id]')];
  const groups = {
    'bo-o1': ['bo-o1-dia', 'bo-o1-width', 'bo-o1-loc'],
    'bo-o2': ['bo-o2-dia', 'bo-o2-width', 'bo-o2-loc'],
    'bo-face': ['bo-face-dia', 'bo-face-rad']
  };
  function sync() {
    Object.entries(groups).forEach(([toggle, ids]) => {
      const enabled = document.getElementById(toggle).checked;
      ids.forEach(id => { document.getElementById(id).disabled = !enabled; });
    });
  }
  function save() {
    const values = {};
    controls.forEach(input => {
      window.capRoundNumericInput?.(input);
      values[input.id] = input.type === 'checkbox' ? input.checked : input.value;
    });
    try { sessionStorage.setItem(storageKey, JSON.stringify(values)); } catch (_) {}
  }
  function restore() {
    try {
      const values = JSON.parse(sessionStorage.getItem(storageKey) || '{}');
      controls.forEach(input => {
        if (!Object.hasOwn(values, input.id)) return;
        if (input.type === 'checkbox' && typeof values[input.id] === 'boolean') input.checked = values[input.id];
        else if (input.type !== 'checkbox' && typeof values[input.id] === 'string') input.value = values[input.id];
        window.capRoundNumericInput?.(input);
      });
    } catch (_) {}
    sync();
  }
  dialog.addEventListener('change', () => { sync(); save(); });
  dialog.addEventListener('blur', save, true);
  dialog.addEventListener('click', event => { if (event.target.closest('a[href]')) save(); }, true);
  window.addEventListener('pagehide', save);
  window.addEventListener('pageshow', restore);
  restore();
})();
