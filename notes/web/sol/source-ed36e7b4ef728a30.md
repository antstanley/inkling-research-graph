---
type: document
title: "User Guide for AMDGPU Backend - LLVM Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://llvm.org/docs/AMDGPUUsage.html
description: Findings from the retrieved public document.
source_sha256: 5114174262e6a176eab24c26792a48d05d3d117723b21c928bbfa5e3fd42bc49
reading_scope: Full extracted publisher body
reviewed_chunks: 44
---

## Extracted text segment 1

- LLVM’s AMDGPU backend generates machine code for AMD GPUs. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The amdgpu target triple stores the instruction set version in its SubArch field. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 2

- A single generic AMDGPU code object can run on any processor it supports. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The AMDGPU backend uses LLVM module flags set by frontends during code generation. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 3

- The amdgcn target supports only 64-bit process address spaces. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- AMDGPU implements its local address space using the hardware Local Data Store. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 4

- AMDGPU synthetic apertures preserve all bits of a special address-space pointer when it is converted to the generic address space and back. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- Cluster multicast DMA lets workgroups with matching load requests populate their own local data stores from one global memory fetch. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 5

- LLVM IR programs use pointers to refer to named barriers. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The strided buffer marker lets LLVM IR represent buffer accesses that use both an index and an offset. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 6

- The AMDGPU ballot intrinsic returns a lane bitmask that records the input predicate for each active lane and sets inactive lanes to zero. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The AMDGPU scheduling barrier uses a mask to select which instruction types may cross it during scheduling. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 7

- AMDGPU cooperative atomic intrinsics divide access to a contiguous memory region among convergent threads. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- AMDGPU tensor intrinsics use a tensor descriptor to transfer data asynchronously between global memory and local data share. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 8

- The AMDGPU backend can use !amdgpu.noclobber metadata to emit scalar loads in place of vector loads. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The amdgpu-expand-waitcnt-profiling attribute splits waits on multiple counter types into separate instructions so PC-sampling profilers can attribute wait cycles to individual counter types. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 9

- The AMDGPU object-linking ABI sets a minimum number of waves per execution unit, which limits how many registers a separately compiled function can use. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The AMDGPU compiler emits symbols in assembly and object output that account for the resource usage of a function and its callees. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 10

- The AMD HSA runtime loader requires a shared code object of type ET_DYN. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The AMDGPU linker uses per-function metadata in .amdgpu.info to propagate resource usage and resolve call graph dependencies across translation units. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 11

- The AMDGPU backend generates Elf64_Rela relocation records for AMDHSA. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- Every HSA kernel has an associated descriptor whose address the AQL dispatch packet uses to invoke the kernel. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 12

- AMDGPU defines separate DWARF register numbers for each wavefront size so that each register definition has a fixed size. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- On AMDGPU, the DWARF lane identifier matches the hardware lane ID within a wavefront. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 13

- AMDGPU uses the DW_AT_LLVM_lane_pc attribute to specify a program location for each lane of a SIMT thread. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The DW_AT_LLVM_active_lane attribute identifies conceptually active lanes using the current EXEC mask in normal regions and the saved mask where EXEC is temporarily modified. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 14

- AMDGPU can embed source text from online compilation in the DWARF Version 5 line table. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- AMDGPU code object versions 3 and later encode their metadata in binary Message Pack format. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 15

- AMDHSA Code Object V3 argument metadata requires each kernel argument's offset to be specified in bytes and to satisfy the argument's alignment. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- AMDHSA Code Object V5 passes the number of full work-groups along each grid dimension as a hidden kernel argument. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 16

- The HSA architected queuing language provides a user-space memory interface for dispatching kernels independently of the agent. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- AQL uses a doorbell signal to notify the kernel agent when its queue has been updated. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 17

- On GFX90A and GFX942, the kernel argument preload length specifies how many doublewords are loaded into user scalar registers before the kernel starts. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- On GFX11, INST_PREF_SIZE specifies how many instruction bytes to prefetch from the kernel entry point in increments of 128 bytes. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 18

- On GFX125 hardware, dynamic VGPR mode gives each wave one VGPR chunk at launch and lets it request more register space during execution. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- On targets that support packed work-item IDs, VGPR0 holds the work-item coordinates for each wavefront lane. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 19

- The documentation explains how LLVM memory model semantics map to AMDGPU machine code. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The HSA memory model uses one happens-before relation across all address spaces. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 20

- The AMDGPU backend uses fence annotations as optimization hints to limit synchronization to selected address spaces. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- On GFX6 through GFX9, scalar and vector memory operations use a common L2 cache across all compute units on the same agent. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 21

- For a global acquire-release atomic read-modify-write at agent or system scope, the wait completes the atomic operation before cache invalidation. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The source places the wait before the sequentially consistent load to give the preceding store more time to complete. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 22

- On GFX90A, tgsplit mode allows wavefronts from one work-group to execute on different compute units. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- On GFX90A, vector and scalar memory operations use the same L2 cache across all compute units on an agent. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 23

- For an agent-scope global acquire, the atomic read-modify-write completes before the cache is invalidated. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- A system-scope release store uses L2 writeback to make earlier global or generic stores and atomic read-modify-write operations visible at system scope. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 24

- The source describes how L2 writeback makes earlier global or generic stores and atomic read-modify-write operations visible at system scope. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The source says the system-scope acquire-release fence waits for the paired acquire atomic operation to finish before invalidating the cache. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 25

- The compiler places the wait at the sequentially consistent load so the preceding store has more time to complete before the wait executes. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- On GFX942, the LDS request queues are shared by the SIMDs within a compute unit, allowing LDS operations from different wavefronts in a work-group to be reordered relative to one another. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 26

- For an agent-scope acquire fence, the wait ensures that the paired atomic operation completes before cache invalidation. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- A system-scope atomic release store uses L2 writeback to make earlier global or generic stores and atomic read-modify-write operations visible at system scope. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 27

- A system-scope release fence uses L2 writeback to make earlier global and generic stores and atomic read-modify-write operations visible at system scope. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- For an agent-scope acquire-release operation on global memory, the wait counter ensures the atomic read-modify-write completes before cache invalidation. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 28

- On GFX10 and GFX11, each compute unit has one vector L0 cache shared by its SIMDs. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The acquire fence waits for the preceding paired atomic operation to complete before invalidating the cache. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 29

- In WGP execution mode, a work-group's wavefronts run on SIMD units in both compute units. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- For global acquire loads at agent or system scope, the memory model waits for the load to complete before invalidating the L1 and L0 caches. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 30

- The source states that a release fence waits for prior memory operations to complete before a paired atomic operation with equal or wider synchronization scope and ordering stronger than unordered. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- For global acquire-release atomic read-modify-write operations at agent or system scope, the source places cache invalidation after the atomic operation completes to prevent subsequent loads from reading stale global data. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 31

- The wait before a sequentially consistent load prevents it from completing ahead of a preceding sequentially consistent store. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- On GFX12, a memory instruction’s SCOPE field determines whether a cache can handle the operation locally or must forward it to the next level. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 32

- CPU and GPU agents access GPU memory through the memory-attached last-level cache. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- In WGP execution mode, a work group’s wavefronts run across both compute units, so work-group synchronization requires explicit management of each unit’s L0 cache. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 33

- The GFX12 acquire fence waits for the paired atomic operation to complete before invalidating the cache. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- For a GFX12 workgroup-scope release store in global or generic memory, the waits ensure earlier memory operations complete before the store executes. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 34

- In the GFX12 acquire-release sequence for global atomic read-modify-write operations, the operation completes before cache invalidation. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- A sequentially consistent workgroup load in global or generic memory waits for preceding sequentially consistent stores of equal or wider synchronization scope to preserve store-to-load ordering. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 35

- On GFX12.5, the EXEC mask selects which lanes participate in a wavefront-wide vector memory operation. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- On GFX12.5, global_wb writes dirty data from affected caches to the next level of the cache hierarchy. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 36

- The GFX12.5 volatile global and generic load and store sequences use waits to preserve hardware ordering across different addresses. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- A GFX12.5 cluster-scope global acquire load completes before cache invalidation so later loads see current global data. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 37

- The GFX12.5 release fence sequence waits for prior memory operations to complete before the paired atomic operation. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The GFX12.5 release sequence uses s_wait_xcnt to preserve atomicity during an XNACK replay for flat and global operations. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 38

- The AMDHSA sequence waits for an atomic read-modify-write to complete before invalidating the caches. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- Waiting before a sequentially consistent load prevents it from being reordered ahead of a preceding sequentially consistent store. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 39

- All threads participating in a cooperative atomic operation must belong to the same wave32. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- For AMDGPU code objects targeting HSA-compatible runtimes, the runtime installs a trap handler that supports the s_trap instruction. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 40

- The AMDGPU calling convention packs the X, Y, and Z work-item IDs into one VGPR. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- AMDPAL stores code object metadata as MessagePack binary data. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 41

- The documentation specifies that PAL exposes 128 user data entries per pipeline for passing arguments from a command buffer to shaders. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- A split AMDGPU core dump stores host process information and AMDGPU agent information in separate core files. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 42

- AMDGPU assembly uses commas between operands and spaces between modifiers. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The AMDGPU assembler selects a vector ALU instruction encoding based on the instruction's operands. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 43

- The .amdhsa_kernel directive creates an aligned AMDHSA kernel descriptor in the current section. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The .amdgpu_info directive starts a metadata block for an individual function in the .amdgpu.info section. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)

## Extracted text segment 44

- The compiler emits SCOPE_CU as the default scope. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
- The compiler omits the default scope when it emits instructions in textual form. [Primary source](https://llvm.org/docs/AMDGPUUsage.html)
