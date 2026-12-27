# cuisines Specification

## Purpose

The tree of cuisines, and the staff tool that keeps it.

## Requirements

### Requirement: The tree
A cuisine SHALL be a place in a tree of at most three levels, written as a path such as `med.italy.sicily`. A recipe may point at any level.

#### Scenario: Too deep
- **WHEN** a fourth level is added, or a move would make one
- **THEN** it is refused

#### Scenario: Same name
- **WHEN** two cuisines inside the same one have the same name in any case
- **THEN** it is refused; under different ones it is accepted

#### Scenario: Loops and dots
- **WHEN** a cuisine is put inside itself, or its name has a dot
- **THEN** it is refused

### Requirement: Choosing a cuisine
The editor SHALL offer the paths the user sees, and take a path or a bare name that only one cuisine has.

#### Scenario: By path or name
- **WHEN** a path, or a name that only one cuisine has, is typed in any case
- **THEN** that cuisine is used

#### Scenario: New cuisine
- **WHEN** `med.italy.marche` is typed and `med.italy` has no `marche`
- **THEN** `marche` is made inside `med.italy`, private to the user

#### Scenario: New area
- **WHEN** a name with no dots is typed that no cuisine has
- **THEN** it becomes an area of the user's own

#### Scenario: Cannot be placed
- **WHEN** the name is one that several cuisines have, or has a blank part or a fourth level
- **THEN** the form says so, and nothing is made

### Requirement: The cuisine tool
Staff SHALL see every cuisine, whose it is, and search them. The list SHALL show the unused ones alone, and sort A to Z or in the order they were added.

#### Scenario: Whose
- **WHEN** a cuisine is private
- **THEN** the tool names its owner

#### Scenario: Unused
- **WHEN** Unused only is ticked
- **THEN** it lists cuisines no recipe of any user is on, or below

#### Scenario: Sorting
- **WHEN** the sort is changed
- **THEN** the list is in the order added

### Requirement: Changing the tree
Staff SHALL add, rename, move, merge and delete cuisines, for every user's recipes.

#### Scenario: Added
- **WHEN** staff add a cuisine
- **THEN** it is shared, inside a shared one

#### Scenario: Renamed and moved
- **WHEN** a cuisine is edited
- **THEN** it has its new name and place

#### Scenario: Merged
- **WHEN** cuisines are merged into one
- **THEN** their recipes move to it

#### Scenario: Deleted
- **WHEN** a cuisine is deleted, after a confirmation that counts every user's recipes
- **THEN** its recipes move to the replacement, or have no cuisine when none is given

#### Scenario: Something inside it
- **WHEN** a cuisine with others inside is deleted or merged
- **THEN** it is refused, unless a delete takes everything inside it too

### Requirement: Private cuisines in the tool
Staff SHALL share a user's cuisine with everyone, or merge it into a shared one. A private cuisine SHALL never end up on another user's recipe.

#### Scenario: Made shared
- **WHEN** Make it global is chosen
- **THEN** everyone sees it; inside a private cuisine, it is refused

#### Scenario: Another user's recipes
- **WHEN** a merge or a delete would put a private cuisine on another user's recipe
- **THEN** it is refused with the reason
