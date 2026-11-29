---
type: document
title: "Full Disclosure: on Linux, 'less' can probably get you owned"
resource: https://seclists.org/fulldisclosure/2014/Nov/74
description: Findings from the retrieved public document.
source_sha256: b504bd465dcba9b8958bdecccb4618e6f973bb6765888c2dec8f1b93c938083a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The source reports that CentOS and Ubuntu shipped less configured to invoke lesspipe-style scripts through LESSOPEN. [Primary source](https://seclists.org/fulldisclosure/2014/Nov/74)
- The author advises users to unset LESSOPEN and LESSCLOSE if their Linux distribution sets them. [Primary source](https://seclists.org/fulldisclosure/2014/Nov/74)
