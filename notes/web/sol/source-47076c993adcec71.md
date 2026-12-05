---
type: document
title: "tarfile — Read and write tar archive files — Python 3.15.2 documentation"
resource: https://docs.python.org/3/library/tarfile.html
description: Findings from the retrieved public document.
source_sha256: ec7dc9bccd17cee54e2857228f97e5635c481f0fc31c2ade37bf8ecbe044457a
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Python 3.8 made the POSIX.1-2001 pax format the default for newly created tar archives. [Primary source](https://docs.python.org/3/library/tarfile.html)
- A tar archive stores each member as a header block followed by its data blocks. [Primary source](https://docs.python.org/3/library/tarfile.html)

## Extracted text segment 2

- TarFile.getmember returns the last occurrence when an archive contains multiple members with the same name. [Primary source](https://docs.python.org/3/library/tarfile.html)
- Starting in Python 3.14, TarFile uses the data extraction filter by default to block links targeting absolute paths or locations outside the extraction destination. [Primary source](https://docs.python.org/3/library/tarfile.html)

## Extracted text segment 3

- Python's tarfile extraction filters limit archive features to reduce security risks during extraction. [Primary source](https://docs.python.org/3/library/tarfile.html)
- The tarfile documentation recommends external limits on disk, memory, and CPU usage when extracting untrusted archives. [Primary source](https://docs.python.org/3/library/tarfile.html)

## Extracted text segment 4

- Python’s tarfile documentation identifies POSIX.1-2001 pax as the default format for new archives. [Primary source](https://docs.python.org/3/library/tarfile.html)
- The pax format stores non-ASCII archive metadata in UTF-8 to make it portable across systems. [Primary source](https://docs.python.org/3/library/tarfile.html)
