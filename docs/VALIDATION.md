# Validation report

**Review date:** 2026-11-28 (Asia/Shanghai)

## What was checked

- 241 unique HTTP(S) URLs were extracted from `README.md`.
- The link checker used concurrent `GET` requests with a browser user agent and a `HEAD` fallback, following redirects and using a 10-second timeout.
- Result at review time: **241 resolved, 0 requiring manual review**.
- The checker confirms URL resolution only. It does not certify a paper's claims, repository health, license compatibility, product pricing, or current feature availability.

## Source mix

| Host family | Links |
| --- | ---: |
| GitHub | 88 |
| arXiv | 47 |
| Shields badges | 37 |
| Hugging Face | 3 |
| ACL Anthology | 2 |
| Other first-party sites | 64 |

## Search and inclusion notes

- Research entries were cross-checked against the paper or project page and placed by the role of the visual signal: rendering, visual-to-code generation, planning/editing, feedback, graphics synthesis, or evaluation.
- Open-source entries link to the repository rather than a secondary roundup. The project description is limited to documented behavior.
- Hosted products are separated from research and open source because their capabilities and terms change independently.
- The [Awesome Visual Coding](https://github.com/kissshhot/Awesome-Visual-Coding) index was used as a discovery cross-list, then entries were rechecked against their primary sources and expanded with code-driven rendering, architecture visualization and additional regional resources.

Run the check again before publishing updates:

```bash
python scripts/check_links.py README.md
```

For Products star ordering, use:

```bash
GITHUB_TOKEN=... python scripts/check_star_order.py README.md
```
