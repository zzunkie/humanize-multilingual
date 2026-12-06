# English (`en`) De-Slop Rules

Write like an engineer explaining what they built or measured, not like a press release or an essay outline.

## High-frequency AI tells to remove

1. **Inflated verbs and filler adjectives:** Cut or replace *delve*, *leverage* (verb), *utilize*, *seamlessly*, *effortlessly*, *robust*, *comprehensive*, *cutting-edge*, *game-changing*, *pivotal*, *landscape*, *tapestry*, *underscore*, *foster*, *harness* (when not referring to an agent harness). Use plain verbs: *use*, *run*, *show*, *cut*, *keep*.
2. **Staged throat-clearing and rhetorical openers:** Delete "In today's fast-paced world", "Let's dive in", "Here's the thing", "The real question is", "Even more telling", "One honest caveat". Start directly with the claim, observation, or number.
3. **Stock negative-contrast formulas:** Break up repeated "It's not X, it's Y" and "Not only X, but also Y" sentences. If X is not a real misconception you need to rebut, state Y directly.
4. **Participial tails (`-ing` tack-ons):** Watch for sentences ending in `, confirming that...`, `, highlighting the importance of...`, `, ensuring that...`, `, enabling developers to...`. Split into a concrete second sentence or cut the tail if it only restates the first half.
5. **Mechanical triads and bold-colon lists:** Avoid defaulting to three parallel adjectives ("fast, reliable, and scalable") or turning every paragraph into `- **Label:** explanation` bullets when plain prose reads faster.
6. **Summary-wrap endings:** Cut "In conclusion", "Ultimately", "Going forward", and moralizing final sentences. End on the last concrete fact or takeaway.
7. **Punctuation:** Replace em dashes (`—`) with commas, parentheses, or periods. Cut filler `actually`, `basically`, `essentially`, `fundamentally`, and `in practice` unless they carry real contrast.
8. **Copula avoidance and false ranges:** Use plain *is* / *has* instead of *serves as a testament/cornerstone*, *stands as*, or *boasts a*. Avoid "from X to Y" pairs that are not an actual scale ("from tiny scripts to enterprise clouds").
9. **2025–2026 discourse markers and vague consensus:** Strip *at its core*, *let's unpack*, *worth noting that*, *the kicker is*, *quietly became/powers*, *industry experts note*, and engagement-bait sign-offs ("Curious how everyone handles this?"). Vary sentence length instead of writing uniform 18-word blocks.
10. **Clustered physical-action metaphors:** One punchy metaphor (`locked in`, `cut three items`, `laid the groundwork`, `closed it as a failure`, `absorbed into`, `without ripping it up`) is fine; stacking four or five in one doc reads like an LLM essay template. Use plain verbs (*decided*, *dropped*, *ended*, *moved*, *switched*) for most actions.
11. **Awkward tool-as-agent phrasing and tribunal jargon:** Write "production data showed" instead of "the production DB confirmed the outcome", and cut audit-report or courtroom phrasing (`self-dismissed`, `judgment withheld`, `illusion check`, `integrity alignment`) in favor of plain engineering terms.
12. **Internal caveat memos as headlines and macro rhythm cloning:** Do not promote internal self-critique notes ("Metrics we chose not to count / judgment withheld") into slide or section titles to perform honesty, and do not repeat the same `[Clause A], [Clause B] shipped X.` headline pattern, 4-column KPI cards, or `01/02` pill badges across consecutive slides or sections. (Note: ordinary English idioms like *root cause*, *hit a ceiling*, *translate a PRD into screens*, or *end-to-end measurement* are natural in English; only flag their literal calques in non-English targets.)

## Examples

- **Before:** "In practice, the real win showed up *during* conversations, confirming that sandboxed execution seamlessly reduces context bloat."
- **After:** "The reduction showed up during the conversation, not on turn one. Running scripts inside the sandbox kept raw payloads out of context."

- **Before:** "It's not just a wrapper; it's a comprehensive workspace that empowers teams to leverage multiple CLIs effortlessly."
- **After:** "It runs multiple CLIs side by side in one window without wrapping their binaries or editing their settings."
