---
type: document
title: "DataInput (Java Platform SE 7 )"
resource: https://docs.oracle.com/javase/7/docs/api/java/io/DataInput.html
description: Findings from the retrieved public document.
source_sha256: 3423945d1313770e8cbcffb16c8e3cf2431b3f75230da5f23ad75f9f285c85ca
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Java's DataInput interface reconstructs values of Java primitive types from bytes read from a binary stream. [Primary source](https://docs.oracle.com/javase/7/docs/api/java/io/DataInput.html)
- The modified UTF-8 format used by DataInput and DataOutput represents supplementary Unicode characters as surrogate pairs. [Primary source](https://docs.oracle.com/javase/7/docs/api/java/io/DataInput.html)

## Extracted text segment 2

- Java's readUTF method uses a two-byte unsigned length field to determine how many encoded bytes to read. [Primary source](https://docs.oracle.com/javase/7/docs/api/java/io/DataInput.html)
- Java's readUTF method throws EOFException if the input ends before it finishes reading the required bytes. [Primary source](https://docs.oracle.com/javase/7/docs/api/java/io/DataInput.html)
