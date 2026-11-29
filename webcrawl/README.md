---
type: document
title: Web and repository reference queue
description: Reproducible queue for nonacademic source links and review coverage.
---

# Web and repository reference queue

Run `python3 webcrawl/update.py` from the workspace to refresh the URL queue and directed edges. The script reads the OKF notes, attributed bibliography entries, and `references.tsv`. Add primary-source links to a note after reviewing it. Use `references.tsv` for source links that do not have a corresponding note or that need an explicit relation.

- `queue.tsv` records URL, review status, local summary, and citations. Pending URLs are a frontier and should not be counted as read.
- `edges.tsv` records the citing source, target, and provenance of each link. Source locator text is retained in the notes. Links added for context and links attributed to source bibliographies carry distinct relation labels.
- The updater preserves manually recorded review statuses and assigns `summarized` when it finds a matching OKF resource.
- The queue records substantive document and bibliography links. Site navigation, same-page anchors, badges, images and other presentation assets are outside the document graph. Academic bibliographies continue in the parallel academic crawl.
