# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md) | **Español** | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português (BR)](README.pt-BR.md)

Un paquete de skills para agentes de programación con dos analizadores equivalentes en **Python (sin dependencias externas)** y **Rust (binario único)** para eliminar tics de IA y calcos del inglés en **9 idiomas × 7 géneros**:

- **9 idiomas**: `en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`
- **7 géneros**: `ui` · `sns` · `deck` · `blog` · `email` · `report` · `docs`

Compatible con **Claude Code**, **Codex**, **Antigravity CLI** y **Cursor**. Creado a partir de flujos reales de edición multilingüe e investigación de comunidades nativas sobre patrones de escritura de IA en cada idioma.

## Cómo funciona

Esta herramienta no hace buscar y reemplazar a ciegas ni aplana todos los textos al mismo tono seco. Su principio es **conservar el propósito de cada género y quitar solo los tics de IA**: en publicaciones sociales (`sns`) reemplaza las llamadas a la acción de plantilla por una pregunta ligada al tema en lugar de eliminar la conversación, y en presentaciones (`deck`) sustituye las aclaraciones defensivas por una nota breve y factual. Funciona en un ciclo de tres pasos:

1. **Escaneo previo (`scan`)**: el analizador en Python o Rust lee el archivo (omite automáticamente bloques de código delimitados y código en línea) y marca avisos `warn` (clichés de IA, calcos del inglés, mezclas regionales y tics propios del género) junto con sugerencias `info` (pistas de estilo según contexto) con el número de línea exacto. El analizador nunca modifica archivos.
2. **Reescritura consciente del género**: tu agente de programación lee tanto [`rules/es.md`](../../rules/es.md) (o el idioma objetivo) como [`genres/<genre>.md`](../../genres/sns.md) junto con el informe del escaneo, y reescribe el texto para que encaje con el idioma y el formato.
3. **Verificación posterior y fidelidad (`scan` + `fidelity`)**: volver a ejecutar `scan --lang <code|auto> --genre <genre>` comprueba si quedan avisos, y `fidelity <original> <rewritten>` verifica que se mantuvieron intactos los números, las URL, las notas al pie, los bloques de código, los campos YAML `slug`/`date`, las claves JSON y los marcadores `{n}`. Ambos comandos devuelven código de salida `1` si detectan fallos, listos para CI o hooks de pre-commit.

## Ejemplos en español

Cada ejemplo siguiente conserva exactamente los mismos hechos, el mismo alcance y las mismas cifras (`fidelity` PASS) mientras adapta el tono a cada género.

### 1. Texto de producto e interfaz (`--genre ui`)

Antes:

```text
Titular: Espacio de trabajo ligero que conecta múltiples APIs sin fisuras.
Estado vacío: Todavía no existen proyectos. ¡Crea uno ahora para desbloquear todo tu potencial!
Error: Se ha producido un error inesperado. Por favor, vuelva a intentarlo más tarde.
```

Después:

```text
Titular: Espacio de trabajo ligero para conectar varias API en paralelo.
Estado vacío: Aún no hay proyectos. Abre una carpeta para empezar tu primera tarea.
Error: No se pudo guardar la solicitud. Inténtalo de nuevo en un momento.
```

Por qué cambió: se corrigió el plural anglicado (`APIs` → `varias API`), se quitaron los clichés de marketing (`sin fisuras`, `desbloquear todo tu potencial`) y se reemplazó el error burocrático (`Se ha producido un error inesperado`) por indicaciones directas sobre qué ocurrió y qué hacer a continuación.

### 2. Publicación social (`--genre sns` · LinkedIn, X, Threads)

Antes:

```text
Seamos honestos. 🚀
El verdadero freno de un equipo no se trata solo de la carga de trabajo, sino de las reuniones recurrentes innecesarias.

En última instancia, sustituir 4 reuniones semanales por documentos asíncronos ahorró 3 horas por persona a la semana, confirmando que tener reglas claras juega un papel crucial para decidir más rápido:
✨ Cancelar toda reunión sin agenda escrita
✨ Registrar los acuerdos en un documento de 5 líneas
✨ Dejar las preguntas dentro del hilo del documento

Trabaja de forma más inteligente, no más dura. ¿Qué opinas? ¡Déjalo en los comentarios! 👇
```

Qué marca el analizador:

```text
$ humanize-check scan --lang es --genre sns sns-borrador.md
sns-borrador.md:1 [es/GENRE-SNS-02/warn] 'Seamos honestos' -> Theatrical SNS opener; open directly with the concrete event, result, or observation.
sns-borrador.md:2 [es/ES-05/warn] 'no se trata solo de la carga de trabajo, sino de' -> Falsa dicotomía retórica ('no es X, sino Y'); describir directamente.
sns-borrador.md:4 [es/ES-01/warn] 'En última instancia' -> Muletilla o adjetivo inflado de IA.
sns-borrador.md:4 [es/ES-03/info] ', confirmando' -> Gerundio de posterioridad; conviene dividir la oración.
sns-borrador.md:4 [es/ES-04/warn] 'juega un papel crucial' -> Calco del inglés o frase cliché de IA.
sns-borrador.md:9 [es/GENRE-SNS-01/warn] 'Déjalo en los comentarios' -> Copy-paste CTA cliché; keep engagement by replacing it with a specific question tied to the post.
Summary: 5 warn, 1 info across 1 file(s).
```

Después de reescribir con [`rules/es.md`](../../rules/es.md) + [`genres/sns.md`](../../genres/sns.md):

```text
Sustituir 4 reuniones semanales por documentos asíncronos breves liberó 3 horas por persona a la semana.

Mantuvimos tres reglas sencillas: sin agenda escrita no hay reunión, cada acuerdo queda en un documento de 5 líneas y las dudas siguen en el hilo.

Quitar esas reuniones aceleró las decisiones desde la primera semana. ¿Qué reunión recurrente eliminó primero tu equipo?
```

Por qué cambió: se quitaron la apertura teatral (`Seamos honestos. 🚀`), la falsa dicotomía (`no se trata solo de ... sino de`), la lista de emojis y el eslogan (`Trabaja de forma más inteligente, no más dura`), y se sustituyó la llamada a la acción de plantilla (`¡Déjalo en los comentarios!`) por una pregunta concreta ligada al tema para conservar el diálogo.

Verificación posterior:

```text
$ humanize-check scan --lang es --genre sns --strict sns-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity sns-borrador.md sns-final.md
PASS: fidelity invariants preserved.
```

### 3. Propuesta o diapositiva (`--genre deck`)

Antes:

```text
Título: Iniciativa de optimización de latencia API: impacto esperado de la caché en el borde
Cuerpo: En horas pico, el 38% de las peticiones del catálogo supera los 800 ms. Esta solución integral introduce sin fisuras caché en el borde para el 64% del tráfico de solo lectura.
Nota al pie: Nota: las cifras reflejan una muestra de 30 días en preproducción y no son valores garantizados en producción. El plazo de despliegue de 2 semanas puede cambiar según la preparación de la infraestructura.
```

Después:

```text
Título: El 38% de las peticiones del catálogo en horas pico supera los 800 ms. La caché en el borde cubre el 64% de solo lectura.
Cuerpo: El tráfico pico del catálogo ralentiza las páginas de pago. Guardar en caché las respuestas de solo lectura en el borde mantiene la mediana por debajo de 120 ms.
Nota al pie: Muestra de 30 días en preproducción · despliegue estándar en 2 semanas.
```

Por qué cambió: se convirtió el título con dos puntos en una conclusión directa, se cortaron los clichés B2B (`solución integral`, `sin fisuras`) y se resumieron las aclaraciones defensivas (`no son valores garantizados en producción`, `puede cambiar según`) en una sola línea factual.

## Géneros admitidos (`--genre`)

| Género | Guía | Propósito que se conserva | Qué se elimina |
| --- | --- | --- | --- |
| `ui` | [genres/ui.md](../../genres/ui.md) | Etiquetas breves, siguiente acción clara | Calcos literales de interfaz, errores burocráticos, estados vacíos grandilocuentes |
| `sns` | [genres/sns.md](../../genres/sns.md) | Tono cercano, pregunta contextual para abrir diálogo | Aperturas teatrales, listas con emojis, falsos contrastes, llamadas a la acción genéricas |
| `deck` | [genres/deck.md](../../genres/deck.md) | Afirmaciones directas, notas factuales de alcance | Títulos con subtítulo tras dos puntos, descargos defensivos, relleno B2B |
| `blog` | [genres/blog.md](../../genres/blog.md) | Voz del autor, argumento completo y mediciones | Introducciones de manual, sujetos inanimados, cierres escolares forzados |
| `email` | [genres/email.md](../../genres/email.md) | Trato cordial, petición concreta y plazo | Saludos de plantilla (`Espero que este correo te encuentre bien`), cierres serviles |
| `report` | [genres/report.md](../../genres/report.md) | Conclusión primero (BLUF), responsables y fechas | Evaluaciones vagas (`avances positivos en general`), pasivas evasivas |
| `docs` | [genres/docs.md](../../genres/docs.md) | Comandos exactos, valores por defecto y límites | Adjetivos promocionales (`potente e intuitivo`), introducciones motivacionales |

## Qué incluye el repositorio

- [`SKILL.md`](../../SKILL.md): invariantes compartidas de edición y enrutamiento por **9 idiomas × 7 géneros**.
- [`rules/patterns.json`](../../rules/patterns.json): fuente única de verdad con **83 reglas regex** (11 comunes, incluidas 8 reglas por género, más 72 reglas específicas para los 9 idiomas), compartida entre Python y Rust.
- [`rules/<lang>.md`](../../rules/es.md) y [`genres/<genre>.md`](../../genres/ui.md): guías originales de estilo para cada idioma y cada género documental.
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py): CLI en Python 3 usando solo la biblioteca estándar, listo para ejecutarse al instante.
- [`cli/`](../../cli/) (`humanize-check`): CLI independiente en Rust (`regex`, `serde`, `serde_json`) que incrusta `rules/patterns.json` en tiempo de compilación y mantiene paridad exacta de salida con Python (verificada en CI).
- [`install.sh`](../../install.sh): instala el skill (`SKILL.md`, `rules/`, `genres/`, `scripts/`) en `~/.agents/skills/humanize-multilingual` y crea enlaces simbólicos en los directorios de agentes detectados (`--uninstall` lo elimina por completo).

## Inicio rápido

### 1. Instalar el skill para agentes (funciona de inmediato con Python 3)

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

Ejecuta el analizador de Python directamente o pide a tu agente que use `humanize-multilingual`:

```bash
# Escanear un archivo o carpeta filtrando por idioma y género
python3 scripts/check_humanize.py scan --lang es --genre sns post.md
python3 scripts/check_humanize.py scan --lang auto --genre ui i18n/

# Comprobar que la edición respetó todas las invariantes
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. Opcional: instalar el CLI independiente en Rust (`humanize-check`)

```bash
cargo install --path cli
```

El binario acepta los mismos parámetros (`--lang`, `--genre`, `--json`, `--strict`, `--patterns`) que el script de Python:

```bash
humanize-check scan --lang es --genre deck slides.md
humanize-check scan --lang auto --genre docs docs/
humanize-check fidelity original.md rewritten.md
```

### 3. Opcional: añadir tu propio estilo

Guarda tus reglas de escritura en `~/.agents/skills/humanize-multilingual/personal/`. El skill lee `<idioma>.md` (por ejemplo, `es.md`) después de las guías incluidas y hace un segundo análisis con `patterns.json`, que usa el mismo formato que [`rules/patterns.json`](../../rules/patterns.json). La carpeta se conserva al reinstalar y con `--uninstall`, y Git la ignora.

## Idiomas admitidos (`--lang`)

El conjunto reúne **83 reglas** en [`rules/patterns.json`](../../rules/patterns.json): **11 reglas comunes** (3 generales y 8 específicas por género) y **72 reglas específicas** repartidas entre los 9 idiomas.

| Idioma | Código | README traducido | Guía de reglas | Reglas (`patterns.json`) | Enfoque principal |
| --- | --- | --- | --- | --- | --- |
| Inglés | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 8 | Verbos inflados, rodeos de cópula, marcadores de discurso 2025-2026, autoridad vaga, colas de participio |
| Coreano | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 17 | Calcos `~에 있어서`, sujetos inanimados, pasivas dobles, aperturas de manual, fórmulas de contraste |
| Japonés | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 8 | Cierres evasivos (`ではないでしょうか`), calcos `静かに無視`, `〜することができます`, exceso de `あなた` |
| Chino simplificado | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 7 | `不是……而是……`, falsas aperturas francas, jerga vacía (`底层逻辑`/`抓手`), `进行+verbo`, `在当地` |
| Chino tradicional (Taiwán) | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 5 | Muletillas de IA y 29 filtros terminológicos China continental a Taiwán (`代碼`→`程式碼`, `緩存`→`快取`) |
| Español | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 7 | Calcos del inglés (`APIs`, `sumérgete`, `desbloquear potencial`), falsas dicotomías, gerundios de posterioridad |
| Alemán | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 6 | `nahtlos`/`Wandteppich`/`facettenreich`, aperturas genéricas, nominalización pesada |
| Francés | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 7 | `faire du sens`, `adresser un problème`, `pierre angulaire`, estilo disertación, contrastes binarios |
| Portugués (Brasil) | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 7 | `divisor de águas`/`mergulhar`, fugas de PT-PT (`ficheiro`/`utilizador`/`ecrã`), gerundismo final |

## Pruebas

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`tests/test_checker.py` ejecuta la suite unitaria de Python y las comprobaciones de paridad entre Python y Rust (incluidos todos los filtros `--genre`) cuando existe el binario `cli/target/debug/humanize-check`.

## Créditos y licencia

Todas las reglas, las guías de género, los scripts, el código Rust y las pruebas de este repositorio se escribieron desde cero. Consulta [CREDITS.md](../../CREDITS.md) para ver los proyectos de código abierto monolingües y debates de comunidades nativas que sirvieron de referencia.

Publicado bajo la [licencia MIT](../../LICENSE).
