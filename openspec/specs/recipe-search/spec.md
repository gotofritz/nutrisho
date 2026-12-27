# recipe-search Specification

## Purpose

Finding a recipe in one's own list, by words, cuisine or tag.

## Requirements

### Requirement: The list
The list SHALL show the user's own recipes, newest first, 20 to a page.

#### Scenario: No search
- **WHEN** the list is opened
- **THEN** every recipe of the user is there, newest first

#### Scenario: Many recipes
- **WHEN** there are more than fit a page
- **THEN** the list has pages

### Requirement: Words
A recipe holding any of the words SHALL be found, once. The best matches come first: more words, then words in the title, then newest.

#### Scenario: Several words
- **WHEN** two words are searched
- **THEN** a recipe with both comes before a recipe with one

#### Scenario: Title first
- **WHEN** a word is in one recipe's title and in another's ingredients
- **THEN** the title comes first

#### Scenario: Phrase
- **WHEN** words are in double quotes
- **THEN** only that exact phrase counts

#### Scenario: Exclusion
- **WHEN** a word starts with `-`
- **THEN** recipes that hold it are left out

#### Scenario: Start of a word
- **WHEN** a few letters are typed, in any case
- **THEN** they match words that start with them, not letters inside a word

#### Scenario: Plural
- **WHEN** `aubergines` is searched
- **THEN** recipes with `aubergine` are found

### Requirement: Where it looks
Search SHALL look in titles, blurbs, ingredients, substitutes, tags and cuisines, or only in titles or only in ingredients. It does not look in the steps.

#### Scenario: Everywhere
- **WHEN** a word is in the blurb, an ingredient, a substitute, a tag or the cuisine
- **THEN** the recipe is found

#### Scenario: Narrowed
- **WHEN** the search is for titles only, or ingredients only
- **THEN** a match elsewhere does not count

#### Scenario: Markup
- **WHEN** `u` is searched and a title is underlined
- **THEN** the tag is not a match

#### Scenario: What matched
- **WHEN** ingredients made a recipe match
- **THEN** the result names them

### Requirement: Filters
The list SHALL be narrowed by a tag, and by a cuisine with everything below it, offering only the ones on the user's recipes.

#### Scenario: Cuisine
- **WHEN** `med.italy` is chosen
- **THEN** recipes of its regions are there too

#### Scenario: Choices
- **WHEN** the filters are opened
- **THEN** they hold only what the user's recipes use, and the cuisines above those

### Requirement: The search box
Every signed-in page SHALL have the search box. A search SHALL be in the address, so that it can be kept as a bookmark.

#### Scenario: On every page
- **WHEN** a signed-in page is opened
- **THEN** it has the box; on a recipe it holds the search the reader came from

#### Scenario: Bad address
- **WHEN** the address holds a filter that means nothing
- **THEN** it is ignored

#### Scenario: Nothing found
- **WHEN** no recipe matches
- **THEN** the page says so
