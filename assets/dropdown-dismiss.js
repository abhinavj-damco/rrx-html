/* Dismiss menus without requiring an item selection. */
(() => {
  const menus = () => [...document.querySelectorAll('details.cap-dropdown[open]')];
  document.addEventListener('pointerdown', event => {
    menus().forEach(menu => { if (!menu.contains(event.target)) menu.open = false; });
  });
  document.addEventListener('click', event => {
    const item = event.target.closest('.cap-menu__item');
    if (item && !item.disabled && item.getAttribute('aria-disabled') !== 'true') {
      const menu = item.closest('details.cap-dropdown');
      if (menu) menu.open = false;
    }
  });
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    const open = menus();
    const focused = open.find(menu => menu.contains(document.activeElement));
    open.forEach(menu => { menu.open = false; });
    if (focused) focused.querySelector('summary')?.focus();
  });
  document.addEventListener('focusin', event => {
    menus().forEach(menu => { if (!menu.contains(event.target)) menu.open = false; });
  });
})();
