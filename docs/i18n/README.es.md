# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md) | **Español** | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português (BR)](README.pt-BR.md)

Un paquete de skills para agentes de programación con dos analizadores equivalentes en **Python (sin dependencias externas)** y **Rust (binario único)** para eliminar tics de IA y calcos del inglés en **9 idiomas**:

`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`

Compatible con **Claude Code**, **Codex**, **Antigravity CLI** y **Cursor**. Nació durante la edición del sitio de producto en 9 idiomas y 117 entradas de blog localizadas de [Yardlet](https://github.com/zzunkie/yardlet), y se afinó con investigación de comunidades nativas sobre patrones de escritura de IA en cada idioma.

## Cómo funciona

Esta herramienta no hace buscar y reemplazar a ciegas ni bloquea la escritura por defecto. Ejecuta un ciclo de revisión en tres pasos:

1. **Escaneo previo (`scan`)**: el analizador en Python o Rust lee el archivo (omite automáticamente bloques de código delimitados y código en línea) y marca avisos `warn` (clichés de IA de alta confianza, calcos del inglés, siglas con plural anglicado, mezclas regionales) y sugerencias `info` (pistas de estilo dependientes del contexto) con el número de línea exacto. El analizador nunca modifica archivos.
2. **Reescritura asistida**: tu agente de programación lee la guía correspondiente en [`rules/es.md`](../../rules/es.md) (o el idioma objetivo) junto con el informe del escaneo y reescribe el texto para que suene redactado directamente en español por un desarrollador.
3. **Verificación posterior y fidelidad (`scan` + `fidelity`)**: volver a ejecutar `scan` confirma que no quedan avisos, y `fidelity <original> <rewritten>` comprueba que se mantuvieron intactos los números, las URL, las notas al pie, los bloques de código, los campos YAML `slug`/`date`, las claves JSON y los marcadores `{n}`. Ambos comandos devuelven código de salida `1` si detectan fallos, por lo que puedes integrarlos en CI o en hooks de pre-commit.

## Ejemplos en español

### 1. Texto de producto e interfaz (`ui-copy.md`)

Antes:

```text
Cabe destacar que esta solución integral conecta tus CLIs sin fisuras, permitiendo desbloquear todo su potencial en cada repositorio.
No se trata solo de abrir terminales, sino también de coordinar varias APIs locales desde una sola vista.
```

Qué marca el analizador:

```text
$ humanize-check scan --lang es ui-copy.md
ui-copy.md:1 [es/ES-01/warn] 'Cabe destacar' -> Muletilla o adjetivo inflado de IA.
ui-copy.md:1 [es/ES-01/warn] 'solución integral' -> Muletilla o adjetivo inflado de IA.
ui-copy.md:1 [es/ES-01/warn] 'sin fisuras' -> Muletilla o adjetivo inflado de IA.
ui-copy.md:1 [es/ES-02/warn] 'CLIs' -> Plural anglicado en sigla; en español usar el artículo plural (las CLI, las API).
ui-copy.md:1 [es/ES-03/info] ', permitiendo' -> Gerundio de posterioridad; conviene dividir la oración.
ui-copy.md:1 [es/ES-04/warn] 'desbloquear todo su potencial' -> Calco del inglés o frase cliché de IA.
ui-copy.md:2 [es/ES-02/warn] 'APIs' -> Plural anglicado en sigla; en español usar el artículo plural (las CLI, las API).
ui-copy.md:2 [es/ES-05/warn] 'No se trata solo de abrir terminales, sino también de' -> Falsa dicotomía retórica ('no es X, sino Y'); describir directamente.
Summary: 7 warn, 1 info across 1 file(s).
```

Después de reescribir con [`rules/es.md`](../../rules/es.md):

```text
Abre varias CLI de agentes en paralelo desde una sola ventana, sin wrappers ni cambios en tu configuración.
Cada sesión conserva su historial, sus credenciales y sus llamadas a las API locales por separado.
```

### 2. Párrafo de blog técnico (`blog-post.md`)

Antes:

```text
En el panorama tecnológico actual, ejecutar llamadas a herramientas dentro del sandbox desempeña un papel crucial para reducir el tamaño del contexto.
Es importante señalar que filtrar las respuestas antes de enviarlas al modelo optimiza el consumo, confirmando que menos ruido mejora la latencia.
En resumen, el promedio bajó de 12 028 B a 2 278 B en 3 548 ejecuciones.
```

Qué marca el analizador:

```text
$ humanize-check scan --lang es blog-post.md
blog-post.md:1 [es/ES-04/warn] 'En el panorama tecnológico' -> Calco del inglés o frase cliché de IA.
blog-post.md:1 [es/ES-04/warn] 'desempeña un papel crucial' -> Calco del inglés o frase cliché de IA.
blog-post.md:2 [es/ES-01/warn] 'Es importante señalar que' -> Muletilla o adjetivo inflado de IA.
blog-post.md:2 [es/ES-03/info] ', confirmando' -> Gerundio de posterioridad; conviene dividir la oración.
blog-post.md:3 [es/ES-06/info] 'En resumen,' -> Cierre escolar repetitivo; terminar en el último hecho concreto.
Summary: 3 warn, 2 info across 1 file(s).
```

Después de reescribir con [`rules/es.md`](../../rules/es.md):

```text
Ejecutar cadenas de llamadas dentro del sandbox deja fuera del contexto los resultados intermedios sin procesar.
Al filtrar la salida antes de devolverla al modelo, el tamaño medio de respuesta bajó de 12 028 B a 2 278 B en 3 548 ejecuciones.
```

Verificación posterior:

```text
$ humanize-check scan --lang es --strict blog-post-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity blog-post.md blog-post-final.md
PASS: fidelity invariants preserved.
```

## Qué incluye el repositorio

- [`SKILL.md`](../../SKILL.md): invariantes compartidas de edición (sin cifras inventadas, conservación de bloques de código, front matter YAML, enlaces, notas al pie y claves JSON) y enrutamiento por idioma.
- [`rules/patterns.json`](../../rules/patterns.json): fuente única de verdad con **59 reglas regex** (3 comunes y 56 específicas para los 9 idiomas), compartida entre Python y Rust.
- [`rules/<lang>.md`](../../rules/es.md): guías de estilo para cada uno de los 9 idiomas sobre clichés de IA, calcos del inglés, diferencias regionales (`zh-Hant` Taiwán frente a `zh-Hans`, `pt-BR` frente a portugués europeo) y ejemplos antes/después.
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py): CLI en Python 3 usando solo la biblioteca estándar, listo para ejecutarse al instante.
- [`cli/`](../../cli/) (`humanize-check`): CLI independiente en Rust (`regex`, `serde`, `serde_json`) que incrusta `rules/patterns.json` en tiempo de compilación y mantiene paridad exacta de salida con Python (verificada en CI).
- [`install.sh`](../../install.sh): instala el skill en `~/.agents/skills/humanize-multilingual` y crea enlaces simbólicos en los directorios de agentes detectados (`--uninstall` lo elimina por completo).

## Inicio rápido

### 1. Instalar el skill para agentes (funciona de inmediato con Python 3)

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

Luego pídele a tu agente que revise un archivo o carpeta de idioma con el skill `humanize-multilingual`, o ejecuta directamente el script de Python:

```bash
# Escanear un archivo o directorio (detecta el idioma por ruta o escritura)
python3 scripts/check_humanize.py scan path/to/posts/

# Escanear un idioma concreto con salida JSON
python3 scripts/check_humanize.py scan --lang es --json i18n/es.json

# Comprobar que la edición respetó todas las invariantes
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. Opcional: instalar el CLI independiente en Rust (`humanize-check`)

Si quieres un binario nativo rápido para pipelines de CI, hooks de pre-commit o repositorios con muchos idiomas:

```bash
cargo install --path cli
```

El binario acepta los mismos parámetros y esquema JSON que el script de Python e incluye `rules/patterns.json` compilado dentro (puedes sobrescribirlo con `--patterns ruta/a/custom.json`):

```bash
humanize-check scan path/to/posts/
humanize-check scan --lang es --strict docs/es/
humanize-check fidelity original.md rewritten.md
```

## Idiomas admitidos

El conjunto reúne **59 reglas** en [`rules/patterns.json`](../../rules/patterns.json): **3 reglas comunes** (`COMMON-01` a `COMMON-03`) y **56 reglas específicas** repartidas entre los 9 idiomas.

| Idioma | Código | README traducido | Guía de reglas | Reglas (`patterns.json`) | Enfoque principal |
| --- | --- | --- | --- | --- | --- |
| Inglés | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 7 | Verbos inflados, rodeos de cópula, marcadores de discurso 2025-2026, autoridad vaga, colas de participio |
| Coreano | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 9 | Calcos `~에 있어서`, sujetos inanimados, pasivas dobles, aperturas de manual, fórmulas de contraste |
| Japonés | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 7 | Cierres evasivos (`ではないでしょうか`), calcos `静かに無視`, `〜することができます`, exceso de `あなた` |
| Chino simplificado | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 6 | `不是……而是……`, falsas aperturas francas, jerga vacía (`底层逻辑`/`抓手`), `进行+verbo`, `在当地` |
| Chino tradicional (Taiwán) | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 4 | Muletillas de IA y 29 filtros terminológicos China continental a Taiwán (`代碼`→`程式碼`, `緩存`→`快取`) |
| Español | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 6 | Calcos del inglés (`CLIs`, `sumérgete`, `desbloquear potencial`), falsas dicotomías, gerundios de posterioridad |
| Alemán | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 5 | `nahtlos`/`Wandteppich`/`facettenreich`, aperturas genéricas, nominalización pesada |
| Francés | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 6 | `faire du sens`, `adresser un problème`, `pierre angulaire`, estilo disertación, contrastes binarios |
| Portugués (Brasil) | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 6 | `divisor de águas`/`mergulhar`, fugas de PT-PT (`ficheiro`/`utilizador`/`ecrã`), gerundismo final |

## Pruebas

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`tests/test_checker.py` ejecuta la suite unitaria de Python y las comprobaciones de paridad entre Python y Rust cuando existe el binario `cli/target/debug/humanize-check`.

## Créditos y licencia

Todas las reglas, los scripts, el código Rust y las pruebas de este repositorio se escribieron desde cero. Consulta [CREDITS.md](../../CREDITS.md) para ver los proyectos de código abierto monolingües y debates de comunidades nativas que sirvieron de referencia.

Publicado bajo la [licencia MIT](../../LICENSE).
