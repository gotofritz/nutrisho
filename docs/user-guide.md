# User guide

How to install Nutrisho, and how to keep your recipes in it.

## Contents

- [Install](#install)
- [First steps](#first-steps)
- [Search](#search)
- [Edit a recipe](#edit-a-recipe)
- [Cook for more or fewer people](#cook-for-more-or-fewer-people)
- [Delete and restore](#delete-and-restore)
- [Clip recipes from web pages](#clip-recipes-from-web-pages)
- [Plurals](#plurals)
- [Units and other names](#units-and-other-names)
- [Clean up ingredients](#clean-up-ingredients)
- [Export and import](#export-and-import)
- [Back up](#back-up)

## Install

You need [uv](https://docs.astral.sh/uv/), which brings the right Python, and `make`.

```bash
git clone https://github.com/gotofritz/nutrisho.git
cd nutrisho
cp server/.env.example server/.env
```

In `server/.env`, set `SECRET_KEY` to a long random string. Then:

```bash
make -C server setup
make -C server bootstrap   # makes the database, and asks for your name and password
make -C server dev         # starts Nutrisho
```

Open <http://127.0.0.1:8987/recipes/> and sign in.

To look around with some recipes in it, run `make -C server seed ARGS="--username <your name>"`.

## First steps

1. Make a recipe from the list of recipes. It opens ready to edit
2. Add its ingredients, in groups if you like, and its steps
3. Press **Done editing** to read it. **Edit recipe** opens it for changes again

You can give a recipe a cuisine, tags and a source. When the source is a web address, it links to
the page. An ingredient can have a substitute (**2 onions or shallots**).

Everything not used every day is on the **Config** page: the trash, import and export, and API keys.

## Search

Type a few words in the search box: `aubergine pasta` lists every recipe with
aubergine **or** pasta in its title, description, ingredients, tags or cuisine,
the recipes with both first. Words match from their start, so `pea` finds peas
but not chickpeas, and a plural finds the singular (`aubergines`). Quote a
phrase (`"olive oil"`) and put a minus before a word to leave it out
(`-mushroom`). On the recipe list you can also search titles or ingredients
only ("what can I cook with this aubergine?") and filter by cuisine or tag.
Opening a result keeps the search, so the recipe page's previous/next arrows
walk the results.

## Edit a recipe

A recipe opens to be read, so a tap changes nothing. Press **Edit recipe**, then click any field, step, ingredient or group header to edit it in place. Changes save straight away. **Done editing** goes back to reading.

A step can carry a **title** — the heading some recipes put in front of the
instruction, like `RAGÚ` or `FOR THE STOCK`. It is optional: leave it empty and
the step reads exactly as before. Recipes imported with the heading buried in
the text (`<u>RAGÚ</u>: Sauté the beef`) were split out in one pass, so the
heading is now its own field, no longer shouted.

The title and the short blurb take a little formatting, written as HTML tags.
The title accepts underline (`<u>…</u>`) and strikethrough (`<s>…</s>`); the
blurb accepts those plus bold (`<b>…</b>`) and italic (`<i>…</i>`), and keeps
the new lines you type (a `<br>` works too). Any other tag is dropped and its
text kept, and a tag you forget to close is closed for you. The browser tab and
the delete prompt show the title as plain text.

You can also:
- Add and delete steps
- Add ingredients to any group
- Add and delete ingredient groups

Removing the last ingredient from a group removes the group with it, as does
moving every ingredient out of one. A recipe's final group always stays, even
when empty — the **+ Add ingredient** button lives inside a group, so a recipe
with none would have nowhere to add to.

## Cook for more or fewer people

Press **Scale** on the recipe's page and give the servings, to see its quantities for them. Nothing is
saved: **Reset** goes back. To keep the new quantities, press **Save as scaled copy**, which makes
another recipe and leaves the first alone.

## Delete and restore

A deleted recipe goes to the trash. **Undo** brings it back straight away, and later you can restore
it from **Trash**, on the Config page. Nothing empties the trash by itself: **Delete for good** does,
one recipe at a time.

## Clip recipes from web pages

The clipper is a browser extension. You select text on a recipe page, send it to the recipe's title,
blurb, ingredients or steps, check what it made of each line, and save.

### Install the clipper

The clipper is not listed on Firefox's add-on site while the server is not
yet public. Each release on GitHub, tagged `ext-v` and a version, carries a
copy signed by Mozilla:

1. Open the newest `ext-v` release on the
   [releases page](https://github.com/gotofritz/nutrisho/releases)
   in Firefox, and click its `.xpi` file
2. Allow the install when Firefox asks, then open the clipper from the
   toolbar button, or the *View* menu under *Sidebar*

Firefox then looks for newer versions by itself and updates the clipper as
it does any other add-on. On its first save the clipper asks where your
Nutrisho is: see [Clip a recipe](#clip-a-recipe) below.

When you save, the recipe you clipped, with the text you picked from the
page and the page's address, goes to your own Nutrisho. When you ask a model,
a group's lines, the steps or the blurb go to the model you set up. Firefox lists both
as data the clipper sends, when it is installed.

Chrome has no signed copy and no updates. Download the `-chrome.zip` from
the release and unzip it, then open `chrome://extensions`, turn on
*Developer mode* and choose *Load unpacked* on that folder. Next time, unzip
over the same folder and click the clipper's reload icon there.

### Clip a recipe

1. Start Nutrisho, sign in, and make an API key on *Config*, then *API keys*. It is shown once, so copy it
   then. (`make -C server manage ARGS="create_api_token <username> --name clipper"`
   makes one from the command line.)

2. Open the clipper's settings (from the sidebar, or the add-on's
   *Preferences* in `about:addons`), enter the server's address and the key,
   and save. The browser asks once for permission to reach that address.
   The clipper talks to a Nutrisho on this computer (`127.0.0.1` or
   `localhost`, over `http`) or at `https://nutrisho.com`. *Advanced Mode*,
   folded away at the bottom of the sidebar, switches between the two and
   sets the port: pick one and press *Use this server*.
3. Select text on a page, right-click, and choose where it goes under *Clip
   into Nutrisho*: *Title* (replaces the recipe's name), *Blurb*,
   *Ingredient group* (a new group), *Ingredient* (adds to the open group, or
   starts one when none is open) or *Steps* (each adds to what is there).
   The sidebar opens with a new recipe named after the page.
   <kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>N</kbd> and the toolbar button clip
   to a new ingredient group.
4. Each ingredient line becomes a row. The ingredient is the longest name
   from your lists in the line. The unit is a name from your lists just
   before it (`600ml` counts) or, failing that, just after it
   (`2 garlic cloves`). The quantity is the number just before the unit, or
   else the nearest number before the ingredient (`2 large eggs`). An amount
   with its unit can also stand a few words earlier: in `190g plain flour`,
   *plain* stays in *Rest*. A line with no name from your lists still keeps
   the amount and unit it starts with (`90ml dark maple syrup`). Every other
   word stays in *Rest*, commas included. *Rest* is a scratch pad and is
   not saved: *Prep*, *Sub* and *Note* beside its name copy it, or the part
   of it you have selected, into *Preparation*, *Substitute* or *Note*, and
   🗑 clears it. On a folded row, what is left in *Rest* shows greyed out.
   *to taste* and *optional* under the note tick those words into it.
   A line belongs to the one before when it starts with a comma or a bracket
   (`(about 2 tsp)`), or the line before ends with a comma. A name your
   lists do not have is marked *new*, and saving makes it one of your own.
   A group's first line becomes its name when it has no amount and either
   nothing in it is known or it starts with *For* (`For the sauce:`). One
   group is open at a time: ▼ opens another and ▲ closes it. Each row
   shows as one line, the way a printed recipe reads it; click the line to
   edit the row, and ▲ folds it again. One row is open at a time, on a pale
   yellow background, and a row with something to fix opens by itself.
   Each group and the open row have × to delete them. ↑ and ↓ move a row;
   the first or last row of a group moves on into the group before or
   after, which opens. ¶ turns a row that is really a heading (`To serve`)
   into the name of a new group holding the rows below it. *+ ingredient*
   at the end of a group adds a row, and *+ group* below the groups adds a
   group; a row left empty is not saved. Each step has a title as well as
   its text, and shows as one line too until you click it; *+ step* adds
   one, and on the open step ↑ and ↓ move it and × deletes it. An empty
   step is left out when you save. Under the recipe's name, the servings,
   cuisine, tags and source show as one line with the blurb beneath; click
   them to edit. Only one thing is open at a time, so opening a step folds
   the row you had open. Text too long for its field is marked at the field as
   you type, says by how much, and stops a save.
5. *Advanced Mode*, at the bottom, picks the server and its port, and keeps
   a *Log* of each request to your Nutrisho and its reply, with sizes and
   times but never your key or what was sent. Only a problem with your lists
   shows outside it.
6. As you type an ingredient, substitute or unit, the field offers the
   names in your lists. *Cuisine* offers the paths in the cuisine tree, such
   as `med.italy.sicily`; a bare name that only one place has, such as
   `sicily`, works too. *Tags* are separated by commas, as on the site. A
   cuisine or tag your lists do not have is marked *new*, and saving makes it
   one of your own: `med.italy.marche` goes inside `med.italy`, and a name
   with no dots is a new area.
7. *Clip*, at the top above the recipe, sends the recipe to your Nutrisho
   and offers *Open in Nutrisho*.
   Saving the same recipe again changes nothing. Your lists load again after
   a save, so the names it made are no longer marked *new*.
8. With a model of your own set up under *Your models* in *Advanced Mode*,
   each group has *Ask the model*: its lines, and nothing else, go to the
   model, and the rows it answers replace the group's. A row whose fields
   are not in its line keeps its own scan, a line in another language comes
   back in English, and *Undo the model's rows* puts the group back. *Ask the
   model* by *Steps* rewrites the method short and colloquial, a stage of the
   cooking to a step; *Undo the model's steps* puts it back. *Ask the model*
   under the blurb, in the open details, makes it short and puts it in
   English; *Undo the model's blurb* puts it back. The model can be MLX or llama.cpp on your computer, as
   [timbuktu](https://github.com/gotofritz/timbuktu/blob/main/docs/user-guide.md#choosing-an-ai-backend)
   starts them, or Anthropic with your own key, in a workspace of its own
   with a low spend limit (see [below](#cap-what-anthropic-can-spend)). You can keep several, each under a
   name: *+ add model* adds one, ✎ edits one and × deletes it, and *Default
   model* picks the one *Ask the model* uses, or *Built in* for none. To ask
   another just once, hold *Ask the model* for a second, right-click it, or
   press Shift+Enter on it, and pick one from the menu, which shows the
   default first, faded, as a reminder; the next click asks the default
   again. *Hold Ask the model for* sets how long the hold is. Each model
   has *Wait for an answer*: three minutes for MLX and llama.cpp, half a
   minute for Anthropic. A big model on a laptop can take longer over a
   long group, so give it more if it gives up before it answers. The note after an ask names the model that answered. *Advanced Mode* says
   whether your model answers, and *Check the model* asks again.

Recipes not yet saved are kept in your browser, even after a restart. A new
browser session opens none of them: pick one under *Draft*, or clip from its
page again. Clipping from another page starts another recipe, while clips
from the same page go on into its recipe even after you change *Source*; ↗
next to *Source* opens it in a new tab. Pick between recipes under *Draft*,
*Discard this draft* to drop one, or *Clear all* at the top to start again.

The keys, Nutrisho's and a model's, are kept in the browser's local storage,
never synced, and are never shown again. Only the
addresses you saved are ever contacted: the recipe goes to your Nutrisho when
you save, and a group's lines, the steps or the blurb to your model when you ask it.

### Cap what Anthropic can spend

Anthropic sets spend limits on a workspace, not on a key, so give the clipper
a workspace of its own:

1. In the [Anthropic Console](https://console.anthropic.com), open
   *Settings*, then *Workspaces*, and create one, for example *Clipper*
2. Open it and set its spend limit to a small monthly amount
3. Under *API keys*, create the key in that workspace, and paste it into the
   set-up's *Anthropic key*

When the workspace reaches its limit, the model stops answering until the
next month, and nothing else of yours is touched. Deleting the key, or the
workspace, cuts the clipper off alone. The organisation's own limit, under
*Settings*, then *Limits*, still caps everything together.

## Plurals

A plural is not a different ingredient — it is how one ingredient reads at a
quantity other than 1. Recipes store `onion` once and the page writes **1
onion** or **2 onions** as the quantity requires. Doubling a recipe therefore
reads correctly without anything being stored twice.

This only happens when there is no unit: `2 onions`, but `200 g onion`, never
`200 g onions`. A quantity you have not filled in stays singular.

The plural is worked out from the name — `tomato` → `tomatoes`, `leaf` →
`leaves`, `chilli` → `chillies`. English being what it is, the rule misses some:
give the ingredient a **plural** of its own in the Edit panel to fix one
(`avocado` → `avocados`). Setting the plural to the singular is how you stop a
word inflecting at all, for a `broccoli` or a `fish`. **Merge plural** fills the
same field in for you, from the row it merges away.

Nothing about this is stored on the recipe: the database always holds the
singular.

Typing a plural in a recipe finds the singular: with `onion` stored, `2 onions`
links `onion` rather than creating an `onions` ingredient.

## Units and other names

Units come from a shared list, so `Tbsp`, `tbsp.`, `tbs` and `tablespoons` are
all stored as `tbsp`. Type any of them in a recipe and the right unit is picked;
the field suggests the rest. Units read in the plural like ingredients do (**1
clove**, **2 cloves**), while abbreviations stay as they are (**200 g**).

Sizes and amounts are not units: put `small` or `large` under preparation, and
`to taste` in the note, with no quantity. The editor tells you if you type one
in the unit field. A unit that is not on the list (`punnet`) becomes your own:
only you see it, until staff add it to the shared list. Staff look after the
units under **Config → Units**: add, rename, merge or delete them, give them
other spellings, and share the ones users made.

Units typed before the list existed are still shown as typed. To move them onto
the list, review what would change, then apply it:

```bash
make -C server manage ARGS="normalise_units"          # dry run: each value and what it becomes
make -C server manage ARGS="normalise_units --apply"
```

Anything it does not recognise is left alone: add it as another spelling of a
unit in the admin, or fix the recipe, and run it again.

Ingredients have other names too: **eggplant** is **aubergine**, **soy sauce**
is **soya sauce**. Staff add these as aliases in the ingredient tool, and a
built-in list of common ones, mostly American names for British ones, can be
added in one go. Review it, then apply it:

```bash
make -C server manage ARGS="add_ingredient_synonyms"          # dry run: each alias and what it means
make -C server manage ARGS="add_ingredient_synonyms --apply"
```

It adds an alias only for an ingredient already on the shared list, folds in
any ingredient of that name (a recipe that used it then uses the shared one),
and leaves a name already aliased to something else alone. It shows in the
ingredient tool's history, where Undo takes the whole run back.

## Clean up ingredients

Ingredients are shared by every recipe, so the same thing can end up stored more
than once — `aubergine` and `eggplant`, `onion` and `onions`, `Onion` and `onion`.

The tool is for staff, since a change reaches every recipe that uses the
ingredient. **Manage ingredients** on the recipe list opens it — or **Clean up
duplicates** on the Ingredients page in Django admin, if that is where you
started. Four columns, left to right: the actions, every ingredient, the recipes
that use whichever ones you tick, and a read-only preview of whichever recipe you
click. When only one recipe matches it opens in the preview on its own; change the
selection or the search and the preview clears with it.
So you can see exactly what a clean-up would touch before committing to it.

Tick one or more ingredients, then:

- **Edit** — rename them, set their family and dietary constraint, or give them a
  plural. Editing one ingredient, Save closes the panel and returns you to the
  columns; editing several, each panel saves on its own and the rest stay open,
  so **Done** is how you leave.
- **Delete** — remove them. If recipes still use one you have to pick a
  replacement, and every mention moves across, including "or use this instead"
  substitutes.
- **Merge** — choose the name to keep; the others fold into it and their recipes
  follow, and their names become its aliases (see **Alias**), so typing one still
  finds it. Renaming the survivor afterwards is a separate Edit.
- **Merge plural** — for exactly two rows that are the same ingredient written
  singular and plural, `apple` and `apples`. Say which one is the singular (the
  likely one is already picked) and it survives, the other one's recipes follow,
  and **the other one's spelling becomes its plural**. Nothing is lost: the name
  that leaves column 2 is the one the recipe page writes above a quantity of 1.
  Plain Merge would drop it and leave the plural to be guessed from the name,
  which is wrong for anything the rule does not cover.
- **Alias** — for exactly one ingredient: list, add or remove the other names it
  goes by, `eggplant` for `aubergine`. Typing an alias, or its plural, in a recipe
  stores the ingredient itself, so recipes always read `aubergine`. Add an alias
  that already exists as an ingredient and that ingredient is merged in, recipes
  and all. Aliases belong to global ingredients: promote a private one first.

Every Delete, Merge, Merge plural, Promote and Alias is listed under **Recent
changes** in the first column. **Undo** on the newest one puts it back exactly:
the ingredients return, ticked, and every recipe that used them points at them
again, unless someone has changed that line since. Undo again to step further
back.

Typing in the search box filters the list; the counts above each column tell you
how many ingredients matched and how many you have selected.

The checkbox in the ingredient column's header selects or clears everything
currently listed — what the search box and the filter below leave, not the whole
table. It shows a tick when all of them are selected, a dash when only some are.

**Unused only** narrows the list to orphans — ingredients no recipe mentions at
all. They pile up on their own: renaming an ingredient on a recipe leaves the old
spelling behind, as does removing the last recipe that used one, and imports add
their own. Tick the filter, select the lot, Delete.

**Plural pairs only** narrows the list to ingredients stored twice, once
singular and once plural — `onion` alongside `onions`. The plural row is always
the one to lose: see [Plurals](#plurals). Tick the filter, select a pair, **Merge
plural**.

British spelling is the canonical one, and ingredient names must now be unique
ignoring case — `Onion` and `onion` can no longer both exist. If your database
predates that rule, list the clashes **before** migrating:

```bash
make -C server manage ARGS="find_ingredient_duplicates"
```

Merge whatever it reports with the tool above, then run the migration. The same
command also lists any singular/plural pairs it finds.

## Export and import

**Export**, on the Config page, downloads all your recipes as one file, those in the trash too.
**Import** reads such a file, here or in another Nutrisho. It only adds: when you have a recipe of
the same name, the new one gets *Imported* after its name. A file with something wrong in it is
refused whole.

## Back up

Recipes live in the database, nowhere else. To take a copy:

```bash
make -C server backup
```

This writes the whole database — every recipe, ingredient and user — to
`server/docs/dump-<date>-<time>.sql`, and refreshes the table layout in
`server/docs/schema.sql`. The dump stays on your machine (git ignores it); keep it
somewhere safe. To restore one, stop the app and move the old database aside
first, together with its `db.sqlite3-wal` and `db.sqlite3-shm` files if they
are there, then:

```bash
cd server
sqlite3 db.sqlite3 < docs/dump-20261030-001904.sql
```

The database is `server/db.sqlite3`. While the app runs, recent changes can sit
in `db.sqlite3-wal` rather than `db.sqlite3`. Never delete that file, and never copy `db.sqlite3` on its own as
a backup: use `make -C server backup`, which always sees every saved change.
