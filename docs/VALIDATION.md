# Validation report

**Review date:** 2026-11-28 (Asia/Shanghai)

## What was checked

- 392 unique HTTP(S) URLs were extracted from `README.md`.
- The link checker used concurrent `GET` requests with a browser user agent, a `HEAD` fallback, and retries for transient network, rate-limit and server errors; it follows redirects with a 10-second timeout.
- Result at review time: **392 resolved, 0 requiring manual review**.
- The checker confirms URL resolution only. It does not certify a paper's claims, repository health, license compatibility, product pricing, or current feature availability.

## Source mix

| Host family | Links |
| --- | ---: |
| GitHub | 157 |
| arXiv | 73 |
| Shields badges | 73 |
| Hugging Face | 4 |
| ACL Anthology | 3 |
| Other first-party sites | 82 |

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
