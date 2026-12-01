---
type: document
title: "git.kernel.org"
resource: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3
description: Findings from the retrieved public document.
source_sha256: 07eebc819b51bdd4839fc3b14952deee9142424ba9d590a93466338eab208725
reading_scope: Full extracted publisher body
reviewed_chunks: 106
---

## Extracted text segment 1

- The updated NVMe sysfs documentation states that reading reconnect_delay returns the delay in seconds. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The updated block-layer documentation describes rules that can introduce delays, specific status codes, or both for selected sector ranges. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 2

- The block layer holds delayed I/O requests above the device driver. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- Landlock increments its access-denial counter regardless of the logging configuration. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 3

- Landlock lets a group of processes restrict ambient access rights, including filesystem and network access. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- Landlock controls capability use after the domain is enforced, regardless of how the process acquired the capability. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 4

- The ARC patch changes the 16-bit and 32-bit raw I/O write helpers to pass addresses in registers, avoiding a GCC-selected addressing mode the store instructions do not support. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The arm64 kexec patch copies the entire relocation section to preserve the kCFI type hash that can sit before the relocation routine’s entry point. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 5

- The PowerPC KVM patch keeps a kernel-private copy of the MMIO length to protect it from a time-of-check to time-of-use race. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The PowerPC KVM patch reads the saved DSISR as a 32-bit value when handling machine checks and hypervisor data-storage interrupts on POWER9. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 6

- The PowerPC KVM patch uses a kernel-private transfer length to complete MMIO loads and accepts only 1-, 2-, 4-, and 8-byte loads. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The PowerPC PASEMI patch initializes the legacy i8259 interrupt cascade, when needed, after the ISA bridge is active. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 7

- The patch makes the RISC-V Sv48 and Sv57 virtual memory options depend on both 64-bit support and an MMU. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The RISC-V context switch now clears the user-space access flag as it saves the outgoing task’s status. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 8

- On s390, the patch makes ptrace reads of gpr2 report the system call number during system call entry. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- For Intel and Zhaoxin CPUs, the patch limits machine-check memory error classification to the memory controller error pattern. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 9

- The patch preserves a block queue's active state when an earlier failed runtime resume already reactivated the queue. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- Block I/O fault injection gains a delay option that holds a request before submitting it or completing it with an error. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 10

- The Rocket driver assigns each core a hardware index based on its position among matching device tree nodes. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The IVPU driver requests runtime autosuspend after re-enabling runtime power management at reset completion. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 11

- The Rocket driver patch moves the interrupt handler’s hardware stop under the job lock to prevent it from stopping a newly submitted task. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The ACPI CPPC probe rejects non-null energy performance preference registers narrower than eight bits to enforce the full 0–255 range. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 12

- The ublk batch cleanup path removes a failed fetch and acquires the next fetch under the queue lock before freeing the failed command. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The Bluetooth UART flush pauses transmit work, then resumes it and replays any transmit wakeup recorded during the pause. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 13

- The Bluetooth VHCI release path flushes pending suspend work before unregistering and freeing the HCI device. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The LJCA GPIO driver skips events whose device-reported pin index falls outside the configured GPIO range before dispatching interrupts or updating the re-enable bitmap. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 14

- The MPSSE GPIO driver rejects USB bulk input endpoints with a maximum packet size below three bytes because each read starts with two status bytes. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The OMAP GPIO driver uses a device-managed call to acquire and prepare the debounce clock, and disables debounce if that call fails. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 15

- The AMDGPU patch tracks successful ATPX handler registration so cleanup preserves a vga_switcheroo handler registered by another driver. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- During a GPU reset, the AMDGPU vblank callback returns the hardware counter value cached by DRM when task context cannot acquire the reset lock. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 16

- The AMDGPU firmware request path adjusts the filename for alternate and preproduction signing variants and keeps the default filename unchanged. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- AMDGPU now uses a shared helper to compute page-table entry flags during initial clearing and when updating invalid, non-PRT entries. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 17

- AMDKFD tracks completed GPU fault cleanup with a per-process device flag to prevent duplicate cleanup by interrupt workers. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- AMDKFD serializes a process's shared virtual memory evictions so concurrent invalidations wait for GPU queues to stop accessing invalidated pages. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 18

- During display teardown, AMDGPU synchronously cancels the self-rescheduling HDMI FRL status poll before destroying its workqueue. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- AMDGPU preserves FreeSync timing by copying the previous plane's flip timing into a replacement plane at commit time when both planes use the same CRTC. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 19

- The AMD display driver patch selects the FreeSync v3 packet for sinks that report AMD VSDB version 3 and a maximum refresh rate above 255 Hz. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The AMD display driver patch warns about a failed HDMI vendor infoframe setup only when the sink advertises HDMI infoframe support. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 20

- An AMDGPU KUnit test expects full-range sRGB in automatic mode over DisplayPort even when the display's EDID contains an HDMI vendor-specific data block. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- An AMDGPU FreeSync KUnit test expects the v1 packet to cap the encoded refresh rate at 255 Hz for a DisplayPort sink with VSDB version 2 and a 320 Hz mode. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 21

- An AMDGPU KUnit test expects disabling the CRTC to release one vblank reference while FreeSync remains in the active variable refresh state. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The DCN42 and DCN42B clock managers initialize their display and pixel-processing clock values from the boot snapshot, multiplying by 10 to convert to kilohertz. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 22

- The AMD FreeSync patch caps refresh rates encoded in v1 and v2 packet fields at 255 Hz to prevent wraparound. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The DRM synchronization object patch sets an architecture-independent limit of 1,048,576 handles per ioctl. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 23

- The DRM patch adds a helper that waits for a previously canceled vblank timer callback to finish if it is still running. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The Intel display patch pads the command buffer with NOPs to move a GOSUB in cacheline slots 6 or 7 to the next cacheline. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 24

- The Radeon ATPX driver tracks whether it successfully registered its VGA switcheroo handler so teardown preserves a handler registered by another driver. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The VC4 fence callback queues asynchronous page-flip completion on a worker because completion can sleep. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 25

- The VC4 driver patch adds a per-CRTC ordered workqueue to complete asynchronous page flips. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The vmwgfx buffer destructor acquires the reservation lock before detaching the backing memory object. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 26

- The vmwgfx patch gives each cursor plane state its own mapping, pin, and reference for its cursor buffer. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The vmwgfx patch adds checks that reject SVGA3D commands whose declared bodies are too short for the fields their handlers read. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 27

- The vmwgfx texture-state handler rejects commands whose trailing data contains a partial state record. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- Before switching a resource’s backing buffer, vmwgfx rejects a range whose end offset overflows or exceeds the buffer size. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 28

- The vmwgfx patch builds a separate scatter-gather table for GEM export so the DRM core can free it during DMA buffer unmapping. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The vmwgfx patch releases the graphics memory manager spinlock before host logging because logging can allocate memory with GFP_KERNEL. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 29

- The vmwgfx patch preserves display unit 0’s screen target so the VM window can still accept input when the display controller is disabled during idle. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The vmwgfx patch releases buffer object reservations when command submission fails to produce a fence. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 30

- The Xe driver treats a TLB invalidation request as canceled when GuC communication is disabled because the GuC reload invalidates all TLBs before communication resumes. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The Dell SMM hardware-monitoring driver rejects maximum fan states above 255 because the BIOS accepts the fan state in a single byte. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 31

- The patch makes the ADXL313 and ADXL345 Kconfig entries select IIO buffering and its kfifo implementation. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch makes the ADXL380 driver reject a range change if the rescaled activity or inactivity threshold would exceed the hardware limit. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 32

- The Aspeed ADC driver retains a global syscon lookup by name when the device tree lacks the trim syscon phandle. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The InvenSense timestamp handler clears its interrupt timing history and sample counter when an output data rate change is pending. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 33

- The AM2315 driver decodes temperature as sign-magnitude, using bit 15 for the sign and bits 14 through 0 for the magnitude in tenths of a degree Celsius. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The ICM42600 patch moves gyroscope FIFO parsing outside the conditional that updates the gyroscope timestamp in both the FIFO parse and hardware flush paths. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 34

- The Linux IIO ACPI mount matrix parser replaces commas with spaces before reading each row as three integers. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch sets the TLV493D magnetometer scale to 0.98 gauss per least significant bit. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 35

- The SX9360 patch converts the requested sampling frequency to the nearest scan period tick, with each tick representing 8192 oscillator cycles. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The SX9500 patch updates channel user counts only when the requested event enable state differs from the current state. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 36

- The irdma driver uses the system page size for fast memory registration when the hardware supports it and splits each system page into 4 KiB hardware pages otherwise. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The irdma patch passes the protection domain explicitly to hardware memory registration, including when re-registering a user memory region after an address translation change. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 37

- The SRP target driver adds a check that rejects empty indirect descriptor tables with an invalid-argument error. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The input core now destroys force-feedback state during device unregistration, after removing the device. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 38

- The patch adds the 8BitDo M30 Wired Controller for Xbox to the xpad device table as an Xbox One controller with Share button mapping. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The BCM VK driver patch adds error cleanup that unmaps completed scatter-gather entries and the in-progress DMA range. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 39

- VMCI event unsubscription now waits for an RCU grace period before freeing the subscription, allowing in-flight event callbacks to finish before the caller frees their data. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The AMT driver passes destination parameters by value when sending membership queries, keeping the response to an unauthenticated Request stateless. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 40

- The AMT relay authenticates Membership Updates before decapsulation and validates the encapsulated IGMP or MLD message before creating or refreshing a tunnel. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The tunnel expiration worker uses the latest recorded activity to recalculate the deadline and reschedules itself if the tunnel is still active. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 41

- The AMT patch defers tunnel creation until the Membership Update passes MAC verification and the encapsulated message passes its IGMP or MLD check. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The bonding patch rejects IEEE 802.15.4 interfaces, including monitor interfaces, and 6LoWPAN interfaces as bond members. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 42

- The Broadcom bnxt driver maps the firmware error for an unavailable parent physical function to ECOMM. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The mlx5 driver closes the old XSK queues before activating their replacements because both sets of queues use the same lockless pool. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 43

- The mlx5 VXLAN reset removes user-configured UDP ports while preserving the default port. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The DWMAC1000 receive path enables delivery of frames with checksum errors only when enhanced descriptors are in use. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 44

- The VIA Rhine platform driver adds a shutdown callback that detaches the network device and closes it if it is running. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The stmmac driver invokes its DMA error handler from the MAC interrupt handler on GMAC4 cores. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 45

- The virtio network driver caps receive-side DMA synchronization at the posted buffer length before validating the device-reported packet length. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The NVMe host driver schedules namespace removals in parallel and waits for them all to finish. Each removal waits through several RCU grace periods. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 46

- The NVMe PCI driver change gives the shared SPCC and Lexar NM610 device ID both the write-zeroes disable quirk and the bogus namespace identifier quirk. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The NVMe target zeroes the error log response buffer and copies complete entries from newest to oldest within the requested transfer length. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 47

- The NVMe Fibre Channel target patch publishes a new queue only when its slot is free, preserving the existing queue and its controller reference. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The file-backed NVMe target patch treats a nonnegative completion count that differs from the requested transfer length as an I/O error. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 48

- The NVMe TCP target waits for in-capsule write data before processing the response when the command is still being received. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The SCMI pin control driver divides drive-strength values by MILLI on reads and multiplies them by MILLI on writes. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 49

- The TPS65132 patch assigns the negative output discharge control to bit 0 and the positive output discharge control to bit 1. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The MPI3MR patch checks the firmware-reported reply frame size before processing controller facts and requires at least 16 dwords, or 64 bytes. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 50

- The patch makes clearing an already empty ALUA logical unit group association return success without changing the association. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch expands the Freescale LPSPI receive and transmit FIFO watermark fields from three bits to four bits. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 51

- The Linux virtual terminal patch uses the same port spinlock for keyboard input and console responses, serializing writes to their shared TTY flip buffer. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- UFS multi-queue cleanup polls for updated command status after a successful cleanup operation for device management commands. It processes the completion queue directly so progress can continue without interrupt delivery. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 52

- The UFS patch keeps the clock-gating suspend flag and suspend hold in place after a failed runtime resume so they are retained for the next attempt. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The UFS patch handles an abort for a device management command by clearing it only in the host controller. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 53

- The ZynqMP DWC3 teardown runs while the clocks are still enabled and asserts the USB resets only when a USB3 PHY is present. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The DWC3 gadget driver keeps the pending End Transfer flag when disabling an endpoint so the endpoint is rearmed only after the command completes. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 54

- The USB mass-storage gadget patch takes a read lock on the file semaphore while flushing data during the switch from asynchronous to synchronous mode. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The USB serial gadget patch holds the TTY port reference from installation through cleanup to keep the port alive. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 55

- The xHCI handoff patch keeps the OS ownership bit set to prevent the BIOS from reclaiming the controller during later suspends. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- During hub polling, the xHCI driver records whether a device is connected and whether its link is inactive when the port is outside reset. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 56

- The Garmin USB serial driver patch checks the payload length against the receive buffer capacity before adding the packet header length. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The Edgeport driver patch checks under a spinlock whether a port open is pending and discards unsolicited open responses to protect the transmit FIFO. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 57

- The UAS detection patch uses the USB product string to distinguish ASMT135x devices from ASM1153 devices that share the zero MaxPower signature. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The UCSI initialization patch sets the connector pointer before enabling notifications so that an immediate connector change event can access the connector array. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 58

- The patch adds a UCSI quirk for HP board 8ED9 that treats a successful version read of zero as UCSI 1.0. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- During framebuffer console teardown, the release path synchronously cancels cursor blink work before freeing cursor state. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 59

- The UFX driver rounds virtual framebuffer allocations up to a page boundary to match the reported memory length. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The DS2482 driver tracks pending strong pullup requests per channel and enables the pullup during the next byte write on that channel. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 60

- The NPCM watchdog driver prepares its clock during probe so the atomic restart callback can enable an already prepared clock. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The STM32 watchdog driver adds a spinlock to serialize access to the early wakeup control register during startup and interrupt handling. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 61

- The watchdog registration code holds a module reference to keep the driver loaded while the hardware watchdog is running. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- When writeback caching is disabled, FUSE calculates the end-of-file position after a short read by adding the number of bytes read to the request offset. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 62

- When a FUSE file-range copy starts beyond the destination’s end, the patch drops cached pages in the gap before publishing the new file size. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch adds a FUSE connection flag that disables request timeouts for transports that cannot revoke requests after handing them to the server. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 63

- The virtio-fs patch zeroes the reply buffer before the server writes to it so that unwritten bytes contain zeros and cannot expose stale heap contents. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The iomap patch scans through the block containing an unaligned end of file so that dirty data in that block retains its delayed allocation reservation. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 64

- The OCFS2 patch moves the checkpoint wait queue to the superblock so it stays available through journal shutdown. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The SMB client patch maps DFS referral byte offsets from the cache character set to the mount character set by matching path components. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 65

- The SMB2 client patch marks a response as malformed and returns the error when signature verification fails. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The XFS patch flushes and invalidates the affected page cache before collapsing or inserting a file range, so a cache failure can stop the operation before the file changes. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 66

- The XFS realtime allocator falls back to a global search when the nearby search finds no space. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The TLB helper returns true to request a flush when the queue is full or a folio is close to its reference count limit. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 67

- The DRM timer stop helper cancels the CRTC's vblank timer and waits for any running callback to finish. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The KASAN slab pre-free check now accepts a flag indicating whether the free follows an RCU grace period. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 68

- The folio reference limit check reserves headroom for concurrent increments, batches, and temporary references. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The pte_table_clamped_end helper caps the exclusive end address at the boundary of the PTE table containing the start address, including when PMDs are folded. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 69

- The AMT patch records when a Membership Update last refreshed a tunnel so the garbage collection work can use that timestamp to reschedule itself. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The networking patch adds a packet drop reason for cases where accumulated receive headroom exceeds the header-offset budget. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 70

- The Landlock namespace denial trace event adds a namespace_op field to distinguish denied namespace creation from denied namespace entry. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch makes io-wq workers use the intersection of the configured affinity and the worker’s current cpuset, falling back to the cpuset when the two masks do not overlap. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 71

- The io_uring patch adds a one-time report of stuck workers when worker shutdown exceeds its warning deadline. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch adds a dedicated mutex to protect BPF state across cgroups, including program lists. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 72

- The patch moves deferred BPF program cleanup to a dedicated per-CPU workqueue to avoid slowing or blocking the system workqueue. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch makes cgroup BPF queries return ENOENT when the BPF reference count reaches zero, guarding against access to effective program arrays during teardown. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 73

- The patch adds a mutex to serialize coherent DMA pool initialization when devices sharing the pool are probed concurrently. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch rounds restricted SWIOTLB pool sizes down to a whole number of segments and rejects pools that would contain zero segments. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 74

- The fair scheduler patch restricts delayed dequeue state to tasks and adds a one-time warning if a group entity reaches the delay or clear helper. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch uses unsigned long arithmetic for sysctl conversions between milliseconds and jiffies. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 75

- The simple ring buffer uses write barriers to publish page data and timestamps before the commit field, then publish the commit field before incrementing the metadata entry count. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The simple ring buffer skips the reader-page swap when an acquire load shows that the reader page is already the tail page. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 76

- The patch matches zero-length data_loc and rel_loc fields as empty strings to prevent reads past the field boundary. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch requires kernel and tracepoint permissions for perf filters with character-pointer predicates because counting filters can reveal kernel strings. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 77

- The timerlat tracer skips starting a kernel workload thread in user-space mode, where the task reading timerlat_fd supplies the workload. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- When a terminal node has a free slot or already holds a leaf with the same index key, associative array insertion preserves the node's shape. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 78

- When all existing leaves and the incoming leaf map to the same slot in a full leaf-only node, insertion adds a shortcut over the shared key prefix and splits the leaves at its far end. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- After a leaf deletion, the associative array can collapse the remaining subtree into a single node and include ancestor branches whose surviving leaves also fit. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 79

- The associative array garbage collector copies the tree depth first without recursion. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The garbage collector compacts a copied node by folding child subtrees into it when their leaves fit in its free slots. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 80

- Associative-array garbage collection removes discarded objects and compacts the internal tree to save memory. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- Fault injection setup switches to DO_ONCE_LITE for random-state seeding because setup handlers run before slab allocation and workqueues are initialized. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 81

- The ARM64 EOR3 RAID XOR dispatcher uses the NEON routine for two operands and EOR3 routines for three through five operands. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The Maple Tree patch adds tests for RCU readers that restart after their leaf is removed, covering both an empty tree and a tree with a single entry at index zero. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 82

- The patch adds an XArray test that starts a lookup inside a multi-index entry, splits the entry, and verifies that the next lookup advances past the original entry's range. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch makes filemap splice reads return EFAULT when acquiring a folio reference fails before any bytes have been spliced. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 83

- The patch sets PG_head before the split folio becomes independent, protecting concurrent atomic flag updates from being overwritten. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- Generic KASAN records an auxiliary stack trace and marks the object as pending an RCU-delayed free when requested. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 84

- The patch adds a precise pin-count check to memfd so it can detect pinned folios without relying on a potentially racy reference-count comparison. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch records which NUMA nodes contribute to the bandwidth sum so later passes compute interleave weights using the same set of nodes. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 85

- The patch makes userfaultfd validate every virtual memory area in a write-protection range before applying changes, preventing partial updates when validation fails. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch stages new userfaultfd unmap events in a temporary list and appends them to the existing list only after the unmap succeeds. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 86

- The Bluetooth 6LoWPAN receive callback returns zero after consuming the packet buffer, preventing the caller from freeing it again. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The Bluetooth HCI connection setup initializes the connection's sysfs device before making the connection visible to RCU readers. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 87

- The Bluetooth L2CAP patch rejects enhanced credit-based channels when the peer advertises an MTU or MPS below the specified minimum. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The Bluetooth L2CAP socket patch uses the channel's connection lock to serialize credit updates with receive processing. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 88

- The BPF message push patch adjusts the scatterlist iterator so an append uses the message's last element. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The sockmap patch skips verdict and parser callback installation on TCP listeners to preserve wakeups for accept calls. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 89

- The patch uses a shared helper to free queued TCP Fast Open requests when listener startup fails or the listener stops. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch restores the default TCP read-ready and write-space callbacks when a cloned socket inherits BPF protocol operations. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 90

- The TCP patch rejects echoed timestamp samples above the round-trip time limit and caps the sample used by the RTT estimator. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- IPv6 generic receive offload uses the protocol delivery path's extension-header limit and skips aggregation when parsing stops at that limit. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 91

- The IPVS patch requires a nonzero client port when creating an outbound connection. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- IPVS waits for an RCU grace period before reusing the list links of a destination recovered from the trash. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 92

- The IPVS patch makes both connection synchronization formats capture connection flags and sequence state under the connection lock. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The IPVS patch prevents outgoing FTP data connections from being redirected to configured FTP control ports. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 93

- The patch makes the maintainer script use the catch-all THE REST section only when no other matching section supplies a mailing list selected by the current options. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch makes SCTP size the pending address deletion parameter using that address's own family, which can differ from the families of the addresses being added. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 94

- Landlock adds default-denied filesystem rights to a layer’s handled mask when the layer handles any filesystem right. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- Landlock denial logs distinguish namespace creation from namespace entry using the namespace_op field. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 95

- Landlock erratum 5 makes a layered domain allow filesystem reparenting only when every layer would allow it independently. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The Landlock patch keeps a shared namespace permission check and reports whether a denial occurred during namespace creation or entry. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 96

- The HP 250 G6 audio fixup disables the ALC282 filter during initialization, loads new coefficients, and re-enables it. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The Realtek driver matches the Lenovo Yoga Pro 7 14ASP9 by its codec subsystem ID because it shares a PCI subsystem ID with the Y780P. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 97

- The CS35L56 driver stores each ASP transmit source selection in software and uses the virtual enum's shift field to identify the channel. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The ES9039Q2M patch enables the DAC clock at component probe to prevent silent analogue output after a reset during suspend. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 98

- The WCD934x driver enables the master clock before codec initialization so register writes reach the hardware. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The patch adds SN6245 to the SoundWire device table and identifies it as register-compatible with the SN6244. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 99

- Qualcomm AudioReach now sets the sample container width to 32 bits for S24_LE in both PCM and shared-memory media format setup, preserving 24 valid bits per sample. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The Meson GX formatter patch replaces the stream mutex with a spinlock and saves and restores local interrupt state around stream start and stop. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 100

- The USB audio driver adds the always-set-rate quirk for the five-stereo Yamaha MODX M variants with MIDI 1.0 and MIDI 2.0. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The x86 tools header adds a CPU feature flag for L2 TLB sizes encoded in units of 32. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 101

- The kernel documentation specifies that GFP_KERNEL_ACCOUNT charges allocations to the active cgroup. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The perf header synchronization script increases the abbreviated commit ID length from 12 to 16 characters while preserving commit order. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 102

- The perf shell test now checks for missing debug information by running a probe in dry-run mode. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- Perf branch histograms now use each branch entry's cycle count as its weight and fall back to 1 when that count is zero. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 103

- The uprobe verifier selftests document that kernel-restored fields such as privilege state are read-only. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The DAMON sysfs memory cgroup path leak selftest defines 4 as the Kselftest skip code. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 104

- The FUSE copy_file_range selftest uses a separate source file and checks that extending the destination leaves its old end-of-file page tail zeroed. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The Landlock selftests exercise commoncap checks outside the capable hook using an unsandboxed baseline and sandbox variants that deny, allow, or leave capabilities unhandled. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 105

- The Landlock capability audit selftest expects the domain deallocation record to report one denial after a denied privileged securebits change and a successful unprivileged change. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- Landlock regression tests expect permitted file renames and exchanges to succeed in either layer order when a filesystem REFER ruleset is combined with a TCP bind or signal-scoping ruleset. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)

## Extracted text segment 106

- The wildcard bind selftest expects a dual-stack IPv6 bind to fail with EADDRINUSE when an IPv4 wildcard listener already occupies the port, even after an IPv6-only socket populates the SO_REUSEPORT bind cache. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
- The shared Maple Tree test header makes warnings fatal by calling assert after printing the warning. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/rawdiff/?id=v7.4-rc4&id2=v7.4-rc3)
