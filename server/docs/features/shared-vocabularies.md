# Shared vocabularies (multi-user)

What each list does is in `openspec/specs/vocabularies/` and `openspec/specs/cuisines/`.
This is how. Units and ingredients have notes of their own: `units.md` and
`ingredient-cleanup-tool.md`.

Every vocabulary model (`Ingredient`, `Tag`, `Unit`, `Cuisine`) has an `owner`, NULL for the
global list (plan 011, #46, #154, #171). Names are unique ignoring case within the global
list and within each owner's own, by a pair of `Lower(...)` constraints. The `resolve_*`
functions of `services/name_resolution.py` find a global row, then the owner's own, and make
a private one on a miss. Every route that changes a global row checks `is_staff`, and its
tests use the `other_user` fixture to show that a signed-in non-staff user is refused and
nothing is written.

- **Tags** are curated by staff in Django admin. `set_tags` (`services/recipe_metadata.py`)
  resolves the comma-separated names.
- **Cuisines** are a tree, `area.region.subregion`, through `Cuisine.parent` (PROTECT).
  Areas are not all places: `anglo` is the US, UK, Ireland, Canada, Australia and New
  Zealand. `fusion` and `modern` are global **tags**, being styles. Migration 0021 seeded
  the tree and folded the old flat names in; anything unmatched stayed as a top-level row
  for staff.

## Resolving a cuisine

`find_cuisine` looks up and never creates. On a miss `resolve_cuisine` makes the missing
levels, private, inside the deepest node the path names. The metadata form only checks the
name (`check_cuisine`); `create_recipe` and `save_metadata` make the cuisine in the save's
transaction, as tags are.

`Cuisine.clean()` forbids dots, loops, a fourth level, a private node inside another user's
and a global node inside a private one. The uniqueness rules are `cuisine_ci_unique_per_parent`
and `cuisine_ci_unique`, with `cuisine_ci_unique_private_per_parent` and
`cuisine_ci_unique_private` for each user's own nodes, so two users may each have a `marche`
under `med.italy`.

## The cuisine tool

`/recipes/cuisines/manage/`; its pure functions are in `services/cuisine_admin.py`. Merge and
Delete act on every user's recipes, and take nodes leaves first, as `parent` is PROTECT. A
private node as survivor or replacement for a node that is not its owner's raises
`CuisineOwnerError`, since those recipes' owners could not see it. The order "as added" is
by primary key, as there is no timestamp, so rows that predate the seeded tree sit above its
first area, `eu`.
