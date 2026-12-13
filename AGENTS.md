# AGENTS.md

`kokeb-labs/.github` holds the organization profile, the community files every repository inherits, the `org/`
settings-as-code and the brand files. The Kokeb Labs engineering standard lives in the
[handbook](https://kokeb-labs.github.io/handbook/) (`kokeb-labs/handbook`); [`standards/`](standards/README.md) here only
points to it and keeps the org checklists.

Agents working here or in any Kokeb Labs repository follow the handbook's
[agents page](https://kokeb-labs.github.io/handbook/standards/agents/). Read it first.

## This repository

- `standards/`: a pointer to the handbook and the org checklists (new organization, new repository). A change to
  the standard is a pull request to `kokeb-labs/handbook`, never a page here.
- `org/`: settings, security, rulesets and labels as code, for `kokeb-labs`, `kokeb-labs-platform`,
  `kokeb-labs-drivers`, `kokeb-labs-boards` and `kokeb-labs-robotics`. Agents may run `org/kokeb_org.py` without
  `--apply` to show the plan; only an organization owner runs it with `--apply`.
- `brand/`: the logo generator. Regenerate the assets with `python3 brand/generate.py`; never edit generated files
  by hand.
- `profile/README.md`: the organization page.

## Checks before pushing

- Markdown: markdownlint with line length 120 (tables and code blocks exempt).
- Python: `python3 -m py_compile org/kokeb_org.py brand/generate.py`.
- JSON and YAML: `python3 -m json.tool` on `org/*.json` and `org/rulesets/*.json`; yamllint on `.github/`.
- Commits are signed off (`git commit -s`).
