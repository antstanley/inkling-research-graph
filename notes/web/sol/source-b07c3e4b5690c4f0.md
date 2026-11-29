---
type: document
title: "operator< - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/operator_lt/
description: Findings from the retrieved public document.
source_sha256: f5261f4b1936382294844edef382b3b49f52a33ea921b2ed12e3ce9e0e788081
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The JSON less-than operator compares integers and floating-point numbers by their exact values, preserving differences that conversion to floating-point could erase. [Primary source](https://json.nlohmann.me/api/basic_json/operator_lt/)
- Starting with C++20, comparing two JSON arrays or objects yields an unordered result if the comparison reaches NaN paired with a number or another NaN before any other difference. [Primary source](https://json.nlohmann.me/api/basic_json/operator_lt/)
