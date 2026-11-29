---
type: document
title: "operator!= - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/operator_ne/
description: Findings from the retrieved public document.
source_sha256: 84cd78288615c3b365f2cb71b736713069ddee6d86e9e9c03204824f3af5aa39
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- When comparing a JSON value with a scalar for inequality, the library converts the scalar to JSON before comparing the two values. [Primary source](https://json.nlohmann.me/api/basic_json/operator_ne/)
- In C++20, the compiler rewrites JSON inequality as the logical negation of an equality comparison. [Primary source](https://json.nlohmann.me/api/basic_json/operator_ne/)
