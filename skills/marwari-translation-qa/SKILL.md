---
name: marwari-translation-qa
description: Translate or review structured page content into clear conversational Marwari while preserving source meaning, redactions, citations, and protected data.
---

# Marwari translation and QA

Use when translating, reviewing, or evaluating Marwari (`mwr`) text. Target accessible conversational Marwar/Jodhpur usage while respecting the intended audience and register. The [master prompt](references/master-prompt.md) provides the complete workflow, linguistic guidance, examples, and protected-token rules; consult it for translation or review. The [reference and evaluation guide](references/reference-and-evaluation.md) lists dictionary resources and a proposed evaluation framework; consult it for research or benchmarking, and verify actual resource access and licensing before use.

Use English as the factual source when provided; Hindi is contextual guidance and other translations are drafts, not independent proof. Preserve uncertainty, negation, attribution, allegations versus findings, speaker identity, and gender anonymity. Copy placeholders, redaction markers, URLs, IDs, numbers, and technical structure exactly; do not reconstruct redacted material. Preserve links and original evidence. Use existing project configuration, content sources, components, and terminology; do not introduce paid APIs or transmit private data without the user's authorization.

Batch source text by stable identifiers and check returned JSON, coverage, identifiers, redaction order, placeholders, numbers, links, and source parity before merging. Review meaning and naturalness against the source, including known failure patterns such as turning “a couple of days” into a definite six days. A structural pass does not establish linguistic accuracy, dialect fluency, or privacy. Record provider, coverage, unresolved questions, and actual review status; never label machine output as native-speaker-reviewed. User instructions determine whether to publish a clearly disclosed machine translation without human review.
