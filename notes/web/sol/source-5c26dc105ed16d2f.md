---
type: document
title: "cd.textfiles.com"
resource: http://cd.textfiles.com/megademo2/INFO/OS2_HPFS.TXT
description: Findings from the retrieved public document.
source_sha256: 8f2b485601cd3eb7ee04cd2d3f844873f759e584e748fa153d42ce9089c8d645
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- HPFS uses a separate free-space bitmap for each disk band, with one bit per sector. [Primary source](http://cd.textfiles.com/megademo2/INFO/OS2_HPFS.TXT)
- HPFS anchors each file and directory in an Fnode that occupies one sector. [Primary source](http://cd.textfiles.com/megademo2/INFO/OS2_HPFS.TXT)

## Extracted text segment 2

- HPFS allocates each 2 KB directory block across four consecutive disk sectors. [Primary source](http://cd.textfiles.com/megademo2/INFO/OS2_HPFS.TXT)
- HPFS stores small extended attributes directly in the Fnode and stores larger sets of attributes in sector runs outside it. [Primary source](http://cd.textfiles.com/megademo2/INFO/OS2_HPFS.TXT)

## Extracted text segment 3

- When HPFS detects a write error, it writes the data to a reserved replacement block and records the substitution in the hotfix map. [Primary source](http://cd.textfiles.com/megademo2/INFO/OS2_HPFS.TXT)
- The article describes a prerelease version of HPFS that was still being modified and tuned. [Primary source](http://cd.textfiles.com/megademo2/INFO/OS2_HPFS.TXT)
