---
type: document
title: "Miscomputations of elliptic curve scalar multiplications in Nettle | The Fuzzing Project"
resource: https://blog.fuzzing-project.org/38-Miscomputations-of-elliptic-curve-scalar-multiplications-in-Nettle.html
description: Findings from the retrieved public document.
source_sha256: 35e97c97c1458f5ffe408083986bb78c78adf9ad735f255eb2727f942ef0f9c2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Hanno Böck reports that fuzzing revealed two carry propagation bugs that caused incorrect elliptic curve scalar multiplication results in Nettle on NIST P-256 and P-384. [Primary source](https://blog.fuzzing-project.org/38-Miscomputations-of-elliptic-curve-scalar-multiplications-in-Nettle.html)
- The report states that Nettle 3.2 fixed all three carry propagation bugs, including a second P-256 bug found by Nettle developer Niels Möller. [Primary source](https://blog.fuzzing-project.org/38-Miscomputations-of-elliptic-curve-scalar-multiplications-in-Nettle.html)
