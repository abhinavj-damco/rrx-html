(() => {
  const panel = document.querySelector('.cap-wizard');
  const fields = [...panel.querySelectorAll('.cap-wizard__body input, .cap-wizard__body select, .cap-wizard__body textarea')];
  const key = (field, i) => field.id || `${field.name || 'field'}-${i}`;
  const read = () => Object.fromEntries(fields.map((field, i) => [key(field, i), field.type === 'checkbox' || field.type === 'radio' ? field.checked : field.value]));
  const defaults = read();
  let filename = 'hub-stress.json';
  function apply(data) {
    fields.forEach((field, i) => {
      const value = data[key(field, i)];
      if (field.type === 'checkbox' || field.type === 'radio') field.checked = value;
      else field.value = value;
    });
    document.getElementById('hs-sections').dispatchEvent(new Event('change'));
  }
  function save(as) {
    let name = filename;
    if (as) {
      name = window.prompt('Save hub stress data as:', filename);
      if (!name || !name.trim()) return;
      name = name.trim().replace(/[\\/:*?"<>|]/g, '-');
      if (!name.endsWith('.json')) name += '.json';
    }
    const url = URL.createObjectURL(new Blob([JSON.stringify({format:'cap-hub-stress',version:1,fields:read()},null,2)], {type:'application/json'}));
    const link = document.createElement('a'); link.href = url; link.download = name; link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    filename = name;
  }
  const input = document.getElementById('bs-open-file');
  input.addEventListener('change', async () => {
    const file = input.files[0]; if (!file) return;
    try {
      const data = JSON.parse(await file.text());
      if (data.format !== 'cap-hub-stress' || data.version !== 1 || !data.fields) throw Error();
      for (const field of fields.filter(field => /^hs-section-[456]-/.test(field.id))) {
        if (!(field.id in data.fields)) data.fields[field.id] = defaults[field.id];
      }
      if (!fields.every((field, i) => typeof data.fields[key(field, i)] === typeof defaults[key(field, i)] && (field.tagName !== 'SELECT' || [...field.options].some(option => option.value === data.fields[key(field, i)])))) throw Error();
      apply(data.fields); filename = file.name;
    } catch (_) { window.alert('Please choose a Hub Stress JSON file saved from this screen.'); }
    input.value = '';
  });
  panel.querySelectorAll('[data-bs-action]').forEach(button => button.addEventListener('click', () => {
    switch (button.dataset.bsAction) {
      case 'new':
        if (JSON.stringify(read()) !== JSON.stringify(defaults) && !window.confirm('Start a new calculation and clear the current entries?')) return;
        apply(defaults); filename = 'hub-stress.json'; break;
      case 'open': input.click(); break;
      case 'save': save(false); break;
      case 'save-as': save(true); break;
      case 'print': window.print(); break;
    }
  }));
})();
