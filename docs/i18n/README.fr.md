# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md) | [Español](README.es.md) | [Deutsch](README.de.md) | **Français** | [Português (BR)](README.pt-BR.md)

Un pack de skills pour agents de développement, livré avec deux vérificateurs équivalents en **Python (zéro dépendance)** et en **Rust (binaire unique)**, conçu pour éliminer les tics d'écriture IA et les calques de l'anglais dans **9 langues × 7 genres** :

- **9 langues** : `en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`
- **7 genres** : `ui` · `sns` · `deck` · `blog` · `email` · `report` · `docs`

Fonctionne avec **Claude Code**, **Codex**, **Antigravity CLI** et **Cursor**. Conçu à partir de flux réels de révision multilingue et d'analyses de communautés natives sur les marqueurs de prose générée par IA dans chaque langue.

## Fonctionnement

Cet outil ne fait pas de rechercher-remplacer aveugle et n'aplatit pas tous les textes sur un même ton sec. Son principe : **préserver l'objectif de chaque genre et retirer uniquement les tics d'IA**. Dans un post social (`sns`), il remplace les appels à l'action copiés-collés par une question ancrée dans le sujet au lieu de supprimer l'échange ; dans un support de présentation (`deck`), il condense les réserves défensives en une note factuelle concise. La boucle se déroule en trois étapes :

1. **Pré-analyse (`scan`)** : le vérificateur Python ou Rust lit le fichier (en ignorant les blocs de code et le code en ligne) et signale les alertes `warn` (clichés IA, anglicismes verbaux, mélanges régionaux, tics propres au genre) ainsi que les pistes `info` (indices de style dépendant du contexte) avec le numéro de ligne exact. Aucun fichier n'est modifié.
2. **Réécriture adaptée au genre** : votre agent lit à la fois [`rules/fr.md`](../../rules/fr.md) (ou la langue visée) et [`genres/<genre>.md`](../../genres/sns.md) avec le rapport d'analyse, puis reformule le texte pour qu'il convienne à la langue et au support.
3. **Contrôle final et fidélité (`scan` + `fidelity`)** : un nouveau passage de `scan --lang <code|auto> --genre <genre>` vérifie les alertes restantes, et `fidelity <original> <rewritten>` confirme que les chiffres, les URL, les notes de bas de page, les blocs de code, les champs YAML `slug`/`date`, les clés JSON et les variables `{n}` sont restés intacts. Les deux commandes retournent le code `1` en cas d'anomalie, prêtes pour la CI ou un hook pre-commit.

## Exemples en français

Chaque exemple ci-dessous conserve exactement les mêmes faits, la même portée et les mêmes chiffres (`fidelity` PASS) tout en ajustant le ton à chaque genre.

### 1. Texte produit et interface (`--genre ui`)

Avant :

```text
Titre : Un espace léger qui fait du sens pour adresser un problème courant et synchroniser vos projets de manière transparente.
État vide : Aucun projet n'existe encore. Créez-en un maintenant pour libérer tout le potentiel de votre équipe !
Erreur : Une erreur inattendue s'est produite. Veuillez aimablement réessayer ultérieurement.
```

Après :

```text
Titre : Un espace léger qui répond à un problème concret : gérer vos projets côte à côte.
État vide : Aucun projet pour l'instant. Ouvrez un dossier pour lancer votre première tâche.
Erreur : Impossible d'enregistrer la requête. Réessayez dans un instant.
```

Pourquoi ce changement : remplacement des anglicismes verbaux (`fait du sens`, `adresser un problème`), suppression des clichés marketing (`de manière transparente`, `libérer tout le potentiel`) et passage d'un message d'erreur bureaucratique (`Veuillez aimablement réessayer ultérieurement`) à une action claire.

### 2. Publication sociale (`--genre sns` · LinkedIn, X, Threads)

Avant :

```text
Soyons honnêtes. 🚀
Pour la productivité d'une équipe, il ne s'agit pas de la charge de travail, mais plutôt de réunions récurrentes inutiles.

Force est de constater que remplacer 4 réunions hebdomadaires par des documents asynchrones a économisé 3 heures par personne chaque semaine, confirmant que des règles claires jouent un rôle crucial pour décider plus vite :
✨ Annuler toute réunion sans ordre du jour écrit
✨ Consigner chaque décision dans un document de 5 lignes
✨ Garder les questions dans le fil du document

Travaillez plus intelligemment, pas plus dur. Qu'en pensez-vous ? Dites-le en commentaire ! 👇
```

Ce que le vérificateur signale :

```text
$ humanize-check scan --lang fr --genre sns sns-brouillon.md
sns-brouillon.md:1 [fr/GENRE-SNS-02/warn] 'Soyons honnêtes' -> Theatrical SNS opener; open directly with the concrete event, result, or observation.
sns-brouillon.md:2 [fr/FR-06/warn] "il ne s'agit pas de la charge de travail, mais plutôt de" -> Binarisme rhétorique d'IA ; formuler l'idée directement.
sns-brouillon.md:4 [fr/FR-01/warn] 'Force est de constater' -> Tournure stéréotypée d'IA en français.
sns-brouillon.md:4 [fr/FR-02/info] ', confirmant que' -> Participe présent en queue de phrase ; couper en deux phrases.
sns-brouillon.md:4 [fr/FR-04/warn] 'jouent un rôle crucial' -> Cliché emphatique ou calque de l'anglais.
sns-brouillon.md:9 [fr/GENRE-SNS-01/warn] 'Dites-le en commentaire' -> Copy-paste CTA cliché; keep engagement by replacing it with a specific question tied to the post.
Summary: 5 warn, 1 info across 1 file(s).
```

Après réécriture avec [`rules/fr.md`](../../rules/fr.md) + [`genres/sns.md`](../../genres/sns.md) :

```text
Remplacer 4 réunions hebdomadaires par de courts documents asynchrones a libéré 3 heures par personne chaque semaine.

Nous avons gardé trois règles simples : pas d'ordre du jour écrit, pas de réunion ; chaque décision tient dans un document de 5 lignes ; les questions restent dans le fil.

Supprimer ces réunions a accéléré les décisions dès la première semaine. Quelle réunion récurrente votre équipe a-t-elle supprimée en premier ?
```

Pourquoi ce changement : suppression de l'accroche théâtrale (`Soyons honnêtes. 🚀`), du binarisme rhétorique (`il ne s'agit pas de ... mais plutôt de`), du mur d'émojis et du slogan (`Travaillez plus intelligemment, pas plus dur`), tandis que le CTA générique (`Dites-le en commentaire !`) laisse place à une question précise liée au sujet au lieu de couper l'échange.

Vérification après édition :

```text
$ humanize-check scan --lang fr --genre sns --strict sns-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity sns-brouillon.md sns-final.md
PASS: fidelity invariants preserved.
```

### 3. Proposition / présentation (`--genre deck`)

Avant :

```text
Titre : Initiative d'optimisation de la latence API : impact attendu du cache en périphérie
Corps : Aux heures de pointe, 38% des requêtes du catalogue dépassent 800 ms. Cette approche incontournable introduit de manière transparente un cache en périphérie pour les 64% de trafic en lecture seule.
Note de bas de page : Remarque : les chiffres reposent sur un échantillon de 30 jours en préproduction et ne constituent pas des valeurs garanties en production. Le délai de déploiement de 2 semaines peut varier selon l'état de l'infrastructure.
```

Après :

```text
Titre : 38% des requêtes du catalogue aux heures de pointe dépassent 800 ms. Le cache en périphérie couvre les 64% en lecture seule.
Corps : Le pic de trafic sur le catalogue ralentit les pages de paiement. Mettre en cache les réponses en lecture seule en périphérie maintient la latence médiane sous 120 ms.
Note de bas de page : Échantillon de 30 jours en préproduction · déploiement standard en 2 semaines.
```

Pourquoi ce changement : transformation du titre à deux-points en conclusion lisible d'un coup d'œil, suppression des clichés (`incontournable`, `de manière transparente`) et condensation des réserves défensives (`ne constituent pas des valeurs garanties en production`, `peut varier selon`) en une seule ligne factuelle.

## Genres pris en charge (`--genre`)

| Genre | Guide | Objectif préservé | Ce qui est retiré |
| --- | --- | --- | --- |
| `ui` | [genres/ui.md](../../genres/ui.md) | Libellés courts, action suivante évidente | Calques littéraux d'interface, erreurs obséquieuses, états vides racoleurs |
| `sns` | [genres/sns.md](../../genres/sns.md) | Ton conversationnel, question contextuelle d'échange | Accroches théâtrales, listes d'émojis, faux contrastes, CTA copiés-collés |
| `deck` | [genres/deck.md](../../genres/deck.md) | Thèses lisibles vite, périmètre factuel | Titres à sous-titre, réserves défensives, formules B2B creuses |
| `blog` | [genres/blog.md](../../genres/blog.md) | Voix de l'auteur, argument complet et mesures | Préambules scolaires, sujets inanimés, conclusions plaquées |
| `email` | [genres/email.md](../../genres/email.md) | Courtoisie, demande explicite et échéance | Ouvertures figées (`J'espère que cet e-mail vous trouve bien`), formules serviles |
| `report` | [genres/report.md](../../genres/report.md) | Conclusion en tête (BLUF), responsables et dates | Appréciations vagues (`avancée globalement positive`), passif d'évitement |
| `docs` | [genres/docs.md](../../genres/docs.md) | Commandes exactes, valeurs par défaut et limites | Adjectifs marketing (`puissant et intuitif`), intros motivationnelles |

## Contenu du dépôt

- [`SKILL.md`](../../SKILL.md) : invariants communs de réécriture et routage sur **9 langues × 7 genres**.
- [`rules/patterns.json`](../../rules/patterns.json) : source unique contenant **83 règles regex** (11 règles communes dont 8 liées aux genres, plus 72 règles propres aux 9 langues), partagées à l'identique entre Python et Rust.
- [`rules/<lang>.md`](../../rules/fr.md) et [`genres/<genre>.md`](../../genres/ui.md) : guides de rédaction originaux pour chaque langue et chaque genre de document.
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py) : CLI Python 3 basé uniquement sur la bibliothèque standard pour un usage local immédiat.
- [`cli/`](../../cli/) (`humanize-check`) : CLI autonome en Rust (`regex`, `serde`, `serde_json`) qui embarque `rules/patterns.json` à la compilation et garantit la même sortie que la version Python (vérifiée en CI).
- [`install.sh`](../../install.sh) : installe le skill (`SKILL.md`, `rules/`, `genres/`, `scripts/`) dans `~/.agents/skills/humanize-multilingual` et crée les liens symboliques dans les dossiers d'agents détectés (`--uninstall` nettoie tout proprement).

## Démarrage rapide

### 1. Installer le skill d'agent (prêt à l'emploi avec Python 3)

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

Lancez le vérificateur Python directement ou demandez à votre agent d'utiliser `humanize-multilingual` :

```bash
# Analyser un fichier ou un dossier avec filtrage par langue et par genre
python3 scripts/check_humanize.py scan --lang fr --genre sns post.md
python3 scripts/check_humanize.py scan --lang auto --genre ui i18n/

# Vérifier que la réécriture a préservé tous les invariants
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. Optionnel : installer le CLI autonome en Rust (`humanize-check`)

```bash
cargo install --path cli
```

Le binaire accepte exactement les mêmes options (`--lang`, `--genre`, `--json`, `--strict`, `--patterns`) que le script Python :

```bash
humanize-check scan --lang fr --genre deck slides.md
humanize-check scan --lang auto --genre docs docs/
humanize-check fidelity original.md rewritten.md
```

### 3. Optionnel : ajouter votre propre style

Placez vos règles d'écriture dans `~/.agents/skills/humanize-multilingual/personal/`. Le skill lit `<langue>.md` (par exemple `fr.md`) après les guides fournis, puis relance une analyse avec `patterns.json`, au même format que [`rules/patterns.json`](../../rules/patterns.json). Ce dossier est conservé lors d'une réinstallation ou avec `--uninstall`, et Git l'ignore.

## Langues prises en charge (`--lang`)

Le fichier [`rules/patterns.json`](../../rules/patterns.json) regroupe **83 règles** : **11 règles communes** (3 générales et 8 par genre) et **72 règles spécifiques** réparties sur 9 langues.

| Langue | Code | README traduit | Guide de règles | Règles (`patterns.json`) | Points ciblés |
| --- | --- | --- | --- | --- | --- |
| Anglais | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 8 | Verbes emphatiques, évitement de la copule, marqueurs de discours 2025-2026, autorité floue, queues participiales |
| Coréen | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 17 | Calques `~에 있어서`, sujets inanimés, doubles passifs, ouvertures scolaires, formules de contraste |
| Japonais | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 8 | Fins évasives (`ではないでしょうか`), calques `静かに無視`, `〜することができます`, abus de `あなた` |
| Chinois simplifié | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 7 | `不是……而是……`, fausses confidences, jargon creux (`底层逻辑`/`抓手`), `进行+verbe`, `在当地` |
| Chinois traditionnel (Taïwan) | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 5 | Chevilles IA et 29 contrôles terminologiques Chine continentale vers Taïwan (`代碼`→`程式碼`, `緩存`→`快取`) |
| Espagnol | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 7 | Calques de l'anglais (`APIs`, `sumérgete`, `desbloquear potencial`), fausses dichotomies, gérondifs de fin de phrase |
| Allemand | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 6 | `nahtlos`/`Wandteppich`/`facettenreich`, introductions génériques, nominalisations lourdes |
| Français | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 7 | `faire du sens`, `adresser un problème`, `pierre angulaire`, remplissage de dissertation, contrastes binaires |
| Portugais (Brésil) | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 7 | `divisor de águas`/`mergulhar`, termes PT-PT (`ficheiro`/`utilizador`/`ecrã`), gérondifs en queue de phrase |

## Tests

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`tests/test_checker.py` lance la suite unitaire Python ainsi que les tests de parité Python/Rust (y compris tous les filtres `--genre`) dès que le binaire `cli/target/debug/humanize-check` est compilé.

## Crédits et licence

Tous les fichiers de règles, les guides de genre, les scripts, le code Rust et les tests de ce dépôt ont été écrits à partir de zéro. Consultez [CREDITS.md](../../CREDITS.md) pour la liste des projets open source monolingues et des échanges de communautés natives qui ont inspiré ce pack.

Distribué sous [licence MIT](../../LICENSE).
