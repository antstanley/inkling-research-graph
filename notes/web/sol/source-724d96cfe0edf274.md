---
type: document
title: "Error compile Android NDK error: 'strtof' is not a member of 'std' · Issue #219 · nlohmann/json · GitHub"
resource: https://github.com/nlohmann/json/issues/219
description: Findings from the retrieved public document.
source_sha256: 18ead5acca69f94ba805d22858882bf61431da86ad7f3febda72a3e544b097d6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- An Android NDK user reported that PR #222 resolved the ERANGE compilation error while errors involving std::strtof and std::strtoll persisted. [Primary source](https://github.com/nlohmann/json/issues/219)
- A participant's inspection of GNU libstdc++ 4.9 headers found that the std::to_string declaration was gated by C++11 and library configuration macros. [Primary source](https://github.com/nlohmann/json/issues/219)
