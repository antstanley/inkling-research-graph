---
type: document
title: "GitHub - DaveGamble/cJSON: Ultralightweight JSON parser in ANSI C · GitHub"
resource: https://github.com/DaveGamble/cJSON
description: Findings from the retrieved public document.
source_sha256: cf2029ec6b1c40857280d7c989e041fb43e2e30b2c532e68c110b97c1fe0c1d6
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- cJSON uses ANSI C89 to support a wide range of platforms and compilers. [Primary source](https://github.com/DaveGamble/cJSON)
- Adding an item to a cJSON array or object transfers ownership to the container, so deleting the container also deletes the item. [Primary source](https://github.com/DaveGamble/cJSON)

## Extracted text segment 2

- cJSON parsing allocates a tree of cJSON items, and the caller releases that tree with cJSON_Delete after use. [Primary source](https://github.com/DaveGamble/cJSON)
- cJSON can parse and print objects with duplicate member names. A case-sensitive lookup returns the first member with the requested name. [Primary source](https://github.com/DaveGamble/cJSON)
