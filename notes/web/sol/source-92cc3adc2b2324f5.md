---
type: document
title: "draft-leach-uuids-guids-01"
resource: https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01.txt
description: Findings from the retrieved public document.
source_sha256: 4d9aff216462f8aeb1ce7b97788a3b55feafdd38af838df9733b32d61e4f280d
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The draft defines UUIDs, also called GUIDs, as 128-bit identifiers. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01.txt)
- The draft specifies that a UUID's variant field determines how the remaining bits are interpreted. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01.txt)

## Extracted text segment 2

- The draft requires version 3 UUID generation to produce the same identifier whenever the same name is used in the same namespace. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01.txt)
- The draft specifies a default wire encoding of 16 octets, with each UUID field written in network byte order. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01.txt)

## Extracted text segment 3

- The draft recommends using 47 cryptographically random bits and setting the multicast bit to distinguish generated UUID node identifiers from network card addresses. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01.txt)
- The draft reports that the sample UUID implementation was tested on Red Hat Linux 4.0 with GCC 2.7.2 and on Windows NT 4.0 with Visual C++ 5.0. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01.txt)

## Extracted text segment 4

- The draft's sample generates a version 3 UUID by hashing the namespace UUID and the supplied name with MD5. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01.txt)
- The draft expresses UUID timestamps in 100-nanosecond ticks counted from October 15, 1582. [Primary source](https://datatracker.ietf.org/doc/html/draft-leach-uuids-guids-01.txt)
