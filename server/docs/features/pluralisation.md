# Pluralisation (`recipes/utils/pluralise.py`, `Ingredient.plural`)

When a name is shown in the plural is in `openspec/specs/plurals/`. This is how.

A plural is the display form of **one** ingredient, never a second row, so nothing persists
it: it is computed on render.

`pluralise.py` holds the rule as a pure function with no Django imports. It leaves names
already ending in `-s` alone, since food nouns ending in `-s` are nearly always already
plural or mass (`oats`, `chives`, `asparagus`). `Ingredient.plural` layers the `plural_name`
override on top; it covers the irregulars the rule deliberately does not chase, and is
edited in the clean-up tool.

`display_ingredient_name` decides from the whole `IngredientInRecipe`: the quantity is
recorded and is not 1, **and** there is no unit, canonical or legacy. The unit check is what
keeps mass nouns safe: `200 g onion` must never become `200 g onions`. A scaled page decides
on the displayed quantity (`ingredient_name_at`). Units follow the same quantity rule; see
`units.md`.
