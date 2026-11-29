---
type: document
title: "FAQ - JSON for Modern C++"
resource: https://json.nlohmann.me/home/faq/
description: Findings from the retrieved public document.
source_sha256: 83ce85a0a5a36d124da90649e418fdb1ae38f5e84c25dd25971c8d7e5a3726cf
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The nlohmann JSON library is header-only, and its json.hpp release header includes the JSON literals. [Primary source](https://json.nlohmann.me/home/faq/)
- Multiple threads can safely read the same basic_json value concurrently. Access to that value requires external synchronization when a thread writes to it concurrently. [Primary source](https://json.nlohmann.me/home/faq/)

## Extracted text segment 2

- The companion project json-schema-validator adds draft 7 JSON Schema validation to the library. [Primary source](https://json.nlohmann.me/home/faq/)
- Destroying a JSON value releases all memory it owns to the allocator, which may retain that memory. [Primary source](https://json.nlohmann.me/home/faq/)
