# plurals Specification

## Purpose

When the name of an ingredient or a unit is shown in the plural.

## Requirements

### Requirement: Plural by quantity
An ingredient without a unit SHALL be shown in the plural when its quantity is anything but 1. The singular is what is stored.

#### Scenario: More than one
- **WHEN** a line has 2 and `onion`
- **THEN** it reads `2 onions`

#### Scenario: Below one
- **WHEN** the quantity is below 1
- **THEN** the name is in the plural

#### Scenario: One or none
- **WHEN** the quantity is 1, or missing
- **THEN** the name is in the singular

#### Scenario: With a unit
- **WHEN** the line has a unit, as in `200 g onion`
- **THEN** the ingredient stays in the singular

### Requirement: Units
A unit SHALL be plural at any recorded quantity but 1, except the ones that never change, such as `g`.

#### Scenario: Cloves
- **WHEN** a line has 2 and `clove`
- **THEN** it reads `2 cloves`

#### Scenario: Grams
- **WHEN** a line has 200 and `g`
- **THEN** it reads `200 g`

### Requirement: Making the plural
The plural SHALL follow a rule for the last word of the name, unless the ingredient or unit has its own.

#### Scenario: Two words
- **WHEN** the name is `spring onion`
- **THEN** the plural is `spring onions`

#### Scenario: Its own plural
- **WHEN** staff gave the ingredient a plural
- **THEN** it is used as written; one equal to the singular means the name never changes
