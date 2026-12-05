---
type: document
title: "MIME Sniffing Standard"
resource: https://mimesniff.spec.whatwg.org/
description: Findings from the retrieved public document.
source_sha256: 39dade0e50e7c8c72f0a35feb721eca88aec3ec9c1633618727ee577f1c0ff5c
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Browsers have historically inspected HTTP response bodies alongside the Content-Type header to determine the effective MIME type. [Primary source](https://mimesniff.spec.whatwg.org/)
- The specification’s MIME sniffing algorithm balances browser compatibility with the security constraints of existing web content. [Primary source](https://mimesniff.spec.whatwg.org/)

## Extracted text segment 2

- For a resource retrieved over HTTP, the user agent takes the supplied MIME type from the last Content-Type header when one is present. [Primary source](https://mimesniff.spec.whatwg.org/)
- A pattern mask determines which bytes matter when comparing a resource header with a MIME type signature. [Primary source](https://mimesniff.spec.whatwg.org/)

## Extracted text segment 3

- The font sniffing rules use the resource header to match font signatures and determine the MIME type. [Primary source](https://mimesniff.spec.whatwg.org/)
- Context-specific MIME sniffing identifies types relevant to the context in which the resource is used. [Primary source](https://mimesniff.spec.whatwg.org/)

## Extracted text segment 4

- The standard identifies Gordon P. Hemsley as its author. [Primary source](https://mimesniff.spec.whatwg.org/)
- Portions of the standard incorporated into source code are licensed under the BSD 3-Clause License. [Primary source](https://mimesniff.spec.whatwg.org/)
