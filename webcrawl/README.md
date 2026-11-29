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

## Primary-document extraction

`extract.py` persists a breadth-first retrieval queue in SQLite. Run `python3 webcrawl/extract.py --db /tmp/inkling-web.sqlite seed` after refreshing `queue.tsv`. It derives depth from either seed, follows links through depth 32, and retains pending and delayed retries. The loader keeps the shorter depth when a previously queued URL is discovered through a shorter route.

`run-batch.js` is the Codex tool-loop transport. Load the function and call it with the tool registry, database path and batch size. It validates each destination and each redirect, queries a pinned public DNS resolver, validates A and AAAA responses and pins the actual connection to the validated addresses. Requests omit credentials and cookies. It uses the approved direct curl transport because subprocess network access is restricted in this workspace.

`python3 webcrawl/extract.py --db /tmp/inkling-web.sqlite snapshot webcrawl/extracted` exports document state, link anchors and redirect chains. HTML extraction uses the main or article region where present. It skips site navigation and footers, attempts a body fallback for other sites, and keeps the original anchor text and closest heading. It records academic referrals for the academic crawler. Extraction status means the transport obtained content, while a summary in `queue.tsv` records a reviewed source.

## Source review with Sol

Stage a reading batch with `python3 webcrawl/read.py --db /tmp/inkling-web.sqlite --count 8 --manifest /tmp/inkling-web-jobs.json`. The worker finds retrieved publisher bytes in the temporary transport directories by SHA-256, extracts prose, and skips resources with an existing summary. Run each manifest command directly, capture its JSONL output, and save it as `output.jsonl` in the corresponding job directory. Then run `python3 webcrawl/read.py --db /tmp/inkling-web.sqlite --collect JOB_DIRECTORY`.

The worker submits source text as untrusted input, disables shell and web search, and rejects completed responses that contain tool activity or lack matching source excerpts. Successful reviews produce OKF notes in `notes/web/sol`. Source passages and verification excerpts stay in local job files. The resulting note records its source fingerprint and whether the reader received all extracted prose or selected passages.

The Codex tool-loop function in `run-read-batch.js` orchestrates the same stage, execute and collect steps for repeated batches.

Restore a published checkpoint into a new database with `python3 webcrawl/extract.py --db /tmp/inkling-web.sqlite restore webcrawl/extracted`. Raw bodies are kept locally. Use `--refetch-unreviewed` after restoring on a machine without the original cache if the reader needs primary prose for previously retrieved documents. Parsed links, redirect chains and prior review outcomes survive a restore.

Use `refresh-traversal` after updating the source queue or link classification. It recomputes reachable depths. The queue follows substantive article-body links, including Wikipedia article links and links to other documents on the same site. Page navigation retained in the snapshot has `kind=navigation`. Nonacademic body links have `kind=web` and academic referrals have `kind=academic`.

After updating the extractor, run `reextract-cached` against the same database to add links from previously fetched, fingerprint-verified primary bodies. Then run `refresh-traversal` to queue the newly reachable links.

Pass `--full-body` to stage the whole extracted publisher body in independently validated chunks. The chunk ledger stores the page fingerprint, state, attempt count, and verified findings for each segment. The page stays partial until every segment passes. Completed notes report the extracted-body scope and count of verified chunks. The original single-pass route remains available and reports whether it covered all extracted prose or selected passages. Use `--coverage webcrawl/extracted/coverage.json` to export counts for both routes.

The transport screens account actions, login and authentication referrals, individualized tracking routes and known marketing redirect services before making requests or following redirects. The public snapshot preserves the original referring page, link text, heading and destination host in `blocked_referrals.tsv` where available. The ledger records verified public replacement documents when an authored reference can be mapped to a canonical publisher page.

## Depth-first citation path

The depth-first ledger keeps the position along a selected citation path distinct from the shortest known breadth-first depth. It records the reviewed predecessor, referring anchor and source locator for each hop. The companion frontier ledger retains outgoing references from each visited document, including references from position 32. The tool-loop runner `run-depth-first.js` can fetch and review selected children using the same transport and reviewer as the breadth-first queue. The focused retrieval and review flags preserve unscheduled siblings in the breadth-first queue. A document already on the path is a cycle and remains visible in the citation evidence.

The first verified technical chain reached position 32 from the ErisInky repository through the companion, research article, TokenDance reference and OpenClaw technical documentation. The terminal page had a shortest known breadth-first depth of 4. The test preserved that page's outgoing references and the earlier branch in the frontier and attempt ledgers.
