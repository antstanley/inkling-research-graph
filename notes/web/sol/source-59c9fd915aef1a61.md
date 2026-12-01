---
type: document
title: "Kconfig « x86 « arch - kernel/git/stable/linux.git - Linux kernel stable tree"
resource: https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1
description: Findings from the retrieved public document.
source_sha256: 04068322d35ea03f4e814ccc5e3e630f544723a0f6914b2954d25f5e7823eb4a
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- The Linux kernel stable tree lists separate rolling branches for long-term support and stable releases. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)
- The stable tree places the x86 Kconfig file in the architecture-specific x86 directory. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)

## Extracted text segment 2

- The x86 kernel configuration uses the 64BIT option to select between 32-bit i386 and 64-bit x86-64 builds. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)
- The x86 DMA memory allocation option lets devices with fewer than 32 address bits allocate memory in the first 16 MB of address space. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)

## Extracted text segment 3

- The Linux NUMAQ configuration changes processor startup and uses Clustered Logical APIC addressing. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)
- Linux KVM guest support includes a paravirtualized clock that lets the host supply time-of-day and system-time information to the guest. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)

## Extracted text segment 4

- The Linux kernel configuration describes an early microcode loader that reads CPU updates from the beginning of the initial RAM disk. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)
- With NUMA support enabled, the kernel tries to allocate memory from the local memory controller of the CPU that will use it. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)

## Extracted text segment 5

- The x86 kernel configuration describes a diagnostic that periodically checks low memory for corruption suspected to originate in the BIOS. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)
- A relocatable kernel image retains relocation information so it can load at a different physical address, allowing a crash recovery kernel to run separately from the primary kernel. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)

## Extracted text segment 6

- The kernel normally appends boot loader arguments to its built-in command line. CONFIG_CMDLINE_OVERRIDE makes it use only the built-in arguments. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)
- The default PCI access mode on 32-bit x86 tries MMCONFIG first, then direct access, and finally falls back to the BIOS. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)

## Extracted text segment 7

- The OLPC XO-1 real-time clock can be programmed to wake the laptop. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)
- On x86-64, the x32 ABI gives processes access to 64-bit registers while using 32-bit pointers to reduce memory use. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/arch/x86/Kconfig?id=refs%2Ftags%2Fv3.11.1)
