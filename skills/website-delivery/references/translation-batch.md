# Translation batch handoff

- Page or shared resource
- Source revision and target locale, audience, script and register
- Exact ordered IDs or JSON paths and expected count
- English source, Hindi context when available, and existing target draft if reviewing
- Relevant language guide, approved glossary and source ambiguities
- Protected IDs, URLs, placeholders, numbers, quotations and redactions
- Output schema and separate uncertainty list
- Provider, model, date, coverage, validation result and review status

Copyable request:

> Translate or review the attached entries in the specified locale. Use English as the authority for factual meaning, uncertainty, negation and speaker intent. Use Hindi for phrasing and context where consistent with English. Follow the attached language guide. Retain accurate existing target text. Preserve exact keys, IDs, order where required, and protected values. Return the complete requested JSON plus a separate uncertainty report. If a batch is incomplete, list exactly what remains. State which checks you actually ran.

Apply source checks after merging, not just on the model's exported fragment. Record the provider without adding conversation links to public repositories.
