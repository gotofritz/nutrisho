# clipper-capture Specification

## Purpose

Taking the text a person selected on a web page into the clipper.

## Requirements

### Requirement: Clipping
Selected text SHALL be clipped from the right-click menu, which says where it goes: title, blurb, a new ingredient group, the open group, or the steps. The shortcut and the toolbar button SHALL clip to a new ingredient group.

#### Scenario: From the menu
- **WHEN** a place is picked under Clip into Nutrisho
- **THEN** the sidebar opens, and the text goes there

#### Scenario: Shortcut and button
- **WHEN** the shortcut or the toolbar button is pressed
- **THEN** the selection is clipped

#### Scenario: Nothing selected
- **WHEN** nothing is selected
- **THEN** nothing is stored, and the last clipping stays

### Requirement: The text as it was seen
The clipped text SHALL keep the lines a person saw, and leave out what the page hides.

#### Scenario: Lists and paragraphs
- **WHEN** the selection holds list items or paragraphs
- **THEN** each has a line of its own

#### Scenario: Hidden text
- **WHEN** the selection spans text the page does not show
- **THEN** it is left out

#### Scenario: Too much
- **WHEN** the selection is longer than the limit
- **THEN** it is cut, and marked as cut

#### Scenario: Pages that cannot be read
- **WHEN** the browser lets no extension read the page
- **THEN** the menu's own copy of the text is used, and the sidebar says what could not be read

### Requirement: Only on request
The clipper SHALL read a page only when asked, and then only the selection, the title and the address.

#### Scenario: Not asked
- **WHEN** a page is open and nothing was clipped
- **THEN** the clipper reads nothing of it

#### Scenario: Asked
- **WHEN** text is clipped
- **THEN** nothing else of the page is taken
