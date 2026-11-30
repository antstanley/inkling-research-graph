---
type: document
title: "Android.mk | Android NDK | Android Developers"
resource: https://developer.android.com/ndk/guides/android_mk
description: Findings from the retrieved public document.
source_sha256: 9c5a907f26c0edef3e39559ff8102851f9f8edbb30c355d24708ed39e6e95d97
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The documentation explains the syntax of the Android.mk build file used by ndk-build. [Primary source](https://developer.android.com/ndk/guides/android_mk)
- The NDK build system parses Android.mk separately for each ABI selected by APP_ABI. [Primary source](https://developer.android.com/ndk/guides/android_mk)

## Extracted text segment 2

- LOCAL_CPP_FEATURES declares a module’s C++ feature requirements so the NDK build system can select compiler and linker flags per module. [Primary source](https://developer.android.com/ndk/guides/android_mk)
- The NDK build system applies LOCAL_C_INCLUDES paths when launching native debugging with ndk-gdb. [Primary source](https://developer.android.com/ndk/guides/android_mk)

## Extracted text segment 3

- The my-dir macro returns the directory of the most recently included makefile. [Primary source](https://developer.android.com/ndk/guides/android_mk)
- The all-subdir-makefiles function lists Android.mk files in every subdirectory beneath the current my-dir path. [Primary source](https://developer.android.com/ndk/guides/android_mk)
