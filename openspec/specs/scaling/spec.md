# scaling Specification

## Purpose

Showing a recipe for another number of people, and keeping a scaled copy.

## Requirements

### Requirement: Other servings
A recipe SHALL be shown at any whole number of servings from 1, given in the page's address, without changing what is stored.

#### Scenario: Shown at 6
- **WHEN** a recipe for 4 is shown at 6 servings
- **THEN** 2 g reads 3 g, the page says it is scaled and not saved, and Reset goes back

#### Scenario: Nothing written
- **WHEN** a recipe is shown at other servings
- **THEN** the stored recipe is unchanged

#### Scenario: Not a number of servings
- **WHEN** the address has something else for the servings
- **THEN** the recipe is shown as stored

#### Scenario: Not editable
- **WHEN** a scaled recipe is shown
- **THEN** its ingredients cannot be edited there

### Requirement: Rounding
Scaled quantities SHALL be computed exactly from the stored ones and rounded only when shown, to two decimals.

#### Scenario: Thirds
- **WHEN** 1 is shown at a third and then at three times that
- **THEN** it reads 1 again

#### Scenario: Very small
- **WHEN** a scaled amount is below 0.01
- **THEN** it shows two significant digits, never 0

#### Scenario: Plurals
- **WHEN** 1 onion is doubled
- **THEN** it reads `2 onions`

### Requirement: Scaled copy
Save as scaled copy SHALL make a new recipe with the servings and quantities shown, leaving the original alone.

#### Scenario: Copied
- **WHEN** a scaled copy is saved
- **THEN** a new recipe opens with those servings and quantities, and the original is unchanged

#### Scenario: Cannot be stored
- **WHEN** a quantity would be too large to store, or would round to 0
- **THEN** the page says so, and no copy is made
