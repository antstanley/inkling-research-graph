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

The default maximum citation depth is 32. Each invocation leaves the remaining jobs in SQLite. Concurrent invocations share work through expiring job leases. A job that fails enters retry with backoff, and a job interrupted while running becomes claimable after its lease expires. Existing notes with matching arXiv resources are reused. The worker writes validated notes to `notes/expanded/` and marks the queue record summarized after writing.

Use `workers/sources/<arXiv-ID>.html` or `workers/sources/<OpenAlex-work-ID>.pdf` for local copies. PDF extraction requires `pdftotext`. For restricted hosts that cannot launch Codex inside the Python worker, add `--stage` to create per-job inputs. Run the emitted Codex command from a shell where it has access, then use `--collect <job-directory>` to validate and publish the result. A staged job directory contains public text, the response schema and lease metadata.

Sol runs in a temporary directory with a read-only sandbox and shell, unified execution and web search disabled. The worker passes normalized article prose as data, rejects event logs containing tool actions, checks that supporting excerpts occur in the submitted text, and constructs citation links itself. The source may still influence the wording of a finding. Claim-level fact checking remains a separate review step, particularly for metrics and limitations.

The `review_scope` field records whether the worker used all available extracted prose or selected passages. The incremental bibliography exporter records the source version, hash, coverage, anchor, and any available target. It preserves earlier records when source files are absent. Run `python3 workers/export_bibliographies.py --prune-cache` after a batch to release completed, hash-matching source files whose bibliography is already recorded. The regular `--fetch` worker also runs the exporter as its cache approaches the `--cache-max-mib` limit.
