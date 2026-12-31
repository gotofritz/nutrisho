# Developer tasks for the extension (#162). Run `make help` in extension/ to list
# them, or `make -C extension <target>` from the root of the repository. They
# have the names they have in every repository; the commands are package.json's
# scripts. Node and pnpm versions are pinned in .nvmrc and package.json.

SHELL := bash
.SHELLFLAGS := -eu -o pipefail -c

BROWSER ?= firefox
# `make release` releases the extension alone, tagged ext-v<version> (plan 012, M15):
# .cz.toml counts only the commits scoped `ext`.
RELEASE_PREFIX := ext-v

include ../mk/common.mk
include mk/typescript.mk

.PHONY: build dev preview zip

build: $(INSTALLED) ## Build for Firefox and Chrome into .output/
	pnpm build
	pnpm build:chrome

dev: $(INSTALLED) ## Run in a fresh browser profile, reloading on change (BROWSER=firefox or chrome)
	pnpm $(if $(filter chrome,$(BROWSER)),dev:chrome,dev)

preview: $(INSTALLED) ## Show each state of the sidebar and settings in a plain page, without a browser extension
	pnpm preview

# Adds the build, and AMO's lint of the Firefox build, to the shared qa. The shared
# targets are named again so that make runs them first: it starts with this line.
qa: lint typecheck test build
	pnpm lint:amo

zip: $(INSTALLED) ## Zip the extension for each browser, and its sources for AMO, into .output/
	pnpm zip
	pnpm zip:chrome
