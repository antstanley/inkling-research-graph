---
type: document
title: "swap - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/swap/
description: Findings from the retrieved public document.
source_sha256: ad4374d81931c64cbf57944ddb80822cde94e0882e726d79a70b6e70813fb316
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Swapping two JSON values preserves references and iterators to their elements and invalidates the past-the-end iterator. [Primary source](https://json.nlohmann.me/api/basic_json/swap/)
- With the default base class, both overloads that swap two JSON values are guaranteed to complete without throwing. [Primary source](https://json.nlohmann.me/api/basic_json/swap/)
