# AGENTS.md

`kokeb-labs/.github` holds the organization profile, the community files every repository inherits, the `org/`
settings-as-code and the brand files. The Kokeb Labs engineering standard lives in the
[handbook](https://kokeb-labs.github.io/handbook/) (`kokeb-labs/handbook`); [`standards/`](standards/README.md) here only
points to it and keeps the org checklists.

Hardware products have more rules (versions, release list, documents, cases, factory test): the `AGENTS.md` of the
hardware platform repository lists where each one stands.

Agents working here or in any Kokeb Labs repository follow the handbook's
[agents page](https://kokeb-labs.github.io/handbook/standards/agents/). Read it first.

## This repository

- `standards/`: a pointer to the handbook and the org checklists (new organization, new repository). A change to
  the standard is a pull request to `kokeb-labs/handbook`, never a page here.
- `org/`: settings, security, rulesets and labels as code, for `kokeb-labs`, `kokeb-labs-platform`,
  `kokeb-labs-drivers`, `kokeb-labs-boards` and `kokeb-labs-robotics`. Agents may run `org/kokeb_org.py` without
  `--apply` to show the plan; only an organization owner runs it with `--apply`.
- `brand/`: copies of the logo files of brand 2. Their one source is the brand kit named in
  [`brand/README.md`](brand/README.md): change them there and copy them again, never edit them here. `generate.py` only
  keeps the concepts that led to the mark.
- `profile/README.md`: the organization page. The banners and the ecosystem map that all six organization pages show
  are drawn by `brand/profile_art.py` into `brand/profile/`; never edit those SVGs by hand.

## Checks before pushing

- Markdown: markdownlint with line length 120 (tables and code blocks exempt).
- Python: `python3 -m py_compile org/kokeb_org.py brand/generate.py brand/profile_art.py`.
- Organization page art: `python3 brand/profile_art.py --check` (re-run without `--check` after changing it).
- JSON and YAML: `python3 -m json.tool` on `org/*.json` and `org/rulesets/*.json`; yamllint on `.github/`.
- Commits are signed off (`git commit -s`).
