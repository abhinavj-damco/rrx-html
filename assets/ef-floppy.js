(() => {
  const input = document.getElementById('ef-file');
  const status = document.getElementById('ef-status');
  const importButton = document.getElementById('ef-import');
  document.getElementById('ef-browse').addEventListener('click', () => input.click());
  input.addEventListener('change', () => {
    document.getElementById('ef-file-name').value = input.files[0]?.name || '';
    importButton.disabled = !input.files.length;
  });
  importButton.addEventListener('click', async () => {
    const file = input.files[0]; if (!file) return;
    if (file.size > 2 * 1024 * 1024) { status.textContent = 'Choose an input file smaller than 2 MB.'; return; }
    importButton.disabled = true;
    try {
      const lines = (await file.text()).split(/\r?\n/);
      const fragment = document.createDocumentFragment();
      lines.forEach((line, i) => {
        const row = document.createElement('tr');
        const number = document.createElement('td'); number.textContent = i + 1;
        const content = document.createElement('td'); content.textContent = line;
        row.append(number, content); fragment.append(row);
      });
      document.getElementById('ef-data').replaceChildren(fragment);
      status.textContent = `${lines.length} lines imported for preview. Calculated values require the EF engineering integration.`;
    } catch (_) { status.textContent = 'The selected file could not be read. Please choose it again.'; }
    finally { importButton.disabled = false; }
  });
  document.getElementById('ef-help').addEventListener('click', () => document.getElementById('ef-help-dialog').showModal());
})();
