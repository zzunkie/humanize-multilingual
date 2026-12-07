# Español (`es`): Reglas de edición

Elimina los calcos del inglés y los tics habituales de textos generados por IA para lograr un español claro, directo y preciso.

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
4. **Mayúsculas y siglas:** Usar mayúscula inicial solo al comienzo de oración y en nombres propios (evitar Title Case inglés en títulos y subtítulos). En español las siglas no llevan `-s` de plural (`las API`, `las URL`, no `APIs` ni `URLs`).
5. **Puntuación:** Evitar la raya larga (U+2014) como muletilla inglesa; preferir comas, paréntesis o punto y seguido. Mantener un estilo de comillas coherente en cada archivo.
6. **Falsas dicotomías y aperturas macro:** Evitar introducciones escolares («En el panorama tecnológico actual…», «Sumérgete en…», «Desbloquea todo su potencial», «Juega un papel crucial»), falsos contrastes tipo LinkedIn («No se trata solo de X, sino de Y», «Más que un simple X») y cierres repetitivos («En resumen, …»).
7. **Calcos verbales y metáforas literales del inglés:** No trasladar palabra por palabra verbos o modismos en inglés (*reduce friction*, *leverage*, *root cause*, *hit a ceiling*, *end-to-end*) cuando en español existe una expresión natural.
   - Ej.: `reducir la fricción` → `simplificar el proceso` o `quitar pasos`; `apalancar` → `aprovechar`; `causa raíz` (en abuso repetitivo) → `causa principal` u `origen`; `tocar techo` → `estancarse`; `medición de extremo a extremo` → `medición completa del proceso`.
8. **Exceso de metáforas físicas y de impacto:** Una metáfora puntual (*sentar las bases para*, *mover la aguja*, *redoblar la apuesta*) puede funcionar, pero acumular varias en un mismo documento delata un texto generado por IA. Preferir verbos directos (`preparar`, `mejorar`, `priorizar`, `sustituir`).
9. **Sujetos inanimados y cruces forzados de herramienta y acción:** No convertir una base de datos, un documento o una herramienta en sujeto artificial de una decisión humana.
   - Ej.: `la base de datos confirmó nuestra hipótesis` → `comprobamos la hipótesis con los datos de producción`; `3 especificaciones se solaparon` → `unificamos 3 especificaciones en un solo flujo`.
10. **Jerga grandilocuente de informe o auditoría:** Evitar el tono de dictamen académico o auditoría interna en documentos cotidianos de trabajo.
    - Ej.: `amerita un análisis más profundo` → `conviene revisarlo más a fondo`; `los hallazgos sugieren una correlación significativa` → `los datos muestran una relación clara`; `al día hábil siguiente` (cuando basta el día siguiente) → `al día siguiente`.
11. **Notas internas de autocrítica convertidas en encabezados:** No subir advertencias defensivas («Limitaciones y advertencias», «Lo que estos datos no demuestran») a títulos grandes de diapositiva o sección para aparentar rigor. Separar con sobriedad los hechos verificados de lo que sigue en prueba.
12. **Clonación de ritmo y plantilla entre secciones o diapositivas:** Aunque cada frase pase una revisión individual, repetir exactamente la misma estructura de título en todas las diapositivas, coronar cada lámina con cuatro tarjetas gigantes de KPI o abusar de etiquetas tipo `01/02` en pastillas delata una plantilla de IA. Alternar títulos nominales con frases cortas y reservar las tarjetas numéricas solo para resultados reales.

## Ejemplo

- **Antes:** «Cabe destacar que esta solución integral soporta múltiples APIs sin fisuras, permitiendo a los equipos optimizar su flujo.»
- **Después:** «Admite varias API desde una sola configuración, sin pasos extra ni adaptadores.»
