# units Specification

## Purpose

The units of measure: how typed ones are understood, the staff tool that keeps them, and cleaning up old free text.

## Requirements

### Requirement: Units
A unit SHALL have a main name, may have a plural and aliases, and measures mass, volume or a count. A user's own unit measures nothing until staff share it.

#### Scenario: Shared unit
- **WHEN** a shared unit has no dimension
- **THEN** it is refused

#### Scenario: Alias
- **WHEN** an alias is the name of a shared unit
- **THEN** it is refused

### Requirement: Understanding what is typed
A typed unit SHALL be recognised by its name, plural or alias, whatever the case, the spaces or a full stop at the end.

#### Scenario: Variants
- **WHEN** `Tbsp`, `tbsp.` or `tablespoons` is typed
- **THEN** `tbsp` is stored

#### Scenario: Size word
- **WHEN** `small` is typed as a unit
- **THEN** it is refused, naming the preparation as its place

#### Scenario: Amount phrase
- **WHEN** `to taste` is typed as a unit
- **THEN** it is refused, naming the note as its place

#### Scenario: Suggestions
- **WHEN** a unit is being typed
- **THEN** the shared units and the user's own are offered

### Requirement: The unit tool
Staff SHALL see every unit with its dimension, owner, aliases and how many lines use it, and search or narrow them to private or unused ones.

#### Scenario: Listed
- **WHEN** the tool is opened
- **THEN** each unit has its owner, aliases and use

#### Scenario: Narrowed
- **WHEN** the list is searched or filtered
- **THEN** names and aliases are searched, and only the private or unused units are left

### Requirement: Changing units
Staff SHALL add, edit, promote, merge and delete units, without any recipe losing its unit.

#### Scenario: Added
- **WHEN** staff add a unit with a free name and a dimension
- **THEN** everyone has it; without either, it is refused

#### Scenario: Edited
- **WHEN** a shared unit is edited
- **THEN** its name, plural and aliases change; a name or alias that already means a unit is refused

#### Scenario: Promoted
- **WHEN** a user's unit is promoted
- **THEN** it is shared, or joins the shared unit of that name, and so do other users' units of that name

#### Scenario: Merged
- **WHEN** units are merged into one
- **THEN** every user's lines move to it, and the old names become its aliases

#### Scenario: Deleted with a replacement
- **WHEN** a unit is deleted with a replacement
- **THEN** its lines have the replacement

#### Scenario: Deleted without one
- **WHEN** a unit is deleted without a replacement
- **THEN** its lines keep its name as text

#### Scenario: Private replacement
- **WHEN** a delete or a merge would put a user's own unit in another user's recipe
- **THEN** it is refused

### Requirement: Old free text
A unit typed before there was a list SHALL be shown as it was written, until its line is edited or `normalise_units` moves it.

#### Scenario: Shown
- **WHEN** a line has an old free-text unit
- **THEN** it is shown as written

#### Scenario: Line edited
- **WHEN** that line is edited and saved
- **THEN** the text becomes a unit

### Requirement: Moving old units
`normalise_units` SHALL list what each old value becomes, and write it only with `--apply`.

#### Scenario: Dry run
- **WHEN** it runs without `--apply`
- **THEN** it lists the values and changes nothing

#### Scenario: Applied
- **WHEN** it runs with `--apply`
- **THEN** spellings become units, size words go to the preparation, and `to taste` goes to the note with its quantity cleared

#### Scenario: Not understood
- **WHEN** a value is none of these, or its field has no room
- **THEN** the line is left as it is
