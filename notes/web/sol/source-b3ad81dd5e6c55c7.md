---
type: document
title: "draft-leach-uuids-guids-00"
resource: https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-00
description: Findings from the retrieved public document.
source_sha256: 8b0831b035fe86cc6faf06903abc0cba672ad0b13ff715ad95c6aeba0e476ccf
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The draft defines the format for universally unique identifiers, also called globally unique identifiers. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-00)
- For each new UUID, the generator atomically reads and increments the clock adjustment, then adds the value it read to the UUID's UTC timestamp. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-00)

## Extracted text segment 2

- The draft specifies a human-readable UUID format that uses zero-padded hexadecimal fields grouped with single dashes. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-00)
- The draft defines a default 16-byte wire encoding for UUIDs, with the most significant byte of each field first. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-00)

## Extracted text segment 3

- The draft’s UUID implementation derives its initial seed from the system time and incorporates the process ID to help distinguish UUID generation across processes. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-00)
- The draft’s UUID generator advances its clock sequence and resets the timestamp adjustment when the system clock moves backward. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-00)
