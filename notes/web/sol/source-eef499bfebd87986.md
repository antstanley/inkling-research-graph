---
type: document
title: "Architecture"
resource: http://www.h2database.com/html/architecture.html
description: Findings from the retrieved public document.
source_sha256: e7446b35e3c6da0a324215a4730b27d529e71ff47d678df9462c7398afa65fcd
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- H2's SQL parser creates a command execution object directly, then H2 applies optimization passes that may improve the command. [Primary source](http://www.h2database.com/html/architecture.html)
- H2 represents indexes internally as a specialized form of table. [Primary source](http://www.h2database.com/html/architecture.html)
