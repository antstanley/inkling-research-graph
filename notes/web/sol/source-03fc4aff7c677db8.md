---
type: document
title: "Configure CMake | Android Studio | Android Developers"
resource: https://developer.android.com/studio/projects/configure-cmake
description: Findings from the retrieved public document.
source_sha256: 9e6bc2403703d9447e188465ffc01cee87da82612cb5a9d719e6ea96ece83384
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Android projects can register a CMake project as a Gradle build dependency so Gradle builds the native library and packages it in the app’s APK. [Primary source](https://developer.android.com/studio/projects/configure-cmake)
- A top-level CMake build script can use add_subdirectory() to add another CMake project as a build dependency and then link against its output. [Primary source](https://developer.android.com/studio/projects/configure-cmake)
