---
type: document
title: "C++ Core Guidelines"
resource: https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines
description: Findings from the retrieved public document.
source_sha256: 899d782ac902fb09ab7dc8c1e63e8e9de312268b90ee1019f3c5fcf04d40634a
reading_scope: Full extracted publisher body
reviewed_chunks: 54
---

## Extracted text segment 1

- The guidelines aim to help developers adopt modern C++ and use a more consistent coding style across code bases. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines envision analysis tools that detect violations and link developers to the rules they violated. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 2

- The C++ Core Guidelines group related rules into profiles for use by tools and readers. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The C++ Core Guidelines favor compile-time checks over run-time checks. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 3

- The C++ guidelines show that a static assertion can check an integer type’s size at compile time. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines show how an ifstream closes its file automatically when an early return ends the stream’s lifetime. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 4

- The C++ guidelines use static analysis as an example of automating checks for compliance with coding rules. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines define a program interface as a contract that specifies what the service provider and the caller expect of each other. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 5

- The guidelines use C++ std::chrono duration types to make the time unit explicit in a function parameter. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines recommend RAII to ensure a mutex is released when the function exits. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 6

- The guidelines explain that declaring a pointer non-null can help static analysis catch errors and let implementations remove redundant null checks. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines show that initialization dependencies between global objects in separate translation units can cause one initializer to access an object before it is initialized. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 7

- The source’s Istream example hides runtime ownership decisions inside a wrapper class. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The source explains that constexpr allows a C++ function to be evaluated at compile time when its arguments are constant expressions. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 8

- The guidelines recommend smart pointer parameters when a function is intended to take or share ownership. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines explain that declaring a function noexcept can help the compiler optimize by reducing the number of possible execution paths. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 9

- The guidelines recommend returning output values directly so callers can recognize them as outputs. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines prefer a named struct when a C++ function returns multiple output values. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 10

- A C++ span provides a non-owning view of a range of elements. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- With std::shared_ptr, releasing the last owner deletes the managed object. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 11

- Applying std::move to a local variable in a return statement prevents named return value optimization, which can elide the move. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- Default arguments let callers omit selected arguments while using the same function implementation. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 12

- The C++ guidelines recommend placing helper functions in the same namespace as their class so argument-dependent lookup can find them. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The C++ guidelines recommend declaring a data member before any member that depends on it, so it is initialized first and destroyed last. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 13

- The C++ guidelines describe default operations as a related set that governs object creation, copying, moving, and destruction. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines illustrate automatic resource cleanup with an ifstream member that closes its open file when the containing object is destroyed. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 14

- The C++ guidelines recommend a public virtual destructor when callers can destroy derived objects through a base-class pointer. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The C++ guidelines describe RAII as acquiring resources in constructors and releasing them in destructors. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 15

- C++ initializes data members in their declaration order, even when the constructor lists the initializers in a different order. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guide’s Vector0 example incurs 100 allocations when default-constructing an array of 100 elements. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 16

- The source explains that copy assignment implemented with copy-and-swap provides the strong exception guarantee. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The source explains that copying a derived object by value through its polymorphic base type can slice the object and change its virtual behavior. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 17

- In C++, a virtual call during construction dispatches according to the part of the object constructed so far. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines recommend that a container compare equal to its copy when value semantics are meaningful for the type. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 18

- A C++ lambda expression creates a callable function object. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines recommend class hierarchies for concepts that already have a hierarchical structure. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 19

- Interface inheritance lets developers add or modify derived classes without affecting users of the base classes. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- A virtual clone function can preserve the most-derived type when copying a polymorphic object and return an owning pointer to the copy. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 20

- In C++, iostream combines the input and output interfaces and synchronizes their use on a single stream. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- A C++ using declaration can bring a base class's overloads into scope alongside a derived class member function of the same name. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 21

- A pointer dynamic_cast returns a null pointer when the object lacks the requested class in its hierarchy. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- All members of a C++ union begin at the same memory address. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 22

- A C++ union can save memory by letting objects of different types share storage when their lifetimes do not overlap. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- C++ enumerations define types whose named constants represent a set of integer values. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 23

- The C++ guidelines describe RAII wrappers that acquire resources during construction and release them during destruction. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines recommend representing arrays with owning containers or non-owning spans, which carry enough information for bounds checks. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 24

- The guidelines recommend span for array parameters because it preserves size information when passing a sequence to a function. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines explain that passing a unique_ptr by value documents and enforces the transfer of ownership to the called function. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 25

- The C++ guidelines recommend suitable abstractions because they can make code shorter and clearer. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The C++ guidelines explain that a declaration introduces a name into a scope. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 26

- The C++ guidelines recommend one declaration per line to improve readability and reduce grammar-related mistakes. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines explain that using auto places the declared name in a consistent position and avoids repeating a type the compiler already knows. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 27

- In C++, direct initialization with braces can invoke an explicit constructor. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines recommend std::unique_ptr to prevent memory leaks when a function returns early or throws an exception. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 28

- The guidelines describe span as a type that checks array access against its bounds at runtime. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines state that C++17 leaves the evaluation order of function arguments unspecified. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 29

- Modifying an object declared const in C++ results in undefined behavior. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- In the source’s slicing example, copying a Circle into a Shape preserves only the Shape portion. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 30

- C++ brace initialization protects built-in types from narrowing conversions and reinterpretation. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The source explains that dereferencing an invalid C++ pointer is undefined behavior and identifies crashes, incorrect results, and memory corruption as possible effects. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 31

- In the C++ example, the unnamed lock_guard releases the mutex at the end of the statement. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines recommend unsigned types for bit manipulation to avoid complications from sign bits. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 32

- The performance rules target developers who need high performance or low latency. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guide recommends using a profiler to identify which parts of a system are performance critical. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 33

- The C++ guidelines explain that cache algorithms favor simple, typically linear access to adjacent data. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The C++ guidelines explain that threads can execute sections of a program independently while sharing memory. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 34

- Clang’s Thread Sanitizer tracks memory accesses at runtime to detect data races that occur during the instrumented execution. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The concurrency guidelines focus on threads that communicate by sharing data. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 35

- The guidelines illustrate how a fixed set of worker threads can process queued messages, avoiding the cost of creating a thread for each message. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- In the synchronized queue example, a consumer that wakes to find the queue empty resumes waiting until work is available. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 36

- The source describes vectorization as applying the same operation to multiple elements of a data structure in parallel. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- Since C++11, initialization of function-local static variables is thread-safe. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 37

- The C++ guidelines recommend planning error handling early because a consistent strategy for errors and resource leaks is difficult to add later. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- When construction of a C++ object fails with an exception, its already constructed members are destroyed before control passes to the caller. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 38

- The guidelines recommend letting exceptions propagate to a function that can recover and using RAII to release resources during stack unwinding. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- C++ evaluates catch clauses in source order, so a base-class handler placed first can intercept exceptions intended for a derived-class handler. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 39

- The C++ guidelines recommend marking a member function const when it leaves the object's observable state unchanged. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- C++ concepts express requirements on template arguments as predicates evaluated at compile time. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 40

- C++20 concepts specify the requirements that template arguments must satisfy. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- A statically bound generic interface can use dynamic dispatch internally to provide a uniform object layout. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 41

- A C++ compiler can recognize concept refinement when a derived concept adds a required operation, such as postfix increment in the source’s iterator example. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The source’s Matrix example uses an iterator type alias to hide the vector used for internal storage. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 42

- Type erasure adds a layer of indirection by concealing type information across a compilation boundary. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- Tag dispatch selects an implementation at compile time based on properties of the argument type. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 43

- The guidelines recommend template aliases for computing types and constexpr functions for computing values at compile time. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- Including the interface header in its implementing source file lets the C++ compiler detect some declaration and definition mismatches during compilation. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 44

- The C++ guidelines recommend using namespace directives sparingly because they can cause name clashes. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The C++ guidelines say cyclic dependencies make source code harder to understand and increase compilation time. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 45

- The C++ guidelines recommend std::vector for arrays that need to resize, since it manages memory allocation. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The bounds-safety guidelines identify range-based for loops as a way to keep iteration within a container’s bounds. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 46

- The C++ iostream library supports sending stream output to memory through string streams. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines explain that cyclic dependencies between libraries complicate the build process. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 47

- The C++ guidelines recommend establishing class invariants during construction so objects are ready to use when their constructors finish. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The C++ guidelines group related rules into profiles so teams can adopt them gradually and target specific classes of errors. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 48

- The C++ type safety profile targets unsafe casts and union use to help prevent unintended type punning. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The Guidelines Support Library checks accesses to span elements against the span’s bounds by default. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 49

- The C++ naming and layout guidelines offer defaults for projects without external style constraints. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines recommend keeping comments brief because verbosity slows comprehension and makes source code harder to read. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 50

- The open-source C++ guidelines aim to support automated enforcement wherever possible. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The guidelines recommend placing const before the type because that notation is familiar to more programmers. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 51

- C++ initializes data members in the order of their declarations in the class definition, regardless of their order in the constructor initializer list. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The factory example calls a post-initialization method after constructing the object, allowing virtual calls to dispatch to derived-class overrides. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 52

- A swap that cannot fail lets a copy assignment operator commit a replacement after the temporary copy has been constructed. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- Owning resource handles can release resources in their destructors, preventing leaks when a function returns early. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 53

- The glossary defines an application binary interface for a particular combination of hardware platform and operating system. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- The glossary describes a linker as a program that combines object code files and libraries to produce an executable. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Extracted text segment 54

- A Technical Specification makes work under development available for immediate use and provides a way to gather feedback. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
- C++ templates support generic programming by parameterizing classes or functions with types or compile-time values. [Primary source](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
