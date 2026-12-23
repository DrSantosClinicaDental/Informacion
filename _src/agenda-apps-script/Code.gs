/**
 * Agenda en línea — Clínica Dental Dr. Santos (Google Apps Script, gratis).
 * Ofrece horarios leyendo su Google Calendar y crea la cita como evento.
 * Instalación paso a paso: LEEME.md (misma carpeta).
 *
 * Privacidad del consultorio: la página nunca recibe cuántas citas hay. Cada día se
 * ofrecen solo unos pocos horarios (OFRECER_POR_PERIODO); los demás, ocupados o no,
 * se muestran igual: "No disponible".
 */
const CONFIG = {
  CALENDARIO: 'primary',                 // 'primary' = su calendario principal; o el ID de otro calendario
  // Horario publicado en el sitio. 0 = domingo … 6 = sábado. Quite un día para no ofrecerlo.
  HORARIO: { 0: ['10:00', '17:00'], 1: ['08:00', '19:00'], 2: ['08:00', '19:00'], 3: ['08:00', '19:00'], 4: ['08:00', '19:00'], 5: ['08:00', '19:00'], 6: ['08:00', '19:00'] },
  PERIODOS: { m: ['08:00', '12:00'], d: ['12:00', '15:00'], t: ['15:00', '19:00'] }, // mañana, mediodía, tarde
  INTERVALO_MIN: 60,                     // cada cuánto puede empezar una cita
  DURACION_MIN: 60,                      // duración de una cita
  DURACION_POR_MOTIVO: {},               // ej. { 'Endodoncia': 90, 'Limpieza dental': 45 }
  MARGEN_MIN: 0,                         // minutos libres entre una cita y otra
  ANTICIPACION_MIN: 120,                 // no ofrecer horarios que empiecen en menos de 2 horas
  DIAS_MAX: 240,                         // hasta cuántos días adelante se puede agendar
  OFRECER_POR_PERIODO: 1,                // horarios que se ofrecen por periodo y día (máximo 3 por día)
  CERRADO: [['2026-12-24', '2027-01-02']], // fechas sin citas (inclusive), formato AAAA-MM-DD
  AVISO_CORREO: false,                   // true = además del aviso en Discord, mandar un correo por cada cita
  CORREO_AVISO: '',                      // a quién mandar ese correo; vacío = la cuenta de Google donde se instaló
  INVITAR_PACIENTE: true,                // si el paciente deja correo, Google Calendar le manda la invitación
  NOMBRE: 'Clínica Dental Dr. Santos',
  DIRECCION: 'Av. Plutarco Elías Calles 315 Sur, Col. El Colegio, 32340 Cd. Juárez, Chih.',
  WHATSAPP: '614 780 4673',
  // Texto que va en el WhatsApp de confirmación (botón del aviso en Discord), escrito por el doctor
  MENSAJE_LLEGADA: 'Le dejo la dirección:\n📍Av. Plutarco Elías Calles 315, Manzanas, 32340 Juárez, Chih.\n\n' +
    '🏬 Local a mano izquierda con vidrio polarizado y número 315 por fuera.\n' +
    '🚗 Se puede estacionar sobre Calle José Borunda (justo a un costado del local)\n\nhttps://maps.app.goo.gl/qTNJBGoJXWsuaH486?g_st=ic',
};
const ZONAS_OK = ['America/Denver', 'America/Ciudad_Juarez', 'America/Boise']; // Cd. Juárez usa la hora de la montaña, igual que El Paso

// ---------- utilidades ----------
const hm = s => { const [h, m] = s.split(':').map(Number); return h * 60 + m; };
const etiqueta = min => String(Math.floor(min / 60)).padStart(2, '0') + ':' + String(min % 60).padStart(2, '0');
const tz = () => Session.getScriptTimeZone();
const fechaDe = d => Utilities.formatDate(d, tz(), 'yyyy-MM-dd');
const diaLocal = f => { const [y, m, d] = f.split('-').map(Number); return new Date(y, m - 1, d); };
const sumarDias = (f, n) => { const d = diaLocal(f); d.setDate(d.getDate() + n); return fechaDe(d); };
const cerrado = f => CONFIG.CERRADO.some(([a, b]) => f >= a && f <= b);
const duracion = motivo => CONFIG.DURACION_POR_MOTIVO[motivo] || CONFIG.DURACION_MIN;
const periodoDe = min => Object.keys(CONFIG.PERIODOS).find(p => min >= hm(CONFIG.PERIODOS[p][0]) && min < hm(CONFIG.PERIODOS[p][1]));
function semilla(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
function json(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function calendario() { return CONFIG.CALENDARIO === 'primary' ? CalendarApp.getDefaultCalendar() : CalendarApp.getCalendarById(CONFIG.CALENDARIO); }
function ocupados(desde, hasta) {
  return calendario().getEvents(desde, hasta).map(ev => ev.isAllDayEvent()
    ? [diaLocal(fechaDe(ev.getAllDayStartDate())).getTime(), diaLocal(fechaDe(ev.getAllDayEndDate())).getTime()]
    : [ev.getStartTime().getTime(), ev.getEndTime().getTime()]);
}
function hoy() { return fechaDe(new Date()); }

// Horarios de un día: libre = sin eventos encimados; ofrecido = de los libres, solo unos pocos por periodo.
function horariosDia(f, oc, dur) {
  const d = diaLocal(f), h = CONFIG.HORARIO[d.getDay()];
  if (!h || cerrado(f) || f > sumarDias(hoy(), CONFIG.DIAS_MAX)) return [];
  const limite = Date.now() + CONFIG.ANTICIPACION_MIN * 60000, mg = CONFIG.MARGEN_MIN * 60000, out = [];
  for (let t = hm(h[0]); t + dur <= hm(h[1]); t += CONFIG.INTERVALO_MIN) {
    const ini = new Date(d.getFullYear(), d.getMonth(), d.getDate(), 0, t).getTime(), fin = ini + dur * 60000;
    out.push({ t, h: etiqueta(t), p: periodoDe(t), libre: ini >= limite && !oc.some(([a, b]) => ini < b + mg && fin + mg > a) });
  }
  for (const p of Object.keys(CONFIG.PERIODOS)) {
    const libres = out.filter(x => x.p === p && x.libre);
    libres.sort((a, b) => semilla(f + p + a.h) - semilla(f + p + b.h)).slice(0, CONFIG.OFRECER_POR_PERIODO).forEach(x => (x.ofrecido = true));
  }
  return out;
}

// ---------- GET ?ics=1: archivo de calendario para el recordatorio del paciente ----------
// El Calendario del iPhone y el de Samsung / Android solo agregan el evento si el archivo viene de internet.
function icsDe(q) {
  const ini = new Date(q.ini), fin = new Date(q.fin || (new Date(q.ini).getTime() + 3600e3));
  if (isNaN(ini) || isNaN(fin) || fin <= ini || fin - ini > 6 * 3600e3) return null;
  const limpio = s => String(s || '').replace(/[^\wÁÉÍÓÚÜÑáéíóúüñ ,.()\/-]/g, '').slice(0, 60);
  const conf = q.conf === '1', z = d => d.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
  const esc = s => s.replace(/\\/g, '\\\\').replace(/,/g, '\\,').replace(/;/g, '\\;');
  const titulo = `Cita dental${conf ? '' : ' (por confirmar)'}: ${limpio(q.motivo) || 'consulta'} — ${CONFIG.NOMBRE}`;
  const nota = conf ? `Para cambiar o cancelar: WhatsApp ${CONFIG.WHATSAPP}` : `Te confirmamos el horario por WhatsApp (${CONFIG.WHATSAPP}).`;
  return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Clinica Dental Dr Santos//Agenda//ES', 'METHOD:PUBLISH', 'BEGIN:VEVENT',
    `UID:${z(ini)}-${Utilities.getUuid()}@clinicadentaldrsantos.com`, `DTSTAMP:${z(new Date())}`, `DTSTART:${z(ini)}`, `DTEND:${z(fin)}`,
    `SUMMARY:${esc(titulo)}`, `DESCRIPTION:${esc(nota)}`, `LOCATION:${esc(CONFIG.DIRECCION)}`,
    'BEGIN:VALARM', 'TRIGGER:-P1D', 'ACTION:DISPLAY', 'DESCRIPTION:Mañana tienes tu cita dental', 'END:VALARM',
    'BEGIN:VALARM', 'TRIGGER:-PT2H', 'ACTION:DISPLAY', 'DESCRIPTION:Tu cita dental es en 2 horas', 'END:VALARM',
    'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
}

// ---------- GET: horarios para mostrar ----------
function doGet(e) {
  if (e && e.parameter && e.parameter.ics) {
    const ics = icsDe(e.parameter);
    if (!ics) return ContentService.createTextOutput('Enlace no válido');
    const out = ContentService.createTextOutput(ics).setMimeType(ContentService.MimeType.ICAL);
    // iPhone (Safari) abre "Agregar al calendario" solo si el archivo NO viene como descarga; Android sí lo necesita como descarga
    return e.parameter.ics === 'ios' ? out : out.downloadAsFile('cita-dental.ics');
  }
  try {
    if (ZONAS_OK.indexOf(tz()) < 0) return json({ ok: false, error: 'zona', msg: 'Configure la zona horaria del proyecto: America/Denver' });
    const q = e.parameter || {};
    const dias = (q.dias || '0,1,2,3,4,5,6').split(',').map(Number), per = (q.per || 'm,d,t').split(',');
    const n = Math.min(10, +q.n || 6), dur = duracion(q.motivo || '');
    let desde = /^\d{4}-\d{2}-\d{2}$/.test(q.desde || '') ? q.desde : hoy(); if (desde < hoy()) desde = hoy();
    const ventana = 45, hasta = sumarDias(desde, ventana);
    const oc = ocupados(diaLocal(desde), diaLocal(sumarDias(hasta, 1)));
    const res = []; let f = desde;
    for (; f <= hasta && res.length < n; f = sumarDias(f, 1)) {
      if (dias.indexOf(diaLocal(f).getDay()) < 0) continue;
      const horas = horariosDia(f, oc, dur).filter(x => per.indexOf(x.p) >= 0).map(x => ({ h: x.h, ok: !!x.ofrecido }));
      if (horas.some(x => x.ok)) res.push({ fecha: f, horas });
    }
    return json({ ok: true, dias: res, sigue: f <= sumarDias(hoy(), CONFIG.DIAS_MAX) ? f : null });
  } catch (err) { return json({ ok: false, error: 'servidor', msg: String(err) }); }
}

// ---------- POST: crear la cita ----------
function doPost(e) {
  let b; try { b = JSON.parse(e.postData.contents); } catch (x) { return json({ ok: false, error: 'datos' }); }
  if (b.web) return json({ ok: true }); // campo trampa para robots
  const tel = String(b.telefono || '').replace(/\D/g, '').replace(/^(52|1)(?=\d{10}$)/, '');
  const nombre = String(b.nombre || '').trim().slice(0, 80), motivo = String(b.motivo || 'Cita').trim().slice(0, 60);
  const correo = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(b.correo || '') ? String(b.correo).trim() : '';
  if (nombre.length < 3 || tel.length !== 10 || !/^\d{4}-\d{2}-\d{2}$/.test(b.fecha || '') || !/^\d{2}:\d{2}$/.test(b.hora || '')) return json({ ok: false, error: 'datos' });
  const cache = CacheService.getScriptCache(), kTel = 'tel' + tel, kMin = 'min' + Math.floor(Date.now() / 60000);
  if (+(cache.get(kTel) || 0) >= 3 || +(cache.get(kMin) || 0) >= 20) return json({ ok: false, error: 'limite' });
  const lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    const dur = duracion(motivo), d = diaLocal(b.fecha);
    const oc = ocupados(d, diaLocal(sumarDias(b.fecha, 1)));
    const slot = horariosDia(b.fecha, oc, dur).find(x => x.h === b.hora);
    if (!slot || !slot.libre) return json({ ok: false, error: 'ocupado' });
    const ini = new Date(d.getFullYear(), d.getMonth(), d.getDate(), 0, slot.t), fin = new Date(ini.getTime() + dur * 60000);
    const origen = String(b.origen || 'Sitio web').slice(0, 40), notas = String(b.notas || '').slice(0, 500);
    const desc = [`Paciente: ${nombre}`, `WhatsApp: ${tel}`, correo ? `Correo: ${correo}` : '', `Motivo: ${motivo}`, notas ? `Comentarios: ${notas}` : '',
      '', `Agendada en línea desde clinicadentaldrsantos.com. Para cambiar o cancelar: WhatsApp ${CONFIG.WHATSAPP}.`].filter((x, i) => x || i === 5).join('\n');
    const opts = { description: desc, location: CONFIG.DIRECCION };
    if (correo && CONFIG.INVITAR_PACIENTE) { opts.guests = correo; opts.sendInvites = true; }
    const ev = calendario().createEvent(`${motivo} · ${nombre}`, ini, fin, opts);
    ev.setTag('origen', origen); ev.setTag('telefono', tel);
    try { ev.setColor(origen.indexOf('QR') >= 0 ? CalendarApp.EventColor.CYAN : CalendarApp.EventColor.GREEN); } catch (x) {}
    cache.put(kTel, String(+(cache.get(kTel) || 0) + 1), 21600); cache.put(kMin, String(+(cache.get(kMin) || 0) + 1), 120);
    if (CONFIG.AVISO_CORREO) try {
      MailApp.sendEmail({ to: CONFIG.CORREO_AVISO || Session.getEffectiveUser().getEmail(), subject: `Nueva cita: ${motivo} — ${Utilities.formatDate(ini, tz(), "dd/MM/yyyy HH:mm")} — ${nombre}`,
        body: `${desc}\n\nOrigen: ${origen}\nYa está en su Google Calendar.` });
    } catch (x) {}
    try { avisarDiscord({ nombre, tel, motivo, notas, origen, fecha: b.fecha, hora: slot.h }); } catch (x) {}
    return json({ ok: true, inicio: ini.toISOString(), fin: fin.toISOString(), invitado: !!opts.guests });
  } finally { lock.releaseLock(); }
}

// ---------- aviso inmediato en Discord (canal privado del consultorio) ----------
// La dirección del webhook NO va en este archivo: se guarda en Configuración del proyecto →
// Propiedades de la secuencia de comandos, con el nombre DISCORD_WEBHOOK.
const DIAS_ES = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
const MESES_ES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
function avisarDiscord(c) {
  const url = PropertiesService.getScriptProperties().getProperty('DISCORD_WEBHOOK') || '';
  if (!/^https:\/\/(?:\w+\.)?discord(?:app)?\.com\/api\/webhooks\//.test(url)) return false;
  const d = diaLocal(c.fecha), [H, M] = c.hora.split(':').map(Number);
  const cuando = `${DIAS_ES[d.getDay()]} ${d.getDate()} de ${MESES_ES[d.getMonth()]}, ${H % 12 || 12}:${String(M).padStart(2, '0')} ${H < 12 ? 'a. m.' : 'p. m.'}`;
  const md = s => String(s || '').replace(/[\\*_~`|>\[\]()#]/g, '\\$&').replace(/@/g, '@\u200b');
  const telVer = `${c.tel.slice(0, 3)} ${c.tel.slice(3, 6)} ${c.tel.slice(6)}`;
  const saludo = `Hola ${String(c.nombre).split(' ')[0]}, le saluda la ${CONFIG.NOMBRE}. Le confirmamos su cita el ${cuando.replace(',', ' a las')}\n\n` + // la hora ya termina en "a. m." o "p. m."
    `${CONFIG.MENSAJE_LLEGADA}\n\n¡Le esperamos!`;
  const enlace = `👉 [Confirmar por WhatsApp](https://wa.me/52${c.tel}?text=${encodeURIComponent(saludo)})`;
  const datos = [`🦷 **Nueva cita — ${cuando}**`, `**Paciente:** ${md(c.nombre)} · ${telVer}`, `**Motivo:** ${md(String(c.motivo).replace(/ \(paciente\)/, ''))}`,
    c.notas ? `**Comentarios:** ${md(c.notas)}` : '', `**Origen:** ${md(c.origen)}`].filter(Boolean).join('\n');
  // Discord acepta máx. 2000 caracteres: los datos se recortan, el enlace de WhatsApp nunca
  const texto = datos.slice(0, Math.max(300, 1880 - enlace.length)) + '\n' + enlace;
  if (enviarDiscord_(url, texto)) return true;
  // Discord a veces bloquea por unos minutos los servidores de Google (error 429 / 1015).
  // El aviso se guarda y se reintenta cada minuto (función procesarColaDiscord, con su activador).
  PropertiesService.getScriptProperties().setProperty('DISCORD_PEND_' + Date.now(), JSON.stringify({ t: texto, n: 0 }));
  return false;
}
function enviarDiscord_(url, texto) {
  const r = UrlFetchApp.fetch(url, { method: 'post', contentType: 'application/json', muteHttpExceptions: true,
    payload: JSON.stringify({ username: 'Agenda en línea', content: texto, flags: 4, allowed_mentions: { parse: [] } }) });
  if (r.getResponseCode() < 300) return true;
  console.error('Discord respondió ' + r.getResponseCode() + ': ' + r.getContentText().slice(0, 300));
  return false;
}
// La ejecuta un activador cada minuto: manda los avisos pendientes. Si no hay, termina al instante.
function procesarColaDiscord() {
  const p = PropertiesService.getScriptProperties(), todo = p.getProperties(), url = todo.DISCORD_WEBHOOK || '';
  const pend = Object.keys(todo).filter(k => k.indexOf('DISCORD_PEND_') === 0).sort();
  for (const k of pend) {
    const it = JSON.parse(todo[k]), hora = Utilities.formatDate(new Date(+k.slice(13)), tz(), 'HH:mm');
    if (enviarDiscord_(url, `⏱️ *Aviso con retraso (la cita se agendó a las ${hora})*\n` + it.t)) { p.deleteProperty(k); continue; }
    if (++it.n >= 240) { p.deleteProperty(k); console.error('Aviso descartado tras 4 horas de intentos: ' + it.t.slice(0, 120)); }
    else p.setProperty(k, JSON.stringify(it));
    break; // si Discord sigue bloqueando, se intenta de nuevo en el siguiente minuto
  }
}

// Si un aviso no llegó: ejecute esta función desde el editor. Vuelve a mandar a Discord
// las citas en línea creadas en los últimos 30 minutos.
function reenviarAvisosRecientes() {
  const desde = Date.now() - 30 * 60000, ahora = new Date();
  const evs = calendario().getEvents(new Date(ahora.getTime() - 86400000), new Date(ahora.getTime() + CONFIG.DIAS_MAX * 86400000))
    .filter(ev => ev.getTag('origen') && ev.getDateCreated().getTime() >= desde);
  evs.forEach(ev => {
    const d = ev.getDescription(), campo = k => ((d.match(new RegExp('^' + k + ': (.*)$', 'm')) || [])[1] || '').trim();
    const ini = ev.getStartTime();
    const ok = avisarDiscord({ nombre: campo('Paciente'), tel: ev.getTag('telefono') || campo('WhatsApp'), motivo: campo('Motivo'), notas: campo('Comentarios'),
      origen: ev.getTag('origen') + ' (reenviado)', fecha: fechaDe(ini), hora: Utilities.formatDate(ini, tz(), 'HH:mm') });
    Logger.log(ev.getTitle() + ' → ' + (ok ? 'aviso reenviado ✓' : 'Discord no lo aceptó ahora; quedó pendiente y se reintenta cada minuto'));
  });
  if (!evs.length) Logger.log('No hay citas en línea creadas en los últimos 30 minutos.');
}

// Ejecute esta función desde el editor para mandar un aviso de prueba a Discord.
function probarAviso() {
  const m = new Date(Date.now() + 86400000);
  Logger.log(avisarDiscord({ nombre: 'Paciente de Prueba', tel: '6141234567', motivo: 'Limpieza dental', notas: 'Esto es solo una prueba', origen: 'Prueba', fecha: fechaDe(m), hora: '11:00' })
    ? 'Aviso enviado ✓ (revise Discord)' : 'No se envió: revise la propiedad DISCORD_WEBHOOK');
}

// Ejecute esta función una vez desde el editor para dar permisos y comprobar que todo funciona.
function probar() {
  Logger.log('Zona horaria del proyecto: ' + tz() + (ZONAS_OK.indexOf(tz()) < 0 ? '  ← cámbiela a America/Denver en Configuración' : '  ✓'));
  Logger.log('Calendario: ' + calendario().getName());
  Logger.log(doGet({ parameter: {} }).getContent().slice(0, 400));
}
