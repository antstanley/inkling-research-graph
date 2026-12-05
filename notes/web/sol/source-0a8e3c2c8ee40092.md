---
type: document
title: "System usernames - doc - snapcraft.io"
resource: https://forum.snapcraft.io/t/system-usernames/13386
description: Findings from the retrieved public document.
source_sha256: bcf4577d8297318ea2fb52aaa5670ddfd59b6c4f966b924e33f638267d23c53d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Snap AppArmor template applies owner-qualified write and link permissions to the revision-specific and shared home directories. [Primary source](https://forum.snapcraft.io/t/system-usernames/13386)
- The Snap AppArmor template uses a bind mount for the writable system area in parallel installs. [Primary source](https://forum.snapcraft.io/t/system-usernames/13386)
