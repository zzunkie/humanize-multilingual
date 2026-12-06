# Español (`es`): Reglas de edición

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
5. **Puntuación:** Evitar la raya larga (U+2014) como muletilla inglesa; preferir comas, paréntesis o punto y seguido. Mantener un estilo de comillas coherente en cada archivo.
6. **Falsas dicotomías y aperturas macro:** Evitar introducciones escolares («En el panorama tecnológico actual…», «Sumérgete en…», «Desbloquea todo su potencial», «Juega un papel crucial»), falsos contrastes tipo LinkedIn («No se trata solo de X, sino de Y», «Más que un simple X») y cierres repetitivos («En resumen, …»).
7. **Calcos verbales y metáforas literales del inglés:** No trasladar palabra por palabra verbos o modismos de producto en inglés (*translate*, *land*, *root cause*, *ceiling*, *end-to-end*) cuando en español suenan forzados.
   - Ej.: `traducir un PRD a pantallas` → `bajar un PRD a pantallas` o `definir las pantallas a partir del PRD`; `aterrizaje` (de *landing*) → `llegada` o `entrada`; `causa raíz` (en abuso repetitivo) → `causa principal` u `origen`; `techo` (de *ceiling*) → `estancamiento` o `límite`; `medición de extremo a extremo` → `medición desde la entrada hasta la compra`.
8. **Exceso de verbos físicos y metáforas de golpe:** Una metáfora puntual de acción física (*close*, *lock*, *cut*, *lay down*, *absorb*, *rip up*) puede dar fuerza, pero acumular cuatro o cinco en el mismo documento delata de inmediato un texto generado por IA. Preferir verbos cotidianos y precisos.
   - Ej.: `cerramos el experimento como fracaso` → `dimos por terminado el experimento` o `lo descartamos`; `bloqueamos los criterios` → `fijamos los criterios`; `cortamos 3 ítems` → `descartamos 3 puntos`; `sentamos las bases` → `preparamos la base`; `absorbido en` → `integrado en`; `sin destripar` / `sin demoler` → `sin rehacer todo`.
9. **Sujetos inanimados y cruces forzados de herramienta y acción:** No convertir una base de datos, un documento o una herramienta en sujeto o instrumento forzado de una acción humana.
   - Ej.: `confirmamos el resultado vía BD de producción` → `verificamos el resultado con los datos reales de producción`; `3 PRD se solaparon` → `unificamos 3 especificaciones en un solo flujo`.
10. **Jerga grandilocuente de auditoría o tribunal:** Evitar el tono de dictamen judicial, tesis o auditoría interna en documentos de trabajo, sobre todo comentarios autocomplacientes del estilo «autodescartado». Usar vocabulario operativo llano.
    - Ej.: `autodescartado` → `descartado por nosotros` o `separado del efecto de pantalla`; `agregación errónea` → `error de conteo` o `clasificación incorrecta`; `juicio en suspenso` → `pendiente de validar`; `al día hábil siguiente` → `al día siguiente`.
11. **Notas internas de autocrítica convertidas en encabezados:** No subir aclaraciones defensivas de uso interno («Métricas que decidimos no contar / juicio en suspenso», «Cautela ante espejismos») a títulos de diapositiva o sección para aparentar honestidad de producto. Separar con sobriedad los hechos verificados de los experimentos todavía abiertos.
12. **Clonación de ritmo y plantilla entre secciones o diapositivas:** Aunque cada frase pase una revisión individual, repetir exactamente la misma cadencia (`[Cláusula A], [Cláusula B] logró X.`) a lo largo de quince diapositivas, coronar cada lámina con cuatro tarjetas gigantes de KPI o abusar de etiquetas tipo `01/02` en pastillas delata una plantilla de IA. Alternar títulos nominales (`Validación y cierre del flujo`) con frases cortas (`Detectamos el cuello de botella.`) y reservar las tarjetas numéricas solo para resultados reales.

## Ejemplo

- **Antes:** «Cabe destacar que esta solución integral soporta múltiples CLIs sin fisuras, permitiendo a los desarrolladores optimizar su flujo.»
- **Después:** «Ejecuta varias CLI en paralelo desde una sola ventana, sin wrappers ni cambios en su configuración.»
