---
type: document
title: "#771125 - mutt: CVE-2014-9116: write_one_header can call mutt_substrdup with begin > end, leading to crash - Debian Bug report logs"
resource: https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=771125
description: Findings from the retrieved public document.
source_sha256: e4c73bcd6755af67f803f428232220b711326220b14dda7a9d0673ca3546f8e4
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Debian bug report records a segmentation fault in Mutt 1.5.23-1.1 while displaying an email. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=771125)
- Debian lists three Mutt package versions that fix CVE-2014-9116, including 1.5.21-6.2+deb7u3. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=771125)

## Extracted text segment 2

- Debian's bug tracker says Mutt's header-writing code could crash when it passed a start position after the end position to mutt_substrdup. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=771125)
- Debian's bug tracker recorded Mutt version 1.5.23-2 as fixing bug 771125. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=771125)

## Extracted text segment 3

- Debian's bug closure notice identifies Mutt 1.5.21-6.2+deb7u3 as the release that fixed bug 771125. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=771125)
- The Debian changelog says the update addressed CVE-2014-0467 by correcting how Mutt duplicates a substring when writing a mail header. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=771125)
