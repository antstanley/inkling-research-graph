---
type: document
title: "MVStore"
resource: http://www.h2database.com/html/mvstore.html
description: Findings from the retrieved public document.
source_sha256: 16139585cf50cd7d762ca81254e0a59bae6304637ad536cd5679766994b37d58
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- H2 uses MVStore, a persistent log-structured key-value store, as its default storage subsystem. [Primary source](http://www.h2database.com/html/mvstore.html)
- An MVStore version captures all maps at one point in time. MVStore copies only pages that change after the snapshot. [Primary source](http://www.h2database.com/html/mvstore.html)

## Extracted text segment 2

- The source describes MVStore as H2’s default storage engine starting with version 1.4. [Primary source](http://www.h2database.com/html/mvstore.html)
- MVStore checks both file headers when opening a store and uses the newer header if both pass validation. [Primary source](http://www.h2database.com/html/mvstore.html)

## Extracted text segment 3

- MVStore stores all its data in a single file. [Primary source](http://www.h2database.com/html/mvstore.html)
- The source reports that in a simple Android test, MVStore ran about twice as fast as SQLite 3. [Primary source](http://www.h2database.com/html/mvstore.html)
