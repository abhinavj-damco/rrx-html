(() => {
  const notes = Array.from({ length: 14 }, () => ['', '', '', '']);
  notes[0] = ['KOP-FLEX DISC COUPLINGS ARE PROVIDED AS FACTORY ASSEMBLED UNITS.', '%%uWARNING:%%u DO NOT TIGHTEN OR LOOSEN DISC PACK BOLTS AND NUTS.', '', ''];
  notes[1] = ['COUPLING IS DESIGNED IN ACCORDANCE WITH API 671, WITH', 'STANDARD EXCEPTIONS PER KOP-FLEX FORM #16-1001.', '', ''];
  notes[2] = ['COUPLING TO BE DYNAMICALLY BALANCED PER API 671.', '(COMPONENT BALANCE AND ASSEMBLY CHECK)', '', ''];
  notes[3] = ['INDICATES EFFECTIVE CENTER OF GRAVITY OF HALF COUPLING.', '', '', ''];
  // Demonstration content for checking the scrollable notes preview.
  notes[4] = ["SAMPLE NOTE 5 — THERMAL GROWTH", "Demonstration text for reviewing the GA Drawing Notes layout.", "This sample can be edited using the numbered note button.", "Layout preview only; no engineering specification is provided."];
  notes[5] = ["SAMPLE NOTE 6 — FIELD BALANCE", "Demonstration text for reviewing the GA Drawing Notes layout.", "This sample can be edited using the numbered note button.", "Layout preview only; no engineering specification is provided."];
  notes[6] = ["SAMPLE NOTE 7 — CUSTOMER BORE SPECIFICATION", "Demonstration text for reviewing the GA Drawing Notes layout.", "This sample can be edited using the numbered note button.", "Layout preview only; no engineering specification is provided."];
  notes[7] = ["SAMPLE NOTE 8 — CUSTOMER DESIGN SPECIFICATION", "Demonstration text for reviewing the GA Drawing Notes layout.", "This sample can be edited using the numbered note button.", "Layout preview only; no engineering specification is provided."];
  notes[8] = ["SAMPLE NOTE 9 — ANTI-WINDAGE DISC", "Demonstration text for reviewing the GA Drawing Notes layout.", "This sample can be edited using the numbered note button.", "Layout preview only; no engineering specification is provided."];
  notes[9] = ["SAMPLE NOTE 10 — BENDING MOMENT", "Demonstration text for reviewing the GA Drawing Notes layout.", "This sample can be edited using the numbered note button.", "Layout preview only; no engineering specification is provided."];
  notes[10] = ["SAMPLE NOTE 11 — CORROSION PROTECTION", "Demonstration text for reviewing the GA Drawing Notes layout.", "This sample can be edited using the numbered note button.", "Layout preview only; no engineering specification is provided."];
  notes[11] = ["SAMPLE NOTE 12 — CUSTOM NOTE A", "Demonstration text for reviewing the GA Drawing Notes layout.", "This sample can be edited using the numbered note button.", "Layout preview only; no engineering specification is provided."];
  notes[12] = ["SAMPLE NOTE 13 — CUSTOM NOTE B", "Demonstration text for reviewing the GA Drawing Notes layout.", "This sample can be edited using the numbered note button.", "Layout preview only; no engineering specification is provided."];
  notes[13] = ["SAMPLE NOTE 14 — CUSTOM NOTE C", "Demonstration text for reviewing the GA Drawing Notes layout.", "This sample can be edited using the numbered note button.", "Layout preview only; no engineering specification is provided."];
  const editor = document.getElementById('ga-note-editor');
  const viewer = document.getElementById('ga-notes-viewer');
  const fields = [...editor.querySelectorAll('input')];
  const checkboxes = [...document.querySelectorAll('input[id^="ga-note-"]')];
  let active = 0;
  document.querySelectorAll('.cap-btn--index').forEach((button, i) => {
    button.setAttribute('aria-haspopup', 'dialog');
    button.setAttribute('aria-controls', editor.id);
    button.addEventListener('click', () => {
      active = i;
      document.getElementById('ga-edit-description').textContent = `Note ${i + 1}: ${checkboxes[i].parentElement.textContent.trim()}`;
      fields.forEach((field, line) => {
        field.value = notes[i][line] || '';
        field.readOnly = document.getElementById('ga-lock').checked;
      });
      editor.showModal();
      fields[0].focus();
    });
  });
  document.getElementById('ga-note-save').addEventListener('click', () => {
    if (!document.getElementById('ga-lock').checked) notes[active] = fields.map(field => field.value);
    editor.close();
  });
  document.getElementById('ga-view-notes').addEventListener('click', () => {
    const selected = checkboxes.flatMap((checkbox, i) => {
      if (!checkbox.checked) return [];
      const text = notes[i].join('\n').trim();
      return [text || `${checkbox.parentElement.textContent.trim()}: No note text entered.`];
    });
    document.getElementById('ga-notes-content').textContent = selected.join('\n\n') || 'No notes selected.';
    viewer.showModal();
  });
  document.querySelectorAll('[data-ga-close]').forEach(button => button.addEventListener('click', () => button.closest('dialog').close()));
})();
