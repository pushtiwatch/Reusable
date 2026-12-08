# Website delivery workflow

Use this alongside the reusable localization playbook ([REDACTED: repository URL]). Keep project decisions in one manifest, with one record for each route. Include alternate, dynamic and generated routes in the inventory. Define sample URLs and render states for dynamic routes. Reconcile against the router, sitemap and rendered site. Record exclusions such as original PDFs or text baked into images.

| Stage | Where the decision lives | Evidence to record |
| --- | --- | --- |
| Foundations | The site's existing JSON design token source. Use primitives for base values and semantic roles for reusable colors, type, spacing, and focus. | Token build or validation, actual contrast and font coverage for each script. |
| Components | Production component code owns structure, behavior, accessibility and slots. Page templates compose components. CSS owns layout rules such as an individual grid or breakpoint. | Inventory each component with reuse, extend, or create, its source and its Storybook story IDs. |
| Content | Each page has one canonical content entry per locale. Shared navigation, footer and site-wide labels live in shared locale resources. | Source path and revision, locale coverage, shared dependencies, and validated references. |
| Translation | English first, then Hindi, then each requested locale using English for meaning and Hindi for context. | Exact batch IDs, source revision, provider and model, output file, review state and unresolved issues. |
| Release | Rendered pages, component stories, and project tests. | Page and locale results, browser widths, keyboard checks, fallback coverage, and live verification. |

## Reuse and composition

A component is reusable production code. A story shows one state of that code. Embedding a card in a grid, or passing a heading into a layout slot, is **component composition**. Compose the same components in stories and production. Reuse a story or fixture when it already covers a required state. Add a story when a meaningful state is absent, such as a long translated label or an empty result. Extend a component only when consumers can share the same semantics and interaction contract. Record why a new component is needed when reuse or extension would be misleading.

## One source per content item

Use JSON for structured pages such as listings, cards, and filters. Use Markdown for prose pages, with front matter for titles, accessibility text, and other metadata if the site's renderer supports it. The HTML or component template remains the renderer. Each content item has one authoritative copy per locale, including when it appears on multiple pages.

A link and an embedded excerpt are separate operations. For a simple link, store a route ID and optional stable anchor. For an intentional excerpt, store a content ID and field or section ID, for example `{"contentId":"help.shipping","field":"summary"}`. Resolve it through a build-time content catalog or the framework's typed collection. Use the current locale first, apply only the configured fallback, and report missing targets. Reject cycles if excerpts can themselves embed content. Keep translations on the owning item. Avoid fetching or scraping another rendered page to populate a card. Preserve immutable primary documents independently and link to the original.

## Language selector and batches

Use a single shared selector, driven by the registry of routes and published locales. Link to the same page in the chosen language, retain supported stable anchors or query parameters, indicate the active language accessibly, and match the page's `lang` and alternate metadata to what is served. Decide and verify fallback behavior before enabling a locale.

Confirm the source revision and expected IDs. Use the [batch template](translation-batch.md), and attach the relevant language guide and minimum authorized source material. Merge by ID into the canonical source after validating the output. Verify schema, order where meaningful, links, exact redactions, placeholders and numbers. Compare meaning and speaker intent separately. Native-speaker corrections can enter an approved glossary with a scope note. Machine output remains machine-reviewed.

| Work | Provider choice |
| --- | --- |
| First draft or routine UI copy | Use an authorized in-app conversation such as DeepSeek, or Z.ai when available. Check a representative batch before scaling. |
| Marwari | Attach the Marwari master prompt and use the established ChatGPT web workflow or another provider that passes a same-source comparison. Check natural Marwari and protected facts before merging. |
| Telugu | Use the established ChatGPT web conversation when available. Attach the Telugu guidance and authoritative source for every batch. |
| Targeted second pass | Use an authorized Gemini, Claude, ChatGPT, DeepSeek, or Z.ai conversation for the specific failure mode. Compare the same input and output contract. |

Log the provider actually used per batch. Check access and limits at execution time. Keep high-impact text with an explicit language review status. Follow the site's approved release policy. A browser conversation is context, not permanent training.

## Run and record

Copy the [manifest template](page-manifest.template.json) and put project-relative paths in it. Record the actual locale URLs in `localeRoutes`. For page references, use `{"kind":"link","targetPage":"shipping","anchor":"returns"}` or `{"kind":"excerpt","targetPage":"shipping","field":"summary"}`. Add production source paths and review evidence. Keep held scopes explicit. From the repository root run:

```sh
python3 .agents/skills/website-delivery/scripts/check_manifest.py path/to/manifest.json
python3 .agents/skills/website-delivery/scripts/check_manifest.py path/to/manifest.json --release
```

The checker validates the manifest, local source paths, references, and declared coverage. It does not discover routes, inspect story IDs, resolve content fields or anchors, parse Markdown structure, judge translations, or confirm browser results. Run the repository's own tools for those and attach their results. Use the [release record](release-record.md) to log results and remaining work.
