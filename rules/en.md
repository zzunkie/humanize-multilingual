# English (`en`) De-Slop Rules

Write like a practitioner explaining what they built or measured, not like a press release or an essay outline.

## High-frequency AI tells to remove

1. **Inflated verbs and filler adjectives:** Cut or replace *delve*, *leverage* (verb), *utilize*, *seamlessly*, *effortlessly*, *robust*, *comprehensive*, *cutting-edge*, *game-changing*, *pivotal*, *landscape*, *tapestry*, *underscore*, *foster*, *harness* (as a marketing verb). Use plain verbs: *use*, *run*, *show*, *cut*, *keep*.
2. **Staged throat-clearing and rhetorical openers:** Delete "In today's fast-paced world", "Let's dive in", "Here's the thing", "The real question is", "Even more telling", "One honest caveat". Start directly with the claim, observation, or number.
3. **Stock negative-contrast formulas:** Break up repeated "It's not X, it's Y" and "Not only X, but also Y" sentences. If X is not a real misconception you need to rebut, state Y directly.
4. **Participial tails (`-ing` tack-ons):** Watch for sentences ending in `, confirming that...`, `, highlighting the importance of...`, `, ensuring that...`, `, enabling developers to...`. Split into a concrete second sentence or cut the tail if it only restates the first half.
5. **Mechanical triads and bold-colon lists:** Avoid defaulting to three parallel adjectives ("fast, reliable, and scalable") or turning every paragraph into `- **Label:** explanation` bullets when plain prose reads faster.
6. **Summary-wrap endings:** Cut "In conclusion", "Ultimately", "Going forward", and moralizing final sentences. End on the last concrete fact or takeaway.
7. **Punctuation:** Replace em dashes (`—`) with commas, parentheses, or periods. Cut filler `actually`, `basically`, `essentially`, `fundamentally`, and `in practice` unless they carry real contrast.
8. **Copula avoidance and false ranges:** Use plain *is* / *has* instead of *serves as a testament/cornerstone*, *stands as*, or *boasts a*. Avoid "from X to Y" pairs that are not an actual scale ("from tiny scripts to enterprise clouds").
9. **2025–2026 discourse markers and vague consensus:** Strip *at its core*, *let's unpack*, *worth noting that*, *the kicker is*, *quietly became/powers*, *industry experts note*, and engagement-bait sign-offs ("Curious how everyone handles this?"). Vary sentence length instead of writing uniform 18-word blocks.
10. **Clustered physical-action metaphors:** One punchy metaphor (`lay the foundation for`, `move the needle`, `double down on`, `rip out`, `carve out`, `lock in`) is fine; stacking four or five in one doc reads like an LLM essay template. Use plain verbs (*prepare*, *improve*, *focus*, *replace*, *finalize*, *drop*) for most actions.
11. **Awkward tool-as-agent phrasing and audit-report jargon:** Write "production logs showed" instead of "the database confirmed our hypothesis", and cut stiff formalisms (`preliminary assessment indicates`, `warrants further deliberation`, `attributable variance`) in favor of plain operational wording.
12. **Internal caveat memos as headlines and macro rhythm cloning:** Do not promote routine caveats ("Caveats and Limitations", "What This Data Does Not Prove") into big slide or section titles to perform objectivity, and do not repeat the same headline template, 4-column KPI cards, or `01/02` pill badges across consecutive slides or sections. (Note: ordinary English idioms like *reduce friction*, *hit a ceiling*, *root cause*, or *end-to-end* are natural in English; only flag their literal calques in non-English targets.)

## Examples

- **Before:** "In practice, the real win showed up *during* peak traffic, confirming that edge caching seamlessly reduces database load."
- **After:** "The drop showed up during peak traffic, not at idle. Caching read-only queries at the edge cut database CPU by half."

- **Before:** "It's not just a note app; it's a comprehensive workspace that empowers teams to leverage shared documents effortlessly."
- **After:** "Teams edit specs, meeting notes, and project checklists in one shared workspace without switching tools."
