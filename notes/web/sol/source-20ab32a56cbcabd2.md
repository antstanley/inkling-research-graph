---
type: document
title: "#775959 - lame: invalid sample rate -> segmentation fault - Debian Bug report logs"
resource: https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=775959
description: Findings from the retrieved public document.
source_sha256: 15bc563c73cf6ff93e7b75ce728648384f860e4dcb332801e7651a5920edf309
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Debian bug report says American fuzzy lop uncovered a segmentation fault during WAV encoding in LAME. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=775959)
- The Debian changelog says LAME package version 3.99.5+repack1-6 added a check for invalid input sample rates. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=775959)

## Extracted text segment 2

- The Debian changelog says the LAME update added validation for the input sample rate. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=775959)
- Fabian Greffrath reported that the patches fixed every bug that fuzzed samples had exposed and that had been reported against Debian’s LAME package by then. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=775959)
