---
type: document
title: "cdn.kernel.org"
resource: https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119
description: Findings from the retrieved public document.
source_sha256: 7a2554462fc6b1372668a58540cd44408c0a483903925197176a4f305fc3767c
reading_scope: Full extracted publisher body
reviewed_chunks: 169
---

## Extracted text segment 1

- The NTFS3 patch makes the filesystem label ioctl return -EROFS on read-only mounts. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The i.MX DSP remoteproc patch limits carveout memory resets to the offline state to preserve software state needed for resume. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 2

- The cgroup selftests now print the test plan after setup checks, allowing an unavailable cgroup v2 mount to be reported as a skip for the entire run. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The libbpf fix checks that the BTF.ext core_relo header exists before reading its fields, addressing a potential buffer overread reported by OSS Fuzz. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 3

- PCI sysfs now validates the firmware instance number independently, so acpi_index can return a valid number even when the optional device name is malformed. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The kernfs commit reports identical object code before and after the group ID read change with GCC 12 on Alpha and GCC 14 on x86-64, including x86-64 builds with and without KCSAN. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 4

- The Linux OOM killer patch uses exact resident memory totals for task selection and console dumps on large many-core systems. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The DAMON reclaim patch stages monitoring settings and the reclaim scheme in a separate context before committing them, preserving internal state such as the quota already charged. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 5

- The patch report says 154 of 22,698 tee() calls returned zero before the fix and zero of 34,429 calls did so afterward in its x86-64 QEMU test. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The TUN fix checks IFF_UP in the batched receive path and drops packets when the device is administratively down. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 6

- The eth_type_trans_careful() helper tries to pull the Ethernet header before parsing and returns a drop reason if that fails. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The BPF selftest uses a dedicated traffic-control program to exercise bpf_skb_adjust_room() with Ethernet-header-sized inputs marked as IPv4 or IPv6. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 7

- The bnxt copybreak fix transfers XDP fragment descriptors to the new socket buffer so the network stack can release the fragments. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- AppArmor registers the SCTP-specific hook to enforce connect permission when an SCTP association is created. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 8

- The patch description reports that AddressSanitizer detected a heap buffer overflow in both IPv4 and IPv6 raw UDP timestamp self-tests. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The blk-iocost patch publishes the cache generation and both weights in one atomic write so readers get a consistent snapshot. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 9

- The Mac partition parser patch uses 64-bit arithmetic to prevent sector counts from wrapping and causing partitions to overlap. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The s35390a real-time clock driver now reads the chip's hour mode on each access to prevent time corruption after a reset in 12-hour mode. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 10

- The s35390a patch replaces a driver structure member with a local variable. The commit describes a runtime memory saving of a few bytes. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ice driver patch keeps E822 transmit timestamps disabled until the driver verifies that transmit offset calibration succeeded. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 11

- The ice driver patch sets the transmit timestamp index's in_use bit after initializing the index and uses a memory barrier to preserve that ordering. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The bcmgenet patch preserves the transmit coalescing setting per ring and reapplies it when the ring is rebuilt. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 12

- The patch notes report that on 32-bit systems, each CPU's contribution to the root cgroup's I/O byte count wraps every 4 GB. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The NVMe RDMA target patch flushes its workqueue during module exit so pending queue cleanup can finish before the module is unloaded. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 13

- The NVMe target patch widens the discard length before converting it to sectors, preventing large discard ranges from being truncated on 4 KiB namespaces. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The kernel debugger patch gives both the I/O and main modules a shared 256-byte buffer size definition so prompt formatting uses the full buffer capacity. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 14

- The mlx4 patch creates Ethernet and InfiniBand auxiliary devices for every mlx4 device and lets each driver determine during probe whether it can use the device. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The mv88e6xxx patch uses unshifted port numbers for statistics snapshots across the 6351 family. The source reports that pings on an EA4500 with an 88E6171 updated only the hardware counters for the port used. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 15

- The AMDGPU patch re-enables GFXOFF for compute on GFX12. The commit reports that idle power on gfx1200 fell from about 9–10 W to about 8 W with two resident KFD queues. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The perf mmap patch preserves the consumed cursor in forward mode so the next drain can read records that were left pending. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 16

- The ALSA USB audio patch explicitly sets the Microbook II data interval to address playback issues. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ALSA pcmtest patch makes the module return ENODEV at initialization when the enable parameter is false, preventing sound card creation. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 17

- The stmmac patch report records a single-stream TCP receive throughput increase from 326 to 378 Mbit/s on a Siflower SF19A2890 after the checksum offload fix. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The lmk04832 clock driver patch makes the probe function propagate errors from the optional reset GPIO lookup. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 18

- The WSA883x driver configures the speaker voltage and current sensing port for two channels so it can transfer both readings. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The thermal power-limit trace event uses nr_cpumask_bits to size and copy its CPU bitmap, preserving entries for higher CPU IDs when IDs are sparse. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 19

- The Ceph messenger patch rejects invalid connection sequence numbers in READY and SEQ replies with a protocol error before changing connection state. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Ceph writeback patch increments the writeback counter only after the folio enters the page array, preventing failed bounce page allocations from inflating the count. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 20

- The Ceph patch tracks dirty folios and makes unmount wait while any remain. The patch report records a passing generic/421 test. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ALSA pcmtest patch validates fill_mode through a parameter callback, rejecting unsupported values at module load and on later parameter writes. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 21

- The cgroup shrinker script now sums object counts across all NUMA nodes and uses the totals for display and sorting. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ALSA sequencer patch adds an atomic flag to the system notification helper in preparation for UMP endpoint and function block notifications. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 22

- The patch notes report that both GDB fixes were tested with standalone GCC-built fixtures that reproduce kernel structure layouts. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The patch series supplies GDB with BPF symbol names, sizes, and line numbers for debugging through QEMU's gdbstub. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 23

- The mlx5e IPsec fix skips neighbors whose address family differs from that of the offloaded security association. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The tcp_mmap selftest removes the unused keepflag variable and its associated -k command-line option. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 24

- The Sparx5 FDMA transmit fix advances the descriptor index only after adding the descriptor to the chain. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ALSA AICA fix advances the destination offset by one 32-bit word per write so the reset clears all 2 MiB of sound RAM with aligned writes. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 25

- The haltpoll patch defines the guest_halt_poll_ns tracepoint only when CONFIG_CPU_IDLE_GOV_HALTPOLL is enabled, avoiding the memory cost of an unused tracepoint. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The AMD Raven audio patch fixes a memory leak on each open and close cycle by freeing the per-substream allocation in acp3x_dma_close(). [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 26

- The wm8994 driver fix enables the newly selected master clock before switching a running audio interface to it, then releases the previous clock. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ionic driver fix releases the port information DMA buffer if device probing fails after port setup, using the same reset routine as device removal. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 27

- The Qualcomm CPUCP mailbox patch changes the interrupt handler to read the full 64-bit register with readq() so the client receives the expected value. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The patch description states that Nord supports 16 CPUCP mailbox IPC channels and that the driver now sizes its channel array from hardware-specific configuration. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 28

- The ALSA ni_capture fix accounts for sample size so the test checks every captured byte in each channel. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Samsung Midas audio driver patch reuses the last configured FLL1 rate when idle and defaults to 12.288 MHz before the first stream. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 29

- The ALSA pcmtest patch stores transfer results as signed frame counts and checks that each transfer completes the full request. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The skbuff patch preserves the allocation CPU during header copies. In its software IPsec benchmark, the source reports that the queued_spin_lock_slowpath profile share fell from 16.09% to 6.84%. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 30

- The ksmbd fix keeps a durable handle’s original open-file reservation through disconnects and reconnects and releases it at final close. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ksmbd interface query checks IPv4 and IPv6 independently and adds an entry for each family only when it finds a usable address. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 31

- The ksmbd patch reports a fallback link speed of 1 Gbps when the query fails or returns zero or SPEED_UNKNOWN. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The stmmac patch gives each transmit queue its own DMA threshold, so an underflow raises only the threshold of the affected queue. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 32

- The source reports that the Marvell PHY patch kept Wake-on-LAN enabled through three link down/up cycles on a Helios4 board. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The GPD Pocket fan driver patch cancels and drains the fan worker before releasing either GPIO. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 33

- The patch report records CRC errors in all 11 frames observed at 1000 Mbit/s after closing and reopening the interface on a BeagleV Ahead with an RTL8211F-VD PHY. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The bcmasp patch removes obsolete counter fields to realign the driver's statistics with the order expected by ethtool. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 34

- The Realtek RTL8211F driver disables PHY-mode Energy Efficient Ethernet so the MAC receive path can detect the link transition to Low Power Idle. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Realtek PHY driver moved into its own subdirectory to prepare for a separate hardware monitoring source file. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 35

- The CS42L56 patch removes the ADC Mute Switch because it changed ADC polarity. The DAI mute callback already handles muting. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The QCA8337 patch report says a prototype restored traffic on a Redmi AX5400 by reading the resolved link speed from the PHY. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 36

- The IPE enforcement audit fix removes an unused buffer that emitted an extra empty AUDIT_MAC_STATUS record. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The BFQ fix initializes the active list for every actuator, including those beyond the first two. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 37

- The ALSA PCM fix removes generic channel-map controls and waits for active readers before freeing their substreams during cleanup. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The source reports that using the 12-bit VLAN ID as the flowtable lookup key increased download throughput from 377 to 936 Mbps on an RTL9617C ONU. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 38

- The octeontx2-af fix updates the CQ and SQ enable bitmaps using each queue type’s own context. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ALSA OSS fix holds module references until final object cleanup, keeping proc entries and mixer adapters valid while they are in use. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 39

- The TLV320AIC32x4 patch gives the I2C and SPI drivers separate static const register-map configurations. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The STA350 limiter's attack and release thresholds each occupy four bits of the same register, giving each a maximum value of 15. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 40

- The BPF patch lets traffic control programs use non-linear socket buffers in BPF_PROG_TEST_RUN. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Qualcomm battery driver patch uses the power-online bit and reported capacity to recognize a full SC8280XP battery while external power is connected. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 41

- The BTF display fix caps nested structure and array rendering at 32 levels to prevent kernel stack overflow. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The End.DT6 fix uses seg6_get_srh() to pull and validate the inner IPv6 Segment Routing Header after decapsulation. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 42

- The BPF perf-event fix protects probe lookup with event_mutex and returns a copy of the probe name that the caller must free. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The patch reports that USB_ADAP_TYPE distinguished a PC port, a USB-C dock, and a PPS charger on the tested Lenovo tablet, while USB_TYPE reported SDP for all three. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 43

- The GRE patch preserves UDP tunnel segmentation flags when completing receive offload for GRE traffic carried over FOU or GUE. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The CALIPSO patch updates the IPv6 payload length after removing the option. The patch report records zero of five forwarded UDP datagrams received before the fix and all five received afterward. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 44

- The bpf_send_signal_task kernel function can send signals to other threads and processes. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- ARC kernel builds with BTF enabled link a copy of libgcc with its debug information stripped. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 45

- The blk-iocost patch counts zone append completions as writes in the latency statistics so the rate feedback loop can respond to device saturation caused by zone appends. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The blk-iocost charging patch reports that a cgroup with a 1% weight issued 16,000 zone appends at zero cost on a zoned null_blk device. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 46

- In a TCP-over-VXLAN test, the bnx2x patch report recorded invalid outer IP lengths in 50 of 200 captured packets with the original driver and zero with the fix. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The BPF cgroup statistics selftest now sets up cgroups before mounting bpffs, keeping the mount private so it cannot hide objects pinned by parallel tests. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 47

- The Linux tracing fix prints signed histogram keys using the same signedness that determines their sort order. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The MediaTek MT8195 ETDM startup fix disables any clocks it already enabled if a later clock fails to enable. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 48

- The MediaTek MT8195 runtime resume fix restores regmap to cache-only mode and turns off register access clocks if register cache synchronization or main clock enablement fails. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Tegra SPI patch reports that a logic analyzer showed CS0 staying low throughout a CS1 transfer and rising only after the CS1 probe failed. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 49

- The Rockchip RK3288 HDMI and analog audio driver patch releases codec and CPU device node references when probing fails and when the driver is removed. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The arm64 signal selftests patch makes each copy rule handle only its own binary. The source reports that the parallel copy failure occurred in all eight cross-build runs at -j8. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 50

- The VXLAN selftest sets the tunnel device's MAC address at creation so systemd-udevd preserves the address expected by the remote static neighbor entry. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The McSPI patch report records 60 spidev writes that completed via PIO without errors or timeouts after deliberately failing DMA transmit setup on a bus with no device attached. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 51

- The ALSA PCM patch adds a runtime reference count so substream release waits for active users to finish before freeing memory. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The GIC patch uses BIT() to generate unsigned interrupt masks and avoid undefined behavior when selecting bit 31. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 52

- The BPF tracepoint recursion self-test now accepts one or more misses because parallel tests can add to the miss count. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The AXI Ethernet patch report says traffic resumed after ten interface down/up cycles and five module reloads on an ADVA TimeCard X2. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 53

- SCSI core adds a union to scsi_failure and scsi_sense_hdr so callers can access ASC and ASCQ as separate 8-bit fields or as a combined 16-bit sense code. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The hisi_sas patch restores the original delays for hardware reset, PHY disable, and host shutdown by giving each operation its own macro. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 54

- The Intel Bluetooth driver fix clears the version data structure before parsing, so fields for omitted optional TLVs remain zero. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The MediaTek Bluetooth driver fix leaves the socket buffer for the caller to free when ISO padding fails, preventing a double free. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 55

- The Bluetooth MSFT fix uses the device lock to let active feature readers finish before failed probe cleanup frees the feature data. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Bluetooth management fix rejects quality report requests during controller unregister to prevent calls into unloaded driver code. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 56

- The Bluetooth ISO patch keeps the listener alive through the queued child's disconnect callback by holding a temporary reference. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Bluetooth devcoredump patch report cites a KASAN finding of a 24-byte write to address zero in the receive handler. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 57

- The Bluetooth fix extends RCU protection so the selected long-term key stays allocated through the blocked-key comparison and warning. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The source reports that journald received five Bluetooth warnings 2.6 to 122.2 seconds after their kernel timestamps because the missing newline delayed log record finalization. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 58

- Bluetooth management clears an advertising instance’s pending flag when Add Advertising completes without HCI communication. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Bluetooth USB driver delivers the event before waking the receive worker so queued ACL packets arrive after the event. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 59

- The MediaTek RPMsg driver drops its reference to the channel's device tree node during device teardown. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The WM8510 codec driver uses bit 0 of the WM8510_ADC register for the ADC Inversion Switch. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 60

- The WM8737 patch switches the microphone and PGA zero-crossing controls to SOC_DOUBLE_R so they can address both channel registers. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The WM8955 patch maps the treble cutoff control to bit 6 of the Treble Control register. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 61

- The cfg80211 patch moves SSID tracking earlier so it still runs when country data is unavailable. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ALSA patch unlinks a PCM substream at the start of final release so subsequent group operations skip the closing substream. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 62

- The ALSA us16x08 mixer patch preserves fixed control indices because its callbacks use those indices to select channels. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ALSA LINE6 patch zero-initializes PCM buffers to prevent memory mapping from exposing uninitialized kernel memory. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 63

- The OCFS2 patch preserves all security extended attributes supplied by stacked Linux security modules when creating an inode. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The SH7785LCR patch restores the PCA9564 controller to I2C bus 0 so the board can register its real-time clock. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 64

- If enabling the MCK generator fails, the Atmel I2S driver disables gclk and resets the MCK configuration. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Intel Atom audio driver explicitly returns zero on successful startup so ASoC marks the DAI as started and can call shutdown during rollback. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 65

- The NVMe/TCP host driver saves the caller's network namespace when allocating the controller and uses it for queue sockets on initial connection, reset, and reconnection. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Qualcomm RCG2 driver attempts to clear force-enable when clock rate programming fails and returns the original programming error. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 66

- The Qualcomm RCG2 fix makes force-enable polling return register read errors to the caller before interpreting the clock status. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Qualcomm multimedia clock driver limits PLL15 configuration to APQ8064 because its registers exceed the MSM8960 register map limit. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 67

- The Comedi pcmmio patch limits interrupt requests to ISA IRQs 1 through 15 and lets the board attach without interrupt support when the supplied value falls outside that range. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The NTFS3 patch marks compressed-frame pages up to date only after a successful read, preventing failed reads from exposing stale kernel memory through the page cache. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 68

- The patch reports that a truncating port close on a MAX14830 took 0.23 seconds at 50 baud and that the fix eliminated character corruption on reopen. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The max310x driver converts RS485 setup and hold delays from milliseconds to bit-times at the current baud rate, rounds up, and caps each delay at 15 bit-times. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 69

- The MediaTek timer patch delays enabling the interrupt until the clock event handler is configured. The source reports testing the fix on a Lenovo Tab E7. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The CALIPSO patch hashes the stored cache key so that insertion and lookup use the same bytes. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 70

- The KASAN report places the invalid access four bytes into a freed 64-byte allocation. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ALSA raw MIDI patch drains pending input work before freeing the input runtime to prevent a use-after-free. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 71

- The msi-ec patch reports maximum charge thresholds for out-of-range controller values. The source reports start and end thresholds of 90% and 100% in a test on an MSI GL65 Leopard 9SCXK. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The asus-wmi patch validates custom fan curves when they are enabled because users write the curve one point at a time, leaving it temporarily inconsistent during edits. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 72

- The source reports that the zswap writeback self-test failure rate rose from 7% at 10 ms of injected I/O delay to 79% at 11 ms. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The PL353 NAND driver fix releases its reference to the SMC memory clock immediately after reading the clock rate to prevent reference leaks. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 73

- A Btrfs log replay bug could mask a failed allocation and leave a replayed file extent item pointing to unallocated space. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- Btrfs now reports a start offset equal to the extent buffer length as an invalid start address. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 74

- The Btrfs fix allows a superblock mirror to be written when its end offset exactly matches the device's end offset. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The block-layer patch uses a shared trylock for IOCB_NOWAIT reads to preserve nonblocking behavior when the inode lock is contended. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 75

- The RDMA mlx5 patch cancels deferred page-fault work before destroying the event queue to prevent the worker from accessing freed queue memory. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ALSA virtio patch clears message fill levels during PCM preparation so that a partially filled message cannot stall playback or capture after a restart. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 76

- The ARM MHUv2 mailbox driver patch makes probe fail after one second if the receiver never becomes ready, preventing an indefinite boot hang. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The FIT generation patch preserves the base DTB and overlay order by extracting input files only from the fdtoverlay command. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 77

- The ABX80X RTC driver patch serializes register writes with a mutex to protect multi-step register operations from races. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The vfio-pci-core patch waits for pending RCU callbacks during module exit so they can finish before the module unloads. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 78

- The ALSA Intel HDA patch cancels delayed probe work during shutdown to handle stalled or slow probes that could resume. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ALSA caiaq patch uses a shared spinlock to serialize MIDI URB completion and rawmidi trigger callbacks, preventing races that can cause double submissions. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 79

- The Xen block backend patch adds a full memory barrier so the drain flag is set before the driver checks for outstanding I/O, preventing a missed completion. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The MediaTek sound card driver retains codec references when card binding is deferred and releases them when the device is unbound. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 80

- The ALSA HDA patch moves the GPU audio warning to the probe failure path so routine device removal avoids a misleading warning. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ALSA USB audio patch corrects UAC2 and UAC3 mixer bitmap indexing by using input pins and output pins as the matrix dimensions. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 81

- The PCI sysfs patch returns -ENODEV when a device lacks an ACPI companion and -EIO when _DSM evaluation fails or returns an unparseable object. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The MediaTek MT8365 audio driver returns zero after successful front-end startup so ASoC marks the interface as started and can call its shutdown handler during rollback. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 82

- On the MT7603E, the commit reports that the station's average RSSI changed from 0 to -41 dBm after the driver began using per-chain signal values. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The mt7615 driver patch checks the common firmware response header and each command-specific payload for sufficient length before reading them. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 83

- In MT7922 tests with a WPA3-SAE access point, the patch report recorded handshake timeouts in 34 of 73 unpatched association attempts and zero of 40 patched attempts. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The mt76x02 patch rejects received frames when the CCMP IV or header padding would extend beyond the packet buffer. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 84

- The mt7925 PCIe reset fix propagates a driver ownership error before the reset changes device state. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The PCIe AER fix releases each recorded device reference once, even when the device has no unmasked error status. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 85

- OCFS2 now checks the extended attribute entry count against the full bucket, allowing valid entries to span multiple 512-byte blocks. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The patch series reports that all 48 OCFS2 extended attribute tests passed in QEMU across the tested block size combinations. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 86

- The zswap-in selftest uses the system page size at runtime to convert its byte threshold to pages. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The cgroup zswap selftests check whether zswap is enabled at runtime and skip when it is globally disabled. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 87

- The new cgroup selftest checks that both zswpout and zswap_incomp increase when incompressible pages are swapped into zswap. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The spi-sun4i driver fix rounds the clock divider up to keep the transfer clock at or below the requested maximum. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 88

- The DMA40 YAML binding restores the optional disabled-channels property and restricts it to valid physical channels. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The commit reports that making local EFI GUID variables static reduced the total size measured by bloat-o-meter by 406 bytes in an x86_64 build with GCC 15.3.0. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 89

- The Allwinner H6 video engine has two IOMMU ports, and the device tree patch adds the missing VE_R port. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The DMA40 patch derives the resource mapping from each variant's event group count, so V4B resources 8 and 9 map exclusively to group 4. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 90

- The DMA40 driver validates that a Device Tree DMA specifier contains exactly three cells before reading its arguments. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The DMA40 probe fix releases the LCPA SRAM node reference after address translation on both success and error paths. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 91

- The DMA40 driver patch adds a cleanup path that frees the IRQ if a later probe step fails. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The DMA40 driver patch advertises cyclic transfer support on physical channels by setting the DMA_CYCLIC capability on dma_both. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 92

- The floppy driver patch unregisters the current platform device if disk registration fails after platform registration succeeds. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The floppy driver patch drains queued work before releasing the IRQ and DMA channel when initialization finds no controller. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 93

- The cfg80211 patch accepts zero as a valid HE OBSS PD offset while preserving the upper bound and the check relating minimum and maximum offsets. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- On a Lenovo Legion Tab Y700 gen 5, the patch author reports that rounding up the compressed display interface width restored the picture after a display power cycle and eliminated the observed DSI FIFO errors. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 94

- The SPARC US-IIe cpufreq patch corrects the frequency-table indices so the driver exposes all five hardware frequency steps. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Firefly-RK3399 patch reports that a 1 kHz test tone was audible through the headphone jack when GPIO4_C5 was high and silent when it was low. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 95

- The Rockchip device-tree patch renames the RK3328 audio card to RK3328 HDMI so ALSA users can distinguish it from HDMI cards on other Rockchip SoCs. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The AB8505 charger driver now binds using USB charger resources alone, matching the hardware's USB-only charger design. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 96

- The patch notes report a 300 ms debounce for falling VBUS on the AB8505 charger, compared with 100 ms on the AB8500. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The AB8505 stores USB link status at the same bit position as the AB8500, but assigns different meanings to the five-bit values. Using the AB8500 decoder misclassifies some reserved AB8505 values as chargers. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 97

- The CXL driver resumes counting after clearing overflow status if the performance monitoring unit is still enabled. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The CXL PCI driver configures event interrupts before adding performance monitoring units so a shared interrupt vector cannot prevent the memory device from being registered. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 98

- The H6 Video Engine has two memory ports and two IOMMU connections. The device-tree binding patch adds the missing second connection. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The i.MX93 clock driver now returns a busy timeout from gate enable so the clock framework treats the enable operation as failed. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 99

- The scsi_debug patch prevents a deadlock by making COMPARE AND WRITE acquire the zone metadata lock before the data lock. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Rockchip USBDP PHY patch switches the PIPE clock to UTMI during PHY reinitialization to prevent xHCI register accesses from causing a system error. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 100

- The Rockchip USBDP driver preserves USB3 status flags during PHY reinitialization so the shared PHY stays powered for USB3 when DisplayPort is turned off. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The MSM display driver calculates CRTC bandwidth from the plane states in the pending configuration, restoring the bandwidth vote immediately when the display is re-enabled. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 101

- The ODROID-HC4 patch reports 157 mismatches in 200 SPI NOR block reads at 104 MHz and zero mismatches in 200 reads at 40 MHz. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Qualcomm display patch reverses the physical encoder shutdown order so the final shared controller reset occurs after both timing engines have stopped. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 102

- The dbx500 PRCMU clocksource driver returns -ENOMEM if timer register mapping fails, before accessing the register block. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The persistent memory driver now uses its existing probe cleanup path to release the gendisk when bad-block initialization fails. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 103

- The MT7629 pinctrl patch adds the missing mux mode for pin 78 in the 2.4 GHz Wi-Fi pin group. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The amd-pstate patch attempts to restore the previous driver mode when registration of the requested mode fails and returns the original error to the caller. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 104

- The RT712 patch limits codec initialization to one reset during both warm and cold reboots. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The STM32MP231 device tree patch aligns the sai3b node's unit address with its non-secure register address, 0x402b0024. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 105

- The ftrtc010 RTC driver fix releases both enabled clocks when RTC device registration fails during probe. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The sm750fb patch frees the framebuffer color map on unbind and on registration failure if allocation succeeded. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 106

- The x86 hibernation patch excludes conventional RAM in page zero from the E820 checksum while preserving all non-RAM entries. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The BD70528 RTC driver fix specifies the wakeup interrupt so an alarm can wake the system independently of the power button's wakeup setting. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 107

- The perf patch caps a symbol’s end at the next symbol’s start to prevent sample misattribution when kernel modules occupy adjacent addresses on x86. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The RDMA/cxgb4 patch keeps the shared device status page read-only by rejecting writable mappings and clearing permission for later write upgrades. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 108

- The Si5351 driver now propagates PLL reset timeouts from clock preparation and leaves the output powered down when the reset fails. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The TI ADPLL driver now unregisters its device-tree clock provider before freeing clock resources during device removal. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 109

- The PCI/IOV patch reads each virtual function’s Revision ID and Subsystem ID from its own configuration space. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The swim driver patch returns -EROFS when a caller opens the floppy device for writing. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 110

- The cpuset patch limits the SCHED_DEADLINE CPU mask shrink check to cpusets with load balancing enabled. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The TI ring accelerator patch corrects the kernel-doc heading for k3_ringacc_init_data so the documentation tool can match it to the declaration. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 111

- The perf change extracts live machine creation so it can be reused outside the libunwind DWARF unwinding tests. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- If register cache synchronization fails during MT8192 runtime resume, the fix restores cache-only mode and disables the clocks enabled earlier in the resume function. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 112

- The Renesas RZ/G2L RSPI patch switches to dma_request_chan() so the driver can defer probing when the DMA controller has yet to initialize. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ALSA caiaq patch corrects the reversed mapping of softkeys 5 through 8 on both Kore controller models. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 113

- The RDMA/hns patch pins the completion queue buffer as writable to match the device's DMA writes. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The mac80211 patch uses the mesh path state lock to make the expiration check and active flag update atomic with respect to writers. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 114

- The SM8150 device tree patch replaces SDHC2’s numeric power-domain index with the SM8150_CX binding constant. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Aardvark PCIe driver patch disables the PHY if probing fails after PHY setup succeeds. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 115

- The Qualcomm msm8974 device tree adds an MDSS reset to the display subsystem node to address a DSI clock that can get stuck during boot. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The patch author reports that the LG Judyln detected its SD card across five reboots with the root filesystem on the card after applying pin settings from the downstream LineageOS kernel. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 116

- ACPI 6.3 defines the PCC OperationRegion as the portion of shared memory after the four-byte signature for every PCC subspace type. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ACPICA commit reports that kmemleak detected two leaked buffers at boot on an arm64 platform whose SSDT declares PCC regions with multiple fields. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 117

- The BMA220 SPI driver patch exports the ACPI match table so a modular build can load the driver when ACPI enumerates a BMA0220 device. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The MediaTek MT8188 audio clock patch disables the APLL clock if the tuner clock fails to enable. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 118

- The RT1308 resume patch returns the register cache synchronization status so ASoC can report failures. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The perf script patch passes the remaining buffer capacity to the formatter for memory-level information. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 119

- The fsl_asrc patch forces clock source register writes even when the cached value already matches the requested value, preventing stale hardware settings after a warm reboot. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The bpftool patch uses logical CPU IDs from the possible CPU mask to label per-CPU map values correctly when CPU numbering has gaps. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 120

- The HREF audio change uses two-link audio graph cards to describe the sound hardware on HREF500 and HREF520. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The UniPhier UART patch uses device-managed clock acquisition so devres releases the clock, including when probe fails. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 121

- The SWIM driver checks the handshake register for CRC errors after reading a sector header or its data, while the final byte is still in the FIFO. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The SWIM patch configures timing parameter memory to enable reads on the original chip. The commit reports that the values were observed in chip memory while MacOS read an MFM floppy disk. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 122

- The StarFive hardware random number generator patch propagates clock and reset failures during probe and resume. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The irdma patch lets large leaf tracking arrays use virtually contiguous memory when their allocation exceeds the kernel's maximum page order. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 123

- The Verdin AM62 device-tree patch resizes the main GPIO line-name arrays to match the corrected line counts of 92 and 52 while preserving each label's index. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The perf data-type browser patch displays each histogram entry's sample count in the samples view, which previously showed zero for every member. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 124

- bpftool light skeletons round memory-mapped data map sizes using the target system’s page size at runtime. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- Generated bpftool skeletons include a dedicated structure for setting initial values of global per-CPU variables before loading. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 125

- The NTFS3 fix makes attr_allocate_frame store the new valid size in the on-disk attribute record. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Raspberry Pi clock driver fix propagates cpufreq device registration errors to prevent the probe from reporting success. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 126

- The MXIC SPI driver now disables ps_clk if enabling the controller clocks fails during runtime resume. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Qualcomm interconnect proxy now sends SMD RPM bus bandwidth requests as 64-bit little-endian values. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 127

- The Kconfig patch makes savedefconfig compare against the range-adjusted default, so it omits values that match that effective default. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The DRA7xx PCIe patch uses a managed clock API to disable the optional clock automatically if probing fails. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 128

- The AMDGPU patch uses the BIOS image size to bound ATOM IIO parsing and prevent out-of-bounds reads. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Milbeaut M10V clock driver now returns divider update timeouts to the clock framework and uses atomic polling while holding the divider spinlock. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 129

- The AD7816 driver patch uses spi_write_then_read() for SPI transfers so an internal bounce buffer avoids DMA cache-line sharing issues. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The CXL switch decoder patch arranges register bytes in little-endian order so target IDs map to the same downstream ports on both little-endian and big-endian hosts. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 130

- The MediaTek MT8173 patch changes the MFG_ASYNC domain clock to CLK_TOP_AXI_MFG_IN_SEL, which controls access to the hardware registers. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The GUP test patch reports pinned bytes by multiplying the number of pages actually pinned by the page size. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 131

- The mac80211 patch reports that skipped transmit queue selections on ath11k fell from about 4,200 to 20 per 20 seconds with the scheduling fix and the author's AQL series applied. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Cadence Sierra PHY patch removes a register write from the PLL_CMNLC1 parent clock lookup that forced the PHY back into training mode. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 132

- The arm64 build fix extends C=2 source checking to the two libfdt objects built by a custom rule. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The MicroBlaze build passes the target endianness through KBUILD_CPPFLAGS so the linker script is preprocessed with the kernel's byte order. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 133

- The GFS2 patch updates the kernel documentation for gfs2_get_link() to describe its return value as a link target or an error pointer. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The commit reports that unfollowing the display panel during I2C HID shutdown eliminates an approximately two-second I2C bus timeout on each MT8196 reboot. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 134

- When a device suspends at runtime, the patch limits supplier idle checks to linked suppliers that opted into runtime power management. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The LXA TAC device tree explicitly sets the console baud rate to 115200 so it matches the barebox setting when Linux boots through GRUB. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 135

- The Fairphone 4 has PON blocks in two power management chips, the PM6350 and PMK8350. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The patch notes report that AB8505 VINTCORE selectors 6 and 7 both map to 1.35 V. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 136

- The AB8505 VANA patch corrects the voltage table so selector 0 reports and programs 1.2 V. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The DesignWare AXI DMA patch encodes burst length as the number of beats minus one in hardware descriptors and preserves the actual beat count for reporting. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 137

- The Spreadtrum DMA driver uses the bulk clock API to roll back clocks already enabled if a later clock fails to enable. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- On either DA8xx MUSB probe failure path, the patch removes the device-tree child devices before unregistering the generic PHY. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 138

- The RDMA/hns patch registers each 64K buffer-table page as separate 4K blocks so the hardware can reach every GMV entry. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The X-Gene PCIe driver uses a managed clock so the kernel releases it automatically when probing fails or the device is removed. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 139

- The mpi3mr driver temporarily treats a reported link speed of zero as 1.5 Gbps during device addition so the operating system can see the device. A later link-up event supplies the actual speed. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The bq2515x charger driver checks both reads used to determine charging status and propagates read errors to the caller. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 140

- The bq24190 charger driver delegates wake interrupt handling to the power management core and keeps system wakeup enabled by default. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The MM8013 fuel gauge driver exports its existing Device Tree match table so its module alias matches what the I2C core emits for Device Tree clients. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 141

- The Xilinx AXI MCDMA driver checks each descriptor's completion bit before moving it to the done list, preventing premature completion reports when interrupts are coalesced. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The DW AXI DMA driver uses the bulk clock API to enable both required clocks together and roll back the first enable if the second fails. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 142

- The SPI NAND patch corrects the structure name in the kernel-doc heading so the documentation tool can associate the comment with its declaration. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Granite Rapids EDAC patch maps physical memory-controller indices to logical indices so ADXL errors can be attributed to the correct controller when the BIOS disables some controllers. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 143

- The MT6797 audio driver fix limits cleanup to clocks that enabled successfully and returns the original error code. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The MediaTek display PWM driver adds one to the register value before converting the period from clock cycles to nanoseconds. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 144

- The irdma fast-registration fix preserves the full 64-bit IOVA on 32-bit kernels by writing it directly to the work queue entry. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The MediaTek SPI NOR driver fix releases the runtime power management reference when controller registration fails during probe. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 145

- The J722S EVM device tree uses a fixed 12.288 MHz clock node to represent the external oscillator that supplies the audio codec on board revision PROC170E2 and later. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The mac80211 patch corrects the AQM debugfs output so the queue limit and memory limit counters appear under their respective labels. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 146

- The clone3 self-test adds CLONE_VM and requires EINVAL to verify the conflict between CLONE_CLEAR_SIGHAND and CLONE_SIGHAND. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ath11k patch adds a soft dependency so the QRTR SMD transport loads before ath11k_ahb, addressing intermittent WLAN initialization failures on WCN6750. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 147

- The i.MX DSP driver acquires a runtime power management reference before creating carveouts and releases it if carveout creation fails. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The FSL RAID driver invokes completion callbacks after releasing the descriptor lock, then moves the completed descriptors to the acknowledgment queue. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 148

- The DLM patch restores variable-length keys for resource objects and lookups in rhashtable. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The FUSE patch uses copy_splice_read for direct I/O to restore reads from zero-size virtual files in older lxcfs versions. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 149

- The Octeon patch reports that on a CN50XX board, TASKLET softirqs fell from 7,133 to 597 per second while transmit throughput stayed steady. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The rtl8723bs patch disables the SDIO function before releasing the host if block size configuration fails during probe. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 150

- The Sony Xperia Tama device tree patch enables hardware flow control for the WCN3990 Bluetooth controller by selecting the four-pin UART6 configuration. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Qualcomm ADSP patch corrects a double timeout conversion. The commit reports that at CONFIG_HZ=250, the bug shortened the intended five-second startup timeout to about 1.25 seconds. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 151

- The Helios4 USB2 PHY device tree fix renames the supply property so the driver uses the reg_5p0v_usb regulator. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Helios4 MMC device tree fix uses vmmc-supply to connect the fixed regulator as the card power supply. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 152

- The BM1390 driver fix shifts the startup averaging value into the correct register field using FIELD_PREP(). [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The TMP117 driver now updates its cached calibration offset only after the I2C write succeeds, so a failed write can be retried with the same value. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 153

- The pcf857x driver adopts GPIO line setter callbacks that return an integer so it can report failures. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The BPF selftest connection helper uses a longer timeout while connecting and restores the test's configured timeout once the connection succeeds. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 154

- The Komeda patch corrects version reporting by decoding VERSION_MINOR as an 8-bit field and VERSION_STATUS as a 4-bit field. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- XFS adds XFS_BMAPI_CONVERT_ONLY so callers can convert unwritten extents using already allocated blocks. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 155

- The Linux CMA patch adds memory acceptance for fixed-address reservations, which TDX and SEV-SNP guests require when those areas are in regular RAM. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The hdlcdrv patch report says unloading baycom_ser_fdx in a QEMU guest closed the active test port once and produced no warnings after the fix. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 156

- The ROSE patch holds each affected socket’s lock during disconnection to synchronize with timer and frame processing. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- When a new call takes over one half of a ROSE through route, the patch sends a Clear Request to the remaining peer and reserves that half’s circuit identifier until confirmation. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 157

- The Linux fork patch acquires the parent's memory map lock before copying its memory descriptor so the child receives consistent heap state. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The userfaultfd patch skips registration updates only when the current and requested modes match exactly. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 158

- The Linux quota fix initializes the dquot cache before mounting the root filesystem to prevent a boot panic when tmpfs root quotas are enabled. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The patch description estimates that sharing the vhost-scsi page-pointer array per queue reduces its memory use from 2 MB to 16 KB for a device with 128 commands and one queue. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 159

- The TMP108 driver fix makes early temperature reads wait for the first conversion, which prevents them from returning the sensor’s power-on value of 0°C. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The kyro framebuffer driver now uses device-managed mappings for screen memory, so the kernel automatically unmaps it when the driver detaches. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 160

- The hugetlb mremap fix clears the source mappings and lets destination page faults populate or share the PMD, avoiding a deadlock during the move. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The SCSI target patch converts affected LUN and device read, write, and total command counters to unsigned 64-bit values. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 161

- The SCSI target patch moves I/O statistics to per-CPU counters. The commit reports up to 33% higher IOPS for 8K I/O with four or more queues when combined with the follow-up patch. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ChipCap2 driver adds a mutex to coordinate access to alarm indicators shared by interrupt handlers and sysfs, addressing a race that can lose alarms. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 162

- The Btrfs RAID56 patch skips sector checksum verification when the corresponding data checksum is missing. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The AMD display patch uses the HDR static metadata to decide whether to set the PQ bit in the FreeSync infopacket for DisplayPort. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 163

- The Linux page allocator patch series restricts which non-blocking requests can take highatomic pages and which can count those pages toward the watermark. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The sht15 driver patch stops deferred work before releasing its resources during both device removal and probe failure. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 164

- The ALSA PCM patch sets CPU latency QoS requests in the prepare callback and clears them in the hw_free and release callbacks. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The hp-wmi patch adds thermal profile support for HP OMEN board 8A17. The patch description reports that all three profiles work and sustained package power under load rises from 45 W to 56–79 W. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 165

- The AMDGPU recovery patch completes KFD and display-audio resume callbacks before restarting DRM scheduler workqueues. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The ChipCap 2 driver patch unregisters the hwmon device before disabling the physical sensor during removal. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 166

- The ChipCap 2 driver fix changes registration order so devres frees the threaded IRQs before unregistering the hwmon device. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The F2FS fix updates the superblock checksum when the area boundary check changes the segment count and the checksum feature is enabled. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 167

- The ACPI patch adds helpers that serialize AML method evaluation under a global mutex for affected callers. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Btrfs patch verifies the resolved subvolume ID under the parent directory lock before deletion. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 168

- The PCIe AER fix frees the memory associated with every dequeued error record, including records whose PCI device is missing. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The Linux 6.12.y memory selftest backport adds the header needed to resolve KSFT_SKIP and restore the build. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)

## Extracted text segment 169

- The hugetlb patch clears a stale userfaultfd write-protection bit in an unregistered memory region so the write fault can proceed. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
- The IP fragment reassembly patch caps each queue's cumulative fragment memory accounting at half of INT_MAX to prevent integer wraparound. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.119)
