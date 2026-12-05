---
type: document
title: "Writing endian-independent code in C IBM Logo Launch Launch Launch"
resource: https://developer.ibm.com/articles/au-endianc/
description: Findings from the retrieved public document.
source_sha256: 6bb959edd1f7baf06ac491d8f8bf4e218c73d41f50b458d37adecdc4a02edae0
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The article explains how to detect a platform's endianness at run time by inspecting the first byte of an integer whose value is one. [Primary source](https://developer.ibm.com/articles/au-endianc/)
- TCP/IP uses big-endian byte order for 16-bit and 32-bit header fields, sending the most significant byte first. [Primary source](https://developer.ibm.com/articles/au-endianc/)

## Extracted text segment 2

- The article aims to keep file byte order consistent across machines by detecting the host's endianness at runtime. [Primary source](https://developer.ibm.com/articles/au-endianc/)
- The article's examples reverse two bytes for a short and four bytes for an int on little-endian processors. [Primary source](https://developer.ibm.com/articles/au-endianc/)
