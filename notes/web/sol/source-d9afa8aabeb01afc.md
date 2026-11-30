---
type: document
title: "Clang Language Extensions - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/LanguageExtensions.html
description: Findings from the retrieved public document.
source_sha256: 85b650d446bdd1bf3d6e8a2e056039e942d3ef4a34ba09ad5d28e15c221d499b
reading_scope: Full extracted publisher body
reviewed_chunks: 20
---

## Extracted text segment 1

- During target offloading, Clang’s __has_builtin checks support for the currently active target. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang’s __datasizeof returns the size of a type with its tail padding excluded. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 2

- Clang's boolean vector extension stores one element per bit. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang's vector element count builtin returns a compile-time constant for fixed-size vectors and determines the count at runtime for scalable vectors. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 3

- The vector reduction builtins support both fixed-length vectors and scalable vectors. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang's masked memory builtins take a Boolean vector as their first argument to control which lanes access memory. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 4

- Clang uses float arithmetic to emulate _Float16 and __bf16 on targets without native support, adding extensions and truncations as needed. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang’s export pragma marks a symbol with external linkage for export from the shared library being built. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 5

- Clang supports binary literals as an extension in every language mode. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang's cxx_implicit_moves feature check indicates whether the compiler automatically generates move constructors and move assignment operators when needed. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 6

- Clang's __builtin_dedup_pack produces an unexpanded pack of unique types in the order they first appear. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang's type trait primitives are builtin constant expressions that help C++ standard library implementations provide user-facing type traits. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 7

- Clang's __builtin_structured_binding_size trait reports how many bindings a decomposable type yields. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang's automatic reference counting for Objective-C handles retain, release, and autorelease operations automatically. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 8

- Clang supports enums with explicitly specified underlying types in Objective-C and in C modes predating C23. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- In Objective-C++, Clang can implicitly convert a C++11 lambda to a block pointer with a matching signature. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 9

- Clang provides an OpenCL extension pragma that enables bitfields in structs and unions. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang's WebAssembly table copy builtin supports copies into overlapping destination regions. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 10

- __builtin_alloca dynamically reserves stack memory that is automatically released when the function ends. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- __builtin_readsteadycounter reads a fixed-frequency counter on supported targets, allowing elapsed time to be calculated from the difference between readings and the counter frequency. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 11

- __builtin_convertvector casts each input element to the destination element type and preserves the number of elements. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- The C23 rotation builtins reduce the rotation count modulo the operand’s bit width and map negative counts to equivalent positive rotations. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 12

- The __builtin_sycl_unique_stable_name builtin computes a unique type name at compile time that stays stable across split compilations. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- The __builtin_popcountg builtin counts set bits in unsigned integers and fixed boolean vectors. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 13

- Clang’s multiprecision addition builtins let C code pass the carry output from one word addition into the next. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang’s checked arithmetic builtins store the result through the third argument and return 1 when the mathematical result exceeds the destination type’s representable range. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 14

- Clang's __builtin_memcpy_inline requires the copy size to be known at compile time. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang's atomic minimum and maximum builtins require an explicit memory ordering and return the value held in memory before the comparison. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 15

- Clang provides builtins that check and adjust the alignment of pointer and integer values. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang’s AMDGPU ballot builtin returns a mask with the input Boolean in each active lane’s bit and zero in each inactive lane’s bit. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 16

- The z/OS compare-and-swap builtins generate the corresponding assembly instructions CS, CSG, and CDSG. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- A vectorized loop uses vector instructions to execute multiple iterations of the original loop in parallel. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 17

- Clang’s double evaluation mode rounds intermediate floating-point results to double precision. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang’s atomic statement attribute adds LLVM IR metadata that guides backend lowering of atomic instructions in the annotated block. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 18

- Clang's attribute pragma can apply a single attribute to multiple declarations. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang's any match rule applies an attribute to each declaration that satisfies at least one of its constituent rules. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 19

- Clang determines the result of __builtin_object_size entirely at compile time. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- Clang's __builtin_dynamic_object_size can evaluate object size at runtime to produce a more precise result. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)

## Extracted text segment 20

- The source explains that Clang intentionally retains its existing scoping behavior for underspecified declarations because implementing the C23 changes would complicate diagnostics. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
- The source reports that Clang rejects the self-initializing auto declaration with a diagnostic about using the variable within its own initializer. [Primary source](https://clang.llvm.org/docs/LanguageExtensions.html)
