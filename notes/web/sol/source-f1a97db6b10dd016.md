---
type: document
title: "C++ library support | Android NDK | Android Developers"
resource: https://developer.android.com/ndk/guides/cpp-support
description: Findings from the retrieved public document.
source_sha256: a7e0d2ac6e2874c745283b488fa7d722ac75e01a4558947e23e3f875d57cfab8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- As of NDK r18, LLVM's libc++ is the only C++ standard library available in the Android NDK. [Primary source](https://developer.android.com/ndk/guides/cpp-support)
- Linking the static C++ runtime into multiple shared libraries duplicates runtime code and increases the application's size. [Primary source](https://developer.android.com/ndk/guides/cpp-support)
