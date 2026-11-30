---
type: document
title: "Paper: Parsing Gigabytes of JSON per Second – Branch Free"
resource: https://branchfree.org/2019/02/25/paper-parsing-gigabytes-of-json-per-second/
description: Findings from the retrieved public document.
source_sha256: d8da4c319e9163441e8a3987daf4536456ded47abdb5674992aa9ea98ef42068
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- In benchmarks on an Intel Core i7-6700, the authors reported that simdjson was about two to three times as fast as the next-best C/C++ parser they measured. [Primary source](https://branchfree.org/2019/02/25/paper-parsing-gigabytes-of-json-per-second/)
- The first stage of simdjson uses SIMD and 64-bit bitwise operations to locate structural and pseudo-structural characters in 64-byte blocks. [Primary source](https://branchfree.org/2019/02/25/paper-parsing-gigabytes-of-json-per-second/)

## Extracted text segment 2

- The authors report that their JSON parsing paper includes benchmarks. [Primary source](https://branchfree.org/2019/02/25/paper-parsing-gigabytes-of-json-per-second/)
- The author attributes much of the JSON parser’s performance loss to code that still uses branches, including index conversion and Stage 2 parsing. [Primary source](https://branchfree.org/2019/02/25/paper-parsing-gigabytes-of-json-per-second/)
