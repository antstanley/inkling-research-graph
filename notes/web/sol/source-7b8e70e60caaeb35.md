---
type: document
title: "draft-leach-uuids-guids-01"
resource: https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01
description: Findings from the retrieved public document.
source_sha256: 113f495ecae326af9e8bd70a706db24e7425daacc39c9cb19689b92f35e01afc
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The 1998 draft defines UUIDs, also called GUIDs, as 128-bit identifiers. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01)
- The draft says the UUID variant field determines how the remaining bits are interpreted. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01)
- The draft says UUIDs can identify long-lived objects across a network. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01)

## Extracted text segment 2

- The draft’s time-based UUID algorithm uses the current timestamp, clock sequence, and node ID. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01)
- Version 3 UUIDs identify names within namespaces. The same name in the same namespace yields the same UUID across runs. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01)
- The draft’s default wire encoding represents a UUID as 16 octets and encodes each field in network byte order. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01)

## Extracted text segment 3

- For systems without an IEEE 802 address, the draft proposes a UUID node ID with 47 cryptographically random bits and the multicast bit set. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01)
- The draft describes a fallback that hashes a buffer of system-specific randomness inputs and uses six bytes of the digest with the multicast bit set. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01)
- The draft warns that UUIDs may be guessable, making them unsuitable as access capabilities. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01)

## Extracted text segment 4

- The draft’s sample creates version 3 UUIDs by hashing the namespace identifier and name with MD5. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01)
- The sample timestamp routine adds a per-tick UUID count to the clock reading. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01)
- The draft’s UUID comparator orders identifiers lexically by field and returns zero when they are equal. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01)
