# recipe-trash Specification

## Purpose

Deleting a recipe without losing it, and getting it back.

## Requirements

### Requirement: Delete goes to the trash
Deleting a recipe SHALL move it to the trash, whole. It SHALL then be missing everywhere but there.

#### Scenario: Deleted
- **WHEN** a recipe is deleted, after a confirmation that says it can be restored
- **THEN** it is in the trash with all its contents, and the next recipe opens

#### Scenario: Hidden
- **WHEN** a recipe is in the trash
- **THEN** the list, the search and their filters leave it out, and its page is a 404

#### Scenario: Name free again
- **WHEN** a new recipe takes the name of one in the trash
- **THEN** it is accepted

### Requirement: Undo and restore
The page after a delete SHALL offer Undo once, and the Trash page SHALL restore any recipe of the user's.

#### Scenario: Undo
- **WHEN** Undo is pressed
- **THEN** the recipe is back, and opens

#### Scenario: Trash page
- **WHEN** the Trash page is opened
- **THEN** it lists the user's deleted recipes only, newest first

#### Scenario: Name taken since
- **WHEN** a recipe is restored and its name is in use
- **THEN** ` Restored` is added to its name, with a number if needed

### Requirement: Delete for good
Only a recipe in the trash SHALL be deleted for good. Nothing empties the trash by itself.

#### Scenario: From the trash
- **WHEN** Delete for good is chosen
- **THEN** the recipe is gone

#### Scenario: Not in the trash
- **WHEN** a recipe that is not in the trash is sent to be deleted for good
- **THEN** it is refused
