---
type: document
title: "Bug 756263 – Buffer overead with XML parser in xmlNextChar, causes segfault when compiled with ASAN"
resource: https://bugzilla.gnome.org/show_bug.cgi?id=756263
description: Findings from the retrieved public document.
source_sha256: 08daf5fdbaf9d6fb65e845a635aafd5ef13349deb74d1aedaa7f2000c614e738
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- GNOME Bugzilla records the libxml2 XML parser buffer overread as resolved and fixed. [Primary source](https://bugzilla.gnome.org/show_bug.cgi?id=756263)
- The bug report attributes the AddressSanitizer crash to a read beyond the parser buffer into global memory. [Primary source](https://bugzilla.gnome.org/show_bug.cgi?id=756263)

## Extracted text segment 2

- Hugh Davenport reported that xmllint segfaulted only in the AddressSanitizer build in this case, and identified the issue as a buffer overread. [Primary source](https://bugzilla.gnome.org/show_bug.cgi?id=756263)
- Alexander Pyhalov reported 16 test errors on patched libxml2 2.9.2 and 15 on libxml2 2.9.3. [Primary source](https://bugzilla.gnome.org/show_bug.cgi?id=756263)
