# Genre Guide: Work Reports, Specs & Meeting Notes (`report`)

Goal: Put the decision, status, or bottleneck at the top, separate verified facts from estimates, and stay scannable.

## Keep the genre's purpose
- Keep structured bullets, tables, dates, owners, and open decisions intact.
- Lead with the conclusion (BLUF / 두괄식) rather than burying the outcome after background history.

## What to cut or rewrite
1. **Vague evaluative filler:** Replace "overall positive progress", "meaningful improvements", "전반적으로 긍정적인 성과" with the actual metric, date, or blocker.
2. **Chronological throat-clearing:** Move "What changed / What is blocked / What needs a decision" above background context.
3. **Phantom authority and passive dodging:** Replace "It was determined that further review may be needed" with who owns the next step and by when.
4. **Mixed bullet grammar:** Keep parallel structure within a single list without turning every bullet into a bloated 4-line paragraph.
5. **Performative analyst jargon and internal caveat headings:** Avoid tribunal or audit-style phrasing (`warrants further deliberation`, `preliminary assessment indicates`, `종합적으로 판단컨대`, `정량적 유효성을 입증`, `익영업일`) and do not elevate internal self-critique notes into top-level headings. Separate confirmed numbers from open experiments directly.
6. **Macro cadence monotony across sections:** Vary section lead-ins instead of opening every section with the same "There are N things..." or identical verb-clause headline template.

## Example
- **Before:** "Overall, the migration demonstrated meaningful progress across teams, though some edge cases may require additional review going forward."
- **After:** "Checkout and billing services are live on Postgres 17. One blocker remains: invoice PDF export times out above 500 rows (owner: Min, fix target: Dec 5)."
