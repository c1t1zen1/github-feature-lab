# GitHub Feature Lab

![GitHub Feature Lab banner (stored with Git LFS)](assets/img/lab-banner.png)

[![CI](https://github.com/c1t1zen1/github-feature-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/c1t1zen1/github-feature-lab/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/github/license/c1t1zen1/github-feature-lab)](LICENSE)

A hands-on lab that exercises GitHub's platform features end to end. Every row below links to the **real artifact** (run, PR, release, package or setting) that demonstrates it. Nothing here is a screenshot.

The tour is tracked in epic **#1**. Each feature is a sub-issue, closed by the PR that demonstrates it.

## Feature map

| Area | Feature | Evidence |
|---|---|---|
| **Planning** | Epic with sub-issues, labels, milestone, assignee | #1 |
| **Actions** | Matrix (3 Pythons + Windows), pip caching, job summary, artifact, composite action, aggregator check | #13 · [`ci.yml`](.github/workflows/ci.yml) · [`summary-banner`](.github/actions/summary-banner/action.yml) |
| **Rulesets** | `main` locked down: PRs only, squash-only, resolved threads, required `ci-ok`, no force push or delete | #3 |
| **Auto-merge** | PRs merge themselves when required checks pass | #4 |
| **Code review** | Draft PR → ready for review → suggested change committed from the UI; threads must be resolved | #5 · #15 |
| **Merge conflicts** | Conflicting edits to the same lines, resolved by merging `main` into the branch | #6 |
| **Pages via Actions** | Build + deploy jobs, OIDC, `github-pages` environment, repo **variable**, masked **secret** | #7 · #18 · [live site](https://c1t1zen1.github.io/github-feature-lab/) |
| **Releases** | `v*` tag → release with categorized generated notes + zipped assets + checksums | #9 · #19 · [releases](https://github.com/c1t1zen1/github-feature-lab/releases) |
| **Packages** | Container image pushed to `ghcr.io` with `GITHUB_TOKEN`, Buildx GHA cache | #8 · #20 · #21 |
| **Git LFS** | Binary assets stored in LFS (the banner above) | #10 · #22 |
| **Markdown** | Alerts, Mermaid, math, GeoJSON map, STL model, footnotes, `<details>`, color chips, permalink snippets | #11 · [showcase](docs/MARKDOWN_SHOWCASE.md) |
| **Security** | Dependabot (Actions, pip, Docker), CodeQL *extended* default setup, secret scanning + push protection, private vulnerability reporting, dependency review on PRs, weekly SPDX SBOM artifact, a practice draft advisory | #12 |

Every sub-issue of #1 is closed. The tour is complete.

## Layout

```text
labkit/          tiny dependency-free helpers (slugify, semver bump), so CI has real work
tests/           unittest suite (run: python -m unittest discover -s tests)
.github/
  actions/       local composite action
  workflows/     CI and other automation
```
