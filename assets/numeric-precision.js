(() => {
  function normalize(input) {
    if (!(input instanceof HTMLInputElement) || !input.matches('[data-precision]')) return;
    const match = input.value.trim().match(/^([+-]?)(\d*)(?:\.(\d*))?$/);
    if (!match || !(match[2] || match[3])) return;
    const precision = Number(input.dataset.precision);
    const fraction = match[3] || '';
    let digits = BigInt((match[2] || '0') + fraction.padEnd(precision, '0').slice(0, precision));
    if (Number(fraction[precision] || 0) >= 5) digits += 1n;
    if (digits === 0n && input.hasAttribute('data-zero-plain')) { input.value = '0'; return; }
    const text = digits.toString().padStart(precision + 1, '0');
    input.value = (match[1] === '-' && digits !== 0n ? '-' : '') +
      (precision ? text.slice(0, -precision) + '.' + text.slice(-precision) : text);
  }
  window.capRoundNumericInput = normalize;
  document.addEventListener('change', event => normalize(event.target), true);
  document.addEventListener('blur', event => normalize(event.target), true);
  document.addEventListener('click', event => {
    if (event.target.closest('a, button')) document.querySelectorAll('input[data-precision]').forEach(normalize);
  }, true);
})();
