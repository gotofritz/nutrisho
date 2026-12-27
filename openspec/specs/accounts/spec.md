# accounts Specification

## Purpose

Who can sign in, what each person can see and change, and what only staff can do.

## Requirements

### Requirement: Login by default
Every page SHALL need a signed-in user, except the login pages, the health check and the clipper's endpoints, which take an API key instead.

#### Scenario: Page asked for while signed out
- **WHEN** a signed-out person opens a page
- **THEN** they get the login page, and signing in takes them to the page they asked for

#### Scenario: Part of a page asked for while signed out
- **WHEN** a signed-out person's browser asks for a part of a page, as when their session has ended
- **THEN** the whole browser goes to the login page, and signing in leads back to the page they were on

#### Scenario: Public routes
- **WHEN** the routes open without signing in are listed
- **THEN** they are exactly the ones on the list the tests keep

#### Scenario: Admin
- **WHEN** a signed-out person opens Django's admin
- **THEN** they get the admin's own login page

### Requirement: Signing in and out
The login page SHALL say when a login fails, keeping the name typed. Log out SHALL be a button on every signed-in page.

#### Scenario: Wrong password
- **WHEN** the wrong password is given
- **THEN** the page says so in an alert, and the username is still there

#### Scenario: Log out
- **WHEN** Log out is pressed
- **THEN** the person is signed out and on the login page

#### Scenario: Log out by link
- **WHEN** the log-out address is opened with a plain link
- **THEN** it is refused, and the person stays signed in

#### Scenario: Back after logging out
- **WHEN** the login page is shown
- **THEN** the pages the browser kept for Back are forgotten, so a shared device cannot show them again

### Requirement: Recipes belong to their owner
A recipe SHALL be seen and changed by its owner only. To anyone else, staff included, it SHALL look as if it did not exist.

#### Scenario: Someone else's recipe
- **WHEN** a user opens or changes another user's recipe, or anything in it
- **THEN** the answer is 404, and nothing is written

#### Scenario: Same name, two owners
- **WHEN** two users each have a recipe called the same
- **THEN** both are kept

#### Scenario: Owner deleted
- **WHEN** a user is deleted
- **THEN** their recipes go with them

### Requirement: Staff tools
The tools that change the lists everyone shares SHALL be for staff only.

#### Scenario: Not staff
- **WHEN** a signed-in user who is not staff opens or uses the ingredient, unit or cuisine tool
- **THEN** they are refused, and nothing is written

#### Scenario: Refusal explained
- **WHEN** that user opened the tool as a page
- **THEN** the page says why, and links to their recipes

#### Scenario: Links
- **WHEN** the Config page is opened
- **THEN** it links to the tools for staff, and does not show them to others

### Requirement: The first account
A command SHALL make the owner's account from the environment, asking for what is missing. It SHALL have no default password, and SHALL never change an existing account.

#### Scenario: From the environment
- **WHEN** `bootstrap_owner` runs with the name, email and password set
- **THEN** a superuser is made

#### Scenario: Asked for
- **WHEN** a value is missing and there is a terminal
- **THEN** the command asks for it

#### Scenario: No terminal
- **WHEN** a value is missing and there is no terminal, or `--noinput` is given
- **THEN** the command fails and makes nothing

#### Scenario: Weak password
- **WHEN** the password is too easy to guess
- **THEN** it is refused

#### Scenario: Run again
- **WHEN** the account is already there
- **THEN** it is left as it is
