---
type: document
title: "Ccache — Compiler cache"
resource: https://ccache.dev/
description: Findings from the retrieved public document.
source_sha256: 4e830cdafe0e0b09bf995c565417204535d9923d2899a073cfd8bf96d8401c79
reading_scope: Extracted publisher prose
---

- Ccache speeds up recompilation by recognizing repeated compilations and reusing cached results. [Primary source](https://ccache.dev/)
- Ccache supports multiple cache levels, with an optional local cache and one or more remote caches. [Primary source](https://ccache.dev/)
- Ccache caches only single-file compilations and delegates multi-file compilation and linking to the compiler. [Primary source](https://ccache.dev/)
