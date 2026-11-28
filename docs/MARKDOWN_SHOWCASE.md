# Markdown showcase

Everything on this page is plain Markdown that **GitHub renders natively**. No images or plugins. [View the raw source](https://github.com/c1t1zen1/github-feature-lab/blob/main/docs/MARKDOWN_SHOWCASE.md?plain=1) to see how each part is written.

## Alerts

> [!NOTE]
> Useful information users should know, even when skimming.

> [!TIP]
> Helpful advice for doing things better or more easily.

> [!IMPORTANT]
> Key information users need to know to achieve their goal.

> [!WARNING]
> Urgent info that needs immediate user attention to avoid problems.

> [!CAUTION]
> Advises about risks or negative outcomes of certain actions.

## Mermaid diagrams

The merge-conflict demo from this repo (#17) as a git graph:

```mermaid
gitGraph
    commit id: "README feature map"
    branch docs-conflict-row
    commit id: "add merge-conflict row"
    checkout main
    branch docs-review-row
    commit id: "add code-review row"
    checkout main
    merge docs-review-row id: "#16 squash"
    checkout docs-conflict-row
    merge main id: "resolve: keep both rows"
    checkout main
    merge docs-conflict-row id: "#17 squash"
```

How a change reaches `main` under the ruleset:

```mermaid
sequenceDiagram
    autonumber
    actor Dev
    participant PR as Pull request
    participant CI as Actions (ci-ok)
    participant Main as main (ruleset)
    Dev->>PR: push branch, open PR
    Dev->>PR: gh pr merge --auto --squash
    PR->>CI: run test matrix
    CI-->>PR: ci-ok ✅
    PR->>Main: auto-merge (squash)
    Main-->>Dev: branch auto-deleted
```

## Math

Inline: the release cadence is $r = \frac{n_{\text{tags}}}{\Delta t}$.

Display:

$$
\text{coverage} = \frac{\sum_{f} \text{lines}_{\text{hit}}(f)}{\sum_{f} \text{lines}_{\text{total}}(f)} \times 100\%
$$

## Maps (GeoJSON)

```geojson
{
  "type": "FeatureCollection",
  "features": [
    { "type": "Feature", "properties": { "name": "Los Angeles" },
      "geometry": { "type": "Point", "coordinates": [-118.2437, 34.0522] } },
    { "type": "Feature", "properties": { "name": "Kyoto (Michi-Neko's valley)" },
      "geometry": { "type": "Point", "coordinates": [135.7681, 35.0116] } }
  ]
}
```

## 3D models (STL)

```stl
solid cube
  facet normal 0 0 -1
    outer loop
      vertex 0 0 0
      vertex 1 1 0
      vertex 1 0 0
    endloop
  endfacet
  facet normal 0 0 -1
    outer loop
      vertex 0 0 0
      vertex 0 1 0
      vertex 1 1 0
    endloop
  endfacet
  facet normal 0 0 1
    outer loop
      vertex 0 0 1
      vertex 1 0 1
      vertex 1 1 1
    endloop
  endfacet
  facet normal 0 0 1
    outer loop
      vertex 0 0 1
      vertex 1 1 1
      vertex 0 1 1
    endloop
  endfacet
  facet normal 0 -1 0
    outer loop
      vertex 0 0 0
      vertex 1 0 0
      vertex 1 0 1
    endloop
  endfacet
  facet normal 0 -1 0
    outer loop
      vertex 0 0 0
      vertex 1 0 1
      vertex 0 0 1
    endloop
  endfacet
  facet normal 0 1 0
    outer loop
      vertex 0 1 0
      vertex 1 1 1
      vertex 1 1 0
    endloop
  endfacet
  facet normal 0 1 0
    outer loop
      vertex 0 1 0
      vertex 0 1 1
      vertex 1 1 1
    endloop
  endfacet
  facet normal -1 0 0
    outer loop
      vertex 0 0 0
      vertex 0 0 1
      vertex 0 1 1
    endloop
  endfacet
  facet normal -1 0 0
    outer loop
      vertex 0 0 0
      vertex 0 1 1
      vertex 0 1 0
    endloop
  endfacet
  facet normal 1 0 0
    outer loop
      vertex 1 0 0
      vertex 1 1 0
      vertex 1 1 1
    endloop
  endfacet
  facet normal 1 0 0
    outer loop
      vertex 1 0 0
      vertex 1 1 1
      vertex 1 0 1
    endloop
  endfacet
endsolid cube
```

## Collapsible sections

<details>
<summary><b>Click to expand: how the ruleset is configured</b></summary>

| Rule | Setting |
|:---|:---:|
| Restrict deletions | ✅ |
| Block force pushes | ✅ |
| Require a pull request | ✅ squash only, threads resolved |
| Required status checks | `ci-ok` |

</details>

## Task lists, footnotes, keyboard keys, colors

- [x] CI matrix with caching
- [x] Rulesets and auto-merge
- [ ] Merge queue (needs an organization-owned repo[^mq])

Press <kbd>.</kbd> on any repo to open it in github.dev, or <kbd>Cmd</kbd> + <kbd>K</kbd> for the command palette.

GitHub draws a swatch next to color codes in backticks: `#0969da` `rgb(46, 160, 67)` `hsl(271, 75%, 60%)`.

## Diffs

```diff
- """Shorten text ... ending with an elipsis if cut."""
+ """Shorten text ... ending with an ellipsis if cut."""
```

## Permalinks render as code snippets

https://github.com/c1t1zen1/github-feature-lab/blob/main/labkit/version.py#L6-L9

[^mq]: Merge queues are available on public repositories owned by organizations. Creating an organization needs a human to complete a CAPTCHA.
