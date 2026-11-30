---
type: document
title: "Apache Avro™ 1.8.0 Specification"
resource: https://avro.apache.org/docs/1.8.0/spec.html
description: Findings from the retrieved public document.
source_sha256: dca094b9a1dcf13b4ec4d89c3ee29f0932ec0c2d58eed0d135900a0c5179e67a
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The Apache Avro specification requires Avro implementations to follow its rules. [Primary source](https://avro.apache.org/docs/1.8.0/spec.html)
- Avro encodes the field values of a binary record in the order declared by its schema. [Primary source](https://avro.apache.org/docs/1.8.0/spec.html)

## Extracted text segment 2

- Avro encodes maps in blocks, allowing a writer to start emitting entries before the total number of entries is known. [Primary source](https://avro.apache.org/docs/1.8.0/spec.html)
- Avro uses synchronization markers between object container file blocks so files can be split for MapReduce processing. [Primary source](https://avro.apache.org/docs/1.8.0/spec.html)

## Extracted text segment 3

- The Avro RPC handshake ensures that the client and server have each other's protocol definitions so they can decode responses and requests, respectively. [Primary source](https://avro.apache.org/docs/1.8.0/spec.html)
- Avro's Parsing Canonical Form normalizes schema JSON and removes attributes such as documentation that readers do not need to parse the data. [Primary source](https://avro.apache.org/docs/1.8.0/spec.html)

## Extracted text segment 4

- Avro serializes each logical type using the encoding of its underlying Avro type. [Primary source](https://avro.apache.org/docs/1.8.0/spec.html)
- Avro stores durations as three little-endian unsigned integers for months, days, and milliseconds, in that order. [Primary source](https://avro.apache.org/docs/1.8.0/spec.html)
