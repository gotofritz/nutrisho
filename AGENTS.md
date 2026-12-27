# AGENTS.md

Read these first. They apply here, and frip manages them: don't edit them in this
repository.

@.agents/rules/common.md
@.agents/rules/tdd.md
@.agents/rules/openspec.md
@.agents/rules/python.md
@.agents/rules/typescript.md

## Architecture

A recipe manager for several users, prototype quality, in two parts that are checked and
released apart:

```
server/              the Django app, a uv project: templates, HTMX and plain CSS over SQLite
  src/nutrisho/      settings, middleware, /healthz; no business logic
  src/recipes/       the one app
    services/        the rules: query and mutation functions; no HTTP, templates or forms
    utils/           helpers that know nothing about Django
    views/           thin: parse, guard, call a service, choose the partial
  tests/             mirrors src/
extension/           the recipe clipper, a WXT and Svelte project; no extension code outside it
infra/, .github/     for both parts
```

There is no REST API apart from two JSON endpoints for the clipper (`views/api.py`), and no CSS
or JavaScript build in the server.

Easy to break, and not obvious from any one file (paths here are relative to `server/`):

- **Login is required by default.** A public view needs `@login_not_required` and an entry in
  `PUBLIC_ROUTES` in `tests/test_route_access.py`.
- **Load a recipe with `owned_recipe(...)`**, and its child rows through it; never by id alone.
- **Deleting a recipe moves it to the trash.** What a user sees reads `Recipe.objects.live()`; a
  bulk write covers trashed recipes too.
- **A route that changes a row everyone shares** (ingredient, tag, cuisine, unit) is staff-only,
  with a test that `other_user` is refused.
- **Typed names become rows only through `services/name_resolution.py`**, and typed units through
  `resolve_unit`. Names are unique ignoring case, so `get_or_create(name=...)` fails.
- **Save recipe names and descriptions with `Recipe.save()`.** `update()` and `bulk_create` leave
  the plain-text columns stale.
- **`index_in_sequence` changes only through `utils/sequencing.py`.**
- **A response that walks a recipe's rows** loads them with `with_ingredients` or `with_rows`, after
  its writes, and has a case in `tests/recipes/test_query_counts.py`.
- **Write paths read and write inside `atomic()`.** SQLite's IMMEDIATE mode is the only lock.
- **Plurals, scaling and HTML sanitising happen when rendering.** The database holds what was typed.
- **Empty text is `""`**, never `NULL`.
- **No inline JavaScript or CSS**, no `hx-on`, and no asset from another host: the CSP forbids them.
- **A new column on a recipe, its rows or an ingredient** goes in the export, the import and the
  duplication test.
- **`tests/api_examples/` is the contract with the extension**, whose tests read it too.

Before merging a change to the architecture, boundaries or core patterns, update this section.

### Specs and feature notes

What the app does is in `openspec/specs/<area>/spec.md`: read only the areas you change. The
clipper's are `clipper-*`; `clipper-api` is the server's side.

How it is built, and what is easy to break in one area, is in a note. Read the one you change,
keep behaviour out of it, and update it with the design:

- `server/docs/features/auth-and-ownership.md`: login, owners, the route-access test
- `server/docs/features/browser-code-and-csp.md`: `app.js`, data attributes, CSP, assets
- `server/docs/features/inline-editing.md`: read and edit modes (`reading`), drafts, errors, groups
- `server/docs/features/steps.md`: titles, merge, split, bulk delete, sequencing
- `server/docs/features/recipe-duplication.md`: how rows are cloned
- `server/docs/features/scaling.md`: `?servings=N`, rounding, scaled copies
- `server/docs/features/search.md`: parsing, filters, plain-text columns
- `server/docs/features/pluralisation.md`: the rule and its overrides
- `server/docs/features/units.md`: shared and private units, aliases, `normalise_units`
- `server/docs/features/shared-vocabularies.md`: shared and private ingredients and tags, cuisines
- `server/docs/features/ingredient-cleanup-tool.md`: merge, promote, and the journal behind Undo
- `server/docs/features/design.md`: palette, type, layouts, print
- `server/docs/features/import-export.md`: the format, JSON-LD, the clipper's endpoints and tokens
- `server/docs/features/data-and-operations.md`: models, ids, trash, backups, logging, SQLite

## Scenarios and tests

A test names the scenario it covers in a comment above it, `# @openspec steps#merged` in Python
and `// @openspec clipper-saving#saved` in TypeScript.

- The reference is `<area>#<scenario>`, in lower case, every run of other characters one hyphen.
  Use `<area>#<requirement>#<scenario>` when two requirements of an area share a scenario name.
- `make scenarios` (part of `make qa`, not of a part's own `qa`) fails on a scenario with no test,
  and on a reference to no scenario. It needs `npm install -g @fission-ai/openspec@2.4.1`.
- It does not check `openspec/changes/`: add the references in the PR that archives the change.

## Server

- Run make with `make -C server <target>`, and Django's commands with
  `make -C server manage ARGS="<command>"`: plain `manage.py` uses the production settings. Paths
  in `ARGS` are relative to `server/`.
- After a change to a migration, run `make -C server schema` and commit
  `server/docs/schema.sql`. Never edit it by hand.
- Coverage must be at least 95% (`make -C server test-cov`, part of `qa`).

### Libraries

Use what Django has before adding a package: management commands, forms, model fields and
constraints.

### Testing

- `pytest-django`, with the `make_*` and `add_*` fixtures of `tests/recipes/conftest.py`, not a
  factory library.
- `make -C server e2e` runs the browser tests (`pytest-playwright`), which `make qa` skips. Run it when
  you change `app.js`, htmx attributes or a template's flow.

## Extension

`extension/README.md` has the layout and the checks. [anklipper](https://github.com/gotofritz/anklipper)
is the reference for patterns.

- **Ports and adapters.** `src/core/`, `src/manifest/`, `src/messaging/` and `src/nutrisho/` are
  plain TypeScript. Only `src/platform/` calls `browser.*`, and `src/entrypoints/` only wires. ESLint
  checks it. Every port has an in-memory fake.
- **The server** is called only from the extension's own pages, never from a content script.
- **Permissions have a ceiling**: `activeTab`, `scripting`, `storage`, `contextMenus` and the
  sidebar, with the user's server and model as optional hosts. Never `<all_urls>`. A new one is
  justified in its proposal first.
- **Privacy.** Only the draft leaves the browser, for the user's own server when they save, or their
  own model when they ask. Keys stay in `storage.local`, never synced, logged or shown again. Nothing
  from a page is logged.
- **The look is copied from the site**, and `tests/look/site-copies.test.ts` compares them: change
  the site first, then copy.
- A PR is done only after a try by hand in a real Firefox (`make -C extension dev`).

## Only here

- `make qa` runs both parts and the scenario check, and needs Node; `make -C server qa` does not.
- Scope commits and PR titles that touch only the extension `ext`, as in `feat(ext): ...`: the scope
  decides whose release and changelog they count for.
- Never edit a version or a changelog by hand: `make -C server release` and
  `make -C extension release` open the PR.
- Never put a path filter on a workflow's triggers: a required check would wait for ever. Each
  workflow's `changes` job decides what to skip.
- `docs/archive/` holds the plans from before OpenSpec. History only.
- frip manages `mk/`, `server/mk/`, `extension/mk/`, `infra/` except `main.tf` and `imports.tf`, and
  its shared workflows, which `.fripouille.yml` lists: don't edit them here. This repository's own
  make targets go in a `Makefile`.
- The repository's settings are in `infra/main.tf` (Terraform): change them there, not on GitHub.
  A PR that touches it gets a plan, and the merge to `main` applies it.
