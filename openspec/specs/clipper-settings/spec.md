# clipper-settings Specification

## Purpose

Where the clipper sends recipes, the key it uses, and what it may reach, keep and show.

## Requirements

### Requirement: The server
The clipper SHALL save to a Nutrisho on the user's computer, at the port they set, or to `https://nutrisho.com`, and nowhere else.

#### Scenario: This computer
- **WHEN** a loopback address and a key are given
- **THEN** they are accepted

#### Scenario: Site
- **WHEN** `https://nutrisho.com` is given
- **THEN** it is accepted

#### Scenario: Something wrong
- **WHEN** the address or the key cannot be used
- **THEN** each field says what is wrong, and nothing is saved

#### Scenario: Switched
- **WHEN** another server is picked in Advanced Mode
- **THEN** the browser asks to reach it, and the key stays

### Requirement: The key is never shown
A saved key SHALL never be shown or logged. Leaving its field empty SHALL keep it.

#### Scenario: Settings opened
- **WHEN** a key is saved and the settings are opened
- **THEN** they say there is one, and do not show it

#### Scenario: Field left empty
- **WHEN** the settings are saved with the key's field empty
- **THEN** the saved key stays

#### Scenario: Log
- **WHEN** a request is logged
- **THEN** the key is not in the log

### Requirement: Permissions
The clipper SHALL ask for no site when it is installed, and for an address only when the user saves it.

#### Scenario: Installed
- **WHEN** the clipper is installed
- **THEN** it can reach no site

#### Scenario: Saved
- **WHEN** an address is saved
- **THEN** the browser is asked for that address first

#### Scenario: Refused
- **WHEN** the user refuses
- **THEN** the settings are saved, and say what is missing

#### Scenario: Never every site
- **WHEN** the permissions are listed
- **THEN** they are the agreed ones, and never every site

#### Scenario: What leaves the browser
- **WHEN** Firefox installs the clipper
- **THEN** it says that a page's text and address leave the browser

### Requirement: Log
Advanced Mode SHALL show each request to Nutrisho with its answer, size and time, never what was sent.

#### Scenario: Shown
- **WHEN** Advanced Mode is opened after a request
- **THEN** the log has the request and its answer, oldest first

### Requirement: The site's look
The clipper SHALL have the colours, fonts and picture of the site.

#### Scenario: Same
- **WHEN** the clipper's copies are compared with the site's
- **THEN** they are the same
