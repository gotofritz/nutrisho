# api-keys Specification

## Purpose

The keys that let the clipper act for a user without their password.

## Requirements

### Requirement: Keys
A key SHALL be shown once, when it is made, and only a digest of it kept.

#### Scenario: Made
- **WHEN** a user makes a key on the API keys page and gives it a name
- **THEN** the page shows it, and never again

#### Scenario: Listed
- **WHEN** the page is opened
- **THEN** it lists the user's own keys only, by name

#### Scenario: Too many
- **WHEN** a user has 10 keys and makes another
- **THEN** it is refused

#### Scenario: Revoked
- **WHEN** a key is revoked
- **THEN** it stops working; another user's key cannot be revoked

### Requirement: Expiry
A key SHALL expire on its date, if it has one, and after 90 days without use unless set otherwise.

#### Scenario: Date passed
- **WHEN** the date of a key has passed
- **THEN** it no longer works

#### Scenario: Not used
- **WHEN** a key was not used for too long
- **THEN** it no longer works; one used recently does

#### Scenario: Told apart
- **WHEN** an expired key is used
- **THEN** the answer says it has expired, and an unknown key gets a plain refusal

### Requirement: Keys by command
`create_api_token` SHALL make a key for any user and print it once, and admin SHALL list and delete keys but not make them.

#### Scenario: Command
- **WHEN** the command is run for a user, with or without a number of days
- **THEN** it prints a key that works for them

#### Scenario: Admin
- **WHEN** staff open the keys in admin
- **THEN** they can delete one and cannot add one
