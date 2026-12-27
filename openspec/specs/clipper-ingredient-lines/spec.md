# clipper-ingredient-lines Specification

## Purpose

How the clipper turns a line of text into a quantity, a unit and an ingredient, using the user's lists.

## Requirements

### Requirement: Ingredient
The ingredient SHALL be the longest name of the user's lists that is in the line as whole words, in any spelling the server knows.

#### Scenario: Longest name
- **WHEN** a line holds two names of the lists, one inside the other
- **THEN** the longer is taken

#### Scenario: Another spelling
- **WHEN** the line has a plural or an alias
- **THEN** the main name is taken

#### Scenario: Part of a word
- **WHEN** a name is only part of a word in the line
- **THEN** it is not taken

### Requirement: Unit and quantity
The unit SHALL be a name of the lists next to the ingredient or next to its amount, and the quantity the nearest number before.

#### Scenario: Before the ingredient
- **WHEN** the unit is just before the ingredient
- **THEN** it is taken

#### Scenario: After the ingredient
- **WHEN** the line is like `2 garlic cloves`
- **THEN** the unit after the ingredient is taken

#### Scenario: Words in between
- **WHEN** the line is like `190g plain flour`
- **THEN** the amount and its unit are taken, and `plain` stays in Rest

#### Scenario: Unknown ingredient
- **WHEN** the lists have no ingredient of the line
- **THEN** the amount and unit at its start are still taken

#### Scenario: Range
- **WHEN** the amount is a range
- **THEN** it stays in Rest

### Requirement: Rest
Every word not taken SHALL stay in Rest, which is never saved. A press SHALL copy it, or the part of it selected, to the preparation, the substitute or the note.

#### Scenario: Nothing lost
- **WHEN** a line is scanned
- **THEN** the words not taken are in Rest as they were written

#### Scenario: Copied
- **WHEN** part of Rest is selected and copied
- **THEN** only that part goes to the field

#### Scenario: Not saved
- **WHEN** the draft is saved
- **THEN** Rest is left out, and the row says so beforehand

### Requirement: Lines that are not one ingredient
A line that continues the one before SHALL be joined to it, and a first line that is a heading SHALL name the group.

#### Scenario: Continued
- **WHEN** a line starts with a comma or a bracket, or the one before ends with a comma
- **THEN** they are one row

#### Scenario: Heading
- **WHEN** the first line has no amount, and nothing in it is known or it starts with `For`
- **THEN** it is the group's name

#### Scenario: First line with an amount
- **WHEN** the first line starts with an amount
- **THEN** it is a row
