# How the lab is wired

```mermaid
flowchart TB
    subgraph PR["Pull request"]
        direction LR
        L[labeler<br/>area labels] --- T[CI matrix<br/>3× Python + Windows]
        T --> OK[ci-ok]
        DR[dependency review] --- CQ[CodeQL extended]
        SC[site check<br/>reusable workflow]
    end
    OK -->|required by ruleset| AM[auto-merge · squash]
    AM --> MAIN[(main)]
    MAIN --> PAGES[Pages deploy<br/>github-pages env]
    MAIN -->|git tag v*| TAG{{tag}}
    TAG --> REL[Release<br/>notes + assets + SHA256SUMS]
    TAG --> IMG[Container → ghcr.io]
    REL -.-> ATT[build provenance<br/>attestations]
    IMG -.-> ATT
    DEP[Dependabot] -->|update PRs| PR
    STALE[stale · daily] -.-> PR
    SBOM[SBOM · weekly] -.-> MAIN
```

| Workflow | Trigger | Purpose |
|---|---|---|
| [`ci.yml`](../.github/workflows/ci.yml) | push, PR, merge group, manual | test matrix, coverage summary, dependency review, `ci-ok` gate |
| [`labeler.yml`](../.github/workflows/labeler.yml) | `pull_request_target` | path-based `area:` labels |
| [`site-check.yml`](../.github/workflows/site-check.yml) | `site/**` changes | calls the account-wide reusable link checker |
| [`pages.yml`](../.github/workflows/pages.yml) | `site/**` on main | build + deploy via the `github-pages` environment |
| [`release.yml`](../.github/workflows/release.yml) | `v*` tag | release with generated notes, assets, attestations |
| [`container.yml`](../.github/workflows/container.yml) | `v*` tag | image to GHCR with SHA-pinned Docker actions + attestation |
| [`sbom.yml`](../.github/workflows/sbom.yml) | weekly, release | SPDX SBOM artifact |
| [`stale.yml`](../.github/workflows/stale.yml) | daily | stale issue/PR triage |

> [!NOTE]
> Why do two workflows listen to the same tag instead of chaining `release → container`? Because events created with `GITHUB_TOKEN` never trigger other workflows. See [#21](https://github.com/c1t1zen1/github-feature-lab/pull/21).
