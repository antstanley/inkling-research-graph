---
type: document
title: "NetBSD Problem Report #6594: the default \"nobody\" credentials (32767:9999) do not match mountd's default (-2:-2)"
resource: http://gnats.netbsd.org/6594
description: Findings from the retrieved public document.
source_sha256: 6bd684c849f0ab21111090cc408aff1ade1b81bde792f2d17864156302e56b76
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The NetBSD report documents a mismatch between the default NFS identity for remote root access and the system's nobody account. [Primary source](http://gnats.netbsd.org/6594)
- The discussion identifies sharing files across NFS as a case where consistent nobody user IDs matter for file ownership. [Primary source](http://gnats.netbsd.org/6594)

## Extracted text segment 2

- Greg A. Woods said the mountd code under discussion runs only at startup and on receipt of SIGHUP, when the daemon reads /etc/exports. [Primary source](http://gnats.netbsd.org/6594)
- The proposed NetBSD exports documentation says mapall applies to every client user ID, including the remote superuser. [Primary source](http://gnats.netbsd.org/6594)

## Extracted text segment 3

- The discussion describes NFS anonymous mapping as a way to give remote superusers a low-privilege local identity. [Primary source](http://gnats.netbsd.org/6594)
- The proposed mountd patch looks for a local account named nfsanon before using fallback user and group IDs. [Primary source](http://gnats.netbsd.org/6594)

## Extracted text segment 4

- The discussion explains that the default NFS anonymous identity is chosen to reduce the chance of granting remote clients a local user's privileges. [Primary source](http://gnats.netbsd.org/6594)
- The NetBSD commit log records an improvement to a mountd error message that was reported in PR 6594. [Primary source](http://gnats.netbsd.org/6594)
