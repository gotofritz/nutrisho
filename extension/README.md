# Nutrisho clipper

A browser extension that clips recipes from web pages into Nutrisho. You
select text on a recipe page, send it to the recipe's title, blurb,
ingredients or steps, check what it made of each ingredient line, give it a
cuisine and tags, and save. It was built under
[plan 012](../docs/archive/2026-11-23-0008-a009848-012-recipe-clipper.md).

How to install it and clip recipes with it is in the
[user guide](../docs/user-guide.md#clip-recipes-from-web-pages). This page is for working on it.

## Releasing it

A change reaches an installed clipper only through a release, so a merged PR
is not enough on its own. To release what has merged since the last `ext-v`
tag:

1. Run `make -C extension release` from the repository root, on a clean checkout. It
   makes a `chore-release-ext-v<next>` branch off `origin/main` with the new
   version and its section of [`CHANGELOG.md`](CHANGELOG.md)
2. Push the branch, open a PR titled `chore(release): ext-v<next>`, and
   merge it
3. Wait a few minutes. The `Release` workflow's *Sign for Firefox* job has Mozilla
   sign the `.xpi`, attaches it to the release and points the update feed at
   it, with nothing to approve. While the run shows it waiting, on *Have Mozilla
   sign the Firefox build*, it is waiting for Mozilla, not for you

Firefox then updates by itself. To update straight away, open
`about:addons`, click the gear and choose *Check for Updates*.

To try what is on `main` before releasing it, pull, run `make -C extension build`, and
load the build by hand: in Firefox from `about:debugging` (see below), which
stands in for the installed copy until Firefox restarts, and in Chrome with
*Load unpacked* on `.output/chrome-mv3/`. The developer guide has
[the release in full](../docs/developer-guide.md#the-extensions-releases).

## Running it

You need Node and pnpm at the versions in [`.nvmrc`](.nvmrc) and
`packageManager` in [`package.json`](package.json). With
[corepack](https://nodejs.org/api/corepack.html), `corepack enable` gives you
the right pnpm. Run everything from the repository root:

```bash
make -C extension setup                # dependencies, from pnpm-lock.yaml
make -C extension dev                  # Firefox, in a fresh profile, reloading on change
make -C extension dev BROWSER=chrome   # the same in Chrome
make -C extension test                 # the tests; ARGS="src/sidebar" narrows them
make -C extension qa                   # every check CI runs
make -C extension build                # .output/firefox-mv3/ and .output/chrome-mv3/
make -C extension zip                  # zips of each build, and of the sources for Mozilla
make -C extension preview              # each state of the sidebar and settings, in a plain page
make -C extension release              # a release branch: the next version and its changelog
```

The other targets run `make -C extension setup` first when `node_modules` is
missing or older than `pnpm-lock.yaml` or `package.json`, so a fresh checkout
or a pull that changed the dependencies needs no separate step.

`make -C extension dev` opens the browser for you, through
[web-ext](https://github.com/mozilla/web-ext), in a profile of its own kept
in `.wxt/firefox-data/`, so the settings you save there survive a restart. To load a build into your own
Firefox, open `about:debugging`, choose *This Firefox*, then *Load Temporary
Add-on*, and pick `.output/firefox-mv3/manifest.json`. Open the sidebar from
the *View* menu, under *Sidebar*.

### Looking at its states

`make -C extension preview` serves [`preview/`](preview/) on Vite's address: a picker of
scenes (nothing clipped, a key expired, a draft filled in, saved, the
settings), each mounted on the in-memory fakes at a sidebar's width. Use it to
look at a change of style without loading the extension.

## The look

The clipper looks like the site (`server/docs/features/design.md`):
`src/styles/tokens.css` holds the site's colour tokens and its two text faces,
`public/fonts/` and `public/img/` the font files and the lineout plate, all
copies of the server's; `tests/look/site-copies.test.ts` fails when either
side changes without the other, and a change to those server files runs the
extension's checks too. `src/styles/clipper.css` styles the elements as the
site does: no boxes, a field is a line, actions are small capitals, Clip sits
on a sunflower wash, and errors alone are smock red. Components add layout
only.

What the clipper does is specified in [`openspec/specs/`](../openspec/specs/), in the
`clipper-*` folders.

## Checks

`make -C extension qa` runs Prettier, ESLint, `svelte-check` and `tsc`, Vitest, and a
build for each browser. The same command runs in the git hooks, on any commit
that touches this directory, and in CI
([`ci-javascript.yml`](../.github/workflows/ci-javascript.yml)). `make -C server qa`, the
server's gate, never needs Node.

Vitest runs two projects: plain TypeScript tests in Node, and component tests
(`*.svelte.test.ts`, `*.dom.test.ts`) in jsdom. The tests in
`tests/manifest/` build the extension for each browser and read the manifest
that comes out.

## Layout

```
src/
  core/                    # pure TypeScript: capture, clipping, settings, the lists, the ports and their fakes
  manifest/                # permissions, ids and the shortcut, merged into the manifest
  messaging/               # the typed messages between background and content script
  nutrisho/                # the server's client: a `fetch` adapter for the NutrishoClient port
  models/                  # the user's own model: MLX and llama.cpp (OpenAI-compatible) and Anthropic
  platform/                # the only code that touches `browser.*`, each with a fake
  background/              # the capture chain: gesture, read the page, store, open the sidebar
  content/                 # reads the selection off the page; injected on a gesture only
  sidebar/                 # the sidebar's Svelte components
  options/                 # the settings form
  entrypoints/             # background, content script, sidebar and options pages: they only wire
  styles/                  # the site's tokens and faces, and the clipper's element rules
public/                    # copies of the site's fonts and lineout plate
preview/                   # the look preview: each state, on the fakes
tests/
  look/                    # the copies match the site's; every preview scene mounts
  manifest/                # the built manifest, per browser
  setup/                   # Vitest setup: fake browser APIs, Testing Library
  support/                 # reads the server's API examples
wxt.config.ts              # WXT: source directory, Svelte, manifest fields
vitest.config.ts           # the two test projects
eslint.config.js           # includes the rule that keeps browser APIs and Svelte out of domain code
```

The rules for the code (boundaries, permissions, privacy, tests first) are in
the Extension section of [`AGENTS.md`](../AGENTS.md#extension).

## How it fits with the server

- The clipper talks to two endpoints, `POST /recipes/api/recipes/` and
  `GET /recipes/api/vocabulary/`, with `Authorization: Bearer <key>`, from its
  own pages and never from a content script. One example of each request and
  reply is in [`server/tests/api_examples/`](../server/tests/api_examples/);
  the server's tests check them against its views, and the extension's tests
  read the same files.
- Commits that touch only the extension are scoped `ext` (`feat(ext): ...`).
  Only those count towards its releases, and the server's leave them out.
- Releases are tagged `ext-v<version>`, separate from the server's
  `server-v<version>`, and its version is the one in `package.json`.
  `make -C extension release` starts one: see
  [the developer guide](../docs/developer-guide.md#the-extensions-releases).
  When its PR merges, CI tags it, attaches the zips to the GitHub release,
  and has Mozilla sign the Firefox build as an unlisted add-on, whose `.xpi`
  it attaches too. The manifest's `update_url` reads `updates.json` on the
  `ext-updates` branch, which the signing job rewrites to name that `.xpi`.
- The icon is drawn once, in [`public/icon/icon.svg`](public/icon/icon.svg),
  after the site's favicon, and rendered as a PNG at each size in
  `public/icon/`, which WXT puts in the manifest.
