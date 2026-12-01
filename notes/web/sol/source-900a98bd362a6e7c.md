---
type: document
title: "ext4: Fix handling of extended tv_sec - kernel/git/stable/linux.git - Linux kernel stable tree"
resource: https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/commit?id=a4dad1ae24f850410c4e60f22823cba1289b8d52
description: Findings from the retrieved public document.
source_sha256: f9db94bb1e756838993d57dc54e50254c7efdaffe38c2e372c5bad1355b676c3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The ext4 patch fixes a decoding bug that made some extended timestamps negative when the low 32 bits were interpreted as a signed value. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/commit?id=a4dad1ae24f850410c4e60f22823cba1289b8d52)
- The patch preserves pre-1970 dates written with legacy epoch bits 1,1 on kernels earlier than 4.20. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/commit?id=a4dad1ae24f850410c4e60f22823cba1289b8d52)
