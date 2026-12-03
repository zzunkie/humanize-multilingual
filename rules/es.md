# Español (`es`) — Reglas de edición

Elimina los calcos del inglés y los tics habituales de textos generados por IA para lograr un español técnico neutro, directo y preciso.

## Calcos del inglés y tics de IA frecuentes

1. **Falsos amigos y traducciones literales:**
   - *Build* → `desarrollar` o `compilar` (evitar `construir` para software y `Creo [producto]` por ambigüedad con «creer»).
   - *Support* → `admitir` o `ser compatible con` (evitar `soportar`).
   - *Assume* → `dar por hecho` o `suponer` (evitar `asumir`).
   - *Streaming* → `en streaming` (evitar `transmitiendo`).
   - *Scraping* → `scraping` (evitar `raspado`).
   - *OAuth scope* → `permiso` (evitar `alcance`).
   - *Wrapper / flag / pipeline* → conservar el anglicismo técnico habitual entre desarrolladores en lugar de traducciones forzadas (`envoltorio`, `bandera`, `tubería`).
2. **Adjetivos inflados y muletillas de IA:** Quitar «sin fisuras», «de manera fluida», «robusto», «integral», «crucial», «cabe destacar», «es fundamental», «en última instancia», «no solo X, sino también Y».
3. **Gerundios de posterioridad:** Evitar cierres como `..., confirmando que...` o `..., permitiendo a los usuarios...`. Dividir en dos oraciones o usar una subordinada clara.
4. **Mayúsculas y siglas:** Usar mayúscula inicial solo al comienzo de oración y en nombres propios (evitar Title Case inglés en títulos y subtítulos). En español las siglas no llevan `-s` de plural (`las CLI`, `las API`, no `CLIs` ni `APIs`).
5. **Puntuación:** Evitar la raya larga (`—`) como muletilla inglesa; preferir comas, paréntesis o punto y seguido. Mantener un estilo de comillas coherente en cada archivo.
6. **Falsas dicotomías y aperturas macro:** Evitar introducciones escolares («En el panorama tecnológico actual…», «Sumérgete en…», «Desbloquea todo su potencial», «Juega un papel crucial»), falsos contrastes tipo LinkedIn («No se trata solo de X, sino de Y», «Más que un simple X») y cierres repetitivos («En resumen, …»).

## Ejemplo

- **Antes:** «Cabe destacar que esta solución integral soporta múltiples CLIs sin fisuras, permitiendo a los desarrolladores optimizar su flujo.»
- **Después:** «Ejecuta varias CLI en paralelo desde una sola ventana, sin wrappers ni cambios en su configuración.»
