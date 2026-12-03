# Kokeb Labs engineering standard

The standard lives in the handbook, and only there:

- Read it: <https://kokeb-labs.github.io/handbook/> (the design of each layer under
  [Standards](https://kokeb-labs.github.io/handbook/standards/), the reasons under
  [Decision records](https://kokeb-labs.github.io/handbook/adr/))
- Source: [`kokeb-labs/handbook`](https://github.com/kokeb-labs/handbook): the rules as data, the standards pages,
  the decision records, the checklists, the org `.clang-format` and `.clang-tidy`, and the checks CI runs
- Change it: a pull request to `kokeb-labs/handbook`; a change to a decision comes with a decision record there

One copy means a rule cannot say one thing here and another there, and adding a repository, a board, a HAL, a driver
or a port never means editing a second copy of the standard.

## What stays here

Only the organization process that `org/` and its owner use, which no code repository follows:

| File | What it is |
| --- | --- |
| [`checklists/new-organization.md`](checklists/new-organization.md) | Setting up a new GitHub organization under Kokeb Labs |
| [`checklists/new-repository.md`](checklists/new-repository.md) | Creating and registering a new repository in an organization |

The checklists for a new driver, handler, HAL or release are in the handbook under
[Checklists](https://kokeb-labs.github.io/handbook/checklists/new-driver/).
