"""Check a website delivery manifest from the repository root."""

import argparse
import json
from pathlib import Path
import sys


def unique_strings(value):
    return (
        isinstance(value, list)
        and all(isinstance(item, str) and item.strip() for item in value)
        and len(set(value)) == len(value)
    )


def check(manifest, root, release=False):
    errors = []

    def require(condition, message):
        if not condition:
            errors.append(message)

    def local_file(value, label, suffixes=None):
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{label}: expected a repository-relative file")
            return
        path = Path(value)
        resolved = (root / path).resolve()
        if path.is_absolute() or not resolved.is_relative_to(root) or not resolved.is_file():
            errors.append(f"{label}: missing or outside repository: {value}")
            return
        if suffixes and path.suffix.lower() not in suffixes:
            errors.append(f"{label}: expected {', '.join(sorted(suffixes))}: {value}")
        elif path.suffix.lower() == ".json":
            try:
                json.loads(resolved.read_text(encoding="utf-8"))
            except (UnicodeError, ValueError, OSError) as exc:
                errors.append(f"{label}: invalid JSON: {exc}")

    if not isinstance(manifest, dict):
        return ["manifest: expected an object"]

    require(manifest.get("version") == 1, "version: expected 1")
    revision = manifest.get("sourceRevision")
    require(isinstance(revision, str) and revision.strip(), "sourceRevision: required")
    if release:
        require(revision != "replace-with-source-commit", "sourceRevision: replace the template value")

    locales = manifest.get("locales")
    if not unique_strings(locales) or "en" not in locales:
        return errors + ["locales: expected unique nonempty locale codes including en"]
    tokens = manifest.get("tokenSources")
    if unique_strings(tokens) and tokens:
        for token in tokens:
            local_file(token, "tokenSources", {".json"})
    else:
        errors.append("tokenSources: expected at least one unique JSON file")

    shared = manifest.get("sharedContent")
    if not isinstance(shared, dict) or set(shared) != set(locales):
        errors.append("sharedContent: expected one source for each declared locale")
    else:
        for locale, source in shared.items():
            local_file(source, f"sharedContent.{locale}", {".json", ".md"})

    components = manifest.get("components")
    if not isinstance(components, dict):
        return errors + ["components: expected a component inventory object"]
    for name, component in components.items():
        label = f"components.{name}"
        if not isinstance(component, dict):
            errors.append(f"{label}: expected an object")
            continue
        require(component.get("decision") in ("reuse", "extend", "create"), f"{label}: invalid decision")
        local_file(component.get("source"), f"{label}.source")
        local_file(component.get("story"), f"{label}.story")

    pages = manifest.get("pages")
    if not isinstance(pages, list) or not pages:
        return errors + ["pages: expected at least one page"]
    ids, routes, references = set(), set(), []
    for index, page in enumerate(pages):
        label = f"pages[{index}]"
        if not isinstance(page, dict):
            errors.append(f"{label}: expected an object")
            continue
        page_id = page.get("id")
        if not isinstance(page_id, str) or not page_id.strip() or page_id in ids:
            errors.append(f"{label}.id: expected a unique nonempty string")
        else:
            ids.add(page_id)
        locale_routes = page.get("localeRoutes")
        if not isinstance(locale_routes, dict) or set(locale_routes) != set(locales):
            errors.append(f"{label}.localeRoutes: expected every declared locale")
        else:
            require(page.get("route") == locale_routes["en"], f"{label}.route: expected the English route")
            for locale, route in locale_routes.items():
                if not isinstance(route, str) or not route.startswith("/") or route.startswith("//") or route in routes:
                    errors.append(f"{label}.localeRoutes.{locale}: expected a unique site path")
                else:
                    routes.add(route)
        page_references = page.get("references")
        if not isinstance(page_references, list):
            errors.append(f"{label}.references: expected an array")
        else:
            for ref in page_references:
                if not isinstance(ref, dict) or ref.get("kind") not in ("link", "excerpt"):
                    errors.append(f"{label}.references: expected link or excerpt objects")
                    continue
                target = ref.get("targetPage")
                if isinstance(target, str) and target.strip():
                    references.append((label, target))
                else:
                    errors.append(f"{label}.references: targetPage is required")
                if ref["kind"] == "excerpt":
                    field = ref.get("field")
                    require(isinstance(field, str) and field.strip(), f"{label}.references: excerpt requires a field")
        used = page.get("components")
        require(unique_strings(used) and all(name in components for name in used), f"{label}.components: unknown or duplicate component")
        sources, reviews = page.get("content"), page.get("review")
        if not isinstance(sources, dict) or set(sources) != set(locales):
            errors.append(f"{label}.content: expected every declared locale")
        else:
            for locale, source in sources.items():
                local_file(source, f"{label}.content.{locale}", {".json", ".md"})
        if not isinstance(reviews, dict) or set(reviews) != set(locales):
            errors.append(f"{label}.review: expected every declared locale")
        else:
            require(reviews["en"] == "source", f"{label}.review.en: expected source")
            allowed = {"machine-reviewed", "human-reviewed"}
            if not release:
                allowed.add("pending")
            for locale in locales:
                if locale != "en":
                    require(reviews[locale] in tuple(allowed), f"{label}.review.{locale}: review status missing or invalid")
        if release:
            local_file(page.get("evidence"), f"{label}.evidence")
    for label, target in references:
        require(target in ids, f"{label}.references: unknown page ID {target}")
    require(unique_strings(manifest.get("excluded")), "excluded: expected a list of unique descriptions")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--release", action="store_true", help="Require recorded review and evidence files")
    args = parser.parse_args()
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError) as exc:
        parser.exit(1, f"{args.manifest}: {exc}\n")
    errors = check(manifest, Path.cwd(), args.release)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Manifest passed for {len(manifest['pages'])} pages and {len(manifest['locales'])} locales.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
