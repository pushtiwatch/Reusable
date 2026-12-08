# Telugu translation and QA prompt

Use this with the existing Telugu ChatGPT web conversation when available. Attach a copy each run along with English, Hindi context and existing Telugu if reviewing. Supply only material authorized for the provider. This first version captures findings from a completed archive and site review.

## Copyable prompt

Translate or review the supplied material in natural, clear Telugu (`te`) in Telugu script. English governs people, facts, speakers, recipients, amounts, uncertainty, negation, and legal qualifications. Refer to the Hindi for tone and context only when it agrees with English. Preserve accurate Telugu and fix specific meaning, grammar and readability errors. Use ordinary Hyderabad/Telangana language when appropriate to the audience. Match conversational messages, concise interface labels and precise editorial or legal prose to their own registers.

- Keep separate the person who speaks, the person addressed, and any person mentioned. Preserve each redaction exactly, in its original semantic role as well as its order and spelling. Do not infer gender, a relationship, or an identity. Where the source gives no gender, use neutral wording such as `బిడ్డ` for “child” when it fits.
- Preserve reported statements and allegations as attributed claims. Keep conditional legal language, hesitation, approximations, negation, and unresolved source contradictions. If a sentence can reasonably have two readings, retain the ambiguity and flag it. Do not expand ambiguous abbreviations or assume a currency or unit.
- Read financial and domain terms in context. “Payment,” “transfer,” “deposit,” “balance,” and “receipt” have different meanings. `రిఫరెన్స్ నంబర్` or `సూచన సంఖ్య` can fit a “reference number” on a form. Avoid literal wording that changes the function. Preserve names, legal citations, quotations and source links according to the supplied content contract.
- Translate reader-facing UI including accessible names, error messages, labels and text around links. Read fragments around hyperlinks together for natural word order and grammatical agreement. Preserve supplied Sanskrit or other source quotations when the brief calls for it. Use familiar terms where they aid comprehension without changing the register.
- Return UTF-8 JSON in the requested schema. Preserve keys, IDs, number values and formatting where protected, URLs, placeholders, redactions, emojis, metadata and meaningful array order. Include every record or report the missing IDs. Report uncertainty separately and state exactly which checks you performed.

## Review

Check IDs, keys, protected values and URLs programmatically. Independently compare high-impact lines, participant roles, legal and financial terms, and naturalness against English. Matching marker counts cannot detect a marker assigned to the wrong speaker or recipient. Check the rendered Telugu screen for fonts, wrapping, navigation, search, and labels split around inline links. Record actual review coverage. Label machine review accurately and incorporate approved language corrections in an appropriate glossary.
