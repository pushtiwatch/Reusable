# Start in [REDACTED: project name]

- Inventory routes and states from `src/App.jsx`, `src/config` and the rendered site before assigning token and content sources.
- Check `src/components` for reuse, including the shared site header, footer, article layout, evidence tables, disclosure patterns and search. Record their actual story files when present. If a component has no story, add the relevant story or document its existing browser fixture and the migration gap.
- Audit JSON token sources, relevant CSS and locale content on the implementation branch. The skill and manifest template do not migrate legacy styles or configure Storybook.
- Keep shared UI strings in one locale resource and map each page's actual content sources and exports. Confirm references before removing a source or changing a public URL. Use the Marwari and Telugu skills for those target locales.
