---
type: document
title: "Running cells - marimo"
resource: https://docs.marimo.io/guides/reactivity/
description: Findings from the retrieved public document.
source_sha256: 885912ff2ad252f8f5f0419189a343c8d4e60b6f8295358f7a487e6e334608e2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- marimo uses static analysis of global variable reads and definitions to build a directed acyclic graph of cell dependencies. [Primary source](https://docs.marimo.io/guides/reactivity/)
- Disabling a cell in marimo blocks execution of both that cell and its dependent cells. [Primary source](https://docs.marimo.io/guides/reactivity/)
