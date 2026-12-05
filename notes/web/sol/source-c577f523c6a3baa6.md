---
type: document
title: "Gateway usage-cost fails with RangeError on 2026.11.6: cause and workaround - Troubleshooting - OpenClaw Community"
resource: https://community.openclaw.ai/t/gateway-usage-cost-fails-with-rangeerror-on-2026-11-6-cause-and-workaround/562
description: Findings from the retrieved public document.
source_sha256: 19ff9cf473978cc6a78a1bfd8e2cc40d421087fac57740cca1c45f8025c8900e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In OpenClaw 2026.11.6, usage-cost reads session archives before filtering by date, so one archive that exceeds the decompressed-size limit aborts the entire report. [Primary source](https://community.openclaw.ai/t/gateway-usage-cost-fails-with-rangeerror-on-2026-11-6-cause-and-workaround/562)
- The report's author found that 26 of 611 session archives exceeded the reader's decompressed-size limit. [Primary source](https://community.openclaw.ai/t/gateway-usage-cost-fails-with-rangeerror-on-2026-11-6-cause-and-workaround/562)
