---
type: document
title: "at - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/at/
description: Findings from the retrieved public document.
source_sha256: fa686fb9af2b18bb78b968216685f84c6bfce66acd6edd0826eee5a7bacdf29d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The JSON at() method checks array bounds and returns a reference to the element at the requested index. [Primary source](https://json.nlohmann.me/api/basic_json/at/)
- If at() throws an exception, the original JSON value remains unchanged. [Primary source](https://json.nlohmann.me/api/basic_json/at/)

## Extracted text segment 2

- The documentation describes checked JSON element access as performing range checks. [Primary source](https://json.nlohmann.me/api/basic_json/at/)
- The example shows that nlohmann JSON's at() method throws an out-of-range exception when a JSON Pointer refers to a missing object key. [Primary source](https://json.nlohmann.me/api/basic_json/at/)
