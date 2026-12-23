// Bind to a form with a submit button and a persistent [role=status] region.
// persist(FormData, AbortSignal) must reject unsuccessful responses, including HTTP errors.
export function bindDraftSave(form, persist) {
  const button = form.querySelector('button[type="submit"]');
  const status = form.querySelector('[role="status"]');
  const initial = button.textContent;
  let revision = 0;
  let pending = null;

  function edit() {
    revision++;
    if (!pending) {
      status.textContent = 'Perubahan belum disimpan.';
      button.textContent = initial;
    }
  }

  async function submit(event) {
    event.preventDefault();
    if (pending) return;
    const snapshot = revision;
    const request = new AbortController();
    pending = request;
    button.setAttribute('aria-disabled', 'true');
    status.textContent = 'Menyimpan…';
    try {
      await persist(new FormData(form), request.signal);
      if (request.signal.aborted) return;
      status.textContent = snapshot === revision
        ? 'Tersimpan.'
        : 'Versi sebelumnya tersimpan. Perubahan terbaru belum disimpan.';
      button.textContent = initial;
    } catch {
      if (request.signal.aborted) return;
      status.textContent = 'Gagal menyimpan. Draf Anda masih ada.';
      button.textContent = 'Coba lagi';
    } finally {
      if (pending === request) {
        pending = null;
        button.removeAttribute('aria-disabled');
      }
    }
  }

  form.addEventListener('input', edit);
  form.addEventListener('submit', submit);
  return () => {
    form.removeEventListener('input', edit);
    form.removeEventListener('submit', submit);
    pending?.abort();
    pending = null;
    button.removeAttribute('aria-disabled');
    button.textContent = initial;
    status.textContent = '';
  };
}
