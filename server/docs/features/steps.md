# Steps

What steps do is in `openspec/specs/steps/`. This is how.

## Titles (`Step.step_title`)

Scraped recipes bury the heading of a step in its text, as `<u>RAGÚ</u>: Sauté the
beef`. The heading is a field of its own instead. It carries **no markup**:
`_step_display.html` escapes the title outright, while `step_text` goes through
`safe_step_html`, and the colon stays outside `.step-title`, being punctuation.
Nothing splits a title off the text at import or save: whether a colon introduces a
heading is a judgement, not a rule.

## Merging, splitting and bulk-deleting (`recipes/services/step_editing.py`)

`create_step`, `save_step`, `merge_steps` and `split_step` write the rows; the text rules
they apply are the pure functions in `recipes/utils/step_text.py`.

Checkboxes (`.step-select`) post `step_ids`. The panel, any error and the `<ol>` live in
`_steps_block.html` (`#steps-block`), which every multi-row action re-renders whole; move
up/down swaps only `#steps-list`. Each up/down pair of routes (steps, ingredient rows,
groups) is one view taking `direction` from the route, which keeps the
`*_move_up`/`*_move_down` names. Selections are posted with the request, never stored; a
stale or foreign id is ignored.

- **Merge** checks the result against the limit an edit obeys, and answers 422 rather than
  truncating.
- **Split** posts the form as typed plus `split_at`, the cursor offset in code points,
  computed by `app.js` from the button's `data-split-at`. The server folds CRLF to LF so
  that offsets match the textarea. The form targets its own row, so success answers with
  `HX-Retarget` onto `#steps-block`. Inline tags cut by a split are left to the render-time
  sanitizer, which balances them.

## Sequencing (`recipes/utils/sequencing.py`)

All `index_in_sequence` changes go through shared, transactional helpers:
`insert_at_index` (create at a DOM position), `remove_and_compact` (delete and close the
gap), `remove_many_and_compact` (delete several, keeping the sequence's base) and
`move_in_sequence` (swap with a neighbour through a `-1` sentinel, for SQLite's
per-statement unique checks). Views must not do index arithmetic of their own.
