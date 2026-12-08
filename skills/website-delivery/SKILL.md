---
name: website-delivery
description: Plan and verify a page-by-page website rollout using JSON design tokens, reusable components, canonical content, and locale QA.
---

# Website delivery

Read [the delivery workflow](references/workflow.md) and copy [the page manifest](references/page-manifest.template.json) for the project. Read [the project starting points](references/project-start.md). Inventory every rendered page and its supported locales before changing implementation. Record scope exceptions explicitly.

1. Identify the existing JSON token source and generate or validate the runtime tokens. Map each screen to reusable production components and Storybook stories. Prefer reuse, then a compatible extension, then a new component when behavior or semantics require one.
2. Choose a canonical JSON or Markdown source per page and locale. Keep shared UI and reusable content in separately owned resources. Resolve cross-page content references with stable IDs and check them at build time.
3. Implement and verify the English page, prepare Hindi against English, then use both for other languages. Use the locale-specific guidance and source revision in every translation batch. Keep original records and protected values intact.
4. Run the manifest checker, the repository's token/content validators, and browser checks on rendered pages. Record semantic review, locale coverage and fallbacks, skipped checks and release decisions. Verify live routes after deployment.

For Marwari (`mwr`), use the sibling `marwari-translation-qa` skill and supply its master prompt. For Telugu (`te`), use the sibling `telugu-translation-qa` skill. Marathi (`mr`) needs its own language guidance and review.

Use the browser provider the user approves. Reuse a relevant conversation when useful and supply the actual instructions and data for each batch. The workflow, record coverage and checks are reproducible. Model wording can vary.
