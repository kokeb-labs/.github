# Governance

## Roles

| Role | Who | Can |
| --- | --- | --- |
| Owner | Organization owners | Everything, including settings, rulesets, releases and the name and logo |
| Maintainer | Members of the `maintainers` team | Review and merge pull requests, triage issues, cut releases of the repositories they maintain |
| Contributor | Anyone | Open issues, discussions and pull requests |

Today one owner maintains every repository. The rules below already work for more people; adding a maintainer is a
team change, not a rewrite.

## How decisions are made

- **Day to day:** in pull requests. A maintainer merges when CI passes and the change follows the
  [engineering standard](https://kokeb-labs.github.io/handbook/).
- **Rules and architecture:** a decision record in the handbook's
  [`docs/adr/`](https://kokeb-labs.github.io/handbook/adr/), proposed in a pull request to `kokeb-labs/handbook` and
  open for comment for at least seven days unless it fixes a defect.
- **Disagreements:** discussed in the pull request or ADR. If maintainers still disagree, the owners decide and
  record why.

## Becoming a maintainer

After a record of good pull requests and reviews in a repository, a maintainer or owner can propose you. Owners add
you to the `maintainers` team. When the second maintainer joins, the review rule changes from "pull request
required" to "one approving review from a code owner" (see [`org/README.md`](org/README.md#review-mode)).

## Contributions and licence

Contributions are accepted under the repository's licence (MIT). Contributors from outside the organisation add a
Developer Certificate of Origin sign-off to every commit; see [CONTRIBUTING.md](CONTRIBUTING.md#sign-off-dco). There
is no contributor licence agreement.
