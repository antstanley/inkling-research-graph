---
type: document
title: "oss-sec: Multiple memory access issues in gstreamer"
resource: https://seclists.org/oss-sec/2017/q1/258
description: Findings from the retrieved public document.
source_sha256: 6c7addd2b20f7273378c596f729e42d3106bef85cec763c91b9c2bdbe0b819b6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The GStreamer 1.10.3 release notes report fixes for crashes, assertions, deadlocks and memory leaks on fuzzed inputs and in other situations. [Primary source](https://seclists.org/oss-sec/2017/q1/258)
- Böck reports that two invalid memory read issues in the ASF and MPEG demuxers remained outside the GStreamer 1.10.3 release. [Primary source](https://seclists.org/oss-sec/2017/q1/258)
