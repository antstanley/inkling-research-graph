---
type: document
title: "Boot to UEFI Mode or Legacy BIOS mode | Microsoft Learn"
resource: https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/boot-to-uefi-mode-or-legacy-bios-mode?view=windows-11
description: Findings from the retrieved public document.
source_sha256: c15fd9706b667b89be7844929248a020a36e89b8bd94aeb98f991c6dbaa27081
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- After installation, Windows automatically boots in the firmware mode used during setup. [Primary source](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/boot-to-uefi-mode-or-legacy-bios-mode?view=windows-11)
- Windows PE reports its boot mode through the PEFirmwareType registry value, where 0x1 indicates BIOS and 0x2 indicates UEFI. [Primary source](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/boot-to-uefi-mode-or-legacy-bios-mode?view=windows-11)
