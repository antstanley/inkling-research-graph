---
type: document
title: "Heap overflow / invalid read in Libtasn1 before 4.5 (TFPA 005/2015) | The Fuzzing Project"
resource: https://blog.fuzzing-project.org/9-Heap-overflow-invalid-read-in-Libtasn1-TFPA-0052015.html
description: Findings from the retrieved public document.
source_sha256: d2ed08b9580df12b54e96e24b597e8a3bd7cc9e3f82671cc47d16f45125f3849
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Hanno Böck reported a 99-byte heap overread in Libtasn1's DER decoder while fuzzing GnuTLS. [Primary source](https://blog.fuzzing-project.org/9-Heap-overflow-invalid-read-in-Libtasn1-TFPA-0052015.html)
- The advisory reports that Libtasn1 4.5 includes the fix for CVE-2015-3622. [Primary source](https://blog.fuzzing-project.org/9-Heap-overflow-invalid-read-in-Libtasn1-TFPA-0052015.html)
