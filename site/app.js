(() => {
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.getElementById('primary-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const expanded = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!expanded));
      nav.classList.toggle('open', !expanded);
    });
  }

  const filterButtons = document.querySelectorAll('.filter-btn');
  const rows = document.querySelectorAll('tbody tr[data-tags]');
  const statusEl = document.getElementById('filter-status');

  if (filterButtons.length && rows.length) {
    filterButtons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const filter = btn.getAttribute('data-filter') || 'all';
        filterButtons.forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
        let visibleCount = 0;
        rows.forEach((row) => {
          const tags = (row.getAttribute('data-tags') || '').split(',');
          const show = filter === 'all' || tags.includes(filter);
          row.classList.toggle('is-hidden', !show);
          if (show) visibleCount += 1;
        });
        if (statusEl) {
          statusEl.textContent = `Showing ${visibleCount} of ${rows.length} properties.`;
        }
      });
    });
  }
})();
