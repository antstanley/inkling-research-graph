---
type: document
title: "Advanced MessagePack capabilities - DEV Community Navigation menu Search Search Close More... Copy link Enter fullscreen mode Exit fullscreen mode Enter fullscreen mode Exit fullsc"
resource: https://dev.to/tarantool/advanced-messagepack-capabilities-4735
description: Findings from the retrieved public document.
source_sha256: b24a437bb02f0305d9fd9d5e14e3f520dd6d15d103f5b0ec686ad906699bb753
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- MessagePack defines nine basic types, including Extension. [Primary source](https://dev.to/tarantool/advanced-messagepack-capabilities-4735)
- The article notes that repeated keys can account for a substantial share of the encoded size when MessagePack serializes an array of records with the same fields. [Primary source](https://dev.to/tarantool/advanced-messagepack-capabilities-4735)

## Extracted text segment 2

- For lists with at least two records, the MessagePack StructList extension stores a shared key list once and packs each record's values in that key order. [Primary source](https://dev.to/tarantool/advanced-messagepack-capabilities-4735)
- The source reports that its example profiles occupied 5,287 bytes as a standard MessagePack array and 2,816 bytes as a StructList. [Primary source](https://dev.to/tarantool/advanced-messagepack-capabilities-4735)
