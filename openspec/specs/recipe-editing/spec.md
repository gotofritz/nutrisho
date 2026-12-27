# recipe-editing Specification

## Purpose

Creating a recipe and changing it in place, by mouse, touch or keyboard, without losing what was typed.

## Requirements

### Requirement: New recipe
A new recipe SHALL need a name and servings, and take a blurb, cuisine, tags and source.

#### Scenario: Created
- **WHEN** the form is sent with a name and servings
- **THEN** the recipe is made, with its cuisine and tags, and opens

#### Scenario: Something missing
- **WHEN** the name or the servings are missing
- **THEN** the form comes back with the error, and nothing is made

### Requirement: Names are unique
A user SHALL not have two recipes of the same name outside the trash. Names that differ only by markup are the same.

#### Scenario: Name taken
- **WHEN** a recipe is created or renamed to a name its owner already uses
- **THEN** the form says so, and nothing is written

#### Scenario: Only markup differs
- **WHEN** the name is `<u>Foo</u>` and there is a `Foo`
- **THEN** it counts as taken

### Requirement: Editing in place
While editing, each line of the recipe SHALL open its own small form in its place. Saving SHALL put the changed line back; Cancel SHALL put back the line as it was.

#### Scenario: Saved
- **WHEN** a line is changed and saved
- **THEN** only that line is replaced, with what is stored now

#### Scenario: Not valid
- **WHEN** what was typed cannot be saved
- **THEN** the form stays, with the text and the error

#### Scenario: Details form
- **WHEN** Edit details is used
- **THEN** name, blurb, servings, cuisine, tags and source are saved together, and the recipe opens

#### Scenario: Two people, two fields
- **WHEN** another field of the recipe changed since the form was opened
- **THEN** saving this one leaves the other as it is now

### Requirement: Drafts
The `+ Add` buttons SHALL open a blank form that is stored only when saved, where it sits on the page.

#### Scenario: Nothing stored yet
- **WHEN** `+ Add` is pressed
- **THEN** a blank form appears, and nothing is made

#### Scenario: Cancelled
- **WHEN** a draft is cancelled
- **THEN** it goes, without a trace

#### Scenario: Saved out of order
- **WHEN** two drafts are open and the lower one is saved first
- **THEN** both end up where they sat on the page

### Requirement: A failed save is never silent
When a change cannot be saved, the page SHALL say so and keep what was typed.

#### Scenario: Refused
- **WHEN** a save fails, for example because the line was deleted in another tab
- **THEN** a banner says the change was not saved, and the form keeps its text

#### Scenario: No connection
- **WHEN** the connection drops during a save
- **THEN** the banner says so, until a later save works

#### Scenario: Row gone
- **WHEN** a line deleted elsewhere is saved
- **THEN** nothing is made again in its place

### Requirement: Keyboard
Everything on the site SHALL work from the keyboard, and every control SHALL have a name.

#### Scenario: Open and cancel
- **WHEN** a line has the focus and Enter is pressed, then Escape
- **THEN** its editor opens, then closes unsaved with the focus back on the line

#### Scenario: Escape in a draft
- **WHEN** Escape is pressed in an unsaved draft
- **THEN** the draft goes

#### Scenario: Every page
- **WHEN** any page or part of one is checked
- **THEN** whatever reacts to a click can be reached by keyboard, and every link, button and field has a name

### Requirement: Key hints
Resting on a control for two seconds, with the pointer or the keyboard, SHALL show which keys work it.

#### Scenario: After a pause
- **WHEN** the pointer rests on a button
- **THEN** its keys appear after the pause, and not before

#### Scenario: Put away
- **WHEN** the pointer leaves, or a key is pressed
- **THEN** the hint goes

#### Scenario: In an editor
- **WHEN** a field of an editor has the focus
- **THEN** the hint names the keys that save and cancel

#### Scenario: After a click
- **WHEN** a control was just clicked
- **THEN** no hint is shown

### Requirement: Focus and announcements
After a change the focus SHALL go somewhere sensible, and what a screen cannot show SHALL be read out by a screen reader.

#### Scenario: Editor opened
- **WHEN** an editor opens
- **THEN** its first field has the focus

#### Scenario: Moved
- **WHEN** a line is moved up or down
- **THEN** the same button keeps the focus, because it keeps its id

#### Scenario: Deleted
- **WHEN** a step, ingredient or group is deleted
- **THEN** that is announced

#### Scenario: Errors
- **WHEN** a form comes back with errors
- **THEN** each error is an alert, and its field is marked
