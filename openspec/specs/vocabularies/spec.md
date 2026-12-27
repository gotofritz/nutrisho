# vocabularies Specification

## Purpose

The lists of ingredients, tags, units and cuisines: what everyone shares, what is one user's own, and how a typed name finds its place.

## Requirements

### Requirement: Shared and private
Each list SHALL have entries everyone sees, kept by staff, and each user's own, which no other user sees.

#### Scenario: Unknown name typed
- **WHEN** a user types an ingredient, tag or unit that neither list has
- **THEN** it is made, private to them

#### Scenario: Known name typed
- **WHEN** a user types a name everyone shares
- **THEN** the shared one is used, even if they have one of their own with that name

#### Scenario: Another user's
- **WHEN** another user has an entry of that name
- **THEN** it is never used or offered

#### Scenario: User deleted
- **WHEN** a user is deleted
- **THEN** their own entries go with them

### Requirement: One entry for each name
Names SHALL be unique whatever their case, within the shared list and within each user's own.

#### Scenario: Another case
- **WHEN** `Onion` is typed and there is `onion`
- **THEN** `onion` is used, spelled as it is stored

#### Scenario: Spaces around
- **WHEN** a name is typed with spaces around it
- **THEN** they do not count

#### Scenario: Two users
- **WHEN** two users each make an entry of the same name
- **THEN** each has their own

### Requirement: Plurals and aliases
A plural or an alias of an ingredient SHALL mean that ingredient. What is stored and shown is always the main name.

#### Scenario: Plural typed
- **WHEN** `onions` is typed and there is `onion`
- **THEN** `onion` is used

#### Scenario: Alias typed
- **WHEN** `eggplant` or `eggplants` is typed, and `eggplant` is an alias of `aubergine`
- **THEN** `aubergine` is used

#### Scenario: Alias and ingredient
- **WHEN** a name is already an ingredient
- **THEN** it cannot also be an alias, nor an alias an ingredient

### Requirement: Tags on a recipe
Tags SHALL be typed as names separated by commas, and saving SHALL replace the ones there.

#### Scenario: Replaced
- **WHEN** the tags of a recipe are edited
- **THEN** it has exactly the ones typed

#### Scenario: Too long
- **WHEN** a tag is longer than a tag may be
- **THEN** it is refused
