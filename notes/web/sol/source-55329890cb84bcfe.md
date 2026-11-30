---
type: document
title: "Bug 759671 – Heap-based buffer overread in xmlNextChar (from parser.c:8472)"
resource: https://bugzilla.gnome.org/show_bug.cgi?id=759671
description: Findings from the retrieved public document.
source_sha256: 31525303e646b2a8b7b926f9ac06cb8e9d5787e524e3d7be0c75aabdede07ebf
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The bug report documents an AddressSanitizer-detected heap buffer overread in libxml2 2.9.3 during XML parsing. [Primary source](https://bugzilla.gnome.org/show_bug.cgi?id=759671)
- The maintainer reported committing a fix that returns immediately when parsing the internal subset encounters an error. [Primary source](https://bugzilla.gnome.org/show_bug.cgi?id=759671)
