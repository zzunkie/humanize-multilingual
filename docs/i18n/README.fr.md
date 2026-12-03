# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md) | [Español](README.es.md) | [Deutsch](README.de.md) | **Français** | [Português (BR)](README.pt-BR.md)

Un pack de skills pour agents de développement, livré avec deux vérificateurs équivalents en **Python (zéro dépendance)** et en **Rust (binaire unique)**, conçu pour éliminer les tics d'écriture IA et les calques de l'anglais dans **9 langues** :

`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`

Fonctionne avec **Claude Code**, **Codex**, **Antigravity CLI** et **Cursor**. Créé lors de la révision du site produit en 9 langues et des 117 articles de blog localisés de [Yardlet](https://github.com/zzunkie/yardlet), puis affiné à partir des analyses de communautés natives sur les marqueurs de prose générée par IA dans chaque langue.

## Fonctionnement

Cet outil ne fait pas de rechercher-remplacer aveugle et ne bloque pas la rédaction par principe. Il applique une boucle de relecture en trois étapes :

1. **Pré-analyse (`scan`)** : le vérificateur Python ou Rust lit le fichier (en ignorant automatiquement les blocs de code et le code en ligne) et signale les alertes `warn` (clichés IA nets, anglicismes verbaux, calques syntaxiques, mélanges régionaux) ainsi que les pistes `info` (indices de style dépendant du contexte) avec le numéro de ligne exact. Aucun fichier n'est modifié.
2. **Réécriture par l'agent** : votre agent lit le guide correspondant dans [`rules/fr.md`](../../rules/fr.md) (ou la langue visée) avec le rapport d'analyse, puis reformule le texte pour qu'il se lise comme un texte rédigé directement en français par un développeur.
3. **Contrôle final et fidélité (`scan` + `fidelity`)** : un nouveau passage de `scan` vérifie qu'il ne reste plus d'alertes, et `fidelity <original> <rewritten>` confirme que les chiffres, les URL, les notes de bas de page, les blocs de code, les champs YAML `slug`/`date`, les clés JSON et les variables `{n}` sont restés intacts. Les deux commandes retournent le code `1` en cas d'anomalie, ce qui permet de les brancher en CI ou en hook pre-commit.

## Exemples en français

Chaque exemple ci-dessous conserve exactement les mêmes faits, la même portée et les mêmes chiffres (`fidelity` PASS) tout en retirant les clichés d'IA et les calques de l'anglais.

### 1. Texte produit et interface (`page-produit.md`)

Avant :

```text
Réunir ses terminaux dans une seule fenêtre Mac fait du sens pour adresser un problème courant : cet outil incontournable lance plusieurs CLI d'agents côte à côte de manière transparente, sans hook ni modification de vos réglages.
```

Ce que le vérificateur signale :

```text
$ humanize-check scan --lang fr page-produit.md
page-produit.md:1 [fr/FR-01/warn] 'incontournable' -> Tournure stéréotypée d'IA en français.
page-produit.md:1 [fr/FR-01/warn] 'de manière transparente' -> Tournure stéréotypée d'IA en français.
page-produit.md:1 [fr/FR-03/warn] 'fait du sens' -> Anglicisme verbal ('faire sens' -> avoir du sens ; 'adresser un problème' -> traiter/corriger).
page-produit.md:1 [fr/FR-03/warn] 'adresser un problème' -> Anglicisme verbal ('faire sens' -> avoir du sens ; 'adresser un problème' -> traiter/corriger).
Summary: 4 warn, 0 info across 1 file(s).
```

Après réécriture avec [`rules/fr.md`](../../rules/fr.md) :

```text
Réunir ses terminaux dans une seule fenêtre Mac a du sens pour corriger un problème courant : l'application lance plusieurs CLI d'agents côte à côte, sans hook ni modification de vos réglages.
```

Pourquoi ce changement : remplacement des anglicismes verbaux (`fait du sens` → `a du sens`, `adresser un problème` → `corriger un problème`) et suppression des clichés (`incontournable`, `de manière transparente`) avec des verbes directs.

### 2. Paragraphe d'article technique (`article-blog.md`)

Avant :

```text
Il convient de noter qu'un taux élevé de succès du cache joue un rôle crucial pour maîtriser le budget en tokens.
Pourtant, sur 8 jours de sessions, ce n'est pas seulement le volume de lectures qui compte, c'est aussi le prix de chaque échec : les lectures du cache représentaient 98% des tokens mais seulement 52% du coût total, confirmant que les défauts de cache pèsent lourd sur la facture.
Chaque défaut déclenche une écriture dans le cache bien plus coûteuse qu'une lecture.
```

Ce que le vérificateur signale :

```text
$ humanize-check scan --lang fr article-blog.md
article-blog.md:1 [fr/FR-01/warn] 'Il convient de noter' -> Tournure stéréotypée d'IA en français.
article-blog.md:1 [fr/FR-04/warn] 'joue un rôle crucial' -> Cliché emphatique ou calque de l'anglais.
article-blog.md:2 [fr/FR-02/info] ', confirmant que' -> Participe présent en queue de phrase ; couper en deux phrases.
article-blog.md:2 [fr/FR-06/warn] "ce n'est pas seulement le volume de lectures qui compte, c'est aussi" -> Binarisme rhétorique d'IA ; formuler l'idée directement.
Summary: 3 warn, 1 info across 1 file(s).
```

Après réécriture avec [`rules/fr.md`](../../rules/fr.md) (même progression en trois phrases, mêmes chiffres) :

```text
On s'attendrait à ce qu'un taux élevé de succès du cache limite le budget en tokens, mais 8 jours de sessions montrent autre chose.
Les lectures du cache représentaient 98% des tokens, pour seulement 52% du coût total.
Chaque défaut de cache impose une écriture bien plus coûteuse qu'une lecture, et ce sont ces écritures qui pèsent lourd sur la facture.
```

Pourquoi ce changement : suppression des tournures de dissertation (`Il convient de noter`, `joue un rôle crucial`), du binarisme rhétorique (`ce n'est pas seulement ... c'est aussi`) et du participe en queue de phrase (`, confirmant que`), tout en gardant les trois phrases, le raisonnement et les chiffres exacts (`8`, `98%`, `52%`).

Vérification après édition :

```text
$ humanize-check scan --lang fr --strict article-blog-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity article-blog.md article-blog-final.md
PASS: fidelity invariants preserved.
```

## Contenu du dépôt

- [`SKILL.md`](../../SKILL.md) : invariants communs de réécriture (aucun chiffre inventé, préservation des blocs de code, du front matter Markdown, des URL, des notes de bas de page et des clés JSON) et routage par langue.
- [`rules/patterns.json`](../../rules/patterns.json) : source unique contenant **59 règles regex** (3 communes et 56 propres aux 9 langues), partagées à l'identique entre Python et Rust.
- [`rules/<lang>.md`](../../rules/fr.md) : guides de rédaction pour chacune des 9 langues couvrant les clichés IA, les calques de l'anglais, les usages régionaux (`zh-Hant` Taïwan vs `zh-Hans`, `pt-BR` vs portugais européen) et des exemples avant/après.
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py) : CLI Python 3 basé uniquement sur la bibliothèque standard pour un usage local immédiat.
- [`cli/`](../../cli/) (`humanize-check`) : CLI autonome en Rust (`regex`, `serde`, `serde_json`) qui embarque `rules/patterns.json` à la compilation et garantit la même sortie que la version Python (vérifiée en CI).
- [`install.sh`](../../install.sh) : installe le skill dans `~/.agents/skills/humanize-multilingual` et crée les liens symboliques dans les dossiers d'agents détectés (`--uninstall` nettoie tout proprement).

## Démarrage rapide

### 1. Installer le skill d'agent (prêt à l'emploi avec Python 3)

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

Demandez ensuite à votre agent de corriger un fichier ou un dossier de langue avec le skill `humanize-multilingual`, ou lancez directement le script Python :

```bash
# Analyser un fichier ou un dossier (détection automatique via le chemin ou l'écriture)
python3 scripts/check_humanize.py scan path/to/posts/

# Analyser une langue précise avec sortie JSON
python3 scripts/check_humanize.py scan --lang fr --json i18n/fr.json

# Vérifier que la réécriture a préservé tous les invariants
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. Optionnel : installer le CLI autonome en Rust (`humanize-check`)

Si vous préférez un binaire natif rapide pour vos pipelines CI, vos hooks pre-commit ou un dépôt multilingue volumineux :

```bash
cargo install --path cli
```

Le binaire accepte les mêmes options et le même schéma JSON que le script Python et embarque `rules/patterns.json` pour tourner depuis n'importe quel dossier (surcharge possible via `--patterns chemin/custom.json`) :

```bash
humanize-check scan path/to/posts/
humanize-check scan --lang fr --strict docs/fr/
humanize-check fidelity original.md rewritten.md
```

## Langues prises en charge

Le fichier [`rules/patterns.json`](../../rules/patterns.json) regroupe **59 règles** : **3 règles communes** (`COMMON-01` à `COMMON-03`) et **56 règles spécifiques** réparties sur 9 langues.

| Langue | Code | README traduit | Guide de règles | Règles (`patterns.json`) | Points ciblés |
| --- | --- | --- | --- | --- | --- |
| Anglais | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 7 | Verbes emphatiques, évitement de la copule, marqueurs de discours 2025-2026, autorité floue, queues participiales |
| Coréen | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 9 | Calques `~에 있어서`, sujets inanimés, doubles passifs, ouvertures scolaires, formules de contraste |
| Japonais | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 7 | Fins évasives (`ではないでしょうか`), calques `静かに無視`, `〜することができます`, abus de `あなた` |
| Chinois simplifié | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 6 | `不是……而是……`, fausses confidences, jargon creux (`底层逻辑`/`抓手`), `进行+verbe`, `在当地` |
| Chinois traditionnel (Taïwan) | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 4 | Chevilles IA et 29 contrôles terminologiques Chine continentale vers Taïwan (`代碼`→`程式碼`, `緩存`→`快取`) |
| Espagnol | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 6 | Calques de l'anglais (`CLIs`, `sumérgete`, `desbloquear potencial`), fausses dichotomies, gérondifs de fin de phrase |
| Allemand | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 5 | `nahtlos`/`Wandteppich`/`facettenreich`, introductions génériques, nominalisations lourdes |
| Français | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 6 | `faire du sens`, `adresser un problème`, `pierre angulaire`, remplissage de dissertation, contrastes binaires |
| Portugais (Brésil) | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 6 | `divisor de águas`/`mergulhar`, termes PT-PT (`ficheiro`/`utilizador`/`ecrã`), gérondifs en queue de phrase |

## Tests

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`tests/test_checker.py` lance la suite unitaire Python ainsi que les tests de parité Python/Rust dès que le binaire `cli/target/debug/humanize-check` est compilé.

## Crédits et licence

Tous les fichiers de règles, les scripts, le code Rust et les tests de ce dépôt ont été écrits à partir de zéro. Consultez [CREDITS.md](../../CREDITS.md) pour la liste des projets open source monolingues et des échanges de communautés natives qui ont inspiré ce pack.

Distribué sous [licence MIT](../../LICENSE).
