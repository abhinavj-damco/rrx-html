(() => {
  const toggle = document.getElementById('hr-puller');
  const controls = ['hr-fine', 'hr-threads', 'hr-ph-dia', 'hr-ph-num'].map(id => document.getElementById(id));
  const dialog = document.getElementById('hr-puller-dialog');
  function sync() {
    controls.forEach(control => { control.disabled = !toggle.checked; });
  }
  toggle.addEventListener('change', sync);
  window.addEventListener('pageshow', sync);
  document.getElementById('hr-puller-info').addEventListener('click', () => {
    dialog.showModal();
  });
  sync();
})();
