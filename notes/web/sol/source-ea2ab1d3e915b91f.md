---
type: document
title: "soc/common/tools/gpt_ini2bin.py - platform/hardware/bsp/intel - Git at Google"
resource: https://android.googlesource.com/platform/hardware/bsp/intel/+/e2ef91a5723be4c50e0bd93f82c329d262c2f366/soc/common/tools/gpt_ini2bin.py
description: Findings from the retrieved public document.
source_sha256: 4ea950058248550e66d7d683efb5a90a7b0b96f630f18c2436dd4cb37a9e39f6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The script reads a GPT partition configuration from an INI file and writes binary output to standard output. [Primary source](https://android.googlesource.com/platform/hardware/bsp/intel/+/e2ef91a5723be4c50e0bd93f82c329d262c2f366/soc/common/tools/gpt_ini2bin.py)
- The script encodes each partition label as UTF-16LE before writing it to the binary output. [Primary source](https://android.googlesource.com/platform/hardware/bsp/intel/+/e2ef91a5723be4c50e0bd93f82c329d262c2f366/soc/common/tools/gpt_ini2bin.py)
