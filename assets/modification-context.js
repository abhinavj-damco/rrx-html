(() => {
  if (new URLSearchParams(location.search).get('mode') !== 'modify') return;
  const page = location.pathname.split('/').pop();
  const isSize = page === 'wizard-size-selection.html';
  const isDBSE = page === 'wizard-shaft-separation.html';
  const isBore = /wizard-(driving|driven)-bore\.html/.test(page);
  if (!isSize && !isDBSE && !isBore) return;
  const title = isSize ? 'Size Information' : isDBSE ? 'DBSE Modifications' : 'Bore Options';
  document.getElementById('step-title').textContent = title;
  document.title = `${title} · HP Wizard`;
  document.querySelector('.cap-wizard__step')?.remove();
  const footer = document.querySelector('.cap-wizard__footer');
  footer.replaceChildren();
  if (isDBSE) {
    const implement = document.createElement('button');
    implement.type = 'button';
    implement.className = 'cap-btn cap-btn--secondary';
    implement.textContent = 'Implement New DBSE';
    implement.disabled = true;
    const inputs = [...document.querySelectorAll('.cap-wizard__body input')];
    const original = inputs.map(input => input.value);
    inputs.forEach(input => input.addEventListener('input', () => {
      implement.disabled = !inputs.some((field, i) => field.value !== original[i]);
    }));
    implement.addEventListener('click', () => {
      inputs.forEach((input, i) => { original[i] = input.value; input.defaultValue = input.value; });
      implement.disabled = true;
    });
    footer.append(implement);
  }
  if (isBore) {
    const end = page.includes('-driven-') ? 'driven' : 'driving';
    const nav = document.createElement('nav');
    nav.className = 'cap-row';
    nav.setAttribute('aria-label', 'Bore selection');
    ['driving', 'driven'].forEach(value => {
      const link = document.createElement('a');
      link.className = 'cap-check';
      link.href = `wizard-${value}-bore.html?mode=modify`;
      const radio = document.createElement('span');
      radio.className = 'cap-radio__input' + (value === end ? ' is-checked' : '');
      radio.setAttribute('aria-hidden', 'true');
      link.append(radio, value === 'driving' ? ' Driving' : ' Driven');
      if (value === end) link.setAttribute('aria-current', 'page');
      nav.append(link);
    });
    footer.append(nav);
    document.getElementById('bore-both')?.closest('label').remove();
    document.querySelectorAll('a[aria-haspopup="dialog"]').forEach(link => {
      const url = new URL(link.href);
      url.searchParams.set('mode', 'modify');
      link.href = url.href;
    });
  }
  const actions = document.createElement('div');
  actions.className = 'cap-wizard__footer-end';
  (isSize ? ['OK'] : ['Cancel', 'OK']).forEach(label => {
    const link = document.createElement('a');
    link.className = 'cap-btn' + (label === 'Cancel' ? ' cap-btn--secondary' : '');
    link.href = 'design-ready.html';
    link.textContent = label;
    actions.append(link);
  });
  footer.append(actions);
})();
