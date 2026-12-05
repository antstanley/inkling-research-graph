---
type: document
title: "AMDGPU Builtins - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/AMDGPUBuiltinReference.html
description: Findings from the retrieved public document.
source_sha256: 9c8ab3159bfec00a97329e5b8240462e4b4dd3b0681e3ab966f4d95799c06003
reading_scope: Full extracted publisher body
reviewed_chunks: 19
---

## Extracted text segment 1

- The document catalogs Clang's target-specific AMDGPU builtins. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The AMDGPU bit-replication builtin duplicates each input bit into an adjacent pair in the result. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 2

- The AMDGPU BF6 unpacking builtin converts 32 packed BF6 values to float32 and applies the same scale factor to every result. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- AMDGPU raw buffer atomic builtins return the value stored at the addressed location before the atomic update. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 3

- AMDGPU tensor DMA transfers tensors asynchronously between global memory and the local data share. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- AMDGPU WMMA builtins distribute matrix multiply-accumulate work across every lane in a wavefront. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 4

- The AMDGPU bf16 WMMA variant with a K dimension of 32 adds an f32 accumulator to the matrix product and converts the result to bf16. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The tied f16 WMMA variants preserve the unselected 16-bit half of the input accumulator in the destination register. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 5

- The mixed-format WMMA builtin provides separate format selectors for matrices A and B, each supporting FP8, BF8, FP6, BF6, or FP4. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The GFX12 WMMA operands A and B each pack four 8-bit floating-point values into each 32-bit word. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 6

- The FP4 wave matrix multiply-accumulate builtin uses a K dimension of 128 and produces a 32x16 result. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- Enabling the clamp flag on the integer wave matrix multiply-accumulate builtins makes the result saturate on overflow. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 7

- The GFX12 wave32 IU4 builtin performs matrix multiply-accumulate on packed 4-bit integers with an inner dimension of 32. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- In wave64 mode, the exclusive prefix scan processes each 32-lane half independently. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 8

- An AMDGCN exclusive prefix scan gives each lane the combined input values of lower-index lanes in its subgroup. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The AMDGCN wave shuffle wraps out-of-range lane indices modulo the wavefront size. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 9

- The AMDGCN bfloat16 cosine builtin takes and returns a bfloat16 value and requires the bf16-trans-insts target feature. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The AMDGCN 32x4B cooperative atomic store requires the gfx1250-insts and wavefrontsize32 target features. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 10

- The AMDGPU builtin for scaled conversion from eight FP16 values to packed FP4 returns a single unsigned integer. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The AMDGPU builtin for scaled conversion from packed FP8 to FP32 requires the fp8-cvt-scale-insts target feature. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 11

- The AMDGCN double-precision division fixup builtin takes three double arguments and returns a double. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The AMDGCN bfloat16 base-2 exponential builtin takes and returns a bfloat16 value. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 12

- The AMDGCN frexp exponent builtin for half precision accepts a _Float16 argument and returns a short. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The 32-bit asynchronous global-to-LDS load builtin requires async-load-to-lds-insts and a wavefront size of 32. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 13

- The AMDGCN 2D array image-load builtin with the f32 suffix returns a scalar float. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The half-precision AMDGCN 2D derivative-sampling builtin requires extended image instructions and 16-bit instructions. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 14

- The AMDGCN half-precision 3D image sampling builtin lists both extended-image-insts and 16-bit-insts as target features. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The AMDGCN scalar 2D mip-level image store builtin takes a float as its first argument and returns void. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 15

- The 32-lane AMDGCN inverse ballot builtin takes a uint32_t argument and returns a Boolean. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The AMDGCN half-precision ldexp builtin requires the 16-bit-insts target feature. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 16

- The AMDGCN permlane16 builtin requires the gfx10-insts target feature. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The AMDGCN raw buffer load b16 builtin returns an unsigned short. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 17

- The AMDGCN single-precision reciprocal square root builtin takes a float and returns a float. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The AMDGCN program counter builtin takes no arguments and returns a 64-bit unsigned integer. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 18

- The AMDGCN bfloat16 square-root builtin requires the bf16-trans-insts target feature. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The AMDGCN 16-by-16-by-32 SWMMAC builtin with FP32 output and FP16 inputs has a variant that targets 64-lane wavefronts on gfx1200. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)

## Extracted text segment 19

- The AMDGCN bfloat16 hyperbolic tangent builtin requires the bf16-trans-insts target feature. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
- The AMDGCN wavefront size builtin takes no arguments and returns an unsigned int. [Primary source](https://clang.llvm.org/docs/AMDGPUBuiltinReference.html)
