# Français (`fr`): Règles de réécriture

Supprime les calques de l'anglais et les tournures stéréotypées d'IA pour obtenir un français sobre, précis et naturel.

## Tics d'IA et calques fréquents

1. **Expressions gonflées et chevilles d'IA:** Éliminer « de manière transparente », « sans couture », « fluide », « robuste », « incontournable », « crucial », « force est de constater », « il convient de noter », « en effet », « par ailleurs », « en somme », « au-delà de X, c'est Y ».
2. **Calques syntaxiques de l'anglais:**
   - Éviter les adverbes en `-ment` empilés et les participes présents en fin de phrase (`..., confirmant ainsi que...`, `..., permettant de...`). Couper en deux phrases nettes.
   - Préférer les verbes directs aux nominalisations lourdes (`effectuer une mesure` → `mesurer`, `fournir une prise en charge` → `prendre en charge`).
   - Conserver les termes techniques courants des développeurs francophones (`API`, `diff`, `hook`, `wrapper`, `prompt`) sans sur-traduire.
3. **Typographie et ponctuation:** Pas de tiret cadratin (U+2014) à l'anglaise dans la prose courante ; utiliser la virgule, les parenthèses ou le point. Respecter la casse française dans les titres (seul le premier mot et les noms propres prennent une majuscule).
4. **Rythme:** Varier la longueur des phrases, supprimer les annonces de plan (« Dans cet article, nous allons voir… ») et les conclusions moralisatrices.
5. **Anglicismes verbaux et style « dissertation »:** Bannir *faire (du) sens* (→ *avoir du sens* / *être logique*), *adresser un problème* (→ *traiter* / *corriger*, réserver *adresser* au réseau ou à la mémoire), *plonger dans*, *pierre angulaire*, *au cœur de*, *véritable catalyseur* et le binarisme systématique (*« Ce n'est pas seulement X, c'est aussi Y »*). Éviter les sous-titres en questions rhétoriques et les sections *Conclusion* qui paraphrasent l'article.
6. **Calques verbaux et métaphores littérales de l'anglais:** Ne pas décalquer mot pour mot des expressions anglaises (*reduce friction*, *leverage*, *root cause*, *hit a ceiling*, *end-to-end*) lorsqu'une formulation française directe existe.
   - Ex.: `réduire la friction` → `simplifier le parcours` ou `supprimer des étapes` ; `faire levier sur` → `s'appuyer sur` ou `exploiter` ; `cause racine` → `cause principale` ou `origine du problème` ; `plafond` → `palier` ou `stagnation` ; `mesure de bout en bout` → `suivi sur l'ensemble du parcours`.
7. **Surenchère de métaphores physiques:** Une image concrète isolée (`poser les fondations de`, `faire bouger les lignes`, `casser les silos`) passe bien, mais en empiler plusieurs dans un même document trahit aussitôt un texte généré par IA. Préférer des verbes simples et précis (`préparer`, `améliorer`, `remplacer`, `fixer`).
8. **Sujets inanimés et couplages artificiels outil-action:** Ne pas transformer une base de données, un outil ou un document en acteur artificiel d'une décision humaine.
   - Ex.: `la base de données a confirmé notre hypothèse` → `nous avons vérifié l'hypothèse sur les données réelles` ; `3 spécifications se sont chevauchées` → `nous avons réuni 3 spécifications dans un même parcours`.
9. **Jargon d'audit ou de rapport hors de propos:** Éviter le lexique administratif ou universitaire trop lourd dans des documents opérationnels.
   - Ex.: `mérite une analyse approfondie` → `reste à vérifier` ; `suggère une corrélation significative` → `montre un lien net` ; `le jour ouvré suivant` (quand on veut simplement dire le lendemain) → `le lendemain`.
10. **Notes internes de prudence promues en titres:** Ne pas transformer des remarques défensives (« Limites et mises en garde », « Ce que ces données ne prouvent pas ») en grands titres de section ou de diapositive pour afficher sa rigueur. Séparer simplement les faits vérifiés des tests encore en cours.
11. **Clonage de rythme et de mise en page d'une section à l'autre:** Même si chaque phrase prise à part semble correcte, répéter la même formule de titre sur toutes les diapositives, aligner systématiquement quatre grandes cartes KPI en haut de page ou multiplier les pastilles `01/02` signe immédiatement un gabarit d'IA. Alterner titres nominaux et phrases courtes, et ne garder les cartes chiffrées que pour de vrais résultats.

## Exemple

- **Avant:** « Force est de constater que cet outil robuste permet de synchroniser plusieurs bases de données de manière transparente, offrant ainsi un gain considérable. »
- **Après:** « L'outil synchronise plusieurs bases de données depuis un seul fichier de configuration, sans étape manuelle. »
