# Français (`fr`): Règles de réécriture

Supprime les calques de l'anglais et les tournures stéréotypées d'IA pour obtenir un français technique sobre, précis et naturel.

## Tics d'IA et calques fréquents

1. **Expressions gonflées et chevilles d'IA:** Éliminer « de manière transparente », « sans couture », « fluide », « robuste », « incontournable », « crucial », « force est de constater », « il convient de noter », « en effet », « par ailleurs », « en somme », « au-delà de X, c'est Y ».
2. **Calques syntaxiques de l'anglais:**
   - Éviter les adverbes en `-ment` empilés et les participes présents en fin de phrase (`..., confirmant ainsi que...`, `..., permettant de...`). Couper en deux phrases nettes.
   - Préférer les verbes directs aux nominalisations lourdes (`effectuer une mesure` → `mesurer`, `fournir une prise en charge` → `prendre en charge`).
   - Conserver les termes techniques courants des développeurs francophones (`CLI`, `diff`, `hook`, `wrapper`, `worktree`, `prompt`) sans sur-traduire.
3. **Typographie et ponctuation:** Pas de tiret cadratin (U+2014) à l'anglaise dans la prose courante ; utiliser la virgule, les parenthèses ou le point. Respecter la casse française dans les titres (seul le premier mot et les noms propres prennent une majuscule).
4. **Rythme:** Varier la longueur des phrases, supprimer les annonces de plan (« Dans cet article, nous allons voir… ») et les conclusions moralisatrices.
5. **Anglicismes verbaux et style « dissertation »:** Bannir *faire (du) sens* (→ *avoir du sens* / *être logique*), *adresser un problème* (→ *traiter* / *corriger*, réserver *adresser* au réseau ou à la mémoire), *plonger dans*, *pierre angulaire*, *au cœur de*, *véritable catalyseur* et le binarisme systématique (*« Ce n'est pas seulement X, c'est aussi Y »*). Éviter les sous-titres en questions rhétoriques et les sections *Conclusion* qui paraphrasent l'article.
6. **Calques verbaux et métaphores littérales de l'anglais:** Ne pas décalquer mot pour mot des verbes ou images de produit anglais (*translate*, *land*, *root cause*, *ceiling*, *end-to-end*) lorsqu'une formulation française directe existe.
   - Ex.: `traduire un PRD en écrans` → `décliner un PRD en écrans` ou `concevoir les écrans à partir du PRD` ; `atterrissage` (pour *landing*) → `arrivée` ou `entrée` ; `cause racine` → `cause principale` ou `origine du problème` ; `plafond` (pour *ceiling*) → `palier` ou `stagnation` ; `mesure de bout en bout` → `suivi de l'arrivée jusqu'à l'achat`.
7. **Surenchère de verbes d'action physique:** Une métaphore concrète isolée (*close*, *lock*, *cut*, *lay down*, *absorb*, *rip up*) peut donner du relief, mais en empiler quatre ou cinq dans un même document trahit aussitôt un texte généré par IA. Préférer des verbes simples et précis.
   - Ex.: `clôturé comme un échec` → `arrêté` ou `abandonné` ; `verrouillé les critères` → `fixé les critères` ; `coupé 3 éléments` → `écarté 3 points` ; `posé les fondations` → `préparé le terrain` ou `mis en place la base` ; `absorbé dans` → `intégré dans` ; `sans tout éventrer` / `sans tout casser` → `sans refonte complète`.
8. **Sujets inanimés et couplages artificiels outil-action:** Ne pas transformer une base de données, un outil ou un document en acteur ou en moyen maladroit d'une décision produit.
   - Ex.: `résultat confirmé via la base de production` → `résultat vérifié sur les données réelles en production` ; `3 PRD se sont chevauchés` → `nous avons réuni 3 spécifications dans un même parcours`.
9. **Jargon d'audit ou de tribunal hors de propos:** Éviter le lexique judiciaire, universitaire ou d'audit interne dans des documents opérationnels, ainsi que les commentaires auto-satisfaits du type « auto-rejeté ». Employer les mots courants du métier.
   - Ex.: `auto-rejeté` / `écarté par nos soins en interne` → `isolé de l'effet d'interface` ou `exclu du calcul` ; `mauvaise agrégation` → `erreur de comptage` ou `mauvais classement` ; `jugement réservé` → `encore en cours d'évaluation` ; `le jour ouvré suivant` → `le lendemain`.
10. **Notes internes de prudence promues en titres:** Ne pas transformer des remarques défensives internes (« Indicateurs que nous avons choisi de ne pas compter / jugement réservé », « Attention à l'illusion d'optique ») en grands titres de section ou de diapositive pour jouer la carte de la transparence. Séparer simplement les faits vérifiés des tests encore en cours.
11. **Clonage de rythme et de mise en page d'une section à l'autre:** Même si chaque phrase prise à part semble correcte, répéter la même structure (`[Proposition A], [Proposition B] a livré X.`) sur quinze diapositives, aligner systématiquement quatre grandes cartes KPI en haut de page ou multiplier les pastilles `01/02` signe immédiatement un gabarit d'IA. Alterner titres nominaux (`Validation et arrêt du test`) et phrases courtes (`Le goulot d'étranglement venait du panier.`), et ne garder les cartes chiffrées que pour de vrais résultats.

## Exemple

- **Avant:** « Force est de constater que cet outil robuste permet d'exécuter plusieurs CLI de manière transparente, offrant ainsi un gain considérable. »
- **Après:** « Plusieurs CLI tournent côte à côte dans une même fenêtre, sans hook ni modification de leurs réglages. »
