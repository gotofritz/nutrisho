# clipper-api Specification

## Purpose

The two endpoints the clipper calls: one saves recipes, the other gives it the user's lists.

## Requirements

### Requirement: Access
Both endpoints SHALL take a key in the `Authorization` header and nothing else.

#### Scenario: No valid key
- **WHEN** the key is missing or wrong
- **THEN** the answer is 401

#### Scenario: Signed in on the site
- **WHEN** a request has the site's session but no key
- **THEN** it is refused, so another site cannot save in a user's name

### Requirement: Saving
A save SHALL take the same documents as an import, and answer with each recipe's id, address and new name, and the warnings.

#### Scenario: Saved
- **WHEN** a recipe is sent
- **THEN** it is made for the key's user, and the answer is 201

#### Scenario: Bad body
- **WHEN** the body cannot be read
- **THEN** the answer is 400, and nothing is written

#### Scenario: Another content type
- **WHEN** the body is not sent as JSON
- **THEN** the answer is 415

### Requirement: The same save twice
A save may name the recipe's id, so that sending it again SHALL not make a second recipe.

#### Scenario: Again
- **WHEN** a save with the same id is sent again
- **THEN** nothing is written, and the answer is 200 with the recipe that is there, even from the trash

#### Scenario: Another user's id
- **WHEN** the id is that of another user's recipe
- **THEN** the answer is 409, and does not say whose it is

#### Scenario: Not a good id
- **WHEN** the id is not a version 7 UUID, or the body holds several recipes
- **THEN** it is refused

### Requirement: Limits
The endpoints SHALL limit how much and how often a client may send.

#### Scenario: Too much at once
- **WHEN** one save holds too many recipes, or too many names the user does not have
- **THEN** the answer is 413, and nothing is written

#### Scenario: Too often
- **WHEN** a key sends more requests in a minute than allowed
- **THEN** the answer is 429 and says how long to wait; other keys are not affected

#### Scenario: Guessing
- **WHEN** an address sends too many wrong keys in a minute
- **THEN** it has to wait

### Requirement: The user's lists
The lists SHALL hold the ingredients, units, cuisines and tags the user sees, with every spelling the server accepts, and the longest text each field takes.

#### Scenario: Sections
- **WHEN** the clipper asks for them
- **THEN** it gets the shared ones and the user's own

#### Scenario: Spellings
- **WHEN** an ingredient or unit is listed
- **THEN** its plural and aliases are with it, under the one the server would use

#### Scenario: Lengths
- **WHEN** a field's limit is listed
- **THEN** a save refuses anything longer

### Requirement: Examples
There SHALL be an example of each request and answer that both the server and the clipper are tested against.

#### Scenario: Server
- **WHEN** an example's request is sent
- **THEN** the answer is exactly the example's

#### Scenario: Clipper
- **WHEN** the clipper makes a request or reads an answer
- **THEN** it is the example's
