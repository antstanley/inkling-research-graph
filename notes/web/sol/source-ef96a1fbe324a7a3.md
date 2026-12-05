---
type: document
title: "curl - TODO"
resource: https://curl.se/docs/todo.html
description: Findings from the retrieved public document.
source_sha256: 91bd02be53064e68e7461099ace62faa3e34e675757b83f3a2b0c3bcd54a24cf
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The curl project TODO lists potential improvements and ideas the project has previously considered. [Primary source](https://curl.se/docs/todo.html)
- The TODO proposes monitoring idle connections in libcurl’s pool to detect closed connections sooner and respond to HTTP/2 pings. [Primary source](https://curl.se/docs/todo.html)

## Extracted text segment 2

- The source proposes letting applications access the response body from a proxy CONNECT request, which curl currently reads and discards. [Primary source](https://curl.se/docs/todo.html)
- The source reports that libcurl sets the SFTP download length from the file size measured before the transfer, so data appended during the transfer is omitted. [Primary source](https://curl.se/docs/todo.html)

## Extracted text segment 3

- The source proposes keeping curl running and accepting transfer requests over a pipe or socket so successive invocations can reuse its connection pool and DNS cache. [Primary source](https://curl.se/docs/todo.html)
- The source proposes splitting a single download into parallel byte-range transfers and combining them into one result to improve download speed. [Primary source](https://curl.se/docs/todo.html)
