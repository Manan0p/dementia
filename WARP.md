# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

Project snapshot
- Language/tooling: not yet defined in this repo. No build system or test framework is configured.
- Git-tracked files detected: README.md, .gitignore
- README indicates the intended layout: place source in src/ and docs in docs/.

Commands (build, lint, test)
- Build: not defined yet
- Lint: not defined yet
- Test (all): not defined yet
- Test (single): not defined yet

When a tech stack is chosen and tooling is added (e.g., package.json, pyproject.toml, go.mod, etc.), update the above with the exact commands to:
- build the project
- run the linter/formatter
- run the full test suite and a single test (by file/test name)

Architecture and structure (high level)
- Current state: repository scaffold only; no source code checked in yet.
- Intended structure (from README):
  - src/: application code and modules
  - docs/: project documentation and notes
- Once modules exist, add a concise “big picture” diagram or description here that explains how the top-level components relate (e.g., entrypoints, core domain, adapters/integrations). Keep this section short and focused on cross-cutting structure rather than enumerating files.

Important local docs
- README.md highlights:
  - Overview: "A new repository scaffold for the Dementia project."
  - Getting Started: use src/ for code and docs/ for notes.
  - Next Steps: define scope/requirements, choose tech stack and create initial modules, set up CI, linters, and testing.

Guidance for future updates to this file
- After picking the tech stack and adding tooling, add the exact build/lint/test commands above and a short architectural overview that spans multiple files/modules (e.g., how services, models, and interfaces interact). Avoid listing every file; focus on the big picture needed to navigate the repo quickly.
