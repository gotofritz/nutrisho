# clipper-drafts Specification

## Purpose

The recipes being put together in the clipper before they are saved, and how they are kept.

## Requirements

### Requirement: A draft for each page
Clipping SHALL start a draft named after the page, with its address as the source. Clips from the same page SHALL go on into its draft.

#### Scenario: First clip
- **WHEN** text is clipped from a page without a draft
- **THEN** a new draft starts, named after the page

#### Scenario: Same page
- **WHEN** more is clipped from that page, even after Source was changed
- **THEN** it goes into the same draft

#### Scenario: Another page
- **WHEN** text is clipped from another page
- **THEN** another draft starts, and the earlier one stays in the list

### Requirement: Where a clip goes
A title SHALL replace the recipe's name; anything else SHALL be added to what is there.

#### Scenario: Title
- **WHEN** text is clipped as the title
- **THEN** it replaces the name

#### Scenario: Blurb and steps
- **WHEN** text is clipped to the blurb or the steps
- **THEN** it is added after what is there, a step for each line or paragraph

#### Scenario: Ingredients
- **WHEN** text is clipped as ingredients
- **THEN** its lines go to the open group, or to a new one when none is open

### Requirement: Drafts are kept
Drafts SHALL be kept in the browser until they are saved or discarded, even after a restart.

#### Scenario: Sidebar opened again
- **WHEN** the sidebar is closed and opened
- **THEN** the draft is there as it was

#### Scenario: New browser session
- **WHEN** the browser was restarted
- **THEN** no draft is open, and the ones kept are listed

#### Scenario: Discarded
- **WHEN** a draft is discarded
- **THEN** it goes, and the last one left opens

#### Scenario: Clear all
- **WHEN** Clear all is pressed
- **THEN** every draft and the clipping go

#### Scenario: Saved ones
- **WHEN** a new draft starts
- **THEN** the drafts already saved go

### Requirement: One thing open
The draft SHALL show each row, step and group as it will read, and open one at a time to edit.

#### Scenario: Row
- **WHEN** a row is opened
- **THEN** the one open before folds

#### Scenario: Step after row
- **WHEN** a step is opened while a row is open
- **THEN** the row folds

#### Scenario: Group
- **WHEN** a group is opened
- **THEN** the one open before closes

### Requirement: Editing
Every part of a draft SHALL be edited, added, moved and deleted by hand.

#### Scenario: Added
- **WHEN** + ingredient, + group or + step is pressed
- **THEN** an empty one is added and opened

#### Scenario: Moved past the end
- **WHEN** the last row of a group is moved down
- **THEN** it is the first of the next group, which opens

#### Scenario: Row that is a heading
- **WHEN** a row is made a heading
- **THEN** it is the name of a new group holding the rows below it

### Requirement: The user's own lists
The fields SHALL offer the names in the user's lists, and mark a name the lists do not have as new.

#### Scenario: Offered
- **WHEN** an ingredient, substitute, unit or cuisine is typed
- **THEN** the field offers the names in the lists

#### Scenario: New
- **WHEN** an ingredient, unit, cuisine or tag is not in the lists
- **THEN** it is marked new

#### Scenario: Lists that do not load
- **WHEN** the lists cannot be loaded
- **THEN** the sidebar says why, and tries again when asked
