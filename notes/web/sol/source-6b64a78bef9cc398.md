---
type: document
title: "PuTTY vulnerability vuln-ecdsa-newkey"
resource: https://www.chiark.greenend.org.uk/~sgtatham/putty/wishlist/vuln-ecdsa-newkey.html
description: Findings from the retrieved public document.
source_sha256: abee3af1592484ae803b4dde13f850f0d79cd98a3963b04d4dd291f791514748
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- If ECDSA key conversion fails midway, PuTTY tries to clear the memory holding the partially constructed key. [Primary source](https://www.chiark.greenend.org.uk/~sgtatham/putty/wishlist/vuln-ecdsa-newkey.html)
- The PuTTY bug record credits American Fuzzy Lop with helping discover the flaw. [Primary source](https://www.chiark.greenend.org.uk/~sgtatham/putty/wishlist/vuln-ecdsa-newkey.html)
