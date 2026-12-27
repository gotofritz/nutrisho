# Import, export and the clipper endpoint (#78)

What they do is in `openspec/specs/import-export/`, `openspec/specs/clipper-api/` and
`openspec/specs/api-keys/`. This is the format, and how it is read and written.

The import page and `POST /recipes/api/recipes/`, which the clipper calls, take the same two
formats through one importer.

`services/recipe_document.py` reads either format into drafts and
`services/recipe_import.py` writes them; `services/recipe_export.py` writes a
document. Nothing else creates recipes in bulk.

## The Nutrisho document

Versioned JSON, `{"format": "nutrisho", "version": 1, ...}`; the shape is in
the `recipe_document.py` docstring. Keys are the models' column names. It holds
every column of every recipe the user owns, trashed ones included
(`deleted_at`), with `created_date`. Text is as typed, inline markup included,
and quantities are decimal strings, so nothing is rounded. Ingredients, units,
tags and the cuisine travel by name (the cuisine as its dotted path), never by
id, so a file moves between servers. The `ingredients` list carries the display
data of every ingredient the recipes use (`plural_name`, `family`,
`dietary_constraint`).

`tests/recipes/test_recipe_export.py` fails when a model gains a column the export does not
write, until it does or the test's `NOT_EXPORTED` says why it need not. The importer reads
what the exporter writes, so add the column to both.

Text longer than its column is refused with the path of the field, as in
`document.recipes[0].steps[2].step_title must be at most 128 characters.`, and
long prose (description, step text) longer than the editor's
`PROSE_MAX_LENGTH`. SQLite does not enforce `max_length`, so without the check
a client could store text no form would let anyone save, and the database
could not move to Postgres. The limits are read from the models.

A document from a newer version is refused, not half-read. Bump `VERSION` when
a change would make an older server misread a file; adding an optional key does
not need it, since readers ignore keys they do not know.

## How an import writes

- A recipe imported into the trash keeps its name.
- Names go through `name_resolution` like typed ones. A new ingredient takes its display data
  from the document's `ingredients` list, while one that is found keeps its own.
- A size word or an amount phrase in a row's `unit` never becomes a unit: it is kept as
  written in `legacy_unit`, where `normalise_units` can move it, and comes back as a warning.
- Steps, groups and rows take their list order (`sequencing.number_in_order`)
  and are written with `bulk_create`, so `Recipe.save()` still runs for the
  recipe itself and keeps `plain_name` current.
- Each recipe is its own transaction: the whole document is read and checked
  first, so a bad file writes nothing, and a large one does not hold the SQLite
  write lock throughout.

## schema.org JSON-LD

Recipe pages embed a `Recipe` node; `utils/json_ld.py` finds it wherever the
page put it (alone, in a list, in an `@graph`, under `mainEntity`) and reads its
loose shapes. What maps where:

| JSON-LD | Recipe |
| --- | --- |
| `name` | `recipe_name` ("Untitled recipe" when absent) |
| `description` | `short_description` |
| `recipeYield` | `servings`: its first whole number, else 1 |
| `url`, else `mainEntityOfPage` | `source_instance`, dropped if over 200 characters rather than cut into a broken link |
| `recipeCuisine` | `cuisine`, if a node matches it |
| `recipeIngredient` | one unnamed group, a row per line |
| `recipeInstructions` | steps: a `HowToStep`'s `name` is its title when it adds to the text, a `HowToSection`'s name titles its first step, and a block of text is a step per paragraph |

Markup is stripped and entities decoded, and text is cut to fit its column
rather than refused, since a page's length is no fault of the user's. `keywords` and `recipeCategory` are
not made into tags: sites fill them for search engines, and each would become a
private tag. Ingredient lines are split by `utils/ingredient_line.py`: a
quantity (whole, decimal with point or comma, fraction, mixed, `½`, the low end
of a range, noted as written), then a unit from the global vocabulary (parsing
knows no owner, so a user's own unit stays part of the name; only after a
quantity, two words before one, an `of` after it dropped), then the name;
after the first comma comes the preparation, brackets are a note, and a size
or an amount phrase moves as the editor would ask (`unit_words.py`).

## The endpoints and API tokens

`views/api.py` holds the app's two JSON endpoints, its only views outside the session login:
`POST /recipes/api/recipes/` and `GET /recipes/api/vocabulary/` (#160). A browser extension's
requests do not come from a page of this site, so a session cookie plus CSRF token does not
fit them; the client sends `Authorization: Bearer <key>`.

- Both views are `@login_not_required` (they are in `PUBLIC_ROUTES`), and the save is
  `@csrf_exempt`. Neither looks at the session: skipping CSRF is safe only because of that.
- 201 answers `{"recipes": [{"id", "name", "url", "renamed", "in_trash"}], "warnings": [...]}`.
  400, 401 (with `WWW-Authenticate: Bearer`), 405, 409, 413, 415 and 429 answer
  `{"error": "..."}`, and the refusals a client must tell apart add a `code` (#149):
  `token_expired`, `unsupported_media_type`, `rate_limited`, `too_many_recipes`,
  `too_many_new_names`. The body limit is Django's `DATA_UPLOAD_MAX_MEMORY_SIZE` (2.5 MB).
- The limits are in `services/api_limits.py`, each a setting with an environment variable of
  the same name: `API_MAX_RECIPES`, `API_MAX_NEW_NAMES`, `API_REQUESTS_PER_MINUTE`,
  `API_FAILED_KEYS_PER_MINUTE` and `API_TOKEN_IDLE_DAYS` (0 turns idle expiry off). The counts
  live in the default cache, per process, in windows of a minute from the first request in each.
- `?id=<uuid>` (#158) must be a version 7 UUID, so that ordering by id stays ordering by age.
  The check and the write share one transaction, whose IMMEDIATE lock keeps two saves of one
  draft from both writing.
- The vocabulary (`services/vocabulary.py`) answers `{"user", "ingredients", "units",
  "cuisines", "tags", "limits"}`. An ingredient or unit is `{"name", "spellings"}`, so the
  clipper looks names up and never inflects one. Lookups ignore case, and a unit's also ignore
  a trailing full stop. `limits` is `recipe_document.FIELD_LENGTHS`. One query per section, so
  its cost does not grow with the library. A new kind of data is a new section, not a new
  endpoint.
- `tests/api_examples/` is replayed by `tests/recipes/test_api_examples.py` against a small
  fixed library and matched exactly. The extension's tests read the same files.
- `ApiToken` (`models/api_token.py`) stores the SHA-256 digest of a key; the key is `nsh_` plus
  43 random characters. An inactive user's keys stop working. An expired key is a 401 with
  `code: token_expired` and `WWW-Authenticate: Bearer error="invalid_token"`.
- The keys page (`views/api_keys.py`) shows a new key in a full page sent
  `Cache-Control: no-store`. `make_own_token` holds the cap, `MAX_TOKENS_PER_USER`; the
  `create_api_token` command has none.

The clipper calls from its own pages, which with a host permission for the server are not
subject to CORS, so the server sends no CORS headers. A content script would be.
