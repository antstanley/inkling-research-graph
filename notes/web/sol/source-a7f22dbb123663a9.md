---
type: document
title: "Fix buffer overflow in copying PS name - fontconfig - Font customization and configuration library (mirrored from https://gitlab.freedesktop.org/fontconfig/fontconfig)"
resource: http://cgit.freedesktop.org/fontconfig/commit?id=fc7e1a9497919c88d790d9395eb01cd7d5121507
description: Findings from the retrieved public document.
source_sha256: 1836ac0be3d9887847ad9d7140482533757026f6f06d9bf47f0a021c1aaf1e26
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Fontconfig patch fixes a buffer overflow that could occur when copying a PostScript font name. [Primary source](http://cgit.freedesktop.org/fontconfig/commit?id=fc7e1a9497919c88d790d9395eb01cd7d5121507)
- The commit message credits American Fuzzy Lop with finding the buffer overflow. [Primary source](http://cgit.freedesktop.org/fontconfig/commit?id=fc7e1a9497919c88d790d9395eb01cd7d5121507)
