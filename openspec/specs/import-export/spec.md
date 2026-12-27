# import-export Specification

## Purpose

Taking all of one's recipes out of Nutrisho, and bringing recipes in from a file or a web page's data.

## Requirements

### Requirement: Export
Export SHALL download all of the user's recipes, the trash included, as one JSON document that names its format and version.

#### Scenario: Downloaded
- **WHEN** Export is chosen
- **THEN** the file holds the user's recipes and nobody else's

#### Scenario: Complete
- **WHEN** a recipe is exported
- **THEN** everything stored about it is there, and quantities are not rounded

### Requirement: Round trip
Importing an export SHALL lose nothing, for the same user or another, on this server or another.

#### Scenario: Another user
- **WHEN** another user imports the file
- **THEN** their export is the same document

#### Scenario: After deleting everything
- **WHEN** a user deletes all their recipes and imports their export
- **THEN** they are all back

### Requirement: Import adds
An import SHALL make new recipes and never change one that is there.

#### Scenario: Name taken
- **WHEN** an imported recipe has the name of one the user has
- **THEN** it gets ` Imported`, with a number if needed, and the result says so

#### Scenario: Known names
- **WHEN** the file names ingredients, tags or units that the user sees
- **THEN** they are used as they are; others become the user's own

#### Scenario: Cuisine that cannot be placed
- **WHEN** a cuisine in the file cannot be placed
- **THEN** the recipe comes in without one, with a warning

### Requirement: Bad files
A file SHALL be checked whole before anything is written, and refused with the place of what is wrong.

#### Scenario: Not a document
- **WHEN** the file is not one Nutrisho can read, or is from a newer version
- **THEN** it is refused, and nothing is written

#### Scenario: Text too long
- **WHEN** a text is longer than its field allows
- **THEN** it is refused, naming the field

#### Scenario: Too large
- **WHEN** the file is too large
- **THEN** it is refused

### Requirement: Recipes from web pages
The import SHALL also take the schema.org data that recipe pages carry, wherever the page put it.

#### Scenario: Read
- **WHEN** a page's JSON-LD is imported
- **THEN** its name, description, servings, source, ingredients and steps make a recipe

#### Scenario: Shapes
- **WHEN** the recipe is alone, in a list or in a graph
- **THEN** it is found

#### Scenario: Too long
- **WHEN** a text of the page is longer than its field
- **THEN** it is cut to fit

#### Scenario: Something missing
- **WHEN** the page gives no name or servings
- **THEN** the recipe is `Untitled recipe`, for 1

#### Scenario: Ingredient line
- **WHEN** a line reads like `3 cloves garlic, finely chopped`
- **THEN** it is split into quantity, unit, name and preparation; what is in brackets is a note
