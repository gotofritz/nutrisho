# recipe-duplication Specification

## Purpose

Making a second recipe out of an existing one, whole and independent of it.

## Requirements

### Requirement: Duplicate
Duplicate SHALL make a full copy of a recipe for its owner, under a new name.

#### Scenario: Everything copied
- **WHEN** a recipe is duplicated
- **THEN** the copy has the same details, tags, steps, groups and ingredients, and the original keeps its own

#### Scenario: Name
- **WHEN** the copy is named
- **THEN** its name says it is a copy, with a number when that name is taken

#### Scenario: Long name
- **WHEN** the name is as long as a name may be
- **THEN** it is shortened to make room
