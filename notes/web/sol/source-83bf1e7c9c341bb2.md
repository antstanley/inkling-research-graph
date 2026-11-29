---
type: document
title: "oss-sec: CVE-2014-9328: clamav: special crafted upack files may lead to segfault"
resource: https://seclists.org/oss-sec/2015/q1/580
description: Findings from the retrieved public document.
source_sha256: 3b18eef435343c1d8229e3adf875c6f6e8716dbacb2b84b171e7b424e50e6a93
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The advisory says ClamAV can unpack UPack-compressed Windows executables during virus scans. [Primary source](https://seclists.org/oss-sec/2015/q1/580)
- The advisory reports that an out-of-bounds access in ClamAV's UPack decompressor could cause a crash. [Primary source](https://seclists.org/oss-sec/2015/q1/580)
