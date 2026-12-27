# clipper-models Specification

## Purpose

Having a model of the user's own tidy a draft: its ingredient lines, steps and blurb.

## Requirements

### Requirement: Models are optional
The clipper SHALL work without a model. Asking one SHALL be offered only once the user has set one up and chosen it.

#### Scenario: None
- **WHEN** Built in is chosen
- **THEN** Ask the model is not offered, and nothing is asked

### Requirement: Setting up models
A user SHALL keep several models, each with a name: MLX or llama.cpp on their computer, or Anthropic with their own key. One is the default.

#### Scenario: Added
- **WHEN** a model is added
- **THEN** the browser asks to reach its address, and it is in the list

#### Scenario: Something wrong
- **WHEN** a field cannot be used, or the name is another model's
- **THEN** the form says so, and saves nothing

#### Scenario: Default deleted
- **WHEN** the default model is deleted
- **THEN** Built in is chosen

#### Scenario: Checked
- **WHEN** the sidebar opens
- **THEN** Advanced Mode says whether the default model answers

#### Scenario: Slow model
- **WHEN** a model does not answer within its own wait
- **THEN** the clipper gives up and says so

### Requirement: Splitting ingredient lines
Asking about a group SHALL send its lines and nothing else, and replace its rows with the ones the model answers.

#### Scenario: Asked
- **WHEN** Ask the model is pressed in a group
- **THEN** its lines are sent, and the rows are replaced

#### Scenario: Made up
- **WHEN** a row of the answer holds a word that is not in its line, or a unit the user does not have
- **THEN** that row keeps the clipper's own reading

#### Scenario: Another language
- **WHEN** a line is in another language
- **THEN** its row comes back in English, and the clipper says which were translated

#### Scenario: Does not fit
- **WHEN** the answer does not fit the lines
- **THEN** it is refused, and nothing changes

### Requirement: Rewriting the steps and the blurb
Asking about the steps or the blurb SHALL send that text only, and replace it with a shorter one in English.

#### Scenario: Steps
- **WHEN** the steps are sent
- **THEN** they are replaced by the rewrite

#### Scenario: Blurb
- **WHEN** the blurb is sent
- **THEN** it is replaced by the rewrite

### Requirement: Undo
What a model changed SHALL be taken back with one press.

#### Scenario: Rows
- **WHEN** Undo is pressed after a group was asked about
- **THEN** its rows are as before

#### Scenario: Steps and blurb
- **WHEN** Undo is pressed after the steps or the blurb were asked about
- **THEN** they are as before

### Requirement: Another model, once
Holding Ask the model, right-clicking it or pressing Shift+Enter SHALL offer the other models for that one time.

#### Scenario: Held
- **WHEN** the button is held for the time set, a second at first
- **THEN** a menu of the models opens, and none is asked yet

#### Scenario: Keyboard and right-click
- **WHEN** Shift+Enter is pressed, or the button is right-clicked
- **THEN** the same menu opens

#### Scenario: Once
- **WHEN** another model was asked, and the button is pressed again
- **THEN** the default is asked
