# Contributing

Thanks for improving **Awesome Code Visual**.

## What belongs here

Add an item when code and a visual artifact are materially connected by at least one of these operations:

- code or a declarative specification renders a visual artifact;
- a screenshot, design, sketch, diagram, or rendered state informs code generation or editing;
- visual inspection or execution feedback changes code;
- code structure is planned, reviewed, or navigated through a visual representation;
- a benchmark evaluates one of the workflows above.

Generic coding assistants, screenshot understanding without code output, and visual tools with no code-facing workflow belong elsewhere.

## Evidence and writing rules

1. Prefer the primary paper, official project repository, official documentation, or first-party announcement.
2. Keep each description factual and short (roughly 25 words or fewer). State the input, output, and distinctive mechanism; avoid unsupported rankings.
3. Include direct code, dataset, paper, or documentation links when available. Add a live GitHub star badge beside each public GitHub repository link.
4. Separate visual fidelity, rendering success, interaction correctness, and code quality. Do not imply that one metric proves another.
5. If a product has a documented limitation, record it rather than inferring capabilities from a demo video.
6. Keep one entry in the section that best describes its primary contribution. Link related implementation or dataset resources from that entry.
7. Check new links with:

   ```bash
   python scripts/check_links.py README.md
   ```

8. Open-source Products use the reference format: a numbered entry, a live `shields.io/github/stars/OWNER/REPO` badge, `[[code]]`/`[[docs]]`/`[[paper]]` links, and a short italic description. Keep the main list ordered by stars; smaller or newer projects belong in Emerging projects.
9. Use English prose throughout the README. Keep source titles and product names in their original form only when needed for identification.
10. For a new research paper, include the canonical arXiv/OpenReview/venue page. For a new project, include the repository and license when the license is easy to verify.
11. Before submitting a Products change, run:

    ```bash
    GITHUB_TOKEN=... python scripts/check_star_order.py README.md
    ```

## Pull requests

Explain why the item fits the scope, provide the source used for the description, and mention any limitation or date-sensitive claim. Keep unrelated formatting changes out of the same pull request.
