---
type: document
title: "Out of bounds read in OpenSSL function X509_cmp_time (CVE-2015-1789) and other minor issues | The Fuzzing Project"
resource: https://blog.fuzzing-project.org/15-Out-of-bounds-read-in-OpenSSL-function-X509_cmp_time-CVE-2015-1789-and-other-minor-issues.html
description: Findings from the retrieved public document.
source_sha256: 553db03804b595e9ef541fd0de728884fc70151ff5c5a2dfc8d9e4d2aac7eedc
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Hanno Böck's fuzzing project aimed to systematically test every way OpenSSL accepts file input. [Primary source](https://blog.fuzzing-project.org/15-Out-of-bounds-read-in-OpenSSL-function-X509_cmp_time-CVE-2015-1789-and-other-minor-issues.html)
- The report identifies CVE-2015-1789 as an out-of-bounds heap read in OpenSSL's X509_cmp_time function. [Primary source](https://blog.fuzzing-project.org/15-Out-of-bounds-read-in-OpenSSL-function-X509_cmp_time-CVE-2015-1789-and-other-minor-issues.html)
