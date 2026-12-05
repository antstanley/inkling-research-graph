---
type: Research Guide
title: Inkling KV cache research
description: Entry points, evidence and coverage for the Inkling citation graph.
---

# Inkling KV cache research

How much of a model's attention cache can be saved, moved or shared before its answers change? This collection follows the references in [Eris's cartridge and sparse-paging experiments](notes/article/inkling-ikv.md) and the [erisinky inference engine](notes/github/erisinky.md). Start with the [document index](index.md) for individual OKF v0.2 summaries.

At 10.49 million tokens the engine ranked the page containing the target first at all three tested positions. It reproduced the target text exactly in **zero of three** generated answers. The distinction between locating the page and recovering its contents also matters when interpreting cache quantization and reuse benchmarks. [Experiment summary](notes/article/inkling-ikv.md)

## Explore the graph

Download [explorer.html](graph/explorer.html) and [explorer-data.gz](graph/explorer-data.gz). Open the HTML file and choose `explorer-data.gz`. A local web server can load the data beside the HTML automatically. Search for a document and follow its incoming or outgoing references. The filter switches between source-document relationships and the OpenAlex citation index.

![Directed relationships among summarized documents](graph/overview.svg)

- The verified citation route follows 128 observed links from the inference engine to Microsoft’s provisioned-throughput guide. The ledger records each referring source, link text and review. [128-hop route](webcrawl/extracted/depth-first.tsv) [Historical 32-hop checkpoint](notes/web/depth-first-path.md)
- The citation table linked from the [document index](index.md) records the citing document, target, source locator and relationship. For larger snapshots, the index links to a manifest that lists the gzip parts in order and gives the checksum of the reassembled TSV.
- The [paper bibliographies](notes/papers/frontier.md) include works awaiting resolution. Some papers reference the same work, so edge counts exceed unique-document counts.
- [Crossref title matches](graph/title-matches.tsv) suggest identifiers for citations printed without a URL. They match titles after normalizing punctuation and case. The [corroborated matches](graph/resolved-citations.tsv) also match the cited year, first author and at least one coauthor for multi-author works. The table retains the original bibliography locator so readers can check the edition.
- The [academic queue](crawl/README.md) supplements the authors' bibliographies with OpenAlex metadata. The [web queue](webcrawl/queue.tsv) tracks other document URLs and their review status.

The two starting documents have depth 0. The requested traversal limit is 128. Discovery and reading are in progress. A record in a queue can precede source review and an individual summary. Worker-generated notes record the scope of the read and link each finding to a paragraph or PDF page.

## Refresh the published map

In the shared workspace, run `python3 graph/refresh.py` to rebuild the index, overview and explorer from a single committed revision of `main`. Each worker checkpoints only its owned paths with `swarm/publish.py`. The final Git push sends the exported `main` bookmark from the local jj Git store. [Academic queue](crawl/README.md) · [Paper reviews](workers/README.md) · [Web queue](webcrawl/README.md)
