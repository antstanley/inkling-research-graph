---
type: Runbook
title: Academic summary worker
description: Read academic full texts from the citation graph and publish source-grounded notes.
---

# Academic summary worker

The worker reads fetched OpenAlex work records from `crawl/citations.sqlite` in breadth-first depth order. It handles arXiv HTML and PDFs. Add `--published` to also read non-arXiv DOI publications using the PDF in the OpenAlex location fields. Add `--pdf-locations path.json` to supply a verified primary-source PDF URL per OpenAlex work ID when location metadata is incomplete.

```sh
python3 workers/summary_worker.py --fetch --jobs 2 --limit 12
```

The default maximum citation depth is 128. Each invocation leaves the remaining jobs in SQLite. Concurrent invocations share work through expiring job leases. A job that fails enters retry with backoff, and a job interrupted while running becomes claimable after its lease expires. Existing notes with matching arXiv resources are reused for eligible work records. Work identity flags suspend automatic claims, note reuse and publication of outstanding leases. The worker writes validated notes to `notes/expanded/` and marks the queue record summarized after writing.

Use `workers/sources/<arXiv-ID>.html` or `workers/sources/<OpenAlex-work-ID>.pdf` for local copies. PDF extraction requires `pdftotext`. For restricted hosts that cannot launch Codex inside the Python worker, add `--stage` to create per-job inputs. Run the emitted Codex command from a shell where it has access, then use `--collect <job-directory>` to validate and publish the result. A staged job directory contains public text, the response schema and lease metadata.

Sol runs in a temporary directory with a read-only sandbox and shell, unified execution and web search disabled. The worker passes normalized article prose as data, rejects event logs containing tool actions, checks that supporting excerpts occur in the submitted text, and constructs citation links itself. The source may still influence the wording of a finding. Claim-level fact checking remains a separate review step, particularly for metrics and limitations.

The `review_scope` field records whether the worker used all available extracted prose or selected passages. The incremental bibliography exporter records the source version, hash, coverage, anchor, and any available target. It preserves earlier records when source files are absent. Run `python3 workers/export_bibliographies.py --prune-cache` after a batch to release completed, hash-matching source files whose bibliography is already recorded. The regular `--fetch` worker also runs the exporter as its cache approaches the `--cache-max-mib` limit.

The [bibliography archive](../notes/expanded/citations/manifest.json) stores the logical `citations.tsv` in ordered gzip parts. Use `webcrawl.citation_table.citation_rows` with the logical TSV path to read either format. The reader checks the reconstructed byte count and SHA-256 against the manifest.

The [first-hop retrieval ledger](../notes/expanded/direct-first-hop-retrieval.tsv) records citation matches and exact-edition access gaps. [Later retrieval attempts](../notes/expanded/breadth-first-retrieval.tsv) record failed source URLs and any verified alternatives.

## Full extracted-text review

The chunk worker records a fixed source version and byte hash, divides the extracted text into ordered chunks and stores per-chunk evidence in SQLite. HTML coverage includes body headings, prose, lists, table text and appendices. HTML references are exported separately. PDF coverage includes the text extracted from all pages. The review and bibliography workers use `pdfinfo` to check physical page counts before assigning links. The review scope records whether invalid character encodings required replacement characters. Image-only content falls outside both extraction methods.

The [PDF page corrections](../notes/expanded/pdf-page-corrections.tsv) record cases where embedded form feeds shifted links in an earlier extraction. The `full_review_pdf_page_map` table stores the verified mapping so the original chunk hashes and anchors remain auditable.

The [proceedings footer audit](../notes/expanded/proceedings-footer-audit.tsv) records hash-matched PDFs whose publisher DOI footer was previously exported as a citation. The preferred bibliography retains verified citation targets and links back to the archived source records through the audit's commit column.

The [arXiv DOI fragment audit](../notes/expanded/arxiv-doi-fragments.tsv) records repaired PDF links, the complete printed identifiers and the original source locators. Links without a version suffix refer to the arXiv work family.

The [source target corrections](../notes/expanded/source-target-corrections.tsv) retain the printed entry, original target, source hash and verified locator for individually resolved citations.

```sh
python3 workers/full_text_worker.py prepare W4399252473 --fetch
python3 workers/full_text_worker.py run W4399252473 --limit 8
python3 workers/full_text_worker.py status W4399252473
```

Use `prepare WORK_ID --arxiv ARXIV_ID` for a verified arXiv counterpart of a published DOI, or `--pdf-url URL` for a verified primary PDF. Use `stage WORK_ID` and `collect JOB_DIRECTORY` when Sol must run outside the worker process. Expired chunk leases return to the queue. Calling `prepare` again with the same source and extraction retains completed chunks. The tables `full_reviews` and `full_review_chunks` distinguish complete reviews from active or superseded reviews and track characters, anchors, hashes and findings. The existing summary note remains available until every chunk in the new review has verified evidence.

`stage-batch WORK_ID` stages up to four chunks of one pinned edition for a single tool-disabled Sol reader. Run the printed command in an approved shell and then call `collect-batch JOB_DIRECTORY`. The collector checks each result against its own chunk and retains valid results if another chunk needs a retry.

Pass `--scratch DIRECTORY` before the subcommand to keep temporary PDFs and detached jobs on the selected volume. Keep detached job files available through collection so failed batches can reuse their existing leases and evidence.

Use `prepare WORK_ID --pdf-url URL --file FILE` for an independently verified copy from a public publisher, institution, or author archive. The worker validates the PDF and its title locally, keeps the public URL as the source locator, and records the file’s SHA-256. Add `--title-page N` if a repository cover sheet comes before the paper’s title page.

Use `--pdf-pages FIRST-LAST` with an explicit PDF URL to review a chapter or other page range. The review and bibliography preserve the physical page numbers and the hash of the original PDF. Title validation starts on the first selected page unless `--title-page` is supplied. Use the same page range when restoring packets. Direct source IDs include the selected range when supplied.

Add `--pdf-layout` for a PDF whose default extraction garbles text order or embeds equation image metadata. The review records this layout and retains page locators. Use the same option when restoring its source packets.

Add `--pdf-content-order` when page-layout extraction interleaves embedded equation metadata. This option uses PDF content order, strips the metadata, and retains the PDF hash and physical page locators. Use the same option with `prepare` or `prepare-source` when restoring its source packets.

Use `prepare WORK_ID --pmc-url URL --file FILE` for an official PubMed Central HTML article. The worker checks the canonical article URL, title and DOI before freezing the source. It reviews the article body and exports the bibliography with its HTML anchors.

Public crawl checkpoints omit queued source packets. After restoring a checkpoint, run `prepare WORK_ID --arxiv ARXIV_IDvN --fetch` or `prepare WORK_ID --pdf-url URL --fetch` with the pinned resource reported by the review. Add `--primary-title` when the pinned source has an independently verified title that differs from the index. When the source and chunk hashes match, the worker recreates the pending packets and retains verified findings. Separate reviewed editions appear as separate linked notes under the same work. The summary prompts restrict security, weapons and biological-risk findings to non-operational descriptions.

Use `prepare-source --title TITLE --pdf-url URL --file FILE --depth DEPTH` when a verified publisher PDF lacks an OpenAlex work ID. The worker creates a stable local ID from the primary PDF URL and verifies the source title and content hash. Any later OpenAlex match can be recorded as a separate crosswalk.

Use `prepare-source --title TITLE --arxiv-html ARXIV_IDvN --depth DEPTH` for the official HTML of an exact arXiv revision. Put verified local HTML in `workers/sources/ARXIV_IDvN.html` or add `--fetch`. The stable ID comes from the pinned HTML URL. Use the same command to restore queued chunks from this rendition.
