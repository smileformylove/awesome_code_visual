# Validation report

**Review date:** 2026-12-03 (Asia/Shanghai)

## What was checked

- 630 unique HTTP(S) URLs were extracted from `README.md`.
- The link checker used concurrent `GET` requests with a browser user agent, a `HEAD` fallback, and retries for transient network, rate-limit and server errors; it follows redirects with a 10-second timeout.
- Result at review time: **629 resolved, 1 requiring manual review**.
- The checker confirms URL resolution only. It does not certify a paper's claims, repository health, license compatibility, product pricing, or current feature availability.

## Source mix

| Host family | Links |
| --- | ---: |
| GitHub | 186 |
| arXiv | 155 |
| Shields badges | 187 |
| Hugging Face | 7 |
| ACL Anthology | 3 |
| Other first-party sites | 92 |

## Search and inclusion notes

- Research entries were cross-checked against the paper or project page and placed by the role of the visual signal: rendering, visual-to-code generation, planning/editing, feedback, graphics synthesis, or evaluation.
- Single-image-to-3D entries distinguish object meshes, 3D Gaussian representations for view synthesis, and multi-object scene generation/reconstruction. A single image cannot determine hidden geometry uniquely, so descriptions state when systems infer unseen structure from learned priors.
- Open-source entries link to the repository rather than a secondary roundup. The project description is limited to documented behavior.
- Hosted products are separated from research and open source because their capabilities and terms change independently.
- The [Awesome Visual Coding](https://github.com/kissshhot/Awesome-Visual-Coding) index was used as a discovery cross-list, then entries were rechecked against their primary sources and expanded with code-driven rendering, architecture visualization, single-image-to-3D repositories and additional regional resources.
- VibeVideoAgent is listed as both a perceptual-feedback method and its MCP implementation; VibeVideoBench is listed separately as the associated code-driven video benchmark with its paper, evaluation code and task dataset.
- The Render Structure Uncertainty entry points to its Harvard DASH publication record; DASH returned HTTP 429 during automated checking, so that one URL needs a manual retry.
- The GenRender Hub was used as a discovery source for generative-renderer and world-model papers; entries were deduplicated against this repository and grouped by executable proxies, rendering systems, benchmarks and surveys.
- The 63 numbered Open-Source products were sorted against live GitHub star counts on the review date; 20 projects below 100 stars are in the collapsed Emerging projects group. Other GitHub repository links carry live star badges; GitLab stars are shown as a dated count because Shields.io does not support GitLab star badges in Markdown images.

Run the check again before publishing updates:

```bash
python scripts/check_links.py README.md
```

For Products star ordering, use:

```bash
GITHUB_TOKEN=... python scripts/check_star_order.py README.md
```
