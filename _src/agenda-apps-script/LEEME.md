# Agenda en línea — instalación (una sola vez, ~5 minutos, en computadora)

El programa `Code.gs` corre gratis en su cuenta de Google. Lee su Google Calendar para ofrecer
horarios sin encimar citas, crea la cita como evento y le avisa por correo.

1. Entre a https://script.google.com con la cuenta de su calendario y toque **Nuevo proyecto**.
   Cambie el nombre "Proyecto sin título" por **Agenda en línea**.
2. Borre lo que aparece en `Código.gs`, pegue todo el contenido de `Code.gs` y guarde (💾).
3. ⚙ **Configuración del proyecto** → **Zona horaria**: elija *(GMT-07:00) Hora de la montaña – Denver*
   (Ciudad Juárez usa la misma hora que El Paso y Denver).
4. Regrese al editor (< >), elija la función **probar** y toque **Ejecutar** → **Revisar permisos** → su cuenta.
   Google avisará que la app no está verificada porque es suya y no está publicada: toque
   **Configuración avanzada** → **Ir a Agenda en línea** → **Permitir** (pide ver/editar su calendario y enviar correos a su nombre).
   En el registro debe aparecer la zona horaria con ✓.
5. **Implementar** → **Nueva implementación** → ⚙ tipo **Aplicación web** →
   Ejecutar como: **Yo** · Quién tiene acceso: **Cualquier persona** → **Implementar**.
   Copie la **URL de la aplicación web** (termina en `/exec`) y pásela a Claude para conectarla al sitio.

## Ajustes (al inicio de Code.gs, sección CONFIG)
- `HORARIO`: días y horas de atención. `CERRADO`: vacaciones o días sin citas.
- `DURACION_MIN` y `DURACION_POR_MOTIVO`: duración de las citas.
- `OFRECER_POR_PERIODO`: cuántos horarios se ofrecen por mañana, mediodía y tarde (los demás salen "No disponible").
- Cualquier evento de su calendario bloquea ese horario; para no recibir citas en un rato, cree un evento ahí.
- Después de cambiar algo: **Implementar → Administrar implementaciones → ✏ → Versión: nueva → Implementar** (la URL no cambia).
