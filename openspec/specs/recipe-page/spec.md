# recipe-page Specification

## Purpose

How a recipe is shown to be read and cooked from: on a computer, on a phone and on paper.

## Requirements

### Requirement: Opens to be read
A recipe SHALL open without any editing control, so that a tap changes nothing. Edit recipe SHALL switch to editing, and Done editing back.

#### Scenario: Reading
- **WHEN** a recipe is opened
- **THEN** it has no edit buttons, tick boxes or move buttons

#### Scenario: Tap while reading
- **WHEN** a line of the recipe is tapped while reading
- **THEN** no editor opens

#### Scenario: Switch
- **WHEN** Edit recipe is pressed, then Done editing
- **THEN** the editing controls appear, then go

#### Scenario: After making a recipe
- **WHEN** a recipe was just created or duplicated
- **THEN** it opens for editing

#### Scenario: Nothing to show
- **WHEN** a recipe without a blurb is read
- **THEN** the page leaves the blurb out; while editing, a dash stands in its place to click

### Requirement: Contents
The page SHALL show the title, blurb, servings, ingredients by group, and method, with the cuisine, tags and source for the screen only.

#### Scenario: Ingredient line
- **WHEN** an ingredient has a preparation and a note
- **THEN** the line reads quantity, unit, name, a comma and the preparation, then the note in brackets

#### Scenario: Quantities
- **WHEN** a quantity is stored as `2.50` or `4.00`
- **THEN** it reads `2.5` or `4`

#### Scenario: Step title
- **WHEN** a step has a title
- **THEN** the title comes first, followed by a colon

#### Scenario: Cuisine and tags
- **WHEN** the recipe has a cuisine or tags
- **THEN** each links to the list of recipes with it

#### Scenario: Source on the web
- **WHEN** the source is a whole `http` or `https` address
- **THEN** it is a link; a book, or any other kind of address, is plain text

### Requirement: Markup in text
A few inline tags typed in a recipe SHALL be shown as formatting: underline and strikethrough in titles, and also bold and italic in blurbs and steps. Everything else SHALL be shown as text. What was typed is stored unchanged.

#### Scenario: Allowed tags
- **WHEN** a step, title or blurb holds an allowed tag
- **THEN** it is formatted

#### Scenario: Other tags
- **WHEN** the text holds any other tag, such as a script
- **THEN** it does nothing on the page

#### Scenario: Tag left open
- **WHEN** a tag is not closed
- **THEN** the formatting ends with that text, and does not run into the rest of the page

#### Scenario: Line breaks
- **WHEN** a blurb has new lines
- **THEN** they are shown

#### Scenario: Markup in a step's title
- **WHEN** a step's title holds a tag
- **THEN** it is shown as typed

### Requirement: Previous and next
The page SHALL lead to the previous and next recipe of the list the reader came from, going round at both ends.

#### Scenario: Within a search
- **WHEN** the recipe was opened from a search
- **THEN** previous and next stay within its results, in their order

#### Scenario: At the end
- **WHEN** the last recipe is shown
- **THEN** next is the first one

#### Scenario: Not in the search
- **WHEN** the recipe is no longer among the results
- **THEN** previous and next go through all the recipes

#### Scenario: Back to the list
- **WHEN** All recipes is followed
- **THEN** it opens the page of the list that holds the recipe

### Requirement: Phones
On a phone the recipe SHALL be a plain list, ingredients first, that never scrolls sideways.

#### Scenario: On a phone
- **WHEN** a recipe is opened on a narrow screen
- **THEN** the ingredients are above the method, and nothing is wider than the screen

#### Scenario: Browser font size
- **WHEN** the reader has set a larger font size in the browser
- **THEN** every text on the site grows with it, because no size is fixed in pixels

### Requirement: Printing
A printed recipe SHALL be the sheet alone, without the tools, cuisine or source.

#### Scenario: Source and cuisine
- **WHEN** a recipe is printed
- **THEN** its source and cuisine are left out
