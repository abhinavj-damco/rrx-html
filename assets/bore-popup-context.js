(() => {
  const end = new URLSearchParams(window.location.search).get('end') === 'driven' ? 'driven' : 'driving';
  const label = end === 'driven' ? 'Driven' : 'Driving';
  const mode = new URLSearchParams(location.search).get('mode') === 'modify' ? '&mode=modify' : '';
  const returnPage = `wizard-${end}-bore.html${mode ? '?mode=modify' : ''}`;
  const popupPages = new Set(['bore-customer-bores.html', 'bore-options.html', 'bore-agma-metric.html', 'bore-metric-shaft.html', 'bore-metric-shaft-driving.html', 'bore-save-menu.html']);

  // Carry the originating end through chained dialogs and their return links.
  document.querySelectorAll('a[href]').forEach(link => {
    const href = link.getAttribute('href');
    if (popupPages.has(href.split('?')[0])) {
      link.setAttribute('href', `${href.split('?')[0]}?end=${end}${mode}`);
    } else if (link.closest('dialog') && /^wizard-(driving|driven)-bore\.html$/.test(href)) {
      link.setAttribute('href', returnPage);
    }
  });
  document.querySelectorAll('dialog input[type="radio"][name="cb-end"]').forEach(radio => {
    radio.checked = radio.value === end;
    radio.defaultChecked = radio.checked;
  });

  // The static popup pages include a wizard backdrop; keep its context consistent.
  const heading = document.getElementById('step-title');
  if (heading) heading.textContent = `${label} Bore`;
  const step = document.querySelector('.cap-wizard__step');
  if (step) step.textContent = end === 'driven' ? 'Step 4 of 6' : 'Step 3 of 6';
  document.title = document.title.replace(/Driving Bore|Driven Bore/g, `${label} Bore`);
  const bothEnds = document.getElementById('bore-both');
  if (bothEnds && end === 'driven') bothEnds.closest('label').remove();
  if (end === 'driven') {
    document.querySelectorAll('.cap-wizard__footer a').forEach(link => {
      if (link.textContent.trim() === 'Back') link.setAttribute('href', 'wizard-driving-bore.html');
      if (link.textContent.trim() === 'Next') link.setAttribute('href', 'wizard-shaft-separation.html');
    });
  }
})();
