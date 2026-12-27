# ingredient-tool Specification

## Purpose

The staff tool that cleans up the ingredients every recipe shares: finding duplicates, merging, renaming, sharing and taking a change back.

## Requirements

### Requirement: Four columns
The tool SHALL show the actions, the ingredients, the staff member's own recipes that use the ticked ones, and a preview of a recipe.

#### Scenario: Recipes using them
- **WHEN** ingredients are ticked
- **THEN** their recipes are listed, only the staff member's own

#### Scenario: One recipe
- **WHEN** exactly one recipe is listed
- **THEN** its preview is shown; with any other number the preview is empty

#### Scenario: Actions
- **WHEN** too few ingredients are ticked for an action
- **THEN** its button is disabled, and a request is refused

### Requirement: Finding ingredients
The list SHALL be searched by any part of a name, and narrowed to unused ingredients, singular and plural pairs, or private ones.

#### Scenario: Search
- **WHEN** part of a name is typed in any case
- **THEN** the matching ingredients are listed, with how many were found and ticked

#### Scenario: Unused
- **WHEN** Unused only is ticked
- **THEN** only ingredients that no recipe of any user has, even as a substitute, are left

#### Scenario: Plural pairs
- **WHEN** there are both `onion` and `onions`, and Plurals only is ticked
- **THEN** both are listed

#### Scenario: Private
- **WHEN** an ingredient is private
- **THEN** it is marked with its owner, and Private only narrows to such ones

#### Scenario: Long list
- **WHEN** more than 100 match
- **THEN** the first 100 are shown, and Show more adds the next

#### Scenario: Select all
- **WHEN** the box above the list is ticked
- **THEN** only the ingredients on show are ticked

### Requirement: Editing
Staff SHALL change an ingredient's name, plural, family and diet.

#### Scenario: Saved
- **WHEN** an ingredient is edited
- **THEN** every recipe shows the change

#### Scenario: Several at once
- **WHEN** several are being edited and one is saved
- **THEN** the others stay open, as typed

#### Scenario: Name taken
- **WHEN** the new name is another ingredient's, in any case
- **THEN** it is refused

### Requirement: Deleting
A used ingredient SHALL be deleted only with a replacement, which takes its place in every user's recipes, as ingredient and as substitute.

#### Scenario: Unused
- **WHEN** an unused ingredient is deleted
- **THEN** it is gone

#### Scenario: Used
- **WHEN** a used ingredient is deleted with a replacement, after a confirmation that counts the recipes
- **THEN** the recipes have the replacement, in the same place

#### Scenario: No replacement
- **WHEN** a used ingredient is deleted without one
- **THEN** it is refused, and nothing is deleted

### Requirement: Merging
Merging SHALL move every recipe to the ingredient picked and delete the others, whose names become its aliases.

#### Scenario: Merged
- **WHEN** two ingredients are merged
- **THEN** every recipe has the one picked, and typing the other name finds it

#### Scenario: Recipe with both
- **WHEN** a recipe has both
- **THEN** it keeps both lines

### Requirement: Merging a plural
Merge plural SHALL take exactly two ingredients, merge the plural into the singular, and keep the plural's spelling.

#### Scenario: Kept spelling
- **WHEN** `chilis` is merged into `chili`
- **THEN** `chili` is shown as `chilis` in the plural, though the rule would say otherwise

#### Scenario: Which is which
- **WHEN** the panel opens
- **THEN** the singular is already picked

#### Scenario: Three
- **WHEN** three are ticked
- **THEN** it is not possible

### Requirement: Aliases
Staff SHALL give a shared ingredient other names, and take them away.

#### Scenario: Added
- **WHEN** an alias is added
- **THEN** typing it means the ingredient

#### Scenario: Already an ingredient
- **WHEN** the alias is the name of another ingredient
- **THEN** that ingredient is merged into this one

#### Scenario: Another's alias
- **WHEN** the alias already means another ingredient
- **THEN** it is refused with the reason

#### Scenario: Private ingredient
- **WHEN** the ingredient is private
- **THEN** it takes no aliases

### Requirement: Promoting
Promoting SHALL share a user's ingredient with everyone, joining every other private ingredient of that name to it.

#### Scenario: Promoted
- **WHEN** a private ingredient is promoted
- **THEN** it is shared, and other users' ones of that name are merged into it

#### Scenario: Already shared
- **WHEN** a shared ingredient has that name
- **THEN** the private one is merged into it

### Requirement: Nobody gets another user's ingredient
A change that would put a private ingredient in another user's recipe SHALL be refused.

#### Scenario: Private replacement
- **WHEN** a private ingredient is to replace one that another user's recipe has
- **THEN** it is refused, and nothing is written

### Requirement: Undo
The tool SHALL list its newest changes and take back the latest one: a delete, a merge, a plural merge, a promotion or an alias.

#### Scenario: Taken back
- **WHEN** Undo is pressed after a merge
- **THEN** the ingredients are back, ticked, and so is each recipe as it was

#### Scenario: Older change
- **WHEN** a newer change has not been undone
- **THEN** an older one cannot be

#### Scenario: Edited since
- **WHEN** a line was edited after the change
- **THEN** undo leaves that line as it is now

#### Scenario: Name taken since
- **WHEN** a deleted name is in use again
- **THEN** undo is refused, naming it

### Requirement: Duplicates report
`find_ingredient_duplicates` SHALL list names that differ only by case, and singular and plural pairs, changing nothing.

#### Scenario: Listed
- **WHEN** there are both kinds
- **THEN** each group is listed

#### Scenario: None
- **WHEN** there are none
- **THEN** it says so

### Requirement: Common synonyms
`add_ingredient_synonyms` SHALL list the aliases a kept list of synonyms would add, British name first, and add them only with `--apply`, as one change that Undo takes back.

#### Scenario: Dry run
- **WHEN** it runs without `--apply`
- **THEN** it lists them and writes nothing

#### Scenario: Applied
- **WHEN** it runs with `--apply`
- **THEN** the aliases are added, and one Undo removes them all

#### Scenario: Used elsewhere
- **WHEN** a synonym already means another ingredient
- **THEN** it is left alone, and the command says so
