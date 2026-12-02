(() => {
  const fields = [
    ['account', 'Customer Account No.', false], ['customer', 'Customer Name', true],
    ['location', 'Location', true], ['project', 'Project Name', false],
    ['order', 'Order Number', false], ['reference', 'Reference Number', false],
    ['cp', "Kop-Flex’s CP No.", false], ['quote', 'Quote Number', true],
    ['quantity', 'Order Quantity', true], ['driving', 'Driving Equipment', false],
    ['driven', 'Driven Equipment', false], ['drawing', 'Assembly Dwg No.', false],
    ['attention', 'Attention To', false], ['generator', 'Quote Generator', false]
  ];
  const storageKey = 'cap-project-information';
  let saved = {};
  try { saved = JSON.parse(sessionStorage.getItem(storageKey) || '{}'); } catch (_) {}
  const sidebarFields = { 'Customer Name': 'customer', 'Project Name': 'project', 'Customer Order No.': 'order', 'Reference Number': 'reference', 'CP Number': 'cp', 'Quote Number': 'quote', 'Order Quantity': 'quantity', 'Driving Equipment': 'driving', 'Driven Equipment': 'driven', 'Assembly Dwg. No.': 'drawing' };
  function updateSidebar() {
    document.querySelectorAll('.cap-project__row').forEach(row => {
      const key = sidebarFields[row.querySelector('dt')?.textContent.trim()];
      if (key && Object.hasOwn(saved, key)) row.querySelector('dd').textContent = saved[key];
    });
  }
  updateSidebar();
  document.querySelectorAll('.cap-rail a[data-project-link]').forEach(link => {
    if (!location.pathname.endsWith('/mod-project.html')) {
      link.href = 'mod-project.html?return=' + encodeURIComponent(location.pathname.split('/').pop() + location.search);
    }
  });
  const main = document.querySelector('[data-project-screen]');
  if (!main) return;
  const requestedReturn = new URLSearchParams(location.search).get('return') || '';
  const returnPage = /^[a-z0-9-]+\.html(?:\?[^#]*)?$/.test(requestedReturn) && !requestedReturn.startsWith('mod-project.html') ? requestedReturn : 'design-ready.html';
  const dialog = document.createElement('section');
  dialog.className = 'cap-wizard project-information-screen';
  dialog.id = 'project-information-screen';
  dialog.setAttribute('aria-labelledby', 'project-information-title');
  dialog.innerHTML = `<form id="project-information-form">
    <header class="cap-wizard__header"><h2 class="cap-wizard__title" id="project-information-title">Project Information</h2></header>
    <div class="cap-wizard__body"><div class="cap-dialog__panel project-information-fields">
    ${fields.map(([key, label, required]) => `<div class="cap-field" style="--cap-label-width:175px"><label class="cap-field__label" for="project-${key}">${required ? '<span class="cap-field__req" aria-hidden="true">*</span>' : ''}${label}</label><div class="cap-field__control"><div class="cap-control"><input class="cap-control__input" style="text-align:left" id="project-${key}" name="${key}" ${required ? 'required' : ''} ${key === 'quantity' ? 'type="number" min="1" step="1"' : 'type="text"'} ${key === 'attention' ? 'aria-describedby="project-attention-hint"' : ''}></div>${key === 'attention' ? '<span class="cap-text-caption cap-muted" id="project-attention-hint">E.g. Smith, John</span>' : ''}</div></div>`).join('')}
    </div></div>
    <footer class="cap-wizard__footer"><div class="cap-wizard__footer-end"><button class="cap-btn cap-btn--secondary" type="button" data-project-cancel>Cancel</button><button class="cap-btn" type="submit">OK</button></div></footer>
  </form>`;
  main.replaceChildren(dialog);
  const form = dialog.querySelector('form');
  function open() {
    fields.forEach(([key]) => { form.elements.namedItem(key).value = typeof saved[key] === 'string' ? saved[key] : ''; });

  }
  function close() { location.href = returnPage; }
  dialog.querySelectorAll('[data-project-cancel]').forEach(button => button.addEventListener('click', close));
  form.addEventListener('submit', event => {
    event.preventDefault();
    saved = Object.fromEntries(new FormData(form));
    try { sessionStorage.setItem(storageKey, JSON.stringify(saved)); } catch (_) {}
    updateSidebar();
    close();
  });
  open();
})();
