# operations Specification

## Purpose

Running the server: its health check, logs, backups, and the commands for its data.

## Requirements

### Requirement: Health check
`/healthz` SHALL say, without signing in, whether the database answers.

#### Scenario: Healthy
- **WHEN** the database answers
- **THEN** the answer is 200, and is never cached

#### Scenario: Database down
- **WHEN** it does not
- **THEN** the answer is 503, and an error is logged

### Requirement: Logs
The server SHALL log to stderr, at the level of `LOG_LEVEL`, and always log security warnings.

#### Scenario: Failed login
- **WHEN** a login fails
- **THEN** it is logged with the name, never the password

#### Scenario: Error
- **WHEN** a page fails
- **THEN** the traceback is logged

#### Scenario: Quiet level
- **WHEN** `LOG_LEVEL` is set high
- **THEN** security warnings are still logged

### Requirement: Backup
`backup_db` SHALL write the schema, always in the same order, and a full dump, while the app is running.

#### Scenario: Dump
- **WHEN** a backup is made
- **THEN** the dump holds the data, and the schema file does not

#### Scenario: While saving
- **WHEN** the app writes during the backup
- **THEN** the dump is of one moment

#### Scenario: Same schema
- **WHEN** it runs twice on the same schema
- **THEN** the schema file does not change

### Requirement: Deleting by command
`delete_recipe` SHALL delete recipes for good by their ids.

#### Scenario: Deleted
- **WHEN** it is given ids
- **THEN** those recipes go, and it says how many

#### Scenario: Unknown id
- **WHEN** no recipe has the id
- **THEN** it warns

### Requirement: Sample data
`seed_demo` SHALL fill a development server with recipes that show every feature, and refuse to run in production.

#### Scenario: Seeded
- **WHEN** it runs on a development server
- **THEN** a demo user has several recipes, and their password is printed

#### Scenario: Again
- **WHEN** it runs again
- **THEN** nothing is added twice; `--reset` makes the recipes anew

#### Scenario: Production
- **WHEN** it runs with the production settings
- **THEN** it refuses
