# clipper-saving Specification

## Purpose

Sending a draft to Nutrisho, and what the clipper says about it.

## Requirements

### Requirement: Saving
Clip SHALL send the draft to the user's Nutrisho and offer to open the recipe there, to edit.

#### Scenario: Saved
- **WHEN** Clip is pressed
- **THEN** the recipe is made, and the sidebar links to it

#### Scenario: Empty parts
- **WHEN** the draft has empty rows, steps or groups
- **THEN** they are left out

#### Scenario: Saved again
- **WHEN** the same draft is saved again
- **THEN** the clipper says nothing changed

#### Scenario: New names
- **WHEN** the save made new names
- **THEN** the lists load again

#### Scenario: Warnings
- **WHEN** the server saved the recipe with warnings
- **THEN** the clipper shows them

### Requirement: What stops a save
A draft with something the server would refuse SHALL not be sent; the clipper SHALL mark the field and open it.

#### Scenario: Missing name
- **WHEN** the draft has no name
- **THEN** nothing is sent, and the clipper says what is missing

#### Scenario: Text too long
- **WHEN** a text is longer than the server takes
- **THEN** its field says by how much as one types, and nothing is sent

#### Scenario: Folded away
- **WHEN** the problem is in a closed group
- **THEN** the group opens

### Requirement: Failures are told apart
Each kind of failure SHALL have its own message, saying what to do, and the draft SHALL be kept.

#### Scenario: Key expired
- **WHEN** the key has expired
- **THEN** the clipper says to make a new one, and leads to the settings

#### Scenario: Too many requests
- **WHEN** the server says to wait
- **THEN** the clipper says how long

#### Scenario: Not a Nutrisho
- **WHEN** something else answers at the address
- **THEN** the clipper says so

#### Scenario: Refused field
- **WHEN** the server refuses a field
- **THEN** it is marked in the draft
