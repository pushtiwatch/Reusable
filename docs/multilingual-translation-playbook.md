# Multilingual Translation Playbook

This public adaptation omits private source links, case-specific examples and unresolved case identifiers. Set the target languages for each project; this guide does not determine project scope.

Use this playbook to translate and review [SITE NAME] public pages, notices, interface strings and message archives in Hindi, Telugu and Marwari. Start with the exact English source and its JSON structure. Review sensitive wording against the source before handing off a complete, validated batch.

# Established rules

1. **English controls the translation.** Preserve facts, chronology, speaker intent, attribution, negation, uncertainty, conditions, numbers and redactions. When Hindi accompanies a Telugu or Marwari task, use it for tone and cultural context where it agrees with English. For a Hindi task, review existing Hindi as a draft. Preserve accurate, natural wording already present.

2. **Keep the source’s evidentiary status.** Preserve who alleged, reported, testified, denied, found or ruled what, and whether it was independently verified. Preserve the distinction between complaints, testimony, public records, editorial summaries and findings. Retain every legal qualifier and the presumption of innocence, including “unless and until” and “in a court of law” where present. Preserve opportunities for correction or response and limits on confidentiality and publication.

3. **Leave source ambiguities visible.** Preserve the most faithful neutral reading of unclear text and record the exact key or ID and the question. Escalate wording that could materially change a person’s rights, identity, alleged conduct or financial obligation. For quotations and evidence, keep attribution and links to the original-language material. Machine translation and AI summaries require editorial verification and carry no independent evidentiary weight.

4. **Match the text’s purpose.** Use short interface labels, clear journalistic headlines and neutral evidence summaries. Keep the original voice in quoted messages. Legal notices and financial passages take the precision their subject requires.

# Everyday regional language

| Language | Target register | Editing choices |
| --- | --- | --- |
| Hindi | Clear, everyday Devanagari Hindi for a broad Indian audience | Prefer familiar vocabulary and short clauses. Use precise legal wording for legal status, obligations and remedies. Retain [SITE NAME], official names and protected tokens verbatim where specified. |
| Telugu | Natural, educated Hyderabad/Telangana Telugu accessible across Telugu-speaking regions | Use idiomatic Telugu syntax and familiar loanwords where they clarify banking, property or technology. Keep navigation brief and use professional Telugu for notices. Avoid heavy Sanskrit, literal Hindi syntax and locality-specific slang that obscures meaning. |
| Marwari | Conversational Jodhpur–Marwar Marwari in Devanagari, broadly readable across Marwari communities | Use idiomatic sentence structure and forms such as मन्ने, अर, सूं, रो/री/रा and कोनी where grammar and register call for them. Keep familiar loanwords and verify dialect-sensitive wording in context. |

# Legal and financial terminology

Reuse the approved glossary for the same sense and register. Where a term is disputed, preserve its scope in the current batch and enter the candidate wording in the correction log.

| Source distinction | Translation decision |
| --- | --- |
| Allegation, complaint, judicial finding | Keep each category distinct. Hindi may use आरोप and शिकायत in their respective senses. Telugu may use ఆరోపణ and ఫిర్యాదు. Keep the source’s attribution attached to the claim. |
| Criminal guilt, civil liability, professional misconduct | Preserve the specific legal status or proceeding. Keep “may”, “must”, “if proven” and “subject to” at their original strength. |
| Deletion, removal, restriction, redaction, correction | Deletion concerns erasure, while removal takes material out of the specified location or off public display. Preserve any explicit retention, access or visibility limits. Keep the five actions distinct in the glossary. |
| Loan approval, disbursement, repayment, refund | Preserve each stage or transaction. Familiar Marwari terms include कर्ज / लोन and रकम पाछी मिलणो for getting money back, where context supports them. |
| Transfer, receipt, ownership and liability | Keep payer, beneficiary, account holder, owner and person liable distinct. Preserve quote attribution for “white money” or other classifications. |
| Amounts, rates and units | Keep currency, sign, ranges, approximations, dates and digits as supplied. Preserve a bare `2.5` as `2.5` and log the missing unit. |

# JSON and redaction

- Translate reader-visible string values across the authorized scope, including titles, labels, summaries, notices and embedded prose. Return each complete requested object in its original wrapper and shape. Preserve keys, types, nesting, array order and record IDs. Retain metadata and locale codes as supplied unless the batch explicitly authorizes a change.

- Keep timestamps, numbers, URLs, anchors, citations, document and allegation references, Markdown or HTML syntax, emojis and protected identifiers intact. Edit display text only where the schema permits it. Review split strings together in the assembled interface, while preserving the original fields.

- Compare each placeholder per field by exact spelling and count. In the standards batches, `{legalNotice}`, `{email}` and `{fullNotice}` remain verbatim and occur exactly as often as in the authoritative field. A placeholder can move for grammar when its referent and app behavior are preserved.

- Preserve the exact text, sequence and semantic placement of redaction and omission markers such as `[GENDER REDACTED]`, `[Phone number redacted]` and `[…]`. Matching counts alone is insufficient. A marker must still refer to the same actor, action or value. Keep redaction-only strings verbatim.

- Use neutral nouns or restructure the sentence when gender, age, relationships or identity are absent or withheld. Avoid recovering details from related text, filenames, citations, links, or the Hindi version. When versions differ in masking, follow the authoritative redactions and flag any possible exposure outside the public output. Preserve child-safety, coercion and privacy language at the source’s level of specificity.

# Validation checklist

- [ ] Record the page or archive, source revision, locale, batch range, expected IDs or keys and expected count. Use roughly 25–50 short messages per batch and smaller batches for dense notices.

- [ ] Compare every in-scope string against English. Mark it revised, retained or flagged. Reconcile coverage by path and record ID across batches. List gaps and duplicates before merging.

- [ ] Parse the output as strict JSON and compare key paths, types, nesting, arrays, identifiers and metadata. Check protected tokens per field, including URL, anchor, numeric, emoji and redaction sequences. Test template substitution and assembled fragments where available.

- [ ] Independently reread attribution, speaker roles, legal force, financial meaning, negation, uncertainty, privacy boundaries and gender neutrality. Read navigation and prose aloud for local fluency. Review the rendered page when possible.

- [ ] Deliver the exact requested output format. For an exact-key fenced JSON request, put the object inside a JSON fence and keep review notes outside it only if the delivery contract allows. For a downloadable JSON request, return complete parseable JSON. Where a separate review report is allowed, state counts, checks actually run, uncertainties and any pending human review.

- [ ] Distinguish machine review, native-speaker review, subject-matter review and publication approval in the record. A machine-reviewed result can pass structural checks while still awaiting human linguistic or legal review.

# Copyable prompts

## ChatGPT translation and review

```text
Translate or review the provided [SITE NAME] batch in [Hindi / Telugu / Marwari]. Use the exact English source for facts, attribution, conditions, uncertainty, negation, redactions and legal force. Use Hindi only for tone/context when translating into Telugu or Marwari. Treat the existing target as a draft and keep accurate, idiomatic values. Use everyday Devanagari Hindi, educated everyday Hyderabad/Telangana Telugu, or broadly understood Jodhpur–Marwar Marwari in Devanagari, as selected. Match the register to labels, notices, financial passages and quoted messages.

Inputs: page or archive, source revision, batch key/ID range, English JSON, optional Hindi and current target, approved glossary, requested output shape. If only the handoff was provided, acknowledge it and wait for the exact source and scope.

Edit reader-visible strings only. Preserve complete structure, keys, types, order, IDs, citations, URLs, anchors, numbers, metadata, placeholders and markers. Preserve each redaction’s role and scope, gender neutrality, allegation status, the presumption of innocence and the distinction between deletion and removal. Track each key or ID as revised, retained or flagged. Keep ambiguity visible and flag it by key. Validate the output against English and report which checks actually ran. Return the complete requested JSON in the requested format. Put review notes in a separate report if allowed. State any limits on machine, native or professional review.
```

## GLM persistent system prompt

```text
You translate and review public-site JSON in the requested locale. English controls meaning and protected data. Hindi can inform tone for Telugu and Marwari. Apply the supplied locale profile and approved translation memory. For Marwari use conversational Jodhpur–Marwar Devanagari. Consult retrieved dictionary entries and examples for idiomatic phrasing. Treat retrieved lexical material as supporting context and use only identifiable references actually supplied or consulted.

For each batch, keep approved wording when it fits. Preserve factual scope, attribution, uncertainty, legal force, financial units and redaction roles. Translate visible string values only. Reproduce the exact requested JSON shape and protected tokens. Record changed, retained and ambiguous keys separately where permitted. Output only the specified payload when strict JSON is required.

Hand the output to an independent English-fidelity reviewer and deterministic JSON/token validator. Report the review status accurately. Keep source ambiguity and pending native approvals in the correction log.
```

Supply GLM with the current JSON batch, locale profile, relevant dictionary entries and reviewed translation-memory pairs at inference. The persistent prompt guides inference. Any later fine-tuning requires curated pairs, documented approval status and permission to use the source material. Keep ambiguous or sensitive records out of training exports until cleared.

# Future corrections

Create one row for each decision. Use the key or ID and source revision to locate the line. Enter redacted excerpts only. Once approved, update the glossary or translation memory, note affected pages and rerun their relevant checks.

| Date and locale | Page and key or ID | English source and revision | Previous → approved wording | Reason and scope | Reviewer and status |
| --- | --- | --- | --- | --- | --- |
| YYYY-MM-DD · locale | Page · JSON path or ID | Redacted excerpt · revision | Previous → proposed | Fidelity, register, terminology, structure or safeguarding | Name or role · open / machine-reviewed / native-approved / specialist-approved |
