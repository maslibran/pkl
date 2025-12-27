// static/js/static.js
document.addEventListener('DOMContentLoaded', () => {
    initTeacherPanel();  // structure page
    initProgramPanel();  // program page
  });
  
  // ---- STRUCTURE / TEACHERS ----
  function initTeacherPanel() {
    const list = document.getElementById('teacherList');
    if (!list) return; // not on that page
  
    const nameEl  = document.getElementById('teacherName');
    const textEl  = document.getElementById('teacherText');
    const photoEl = document.getElementById('teacherPhoto');
  
    // Inner function = scoped to this init (won't clash)
    const updateTeacher = (btn, pushUrl = true) => {
      list.querySelectorAll('button.list-group-item').forEach(el => {
        el.classList.remove('active'); el.setAttribute('aria-selected', 'false');
      });
      btn.classList.add('active'); btn.setAttribute('aria-selected', 'true');
  
      const id    = btn.dataset.id;
      const name  = btn.dataset.name || 'Profil Guru';
      const pos   = btn.dataset.position || '';
      const photo = btn.dataset.photo || '';
  
      if (nameEl) nameEl.textContent = name;
      if (textEl) textEl.textContent = pos;
      if (photoEl) {
        if (photo) { photoEl.src = photo; photoEl.alt = name; }
        else { photoEl.src = 'https://via.placeholder.com/400x533?text=NO+IMAGE'; photoEl.alt = 'Tidak ada foto'; }
      }
  
      if (pushUrl && id && history.pushState) {
        const url = new URL(location); url.searchParams.set('guru', id);
        history.pushState({ guru: id }, '', url);
      }
    };
  
    list.addEventListener('click', e => {
      const btn = e.target.closest('button.list-group-item'); if (!btn) return;
      e.preventDefault(); updateTeacher(btn, true);
    });
  
    // Sync from ?guru= on first load
    const wanted = new URLSearchParams(location.search).get('guru');
    if (wanted) {
      const match = list.querySelector(`button.list-group-item[data-id="${wanted}"]`);
      if (match) updateTeacher(match, false);
    }
  
    // Back/forward support
    addEventListener('popstate', () => {
      const id = new URLSearchParams(location.search).get('guru');
      const btn = id
        ? list.querySelector(`button.list-group-item[data-id="${id}"]`)
        : list.querySelector('button.list-group-item');
      if (btn) updateTeacher(btn, false);
    });
  }
  
  // ---- PROGRAMS ----
  function initProgramPanel() {
    const list = document.getElementById('programList');
  if (!list) return; // Not on the programs page.

  const titleEl = document.getElementById('programTitle');
  const descEl  = document.getElementById('programDescription');
  const schedEl = document.getElementById('programSchedule');

  function updateProgram(btn, pushUrl = true) {
    if (!btn) return;

    // Active state
    list.querySelectorAll('button.list-group-item').forEach(el => {
      el.classList.remove('active');
      el.setAttribute('aria-selected', 'false');
    });
    btn.classList.add('active');
    btn.setAttribute('aria-selected', 'true');

    // Update detail
    const key   = btn.dataset.key || '';
    const title = btn.dataset.title || 'Program';
    const desc  = btn.dataset.description || '';
    const sched = btn.dataset.schedule || '';

    if (titleEl) titleEl.textContent = title;
    if (descEl)  descEl.textContent  = desc;   // pre-line CSS preserves line breaks
    if (schedEl) schedEl.textContent = sched;

    // Update URL (deep-link) without reload
    if (pushUrl && key && window.history && window.history.pushState) {
      const url = new URL(window.location);
      url.searchParams.set('program', key);
      window.history.pushState({ program: key }, '', url);
    }
  }

  // Click delegation
  list.addEventListener('click', function (e) {
    const btn = e.target.closest('button.list-group-item');
    if (!btn || !list.contains(btn)) return;
    e.preventDefault();
    updateProgram(btn, true);
  });

  // First load: sync from ?program=
  const params = new URLSearchParams(window.location.search);
  const wanted = params.get('program');
  if (wanted) {
    const match = list.querySelector(`button.list-group-item[data-key="${wanted}"]`);
    if (match) updateProgram(match, false);
  }

  // Back/forward support
  window.addEventListener('popstate', function () {
    const params = new URLSearchParams(window.location.search);
    const key = params.get('program');
    const btn = key
      ? list.querySelector(`button.list-group-item[data-key="${key}"]`)
      : list.querySelector('button.list-group-item'); // fallback
    if (btn) updateProgram(btn, false);
    });
  }
  