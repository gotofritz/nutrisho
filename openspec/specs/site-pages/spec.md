# site-pages Specification

## Purpose

What every page has in common: the header, the Config page, the look, and what a page may load or run.

## Requirements

### Requirement: Header
Every signed-in page SHALL have the same header: Recipes, New recipe, Config, Log out and the search box, marking the page one is on.

#### Scenario: Links
- **WHEN** a signed-in page is opened
- **THEN** the header has those links and no others, and marks the current one

#### Scenario: Login page
- **WHEN** the login page is opened
- **THEN** it has no header

### Requirement: Config
The Config page SHALL lead to everything that is not used every day.

#### Scenario: Tools
- **WHEN** Config is opened
- **THEN** it links to the trash, import and export, and API keys

### Requirement: Contents page
The list of recipes SHALL read like a book's contents: name, cuisine and servings, and the blurb, numbered on from page to page.

#### Scenario: Entry
- **WHEN** the list is shown
- **THEN** each entry has the recipe's cuisine, servings and blurb

#### Scenario: Second page
- **WHEN** the second page is shown
- **THEN** its numbers go on from the first

### Requirement: Structure for screen readers
Each page SHALL state its language and have one main part, and a recipe SHALL have a proper outline of headings.

#### Scenario: Page
- **WHEN** any page is opened
- **THEN** it is in English and has one main part

#### Scenario: Recipe outline
- **WHEN** a recipe is opened
- **THEN** its title, its method and ingredients, and its groups are headings of three levels

#### Scenario: Repeated controls
- **WHEN** a page has the same button on every row
- **THEN** each says which row it is for

### Requirement: Contrast and size
Field edges SHALL have a contrast of at least 3 to 1, and the move buttons SHALL be at least 24 pixels wide and high.

#### Scenario: Fields
- **WHEN** the colour of a field's edge is measured
- **THEN** it is at least 3 to 1

#### Scenario: Buttons
- **WHEN** the move buttons are measured
- **THEN** they are at least 24 pixels each way

### Requirement: Nothing from elsewhere
Pages SHALL load everything, fonts included, from the site itself.

#### Scenario: Fonts
- **WHEN** a page is loaded
- **THEN** it asks no other site for a font, style or script

### Requirement: Content security
Pages SHALL tell the browser to run only the site's own files: no inline script or style, and no frame around the site.

#### Scenario: Policy
- **WHEN** a page is sent
- **THEN** it has an enforced policy that allows the site only, and no inline code

#### Scenario: Templates
- **WHEN** the templates are checked
- **THEN** none has inline script, handlers or styles
