---
type: document
title: "#768485 - dpkg: CVE-2014-8625: format string vulnerability - Debian Bug report logs"
resource: https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=768485
description: Findings from the retrieved public document.
source_sha256: 5bafce32c304e69a9498aff2efe1ebff17147b7f207de7a0d6af7eea11d6dd0c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Debian's bug tracker lists dpkg 1.17.22 as the release that fixed CVE-2014-8625. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=768485)
- The dpkg changelog says the fix escapes package and architecture names when generating control file parsing warnings. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=768485)

## Extracted text segment 2

- When configuring a named package, dpkg registers all pending triggers for deferred processing. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=768485)
- The dpkg changelog treats trigger cycles involving direct dependencies as ordinary trigger cycles. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=768485)
