---
type: document
title: "json.hpp:5746:32: error: 'to_string' is not a member of 'std' · Issue #136 · nlohmann/json · GitHub"
resource: https://github.com/nlohmann/json/issues/136
description: Findings from the retrieved public document.
source_sha256: 7ad40a8d96683d3858d86d73963a945ba2d9e33230e4d93a999f214f3d641b39
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Android compatibility patch supplies replacements for std::to_string and std::strtold for builds using Android NDK r10e. [Primary source](https://github.com/nlohmann/json/issues/136)
- The patch author reported that unit tests passed on an Android emulator with the compatibility changes. [Primary source](https://github.com/nlohmann/json/issues/136)
