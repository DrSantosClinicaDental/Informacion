/* Clínica Dental Dr. Santos — comportamiento del sitio (sin librerías) */
{
  const TZ = 'America/Ciudad_Juarez';
  const EN = document.documentElement.lang === 'en';
  // Horario: 0 = domingo … 6 = sábado. [abre, cierra] en horas.
  const HOURS = {0: [10, 17], 1: [8, 19], 2: [8, 19], 3: [8, 19], 4: [8, 19], 5: [8, 19], 6: [8, 19]};
  // Días cerrados extraordinarios (AAAA-MM-DD, hora de Juárez).
  const CLOSED = ['2026-12-24', '2026-12-25', '2026-12-26', '2026-12-27', '2026-12-28', '2026-12-29', '2026-12-30', '2026-12-31', '2027-01-01', '2027-01-02'];

  const parts = (d) => Object.fromEntries(new Intl.DateTimeFormat('en-CA', {timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23', weekday: 'short'}).formatToParts(d).map(p => [p.type, p.value]));
  const now = new Date();
  const p = parts(now);
  const today = `${p.year}-${p.month}-${p.day}`;
  const dow = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(p.weekday);
  const hour = +p.hour + (+p.minute) / 60;
  const fmt = (h) => EN ? `${((h + 11) % 12) + 1}:00 ${h < 12 ? 'am' : 'pm'}` : `${((h + 11) % 12) + 1}:00 ${h < 12 ? 'a. m.' : 'p. m.'}`;

  // Origen de la visita: si llegó por un anuncio de Google, se recuerda hasta que agende (lo lee agenda.js)
  try { const q = new URLSearchParams(location.search); if (q.get('gclid')) sessionStorage.setItem('gclid', q.get('gclid')); if (q.get('utm_source')) sessionStorage.setItem('utm', q.get('utm_source') + '/' + (q.get('utm_medium') || '')); } catch (e) {}

  // Avisos con fecha: data-from / data-until (inclusive)
  document.querySelectorAll('[data-until],[data-from]').forEach(el => {
    const from = el.dataset.from, until = el.dataset.until;
    el.hidden = (until && today > until) || (from && today < from);
  });

  // Indicador "abierto ahora"
  const status = document.querySelectorAll('[data-open]');
  if (status.length) {
    const closedToday = CLOSED.includes(today);
    const [o, c] = HOURS[dow];
    let txt, cls;
    if (!closedToday && hour >= o && hour < c) {
      txt = EN ? `Open now · closes at ${fmt(c)}` : `Abierto ahora · cierra a las ${fmt(c)}`; cls = 'on';
    } else {
      // buscar la siguiente apertura
      let d = new Date(now), label = '';
      for (let i = 0; i < 16; i++) {
        const q = parts(d), key = `${q.year}-${q.month}-${q.day}`;
        const wd = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(q.weekday);
        const [oo] = HOURS[wd];
        const later = i > 0 || hour < oo;
        if (!CLOSED.includes(key) && later) {
          const when = i === 0 ? (EN ? 'today' : 'hoy') : i === 1 ? (EN ? 'tomorrow' : 'mañana') : new Intl.DateTimeFormat(EN ? 'en-US' : 'es-MX', {timeZone: TZ, weekday: 'long', day: 'numeric', month: 'long'}).format(d);
          label = EN ? `Closed · opens ${when} at ${fmt(oo)}` : `Cerrado · abre ${when} a las ${fmt(oo)}`;
          break;
        }
        d = new Date(d.getTime() + 864e5);
      }
      txt = label || (EN ? 'Closed' : 'Cerrado'); cls = 'off';
    }
    status.forEach(el => { el.classList.add(cls); el.lastChild.textContent = txt; });
    document.querySelectorAll(`.hours tr[data-d~="${dow}"]`).forEach(tr => tr.classList.add('today'));
  }

  // Conversiones de Google Ads (las mismas etiquetas que el sitio anterior)
  const g = (label, extra = {}) => { try { window.gtag && gtag('event', 'conversion', Object.assign({send_to: label, value: 1.0, currency: 'MXN'}, extra)); } catch (e) {} };
  document.addEventListener('click', e => {
    const a = e.target.closest('a');
    if (!a) return;
    const ev = (name) => { try { window.gtag && gtag('event', name, {page_path: location.pathname, link_text: (a.textContent || '').trim().slice(0, 60)}); } catch (e) {} };
    if (a.href.includes('wa.me/')) { g('AW-17076577011/k6WcCIfKz5MbEPPF384_'); ev('clic_whatsapp'); }
    else if (a.href.startsWith('tel:')) { g('AW-17076577011/qhgRCITKz5MbEPPF384_'); ev('clic_llamada'); }
    else if (a.href.includes('google.com/maps')) ev('clic_como_llegar');
  });
  const form = document.querySelector('form[data-conv]');
  if (form) form.addEventListener('submit', () => { g(form.dataset.conv); try { window.gtag && gtag('event', 'formulario_cita', {page_path: location.pathname}); } catch (e) {} });

  // Motivo preseleccionado desde la URL (?motivo=Implantes)
  const sel = document.querySelector('select[name="motivo"]');
  const m = new URLSearchParams(location.search).get('motivo');
  if (sel && m) [...sel.options].forEach(o => { if (o.value === m) o.selected = true; });
}
