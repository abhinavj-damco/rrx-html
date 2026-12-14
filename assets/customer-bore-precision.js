/* The CAP display precision is identical for either end and every action. */
(() => {
  const dialog = document.querySelector('dialog[aria-labelledby="cb-title"]');
  if (!dialog) return;
  const precision = {
    'Shaft (in)': 4, 'Large Bore (in)': 4, 'Small Bore (in)': 4,
    'Taper Rate (in/ft)': 3, 'Hub Length (in)': 3, 'Hub Body O.D.': 2,
    'Nut Width (in)': 3, 'Nut Diameter (in)': 3, 'Diameter (in)': 3,
    'Width (in)': 3, 'Location': 3, 'Keyway Width (in)': 3,
    'Bore/Key Depth (in)': 3, 'Keyway Radius': 3, 'Number Keys': 0,
    'Diameter B.C': 3, 'Depth': 3, 'Radius (in)': 3
  };
  function format() {
    dialog.querySelectorAll('.cap-readonly').forEach(row => {
      const digits = precision[row.querySelector('dt')?.textContent.trim()];
      const value = row.querySelector('dd');
      if (digits === undefined || !value) return;
      const input = document.createElement('input');
      input.dataset.precision = digits;
      input.value = value.textContent.trim();
      window.capRoundNumericInput(input);
      value.textContent = input.value;
    });
  }
  dialog.addEventListener('change', format);
  dialog.addEventListener('click', event => {
    if (event.target.closest('button, a')) format();
  }, true);
  window.addEventListener('pageshow', format);
  format();
})();
