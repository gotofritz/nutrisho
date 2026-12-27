# Search (`recipes/services/recipe_search.py`, `recipes/utils/search_query.py`)

What search does is in `openspec/specs/recipe-search/`. This is how.

The box at the top of every signed-in page (`partials/_site_search.html`, rendered by
`base.html` and again by `_recipe_content.html` for a boosted visit) is a plain GET to the
list. On the list, typing or picking a filter swaps `#search-results` only
(`partials/_search_results.html`, chosen by `HX-Target`) and pushes the URL.

The URL is the state: `q`, `in`, `cuisine`, `tag` and `page`, parsed by `views/_search.py`.
`search_from` builds a `RecipeSearch`; `search_recipes` turns it into one queryset.

- **Terms.** `parse_query` reads words, phrases and exclusions, and caps the total at
  `MAX_TERMS`.
- **Matching.** A term matches at the start of a word, `(^|\W)term`, through `__iregex`
  (Django's SQLite backend runs Python's `re`; PostgreSQL reads the pattern the same way,
  unlike `\b`). `term_variants` adds the singulars a plural may come from, the reverse of
  `utils/pluralise.py`. Every match is an `EXISTS` or a single-row join, so a recipe never
  repeats however many ingredients match.
- **Steps are not searched**: their text carries inline tags and has no plain-text column.
- **What matched.** `matched_ingredients` fetches the names for a page in one query.

**Plain text.** Titles and descriptions are stored as typed, inline tags and all (#17), so a
raw `icontains` for `u` would match every underlined title. `Recipe.save()` writes their
tag-free text (`utils/plain_text.py`) into `plain_name` and `plain_description`, adding them
to `update_fields` when only the typed field is saved; search reads only those, and names
are unique per owner by `plain_name` (`recipes_recipe_unique_plain_name_per_owner`).
Anything writing names must go through `save()`: a queryset `update()` or `bulk_create`
would leave the plain columns stale.

**Prev/next** on the recipe page: the result links carry the search, and `_get_recipe_nav`
takes the ids of `search_recipes` for it, in list order.
