---
type: document
title: "oss-sec: CVE-2015-2170: clamav: crash on crafted upx packed file"
resource: https://seclists.org/oss-sec/2015/q2/343
description: Findings from the retrieved public document.
source_sha256: 3ce8027df013db15028440ddf71f5ecd19b122676ccfa544548e2cb21c8396e8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- ClamAV can unpack UPX-compressed executables while scanning them for viruses. [Primary source](https://seclists.org/oss-sec/2015/q2/343)
- The advisory reports that ClamAV 0.98.7 fixed missing overflow detection in two unpacking range checks. [Primary source](https://seclists.org/oss-sec/2015/q2/343)
