# steps Specification

## Purpose

The method of a recipe: its steps, their titles, and reshaping them.

## Requirements

### Requirement: Steps
A step SHALL have a text and may have a title. Steps SHALL be added, edited, deleted and moved, and always numbered without gaps.

#### Scenario: Added
- **WHEN** a step is added after others
- **THEN** it is the last one, or where its form sat on the page

#### Scenario: Deleted
- **WHEN** a step is deleted
- **THEN** the ones below move up

#### Scenario: Moved
- **WHEN** a step is moved up or down
- **THEN** it changes places with its neighbour; the first cannot go up, nor the last down

#### Scenario: Title cleared
- **WHEN** a step's title is emptied and saved
- **THEN** the step has no title, and shows no colon

#### Scenario: Empty text
- **WHEN** a step is saved without text
- **THEN** it is refused

#### Scenario: Two moves at once
- **WHEN** two moves are made at the same time
- **THEN** both are done, and the order stays whole

### Requirement: Selecting steps
Ticking steps SHALL show a panel that merges or deletes them together. Steps of other recipes SHALL never be touched.

#### Scenario: Panel
- **WHEN** steps are ticked and unticked
- **THEN** the panel appears and goes, and Merge needs two

#### Scenario: Bulk delete
- **WHEN** Delete is chosen for several steps
- **THEN** it asks first, then removes them and closes every gap

#### Scenario: Nothing selected
- **WHEN** the selection holds no step of this recipe
- **THEN** it is refused, and nothing changes

### Requirement: Merging
Merging SHALL append the ticked steps, however far apart, onto the one highest on the page, which keeps its title.

#### Scenario: Merged
- **WHEN** several steps are merged
- **THEN** their texts are joined in order in the highest, and the others go

#### Scenario: Too long
- **WHEN** the result is longer than a step may be
- **THEN** it is refused, and nothing changes

### Requirement: Splitting
Split at cursor SHALL cut a step in two where the cursor is, saving what was typed. The first half keeps the title; the second is a new step right below, without one.

#### Scenario: Split
- **WHEN** the cursor is between two words
- **THEN** the rest of the text is a new step below

#### Scenario: Inside a word
- **WHEN** the cursor is inside a word
- **THEN** the cut is before that word

#### Scenario: One half blank
- **WHEN** the cut would leave a half blank
- **THEN** it is refused, and the form stays open with its text

#### Scenario: Emoji and line breaks
- **WHEN** there are emoji or line breaks before the cursor
- **THEN** the cut is still where the cursor was
