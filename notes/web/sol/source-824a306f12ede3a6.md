---
type: document
title: "oss-security - exiv2: multiple memory safety issues"
resource: https://www.openwall.com/lists/oss-security/2017/06/30/1
description: Findings from the retrieved public document.
source_sha256: 8ec5a7c19a823fcdec932b54575c56a7d19f7227955e20384d1ed41fc3c6b2d6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Hanno Böck reported three memory safety issues in Exiv2, an image metadata parsing library. [Primary source](https://www.openwall.com/lists/oss-security/2017/06/30/1)
- The report documents a one-byte out-of-bounds write in Exiv2’s TIFF parser. [Primary source](https://www.openwall.com/lists/oss-security/2017/06/30/1)
