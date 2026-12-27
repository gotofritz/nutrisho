# Scaling (`recipes/utils/scaling.py`, `recipes/services/recipe_scaling.py`)

What scaling does is in `openspec/specs/scaling/`. This is how.

Scaling is presentation, not a write (#36). `parse_servings` reads `?servings=N` (1 to
32767), `scale_factor` turns it into an exact `Fraction` of the stored servings (None when
there is nothing to scale), and the `scaled_quantity` filter scales each quantity on
render. A quantity is multiplied before it is divided and every view starts from the stored
value, so nothing drifts. Rounding is half up. The URL is the state, so a scaled page is
bookmarkable and printable.

A scaled page renders `_scaled_ingredients.html`, a read-only list, instead of the inline
editors: those would show and save stored quantities. Plurals follow the displayed quantity
(`ingredient_name_at`, `unit_at`).

"Save as scaled copy" posts to `scale/copy/`, which calls `save_scaled_copy`:
`duplicate_recipe` (#35), then the copy's servings and quantities are set at the column's
two decimals. A quantity that would overflow `DecimalField(7, 2)` or round to `0.00` raises
`ScaleError` inside the transaction, so nothing is created. Nothing writes scaled values
onto an existing recipe.
