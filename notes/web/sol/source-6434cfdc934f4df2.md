---
type: document
title: "Enabling string conversion functions in MinGW"
resource: https://tehsausage.com/mingw-to-string
description: Findings from the retrieved public document.
source_sha256: e0b874bfc2459e71e1b949c335598bdaee13aa8a29debb12b91fefb80b863021
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The patch enables C++11 string and numeric conversion functions in the std namespace for the official MinGW distribution. [Primary source](https://tehsausage.com/mingw-to-string)
- The author warns that replacing the Windows swprintf and vswprintf signatures with standard signatures can break existing programs. [Primary source](https://tehsausage.com/mingw-to-string)
