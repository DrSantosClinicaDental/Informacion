/* Agenda en línea — Clínica Dental Dr. Santos.
   Pasos: motivo → días y horario que se le facilitan → horarios disponibles → datos → listo.
   El horario real viene de Google Calendar (Google Apps Script) y la cita se guarda ahí mismo.
   Si Google no responde, el paciente envía su cita por WhatsApp con los datos ya escritos. */
(function () {
  const API = 'https://script.google.com/macros/s/AKfycbxq7iCLc8r9SqD0-2L080S1BU0gb4J2BkGJKbti5pYGY6v3ujrSEz05SyV6zjDlYcX8/exec'; // aplicación web de Apps Script
  const WA = '526147804673', TZ = 'America/Denver'; // Cd. Juárez usa la misma hora que El Paso (hora de la montaña)
  const DIRECCION = 'Av. Plutarco Elías Calles 315 Sur, Col. El Colegio, 32340 Cd. Juárez, Chih.';
  const MAPS = 'https://www.google.com/maps/dir/?api=1&destination=Clinica%20Dental%20Dr.%20Santos&destination_place_id=ChIJd_9GH7FZ54YRHD_Q8E2qVlM';
  // Respaldo sin conexión: mismo horario y mismas reglas que el Apps Script (sin leer el calendario)
  const HORARIO = { 0: ['10:00', '17:00'], 1: ['08:00', '19:00'], 2: ['08:00', '19:00'], 3: ['08:00', '19:00'], 4: ['08:00', '19:00'], 5: ['08:00', '19:00'], 6: ['08:00', '19:00'] };
  const PERIODOS = { m: ['08:00', '12:00'], d: ['12:00', '15:00'], t: ['15:00', '19:00'] };
  const CERRADO = [['2026-12-24', '2027-01-02']];

  const root = document.querySelector('[data-agenda]'); if (!root) return;
  const modo = root.dataset.agenda; // 'nueva' (sitio / Google Ads) o 'proxima' (QR en la clínica)
  const qs = new URLSearchParams(location.search);
  try { if (qs.get('gclid')) sessionStorage.setItem('gclid', qs.get('gclid')); if (qs.get('utm_source')) sessionStorage.setItem('utm', qs.get('utm_source') + '/' + (qs.get('utm_medium') || '')); } catch (e) {}
  const ss = k => { try { return sessionStorage.getItem(k) || ''; } catch (e) { return ''; } };
  try { if (qs.get('o') === 'whatsapp') sessionStorage.setItem('viaWa', '1'); } catch (e) {}
  const origen = modo === 'proxima' ? (qs.get('o') === 'recordatorio' ? 'Recordatorio WhatsApp' : 'QR clínica') : (ss('gclid') || /google\/(cpc|ppc|paid)/.test(ss('utm')) ? 'Google Ads' : (ss('viaWa') || /^whatsapp/i.test(ss('utm')) ? 'Mensaje de WhatsApp' : 'Sitio web'));

  const APPLE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.4 12.6c0-2.4 2-3.5 2-3.6-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9s-1.8-.9-3-.8c-1.5 0-3 .9-3.8 2.3-1.6 2.8-.4 7 1.2 9.3.8 1.1 1.7 2.4 2.9 2.3 1.2 0 1.6-.7 3-.7s1.8.7 3 .7c1.3 0 2.1-1.1 2.8-2.3.9-1.3 1.3-2.6 1.3-2.6s-2.5-1-2.5-3.7zM14.1 5.6c.6-.8 1.1-1.9 1-3-.9 0-2.1.6-2.7 1.4-.6.7-1.1 1.8-1 2.8 1 .1 2.1-.5 2.7-1.2z"/></svg>';
  const ANDROID = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.6 9.5l1.7-3a.4.4 0 0 0-.7-.4l-1.8 3A10.5 10.5 0 0 0 12 8a10.5 10.5 0 0 0-4.8 1.1l-1.8-3a.4.4 0 1 0-.7.4l1.7 3A9.9 9.9 0 0 0 1.5 17h21a9.9 9.9 0 0 0-4.9-7.5zM7 14.3a1 1 0 1 1 0-2 1 1 0 0 1 0 2zm10 0a1 1 0 1 1 0-2 1 1 0 0 1 0 2z"/></svg>';
  const DIAS = [['1', 'Lun'], ['2', 'Mar'], ['3', 'Mié'], ['4', 'Jue'], ['5', 'Vie'], ['6', 'Sáb'], ['0', 'Dom']];
  const PER = [['m', 'Mañana', '8 a 12'], ['d', 'Mediodía', '12 a 3'], ['t', 'Tarde', '3 a 7']];
  const MOTIVOS = JSON.parse(root.dataset.motivos || '[]');
  const PROXIMAS = [
    { id: 'limpieza', t: 'Limpieza y revisión', s: 'Normalmente cada 6 meses', motivo: 'Limpieza y revisión (paciente)', en: 182 },
    { id: 'tratamiento', t: 'Continuar mi tratamiento', s: 'Endodoncia, resina, corona u otro', motivo: '', en: 7 },
    { id: 'otra', t: 'Otra cita', s: 'Revisión, dolor u otro motivo', motivo: 'Cita de seguimiento (paciente)', en: 1 },
  ];
  const TRAT = ['Endodoncia', 'Resina', 'Corona', 'Extracción', 'Ortodoncia', 'Otro tratamiento'];
  const CUANDO = [[7, 'En 1 semana'], [14, 'En 2 semanas'], [30, 'En 1 mes'], [91, 'En 3 meses'], [182, 'En 6 meses'], [1, 'Lo antes posible']];

  const st = { paso: 0, motivo: '', prox: null, trat: '', en: 0, dias: new Set(), per: new Set(), lista: [], sigue: null, sel: null, cargando: false };
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const hoy = () => new Intl.DateTimeFormat('en-CA', { timeZone: TZ }).format(new Date());
  const sumar = (f, n) => { const d = new Date(f + 'T12:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); };
  const largo = f => new Date(f + 'T12:00:00Z').toLocaleDateString('es-MX', { timeZone: 'UTC', weekday: 'long', day: 'numeric', month: 'long' });
  const corto = f => new Date(f + 'T12:00:00Z').toLocaleDateString('es-MX', { timeZone: 'UTC', weekday: 'short', day: 'numeric', month: 'short' });
  const h12 = h => { const [a, b] = h.split(':').map(Number); return `${a % 12 || 12}:${String(b).padStart(2, '0')} ${a < 12 ? 'a. m.' : 'p. m.'}`; };
  function aUTC(fecha, hora) {
    const [y, m, d] = fecha.split('-').map(Number), [H, M] = hora.split(':').map(Number);
    let t = Date.UTC(y, m - 1, d, H, M) + 7 * 3600e3;
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', { timeZone: TZ, hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date(t)).map(x => [x.type, x.value]));
    t -= ((+p.hour % 24) * 60 + +p.minute - (H * 60 + M)) * 60000; return new Date(t).toISOString();
  }
  const esIOS = /iPhone|iPad|iPod/.test(navigator.userAgent) || (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
  const motivoVer = () => motivoFinal().replace(/ \(paciente\)/, '');
  const motivoFinal = () => modo === 'proxima' ? (st.prox?.id === 'tratamiento' ? `Continuación: ${st.trat || 'tratamiento'} (paciente)` : st.prox?.motivo) : st.motivo;
  const gt = (...a) => { try { window.gtag && window.gtag(...a); } catch (e) {} };
  const pasos = modo === 'proxima' ? ['Tu cita', 'Cuándo', 'Horario', 'Tus datos'] : ['Motivo', 'Cuándo', 'Horario', 'Tus datos'];

  // ---- disponibilidad ----
  async function pedir(desde) {
    const p = { desde, dias: [...st.dias].join(','), per: [...st.per].join(','), motivo: motivoFinal(), n: 4 };
    if (API) {
      try {
        const r = await fetch(API + '?' + new URLSearchParams(p), { redirect: 'follow' }); const j = await r.json();
        if (j.ok) return j;
      } catch (e) {}
    }
    return local(p);
  }
  function semilla(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
  const hm = s => { const [h, m] = s.split(':').map(Number); return h * 60 + m; };
  function local(p) { // sin calendario: mismas reglas, se confirma por WhatsApp
    const dias = p.dias.split(',').map(Number), per = p.per.split(','), res = []; let f = p.desde < sumar(hoy(), 1) ? sumar(hoy(), 1) : p.desde;
    for (let i = 0; i < 45 && res.length < 4; i++, f = sumar(f, 1)) {
      const dow = new Date(f + 'T12:00:00Z').getUTCDay(), h = HORARIO[dow];
      if (!h || dias.indexOf(dow) < 0 || CERRADO.some(([a, b]) => f >= a && f <= b)) continue;
      const slots = []; for (let t = hm(h[0]); t + 60 <= hm(h[1]); t += 60) { const pp = Object.keys(PERIODOS).find(k => t >= hm(PERIODOS[k][0]) && t < hm(PERIODOS[k][1])); slots.push({ h: String(t / 60).padStart(2, '0') + ':00', p: pp }); }
      for (const k of Object.keys(PERIODOS)) { const l = slots.filter(x => x.p === k); l.sort((a, b) => semilla(f + k + a.h) - semilla(f + k + b.h)); if (l[0]) l[0].ok = true; }
      const horas = slots.filter(x => per.indexOf(x.p) >= 0).map(x => ({ h: x.h, ok: !!x.ok }));
      if (horas.some(x => x.ok)) res.push({ fecha: f, horas });
    }
    return { ok: true, dias: res, sigue: f, local: true };
  }

  // ---- pintar ----
  function pintar() {
    const P = st.paso;
    let h = P < 4 ? `<ol class="ag-pasos">${pasos.map((t, i) => `<li class="${i < P ? 'hecho' : i === P ? 'actual' : ''}"><span>${i + 1}</span>${t}</li>`).join('')}</ol>` : '';
    if (P === 0 && modo === 'nueva') h += `<h2 class="ag-t">¿Qué necesitas?</h2><div class="ag-chips">${MOTIVOS.map(m => `<button type="button" class="ag-chip${st.motivo === m ? ' on' : ''}" data-m="${esc(m)}">${esc(m)}</button>`).join('')}</div>`;
    if (P === 0 && modo === 'proxima') {
      h += `<h2 class="ag-t">¿Qué cita te indicó el doctor?</h2><div class="ag-cards">${PROXIMAS.map(x => `<button type="button" class="ag-card${st.prox?.id === x.id ? ' on' : ''}" data-p="${x.id}"><b>${x.t}</b><small>${x.s}</small></button>`).join('')}</div>`;
      if (st.prox?.id === 'tratamiento') h += `<h3 class="ag-st">¿Qué tratamiento?</h3><div class="ag-chips">${TRAT.map(t => `<button type="button" class="ag-chip${st.trat === t ? ' on' : ''}" data-tr="${t}">${t}</button>`).join('')}</div>`;
      if (st.prox) h += `<h3 class="ag-st">¿Para cuándo?</h3><div class="ag-chips">${CUANDO.map(([n, t]) => `<button type="button" class="ag-chip${st.en === n ? ' on' : ''}" data-en="${n}">${t}</button>`).join('')}</div>
        <div class="ag-nav"><span></span><button type="button" class="btn btn-dark" data-ir="1"${st.prox?.id === 'tratamiento' && !st.trat ? ' disabled' : ''}>Continuar</button></div>`;
    }
    if (P === 1) h += `<h2 class="ag-t">¿Qué días se te facilitan?</h2><p class="ag-muted">Elige uno o varios.</p>
      <div class="ag-chips ag-dias">${DIAS.map(([v, t]) => `<button type="button" class="ag-chip${st.dias.has(+v) ? ' on' : ''}" data-d="${v}">${t}</button>`).join('')}<button type="button" class="ag-chip${st.dias.size === 7 ? ' on' : ''}" data-d="todos">Cualquier día</button></div>
      <h2 class="ag-t">¿En qué horario?</h2><div class="ag-chips">${PER.map(([v, t, s]) => `<button type="button" class="ag-chip ag-per${st.per.has(v) ? ' on' : ''}" data-pe="${v}"><b>${t}</b><small>${s}</small></button>`).join('')}</div>
      <div class="ag-nav"><button type="button" class="ag-link" data-ir="0">‹ Atrás</button><button type="button" class="btn btn-dark" data-buscar${st.dias.size && st.per.size ? '' : ' disabled'}>Ver horarios disponibles</button></div>`;
    if (P === 2) {
      h += `<h2 class="ag-t">Elige tu cita</h2><p class="ag-muted">Horarios de Cd. Juárez (misma hora que El Paso).</p>`;
      if (st.cargando && !st.lista.length) h += `<div class="ag-cargando"><span></span>Buscando horarios…</div>`;
      else if (!st.lista.length) h += `<div class="ag-vacio">No encontramos horarios con esos días y horario. <button type="button" class="ag-link" data-ir="1">Probar otros días u horarios</button></div>`;
      h += st.lista.map(d => `<div class="ag-dia"><h3>${largo(d.fecha)}</h3><div class="ag-horas">${d.horas.map(x => x.ok
        ? `<button type="button" class="ag-hora" data-f="${d.fecha}" data-h="${x.h}">${h12(x.h)}</button>`
        : `<span class="ag-hora no" aria-label="${h12(x.h)}: no disponible">${h12(x.h)}<small>No disponible</small></span>`).join('')}</div></div>`).join('');
      if (st.lista.length && st.sigue) h += `<button type="button" class="ag-mas" data-mas${st.cargando ? ' disabled' : ''}>${st.cargando ? 'Buscando…' : 'Ver más fechas'}</button>`;
      h += `<div class="ag-nav"><button type="button" class="ag-link" data-ir="1">‹ Cambiar días u horario</button><span></span></div>`;
    }
    if (P === 3) h += `<div class="ag-resumen"><div><small>Tu cita</small><b>${esc(largo(st.sel.fecha))} · ${h12(st.sel.hora)}</b><span>${esc(motivoVer())}</span></div><button type="button" class="ag-link" data-ir="2">Cambiar</button></div>
      <form class="ag-form" data-clarity-mask="True" novalidate>
        <label>Nombre completo<input name="nombre" required autocomplete="name" placeholder="Nombre y apellidos"></label>
        <label>WhatsApp<input name="telefono" type="tel" inputmode="tel" required autocomplete="tel" placeholder="656 000 0000"></label>
        <label>Correo <span class="ag-opc">(opcional, para enviarte la invitación a tu calendario)</span><input name="correo" type="email" inputmode="email" autocomplete="email" placeholder="tu@correo.com"></label>
        <label>Comentarios <span class="ag-opc">(opcional)</span><textarea name="notas" rows="2" placeholder="${modo === 'proxima' ? 'Ej. qué diente o tratamiento' : 'Ej. tengo dolor en una muela de abajo'}"></textarea></label>
        <input name="web" class="ag-trampa" tabindex="-1" autocomplete="off" aria-hidden="true">
        <p class="ag-error" role="alert"></p>
        <button class="btn btn-dark ag-confirmar" type="submit">Confirmar cita</button>
        <p class="legal">Al confirmar aceptas nuestro <a href="/aviso-de-privacidad/">aviso de privacidad</a>. Para cambiar o cancelar tu cita, escríbenos por WhatsApp.</p>
      </form>`;
    if (P === 4) h += st.fin;
    root.innerHTML = h;
  }

  function finHTML(r, datos) {
    const conf = !!r.inicio, fecha = `${largo(st.sel.fecha)} a las ${h12(st.sel.hora)}`;
    const wa = `https://wa.me/${WA}?text=` + encodeURIComponent(conf ? `Hola, soy ${datos.nombre}. Agendé mi cita en línea para el ${fecha} (${motivoFinal()}).` : `Hola, soy ${datos.nombre}. Envié una solicitud de cita para el ${fecha} (${motivoFinal()}). ¿Me la confirman?`);
    const z = s => s.replace(/[-:]/g, '').replace(/\.\d{3}/, '');
    const ini = r.inicio || aUTC(st.sel.fecha, st.sel.hora), fin = r.fin || new Date(new Date(ini).getTime() + 3600e3).toISOString();
    const titulo = `Cita dental${conf ? '' : ' (por confirmar)'}: ${motivoFinal().replace(/ \(paciente\)/, '')} — Clínica Dental Dr. Santos`;
    const nota = conf ? 'Para cambiar o cancelar: WhatsApp 614 780 4673' : 'Te confirmamos el horario por WhatsApp (614 780 4673).';
    const g = `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(titulo)}&dates=${z(ini)}/${z(fin)}&location=${encodeURIComponent(DIRECCION)}&details=${encodeURIComponent(nota)}`;
    const ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Clinica Dental Dr Santos//Agenda//ES', 'METHOD:PUBLISH', 'BEGIN:VEVENT', `UID:${z(ini)}-${Math.random().toString(36).slice(2)}@clinicadentaldrsantos.com`, `DTSTAMP:${z(new Date().toISOString())}`,
      `DTSTART:${z(ini)}`, `DTEND:${z(fin)}`, `SUMMARY:${titulo}`, `DESCRIPTION:${nota.replace(/,/g, '\\,')}`, `LOCATION:${DIRECCION.replace(/,/g, '\\,')}`,
      'BEGIN:VALARM', 'TRIGGER:-P1D', 'ACTION:DISPLAY', 'DESCRIPTION:Mañana tienes tu cita dental', 'END:VALARM',
      'BEGIN:VALARM', 'TRIGGER:-PT2H', 'ACTION:DISPLAY', 'DESCRIPTION:Tu cita dental es en 2 horas', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    st.ics = ics;
    // La dirección de la página guarda la cita (sin nombre ni teléfono): si el paciente la abre en Safari o Chrome,
    // aparece directo el botón para guardarla en su calendario.
    try { history.replaceState(null, '', location.pathname + '?' + new URLSearchParams({ recordar: 1, ini, fin, m: motivoVer(), c: conf ? 1 : 0 })); } catch (e) {}
    const cal = calHTML(ini, fin, motivoVer(), conf, g);
    return `<div class="ag-listo"><div class="ag-ok">${conf ? '✓' : '✉'}</div>
      <h2>${conf ? '¡Tu cita quedó agendada!' : '¡Recibimos tu solicitud!'}</h2>
      <p class="ag-fecha">${esc(fecha[0].toUpperCase() + fecha.slice(1))}</p><p class="ag-muted">${esc(motivoVer())}</p>
      <p>${conf ? (r.invitado ? 'Te enviamos la invitación a tu correo.' : 'Guárdala en tu calendario para no olvidarla.') : 'Te confirmamos tu horario por WhatsApp a la brevedad.'}</p>
      <p class="ag-aviso-envio" hidden></p>
      ${cal}
      <div class="ag-donde"><b>Dónde</b><span>${DIRECCION}</span><a href="${MAPS}" target="_blank" rel="noopener">Cómo llegar →</a></div>
      <div class="ag-btns"><a class="btn btn-wa" href="${wa}" target="_blank" rel="noopener">${conf ? 'Avisar por WhatsApp' : 'Escribir por WhatsApp'}</a></div>
      <p class="ag-muted small">¿Necesitas cambiarla? Escríbenos por WhatsApp al 614 780 4673.</p></div>`;
  }

  // Navegadores dentro de apps (Messenger, Facebook, Instagram, TikTok…): ahí el teléfono no deja guardar en el calendario
  const enApp = /FBAN|FBAV|FB_IAB|FBIOS|Messenger|Instagram|TikTok|musical_ly|BytedanceWebview|Snapchat|LinkedInApp|Line\//i.test(navigator.userAgent);
  const esAndroid = /Android/i.test(navigator.userAgent);
  function calHTML(ini, fin, motivo, conf, g) {
    // El archivo .ics servido desde internet lo abren el Calendario del iPhone y el de Samsung / Android sin apps extra.
    const icsURL = API ? API + '?' + new URLSearchParams({ ics: 1, ini, fin, motivo, conf: conf ? 1 : 0 }) : '';
    if (enApp && icsURL) { // primero hay que salir a Safari / Chrome, con esta misma página
      const aqui = location.href.replace(/^https:\/\//, '');
      const salir = esAndroid ? `intent://${aqui}#Intent;scheme=https;package=com.android.chrome;end` : `x-safari-https://${aqui}`;
      return `<div class="ag-recordar"><b>Pon un recordatorio en tu celular</b>
        <p class="ag-tip">Estás dentro de otra app (Messenger, Facebook o Instagram) y ahí tu celular no deja guardar citas en el calendario. Ábrela en ${esAndroid ? 'Chrome' : 'Safari'}:</p>
        <div class="ag-btns"><a class="btn btn-dark" href="${salir}" data-rec="salir-app">Abrir en ${esAndroid ? 'Chrome' : 'Safari'}</a></div>
        <small>Si el botón no hace nada: toca los tres puntos (⋯) ${esAndroid ? 'o (⋮) ' : ''}de arriba y elige <b>Abrir en ${esAndroid ? 'Chrome / navegador' : 'Safari'}</b>. Se abrirá esta página con el botón para guardar tu cita.</small></div>`;
    }
    const boton = (ico, txt, tipo) => icsURL ? `<a class="btn ${tipo === 'apple' ? 'btn-dark' : 'ag-btn-claro'}" href="${tipo === 'apple' ? icsURL.replace('ics=1', 'ics=ios') : icsURL}" data-rec="${tipo}">${ico}${txt}</a>`
      : `<button type="button" class="btn ${tipo === 'apple' ? 'btn-dark' : 'ag-btn-claro'} ag-ics" data-rec="${tipo}">${ico}${txt}</button>`;
    return `<div class="ag-recordar"><b>Pon un recordatorio en tu celular</b>
      <div class="ag-btns">${boton(APPLE, 'iPhone', 'apple')}${boton(ANDROID, 'Android / Samsung', 'android')}</div>
      <small>Te avisa un día antes y 2 horas antes. ¿Usas Google Calendar? <a href="${g}" target="_blank" rel="noopener" data-rec="google">Agrégalo ahí</a>.</small>      ${icsURL ? '' : '<p class="ag-tip" hidden>En iPhone: toca <b>Descargar</b> y luego abre el archivo desde las descargas de Safari (flecha azul) para agregarlo a tu Calendario.</p>'}</div>`;
  }
  // Página abierta desde el enlace "recordar" (por ejemplo, tras pasar de Messenger a Safari)
  function recordarHTML() {
    const ini = qs.get('ini'), fin = qs.get('fin'), m = (qs.get('m') || 'Cita dental').slice(0, 60), conf = qs.get('c') === '1';
    const d = new Date(ini), d2 = new Date(fin);
    if (isNaN(d) || isNaN(d2) || d2 <= d || d2 - d > 6 * 3600e3) return '';
    const z = s => s.replace(/[-:]/g, '').replace(/\.\d{3}/, '');
    const titulo = `Cita dental${conf ? '' : ' (por confirmar)'}: ${m} — Clínica Dental Dr. Santos`;
    const g = `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(titulo)}&dates=${z(d.toISOString())}/${z(d2.toISOString())}&location=${encodeURIComponent(DIRECCION)}`;
    const cuando = d.toLocaleString('es-MX', { timeZone: TZ, weekday: 'long', day: 'numeric', month: 'long', hour: 'numeric', minute: '2-digit' });
    return `<div class="ag-listo"><div class="ag-ok">✓</div><h2>Guarda tu cita en tu calendario</h2>
      <p class="ag-fecha">${esc(cuando[0].toUpperCase() + cuando.slice(1))}</p><p class="ag-muted">${esc(m)}</p>
      ${calHTML(d.toISOString(), d2.toISOString(), m, conf, g)}
      <div class="ag-donde"><b>Dónde</b><span>${DIRECCION}</span><a href="${MAPS}" target="_blank" rel="noopener">Cómo llegar →</a></div>
      <p class="ag-muted small">¿Necesitas cambiarla? Escríbenos por WhatsApp al 614 780 4673. · <a href="${location.pathname}">Agendar otra cita</a></p></div>`;
  }

  async function buscar(mas) {
    st.cargando = true; if (!mas) { st.lista = []; st.sigue = null; } st.paso = 2; pintar();
    let desde = mas ? st.sigue : (modo === 'proxima' ? sumar(hoy(), Math.max(1, st.en - (st.en > 20 ? 7 : 0))) : hoy());
    const r = await pedir(desde); st.cargando = false;
    st.lista = st.lista.concat(r.dias || []); st.sigue = r.sigue; st.local = !!r.local; pintar();
  }

  async function enviar(form) {
    const f = Object.fromEntries(new FormData(form)), err = form.querySelector('.ag-error'), btn = form.querySelector('.ag-confirmar');
    const tel = (f.telefono || '').replace(/\D/g, '').replace(/^(52|1)(?=\d{10}$)/, '');
    if ((f.nombre || '').trim().length < 3) return (err.textContent = 'Escribe tu nombre completo.');
    if (tel.length !== 10) return (err.textContent = 'Escribe un WhatsApp de 10 dígitos.');
    if (f.correo && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.correo)) return (err.textContent = 'Revisa tu correo.');
    err.textContent = ''; btn.disabled = true; btn.innerHTML = '<span class="ag-spin"></span>Agendando…';
    const datos = { nombre: f.nombre.trim(), telefono: tel, correo: (f.correo || '').trim(), notas: (f.notas || '').trim(), web: f.web, motivo: motivoFinal(), fecha: st.sel.fecha, hora: st.sel.hora, origen };
    let r = null;
    if (API) {
      try { const c = new AbortController(), tm = setTimeout(() => c.abort(), 25000); r = await (await fetch(API, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(datos), redirect: 'follow', signal: c.signal })).json(); clearTimeout(tm); } catch (e) { r = null; }
      if (r && !r.ok && r.error === 'ocupado') { btn.disabled = false; btn.textContent = 'Confirmar cita'; st.lista = []; err.innerHTML = 'Ese horario se acaba de ocupar. <button type="button" class="ag-link" data-ir="2">Elegir otro</button>'; buscar(); return; }
      if (r && !r.ok && r.error === 'limite') { btn.disabled = false; btn.textContent = 'Confirmar cita'; return (err.textContent = 'Ya recibimos varias citas con este número. Escríbenos por WhatsApp para ayudarte.'); }
      if (r && !r.ok) r = null;
    }
    if (!r) { // Google no respondió: la cita no se guardó; se envía por WhatsApp con los datos ya escritos
      const txt = `Hola, soy ${datos.nombre}. Quiero agendar una cita el ${largo(datos.fecha)} a las ${h12(datos.hora)} (${motivoVer()}).${datos.notas ? ' ' + datos.notas : ''}`;
      btn.disabled = false; btn.textContent = 'Intentar de nuevo';
      err.innerHTML = `No pudimos guardar tu cita en este momento. <a class="btn btn-wa" href="https://wa.me/${WA}?text=${encodeURIComponent(txt)}" target="_blank" rel="noopener" data-wa-respaldo>Enviarla por WhatsApp</a>`;
      gt('event', 'agenda_error', { origen });
      return;
    }
    st.fin = finHTML(r, datos); st.paso = 4; pintar(); root.scrollIntoView({ behavior: 'smooth', block: 'start' });
    if (modo === 'nueva' && root.dataset.conv) gt('event', 'conversion', { send_to: root.dataset.conv, value: 1.0, currency: 'MXN' });
    gt('event', modo === 'proxima' ? 'cita_qr' : 'cita_agendada', { motivo: datos.motivo, origen, confirmada: !!r.inicio });
  }

  root.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b || b.disabled) return;
    if (b.dataset.m) { st.motivo = b.dataset.m; st.paso = 1; gt('event', 'agenda_motivo', { motivo: st.motivo }); }
    else if (b.dataset.p) { st.prox = PROXIMAS.find(x => x.id === b.dataset.p); st.en = st.prox.en; if (st.prox.id !== 'tratamiento') st.trat = ''; }
    else if (b.dataset.tr) st.trat = b.dataset.tr;
    else if (b.dataset.en) st.en = +b.dataset.en;
    else if (b.dataset.d) { if (b.dataset.d === 'todos') st.dias = st.dias.size === 7 ? new Set() : new Set([0, 1, 2, 3, 4, 5, 6]); else { const v = +b.dataset.d; st.dias.has(v) ? st.dias.delete(v) : st.dias.add(v); } }
    else if (b.dataset.pe) { const v = b.dataset.pe; st.per.has(v) ? st.per.delete(v) : st.per.add(v); }
    else if ('buscar' in b.dataset) return buscar(false);
    else if ('mas' in b.dataset) return buscar(true);
    else if (b.dataset.h) { st.sel = { fecha: b.dataset.f, hora: b.dataset.h }; st.paso = 3; pintar(); root.querySelector('[name=nombre]')?.focus({ preventScroll: true }); return; }
    else if (b.dataset.ir) { st.paso = +b.dataset.ir; if (st.paso === 2 && !st.lista.length) return buscar(false); }
    else return;
    pintar();
  });
  root.addEventListener('submit', e => { e.preventDefault(); enviar(e.target); });
  root.addEventListener('click', e => {
    const r = e.target.closest('[data-rec]'); if (!r) return;
    gt('event', 'agenda_recordatorio', { tipo: r.dataset.rec });
    if (!r.classList.contains('ag-ics') || !st.ics) return; // con Apps Script, el enlace entrega el archivo desde internet
    // Mientras no esté conectado Apps Script: se descarga el archivo generado en la página
    const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(new Blob([st.ics], { type: 'text/calendar' })), download: 'cita-dental.ics' });
    document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 4000);
    if (esIOS) { const t = root.querySelector('.ag-tip'); if (t) t.hidden = false; }
  });
  if (modo === 'proxima' && qs.get('cita')) { const p = PROXIMAS.find(x => x.id === qs.get('cita')); if (p) { st.prox = p; st.en = p.en; } }
  if (qs.get('recordar')) { const h = recordarHTML(); if (h) { st.fin = h; st.paso = 4; } }
  pintar();
})();
