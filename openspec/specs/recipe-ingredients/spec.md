# recipe-ingredients Specification

## Purpose

The ingredient list of a recipe: its lines, their substitutes and the groups they sit in.

## Requirements

### Requirement: Ingredient lines
A line SHALL have a name, and may have a quantity, a unit, a preparation, a note and a substitute. Lines SHALL be added, edited, deleted and moved within their group.

#### Scenario: Added
- **WHEN** a line is added to a group
- **THEN** it is in that group, where its form sat

#### Scenario: Renamed
- **WHEN** a line's name is changed
- **THEN** the line uses the other ingredient, and the first one keeps its name for other recipes

#### Scenario: Negative quantity
- **WHEN** the quantity is below zero
- **THEN** it is refused

#### Scenario: Moved
- **WHEN** a line is moved up or down
- **THEN** it changes places with its neighbour in the group

#### Scenario: Refused line
- **WHEN** a line cannot be saved
- **THEN** no ingredient or unit is made for it either

### Requirement: Substitutes
A line may name another ingredient to use instead, which SHALL be shown after it, as in `onions or shallots`.

#### Scenario: Shown
- **WHEN** a line of onions has shallots as its substitute
- **THEN** it reads `2 onions or shallots`

#### Scenario: Cleared
- **WHEN** the substitute is emptied and saved
- **THEN** the line has none

#### Scenario: Itself
- **WHEN** the substitute is the same ingredient, under this or another name
- **THEN** it is refused

### Requirement: Suggestions
Typing a name SHALL suggest up to 20 ingredients the user can see, those starting with the text first.

#### Scenario: Order
- **WHEN** some names start with the text and others hold it
- **THEN** the ones that start with it come first

#### Scenario: Other users' ingredients
- **WHEN** another user has a matching ingredient of their own
- **THEN** it is not suggested

#### Scenario: As one types
- **WHEN** a name is typed in the editor
- **THEN** the suggestions fill in

### Requirement: Groups
Ingredients SHALL sit in groups, such as the sauce. The only group of a recipe may be unnamed; with two, each SHALL have a name.

#### Scenario: Second group without a name
- **WHEN** a recipe has a group and another is added without a name
- **THEN** it is refused

#### Scenario: Name removed
- **WHEN** a group's name is emptied
- **THEN** it is accepted for the only group, and refused when there are others

#### Scenario: Moved
- **WHEN** a group is moved up or down
- **THEN** it changes places with its neighbour

### Requirement: Moving lines between groups
Ticked lines SHALL move together to another group or a new one, keeping the order they had on the page.

#### Scenario: To another group
- **WHEN** lines of several groups are moved to one
- **THEN** they are there in page order

#### Scenario: To a new group
- **WHEN** lines are moved to a new group
- **THEN** the group is made with them; without a name it is refused

### Requirement: Empty groups go
A group that loses its last line SHALL go too, except the recipe's last group.

#### Scenario: Emptied
- **WHEN** the last line of a group is deleted or moved away
- **THEN** the group goes from the recipe and from the page

#### Scenario: Only group
- **WHEN** the only group is emptied
- **THEN** it stays

### Requirement: Deleting a group
Deleting a group SHALL delete its lines, after asking and saying how many. A recipe's last group SHALL not be deleted.

#### Scenario: Asked
- **WHEN** a group with lines is deleted
- **THEN** the question says how many ingredients go; an empty group goes without asking

#### Scenario: Last group
- **WHEN** the only group is deleted
- **THEN** there is no button for it, and a request is refused with the ingredients kept
