# Units (`models/unit.py`, `name_resolution.find_unit`/`resolve_unit`, `normalise_units`)

What units do is in `openspec/specs/units/`, and shared and private lists in
`openspec/specs/vocabularies/`. This is how.

`IngredientInRecipe.unit` is a foreign key to `Unit` (#67, #154): a canonical singular
`name`, an optional `plural_name`, a `dimension` (`mass`, `volume` or `count`) and an
`owner`, NULL for the global list. Names are unique ignoring case within the global list
(`unit_name_ci_unique`) and within each user's own (`unit_name_ci_unique_per_owner`).
`Unit.clean` asks a global unit for a dimension. `UnitAlias` maps input-only spellings to a
global unit: no recipe references one, and `UnitAlias.clean` keeps a name from being both.
Migration `0026_seed_units` seeds the starting vocabulary; abbreviations are seeded with a
plural equal to their name, so that they never change.

## Resolving input

- `find_unit(text, owner=...)` looks up without creating: name, plural, alias, then an
  alias's plural, global first. `owner=None` sees the global units only.
- `resolve_unit(text, owner=...)` makes a private unit on a miss. It returns None for blank
  text, a size word and an amount phrase (`utils/unit_words.py`). The editor's form refuses
  those two; anything else is resolved inside the row's write
  (`ingredient_groups.resolve_row_names`), so a refused form makes no unit.

## The staff tool

`/recipes/units/manage/` is built like the cuisine tool (`views/unit_admin.py`,
`services/unit_admin.py`, `forms/unit_admin_forms.py`). A private unit may only replace
units in its owner's recipes: anything else raises `UnitScopeError`.

## Display

`display_unit` uses the stored quantity and `unit_at` the scaled one. Any unit, canonical or
legacy, keeps the ingredient name singular.

## Legacy text and the clean-up command

Units typed before #67 were free text. Migration `0025_unit_vocabulary` keeps that text in
`IngredientInRecipe.legacy_unit` and leaves `unit` empty. Reversing it writes each canonical
unit's name back into the text column; reversing `0032_private_units` does the same for
private units, and deletes them.

`normalise_units` (`services/unit_normalisation.py`) moves the text. It reads the global
units only, since one value may be in many users' rows, and never makes a private unit. It
clears the quantity beside `to taste`, since scaling would multiply it. For a value it
leaves, add an alias or edit the rows, and run it again. `--apply` is one transaction, and
reports by id the rows it skips. Once a production database reports "No legacy units left",
a later migration can drop `legacy_unit`.
