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
- A reference imported from a verified academic route may record its `source_depth` and `depth_evidence` in `references.tsv`. The source keeps the original page locator. The updater uses the shallower depth when another route is known.
- The queue records substantive document and bibliography links. Site navigation, same-page anchors, badges, images and other presentation assets are outside the document graph. Academic bibliographies continue in the parallel academic crawl.

## Primary-document extraction

`extract.py` persists a breadth-first retrieval queue in SQLite. Run `python3 webcrawl/extract.py --db "$INKLING_WEB_QUEUE" seed` after refreshing `queue.tsv`. It derives depth from either seed, follows links through depth 128, and retains pending and delayed retries. The loader keeps the shorter depth when a previously queued URL is discovered through a shorter route.

`run-batch.js` is the Codex tool-loop transport. Load the function and call it with the tool registry, database path and batch size. It validates each destination and each redirect, queries a pinned public DNS resolver, validates A and AAAA responses and pins the actual connection to the validated addresses. Requests omit credentials and cookies. It uses the approved direct curl transport because subprocess network access is restricted in this workspace. Each batch starts in the shallowest eligible layer and distributes requests across publishers before filling remaining slots. Wikimedia projects share one cooldown and start at most one URL per batch. Other publishers start at most two, with up to four for GitHub. Publisher cooldowns from HTTP 429 and applicable Retry-After responses survive restarts. [Wikimedia User-Agent Policy](https://foundation.wikimedia.org/wiki/Policy%3AWikimedia_Foundation_User-Agent_Policy) [Retry-After guidance](https://www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits)

`python3 webcrawl/extract.py --db "$INKLING_WEB_QUEUE" snapshot webcrawl/extracted` exports document state, link anchors and redirect chains. HTML extraction uses the main or article region where present. It skips site navigation and footers, attempts a body fallback for other sites, and keeps the original anchor text and closest heading. It records the document sources in legacy HTML framesets and identifies frames named as menus or navigation. It also records explicit URLs, DOIs and arXiv IDs printed in visible document prose, with the nearest heading, PDF page or Word paragraph as available. Printed references flow through the same public-source screening and academic referral pipeline as hyperlinks. Extraction status means the transport obtained content, while a summary in `queue.tsv` records a reviewed source.

A shared DNS transport failure or a transport response with missing metadata records a retry deadline and preserves the publisher-attempt count and any observed redirects. A resolver response containing a nonpublic address blocks the destination.

The extractor reads rendered Markdown in GitHub issues, pull requests and discussions, as well as the article body in GitHub wikis. Reprocessing 81 cached bodies recovered 835 web links and one academic referral. Sol completed 80 full-source reviews against the original fingerprints. One pull request had insufficient prose. The `reextract-cached` command accepts repeated `--focus` options to limit reprocessing to queued URLs.

The extractor and reader decode Unicode byte order marks before parsing text. The cached Stojkov dialectology page passed a complete review after re-extraction from its original UTF-16 bytes. The ISO letter-ballot endpoint retained its unavailable response fingerprint, and the separately cited PDF archive route remains recorded. [Dialectology review](../notes/web/sol/source-dcc428990698fd3b.md)

The reader validates excerpts from unspaced Chinese and Japanese text using consecutive characters. The Moore Threads software agreement passed a full review after the revised check retained all twelve extracted paragraphs. Its reading ledger retains eight attempts. [Software agreement review](../notes/web/sol/source-dc9a8654e311bdf3.md)

The extractor trims whitespace around hyperlink addresses and encodes literal spaces inside paths. An audit of 33,106 cached HTML bodies recovered 1,703 web referrals and three academic referrals from 595 fingerprint-matched sources, including 19 PDF links on David Waltz’s publication page. [Waltz’s publication page review](../notes/web/sol/source-e6f7ea0885912591.md) [Hyperlink ledger](extracted/links/manifest.json)

The crawl classified 22 fingerprint-verified Anubis challenge responses as publisher access interstitials. Twelve generated notes described these responses, including 11 that appeared in an earlier checkpoint. The corrected coverage excludes those notes and keeps the response fingerprints, access outcomes and review history. Four links from the challenge text remain in the ledger as navigation.

A later audit found four missing-page responses and one verification screen. Two generated reviews were removed from active coverage. All five source fingerprints and nine navigation links remain in the ledger. The numbered Tinker tutorial 404 retains its complete source review.

A follow-up matched 35 more responses to their recorded fingerprints. Twenty-nine were browser checks or gateway rejections. Six were publisher missing-page responses delivered with HTTP 200. Seven previously published reviews described these responses and have been removed from coverage. The document and review ledgers retain the access results and fingerprints. All 31 previously extracted links from these responses remain recorded as navigation.

The historical redirect audit matched 44 original requests to captured homepage, login or access responses. It archived nine earlier review notes and retained all 2,025 extracted links from those responses as navigation. A follow-up covered four `www.geocities.com` addresses that reached the same Yahoo homepage and preserved 312 more navigation records. The queue keeps each original citation and redirect chain. A stale graph edge from one of these responses is excluded when the updater recomputes citation depth. [Redirect scope ledger](extracted/redirect-source-scope.tsv)

A publisher access audit checked 176 cached responses against their recorded hashes and removed 128 sign-in and account form reviews from document coverage. It retains 173 original document requests and 495 safe links as navigation. The public queue screens 24 account endpoints and redacts sign-in redirect destinations to their host. [Redirect scope ledger](extracted/redirect-source-scope.tsv)

## Source review with Sol

Stage a reading batch with `python3 webcrawl/read.py --db "$INKLING_WEB_QUEUE" --count 8 --manifest .jj/inkling-web-jobs.json`. The worker finds retrieved publisher bytes in the temporary transport directories by SHA-256, extracts prose, and skips resources with an existing summary. Run each manifest command directly, capture its JSONL output, and save it as `output.jsonl` in the corresponding job directory. Then run `python3 webcrawl/read.py --db "$INKLING_WEB_QUEUE" --collect JOB_DIRECTORY`.

The worker submits source text as untrusted input, disables shell and web search, and rejects completed responses that contain tool activity or lack matching source excerpts. Successful reviews produce OKF notes in `notes/web/sol`. Source passages and verification excerpts stay in local job files. The resulting note records its source fingerprint and whether the reader received all extracted prose or selected passages.

After an excerpt validation failure, the reader can use an index of exact publisher excerpts. The collector resolves each chosen ID back to its consecutive source words and checks that the findings use distinct evidence. This recovered 27 Abkhaz-language reviews whose earlier excerpts had failed validation.

The Codex tool-loop function in `run-read-batch.js` orchestrates the same stage, execute and collect steps for repeated batches. It collects completed reviews while slower jobs are still running and interrupts a stalled job after three minutes. Interrupted jobs remain eligible for retry after their staging lease expires.

Restore a published checkpoint into a new database with `python3 webcrawl/extract.py --db .jj/inkling-web-restored.sqlite restore webcrawl/extracted`. Large document and hyperlink ledgers use ordered gzip parts with a checksum. The restore command reads the flat and sharded formats. Raw bodies are kept locally. Use `--refetch-unreviewed` after restoring on a machine without the original cache if the reader needs primary prose for previously retrieved documents. Parsed links, redirect chains and prior review outcomes survive a restore.

Use `refresh-traversal` after updating the source queue or link classification. It recomputes reachable depths. The queue follows substantive article-body links, including Wikipedia article links and links to other documents on the same site. Page navigation retained in the snapshot has `kind=navigation`. Nonacademic body links have `kind=web` and academic referrals have `kind=academic`.

When the web updater calculates depth from the integrated graph, it skips the exact bibliography rows listed in the citation exclusions and recomputes affected depths from the remaining routes. This also applies when a preferred bibliography replaces the original row. Earlier graph and bibliography checkpoints preserve the raw targets and source locators. [Citation exclusions](../crawl/excluded-citations.tsv)

After updating the extractor, run `reextract-cached` against the same database to add links from previously fetched, fingerprint-verified primary bodies. Then run `refresh-traversal` to queue the newly reachable links.

For PDFs, `pdftotext` extracts the visible text and `qpdf` reads URI link annotations. The queue retains printed URLs, printed DOI references and link annotations with a page locator. PDFs with extractable text enter the same Sol review flow. Scans without a text layer and extraction failures retain their limitations in the document ledger. Use `reextract-cached --mime application/pdf` to process PDFs retrieved before support was added.

For DOCX sources, the extractor reads the Word body, table rows, footnotes and endnotes from the publisher archive. It preserves external hyperlink anchors and printed HTTP references with their paragraph locators.

Pass `--full-body` to stage the whole extracted publisher body in independently validated chunks. The chunk ledger stores the page fingerprint, state, attempt count, and verified findings for each segment. The page stays partial until every segment passes. Completed notes report the extracted-body scope and count of verified chunks. The original single-pass route remains available and reports whether it covered all extracted prose or selected passages. Use `--coverage webcrawl/extracted/coverage.json` to export counts for both routes.

Full-body runs also review cached sources whose older manual notes lack complete coverage. The queue links to the complete Sol notes, which retain their own source hash and chunk evidence alongside the original notes.

The transport screens account actions, login and authentication referrals, individualized tracking routes and known marketing redirect services before making requests or following redirects. This includes Blogger sharing controls, editing screens, comment forms and moderation controls. Public Blogger profiles and Blogspot posts qualify as document destinations. The public snapshot preserves the original referring page, link text, heading and destination host in `blocked_referrals.tsv` where available. For a blocked HTTP redirect, it records the original document, redacted destination hostname and rejection reason. The ledger records verified public replacement documents when an authored reference can be mapped to a canonical publisher page.

## Depth-first citation path

The depth-first ledger keeps the position along a selected citation path distinct from the shortest known breadth-first depth. It records the reviewed predecessor, referring anchor and source locator for each hop. The companion frontier ledger retains outgoing references from each visited document, including references from the cutoff at position 128. The tool-loop runner `run-depth-first.js` can fetch and review selected children using the same transport and reviewer as the breadth-first queue. The focused retrieval and review flags preserve unscheduled siblings in the breadth-first queue. A document already on the path is a cycle and remains visible in the citation evidence.

The first verified technical chain reached position 32 from the ErisInky repository through the companion, research article, TokenDance reference and OpenClaw technical documentation. The terminal page had a shortest known breadth-first depth of 4. Its outgoing references and the earlier branch are preserved in the [historical account](../notes/web/depth-first-path.md). Hop 33 followed the OpenShell link from the sandbox configuration and reached a fully reviewed publisher document. The continuation reached 128 observed citations through 129 distinct reviewed documents. Azure Model Router links to the terminal document, Microsoft’s provisioned-throughput guide, under its serverless deployment section. The guide’s shortest known breadth-first depth was 9 at this checkpoint, and its 31 outbound references are retained. [128-hop path](extracted/depth-first.tsv) [OpenShell review](../notes/web/sol/source-38ce571e24111fbc.md) [Terminal review](../notes/web/sol/source-b6b9971c5506736a.md)

## Web lane handoff

The active SQLite queue is now on the project volume under `.jj/inkling-web-storage.*/queue.sqlite`. Set `INKLING_WEB_QUEUE` to its exact absolute path before running commands against it. The cutover copy passed SQLite integrity and row-count checks. Earlier queue files under `/tmp` are historical snapshots. Publisher bodies are cached under `.jj/inkling-citations.*` in this workspace. Earlier bodies remain under `/tmp/inkling-citations.*`. The reader verifies each body by SHA-256 before review.

New review jobs, manifests and export scratch belong on the project volume under `.jj`. Earlier review jobs keep their existing paths.

The public transfer limits each response to 2.5 MB. The reader can reuse registered public captures up to 10 MB after checking their SHA-256.

From the Codex tool loop, load the authored `run-read-batch.js` function and pass the active queue path as its second argument. The final flag in `runWebReadBatch(tools, queuePath, 10, true)` enables full extracted-body review. To stage and collect the same jobs manually, use the reader commands below. Run the Sol commands from the manifest through the approved direct Codex tool transport and save each JSONL outcome in the corresponding job directory.

```sh
python3 -B webcrawl/read.py --db "${INKLING_WEB_QUEUE:?Set the active queue path}" --full-body --count 10 --manifest .jj/inkling-next-web-jobs.json
python3 -B webcrawl/read.py --db "$INKLING_WEB_QUEUE" --collect JOB_DIRECTORY
python3 -B webcrawl/read.py --db "$INKLING_WEB_QUEUE" --coverage webcrawl/extracted/coverage.json
```

Review the cached shallow sources first. For new retrieval, choose hyperlinks from reviewed source bodies and pass their URLs as the fourth argument to the authored `run-batch.js` function. The existing breadth-first queue and the depth-first trail provide the observed source and anchor evidence. To refresh the public ledgers, scrub restricted referrals, export a snapshot to a temporary directory and publish the changed review ledgers and notes. A review-only checkpoint can reuse the published retrieval snapshot whenever the source fingerprints already exist there.

The vector database survey adds 24 numbered project references from PDF page 22. All 24 normalized destinations were extracted, and 23 yielded complete reviews of the available body. The MyScale landing response had no extractable prose, and its public documentation received a separate complete review. The original FLANN spelling with PDF ligatures remains in the academic bibliography and the unavailable-request record. The normalized repository redirected to its HTTPS project and was fully reviewed. [Survey review](../notes/expanded/W4400641571.md) [Original bibliography page](https://dbgroup.cs.tsinghua.edu.cn/ligl/papers/vldbj2024-vectordb.pdf#page=22) [MyScale documentation review](../notes/web/sol/source-9a828528fb8e21d2.md) [FLANN review](../notes/web/sol/source-1ff2479941b6ce3f.md)

The Codex paper's reference 18 linked directly to the unversioned GPT-Neo repository and shortened its known web depth from 5 to 3. The repository received a complete review of its extracted body. [Codex bibliography](https://arxiv.org/html/2107.03374v2#bib.bib18) [GPT-Neo repository review](../notes/web/sol/source-3991aa609d6166a6.md)

The local queue contained 601 extracted bodies, 70,559 pending documents and 132 documents marked for retry at handoff. The published enumeration still records 581 extracted documents and 63,142 pending. The published review counters are 107 full chunked notes, 143 whole-prose single-pass notes, 15 selected-passage notes and 99 manual source notes. Seven chunked pages remain incomplete, with 334 successful chunk checks across the lane. The recent rejected batches stayed in the ledger. Five partial pages recorded a response with an unexpected tool event, one recorded an unexpected finding count and one recorded an evidence-excerpt mismatch. Continue the remaining cached reviews and keep those incomplete until their evidence validates. [Review coverage](extracted/coverage.json) [Chunk ledger](extracted/reading_chunks.tsv)

The continuing crawl has published 39,000 extracted documents, 1,002,943 pending and 3,402 awaiting retry. Sol verified 18,619 additional full-body notes after handoff, including upgrades to all 15 earlier selected-passage notes. The checkpoint records 1 incomplete chunked reviews, 2,457,425 web link records, 17,334 academic referrals, 22,200 redirects and 48,751 blocked referrals. Re-extracting 9,309 cached documents added 3,104 printed-reference evidence rows, including 252 academic referrals. The document and hyperlink ledgers use checksummed gzip parts. Reviewed publisher files include Thinking Machines Lab’s training-data disclosures for Inkling, Inkling-Small and Inkling 2 Small. [Document queue manifest](extracted/documents/manifest.json) [Review coverage](extracted/coverage.json) [Hyperlink ledger](extracted/links/manifest.json)
