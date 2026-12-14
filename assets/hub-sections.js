(() => {
  const count = document.getElementById('hs-sections');
  function sync() {
    const number = Math.max(1, Math.min(6, Math.trunc(Number(count.value) || 1)));
    for (let i = 1; i <= 6; i++) {
      document.getElementById(`hs-sec${i}`).style.removeProperty('color');
      document.getElementById(`hs-sec${i}`).classList.toggle('is-disabled', i > number);
      document.querySelectorAll(`input[aria-labelledby^="hs-sec${i} "]`).forEach(input => { input.disabled = i > number; });
    }
  }
  count.addEventListener('input', sync);
  count.addEventListener('change', () => {
    count.value = Math.max(1, Math.min(6, Math.trunc(Number(count.value) || 1)));
    sync();
  });
  window.addEventListener('pageshow', sync);
  sync();
})();
