---
type: Runbook
title: Academic summary worker
description: Read academic full texts from the citation graph and publish source-grounded notes.
---

# Academic summary worker

The worker reads fetched OpenAlex work records from `crawl/citations.sqlite` in breadth-first depth order. It currently handles arXiv DOI records with readable arXiv HTML. A primary publisher or preprint may need separate retrieval when a work uses a different DOI or only has a PDF.

```sh
python3 workers/summary_worker.py --fetch --jobs 2 --limit 12
```

The default maximum citation depth is 32. Each invocation leaves the remaining jobs in SQLite. Concurrent invocations share work through expiring job leases. A job that fails enters retry with backoff, and a job interrupted while running becomes claimable after its lease expires. Existing notes with matching arXiv resources are reused. The worker writes validated notes to `notes/expanded/` and marks the queue record summarized after writing.

Use `workers/sources/<arXiv-ID>.html` for locally fetched copies. For restricted hosts that cannot launch Codex inside the Python worker, add `--stage` to create per-job inputs. Run the emitted Codex command from a shell where it has access, then use `--collect <job-directory>` to validate and publish the result. A staged job directory contains public text, the response schema and lease metadata.

Sol runs in a temporary directory with a read-only sandbox and shell, unified execution and web search disabled. The worker passes normalized article prose as data, rejects event logs containing tool actions, checks that supporting excerpts occur in the submitted text, and constructs citation links itself. The source may still influence the wording of a finding. Claim-level fact checking remains a separate review step, particularly for metrics and limitations.

Run `python3 workers/export_bibliographies.py` to export versioned primary-source bibliography links from the cached HTML for published notes into `notes/expanded/citations.tsv`.
