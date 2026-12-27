# Ingredient clean-up tool (`recipes/services/`, `recipes/views/ingredient_admin.py`)

What the tool does is in `openspec/specs/ingredient-tool/`. This is how.

It is a subsystem of its own under `/recipes/ingredients/manage/`, separate from the
per-recipe inline editor and Django admin; the `manage/` prefix keeps it clear of the
`<recipe_id>/ingredients/...` routes. Every route is wrapped in `htmx_staff_required`
(`views/_auth.py`): an htmx request gets a short plain-text 403, which the htmx config never
swaps, so the global banner reports it; a full page raises `PermissionDenied`.

`services/ingredient_admin.py` holds pure query and mutation functions with no HTTP
concerns. Views own request parsing, guards and partial selection.

## The page

- Clicking an action collapses columns 2-4 into a full-width workspace panel and turns the
  clicked button into Cancel.
- Column 4 is a template of its own, not a trimmed `partials/_recipe_content.html`: that one
  brings the site header and margin tools, and `hx-get` edit triggers. Every response that
  rebuilds the matches rebuilds the preview with it, so a preview never outlives them.
- **Selection lives in the request.** Checkboxes post `ingredient_ids`, and every re-rendered
  partial echoes them back. A change or a search refreshes its own column and swaps the other
  affected fragments out of band, so counts, the select-all box and the buttons' state are all
  server-rendered. The workspace carries the selection as hidden inputs, since it replaces the
  column holding the checkboxes.
- `hx-include` must name the inputs themselves (`.ingredient-pick:checked`,
  `.workspace-pick`): pointing it at a container sends nothing.
- `indeterminate` is a DOM property with no HTML attribute. The select-all box carries
  `data-indeterminate`, and `app.js` sets the property from it on load and after every swap.
  The row checkboxes trigger with `hx-trigger="change target:.ingredient-pick"`, so that a tick
  of the select-all box fires only its own request.
- **Paging (#80).** How many rows are on show (`PAGE_SIZE` at first) travels as `limit` in the
  hidden `#ingredient-limit` input. Every `hx-include` in the tool names it except search and
  the filter boxes, which start afresh; a test checks the templates for this. The column is
  never shorter than its last selected row.
- **Filters** are one typed mapping (`_Filters`), forwarded as `**filters`, so adding one does
  not widen every call site.
- Saving the only edit panel closes the workspace (`HX-Retarget` onto `#columns`): re-rendering
  a lone panel looks like nothing happened. The panels carry the selection, so that the view
  can tell whether others are open.

## Typed names

`services/name_resolution.py` is the only place that turns a typed name into a row. After the
name misses, `find_ingredient` tries a visible row whose **plural** is the typed name, then an
**alias** in `IngredientAlias`, then an alias's rule plural; global rows win at every step. The
names carry a `Lower(...)` constraint (`ingredient_name_ci_unique` for global rows,
`ingredient_name_ci_unique_per_owner` for private ones), so a raw `get_or_create(name=...)`
would answer 500 on `Onion` when `onion` exists (#34).

Aliases are input-only, global and staff-defined: no recipe references one.
`IngredientAlias.clean` and `IngredientForm` keep a name from being both an ingredient and an
alias, and the services fold any same-named rows in before adding one.

## Repointing (important)

`IngredientInRecipe.ingredient` *and* `.substitute` are both `on_delete=PROTECT`, so
`delete_ingredients` and `merge_ingredients` repoint **both** inside one transaction before
deleting. A delete with no usable replacement answers 422 rather than letting PROTECT surface
as a 500. A private replacement for another user's recipe raises `IngredientScopeError`.

Merge, Merge plural, Promote and Alias all end in `delete_ingredients`, which hands a global
replacement the victims' aliases, so none is orphaned; without a replacement they cascade.

- Unused ingredients are never pruned by themselves: renames, deletions and imports leave
  them, and whether they are junk is the owner's call.
- An `onions` row beside `onion` is bad data, since a plural is a display form. Fixing it is a
  merge in the tool, never a data migration: which row survives is the owner's call.
- **Merge plural** writes the deleted name **verbatim** onto `plural_name`, even when the rule
  agrees, and over any earlier override. `suggest_singular` preselects the half that pluralises
  into the other. `_SELECTION_BOUNDS` caps it at two: with two plural rows there is no telling
  which spelling wins.
- British spelling wins. The synonym list is in `services/ingredient_synonyms.py`, each group
  British name first: edit it there and run `add_ingredient_synonyms` again.
- A database from before the case constraint is cleaned up with `find_ingredient_duplicates`
  before migrating.

## History and Undo (#75)

Each view runs its service inside `journaled(user=request.user)`
(`services/ingredient_journal.py`) and passes the `Journal` down. The services note each step
just before writing it: rows about to be deleted (whole, with the aliases that would cascade),
recipe rows and aliases about to be repointed, rows created and fields about to change. The
outermost service names the change. On success the steps are one `IngredientChange` row; a
failure rolls the record back with the change.

`undo_change` replays the steps backwards, but only for the newest change not yet undone, so
that a later change never stands on rows an undo takes back. Deleted rows come back with their
old ids (SQLite `AUTOINCREMENT` never reuses one). A recipe row goes back only if it still
points where the change left it.
