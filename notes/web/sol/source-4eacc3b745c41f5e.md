---
type: document
title: "MessagePack: It's like JSON. but fast and small."
resource: https://msgpack.org/
description: Findings from the retrieved public document.
source_sha256: 23af0e74b9307951cafe73af43914f31a21784dcb40dbc5f31cacab57366c55d
reading_scope: Full extracted publisher body
reviewed_chunks: 35
---

## Extracted text segment 1

- MessagePack represents small integers using one byte each. [Primary source](https://msgpack.org/)
- The source reports that more than 50 programming languages and environments support MessagePack. [Primary source](https://msgpack.org/)

## Extracted text segment 2

- MsgPack uses its timespec object to serialize and deserialize timestamps. [Primary source](https://msgpack.org/)
- The Unpacker's format-specific methods check for index overflow and type mismatches during deserialization. [Primary source](https://msgpack.org/)

## Extracted text segment 3

- The Arduino MessagePack library provides a function that identifies the next value’s type while leaving the stream position unchanged. [Primary source](https://msgpack.org/)
- According to the CMP documentation, the C library implements version 5 of the MessagePack specification. [Primary source](https://msgpack.org/)

## Extracted text segment 4

- MPack's Node API decodes MessagePack data into an immutable tree of dynamically typed nodes. [Primary source](https://msgpack.org/)
- CWPack processes data in memory buffers and calls user-defined handlers when a packing buffer fills or an unpacking buffer needs a refill. [Primary source](https://msgpack.org/)

## Extracted text segment 5

- MPack can serialize a MessagePack object model to either a byte array or a stream. [Primary source](https://msgpack.org/)
- The LsMsgPack parser tracks byte offsets and errors as it parses MessagePack data. [Primary source](https://msgpack.org/)

## Extracted text segment 6

- MessagePack for C# includes built-in support for LZ4 compression. [Primary source](https://msgpack.org/)
- MessagePack for C# serializes objects as arrays when all member keys are integer indexes. [Primary source](https://msgpack.org/)

## Extracted text segment 7

- MessagePack for C# serializes union values as arrays with two elements. [Primary source](https://msgpack.org/)
- The MessagePack for C# typeless API embeds type information in serialized data so callers can omit explicit type arguments. [Primary source](https://msgpack.org/)

## Extracted text segment 8

- The source reports a mean serialization time of 84.11 nanoseconds for MessagePack for C# in IntKey mode. [Primary source](https://msgpack.org/)
- In MessagePack for C#, Lz4Block compresses the entire serialized sequence into one LZ4 block. [Primary source](https://msgpack.org/)

## Extracted text segment 9

- MessagePack for C# provides extension points for customizing serialization of user-defined types. [Primary source](https://msgpack.org/)
- The high-level MessagePack API uses an internal memory pool to reduce allocations. [Primary source](https://msgpack.org/)

## Extracted text segment 10

- MessagePackReader automatically supports both the old and new versions of the MessagePack specification. [Primary source](https://msgpack.org/)
- CompositeResolver combines resolvers and formatters in an ordered list so their behavior can be reused or overridden. [Primary source](https://msgpack.org/)

## Extracted text segment 11

- MessagePack for C# supports ahead-of-time formatter generation for strict AOT environments such as Xamarin and Unity IL2CPP. [Primary source](https://msgpack.org/)
- GoodForm is a form validation library that supports serialization and deserialization in both MessagePack and JSON. [Primary source](https://msgpack.org/)

## Extracted text segment 12

- msgpack11 is a C++11 library that parses and serializes MessagePack data. [Primary source](https://msgpack.org/)
- clojure-msgpack offers a streaming API for reading and writing MessagePack data through byte streams. [Primary source](https://msgpack.org/)

## Extracted text segment 13

- The Dart library requires developers to write message classes by hand and define methods that convert between each message and its list of fields. [Primary source](https://msgpack.org/)
- Msgpax provides a Plug parser for requests whose bodies are encoded in MessagePack. [Primary source](https://msgpack.org/)

## Extracted text segment 14

- MessagePack.FSharpExtensions extends MessagePack-CSharp to support F# types such as options, lists, maps, sets, and discriminated unions. [Primary source](https://msgpack.org/)
- The msgp code generator produces MessagePack serialization methods for every exported type declared in a Go source file. [Primary source](https://msgpack.org/)

## Extracted text segment 15

- The jackson-dataformat-msgpack library extends Jackson's streaming API to read and write MessagePack data. [Primary source](https://msgpack.org/)
- The msgpack-lite library provides a streaming interface for encoding and decoding MessagePack data. [Primary source](https://msgpack.org/)

## Extracted text segment 16

- Msgpack-lite supports custom codecs that serialize and deserialize instances of user-defined classes. [Primary source](https://msgpack.org/)
- Msgpackr encodes JavaScript objects as MessagePack maps by default. [Primary source](https://msgpack.org/)

## Extracted text segment 17

- Enabling structuredClone in msgpackr preserves object identity when serializing cyclic references. [Primary source](https://msgpack.org/)
- Msgpackr streams encode each record structure on first use and reference it in later messages. [Primary source](https://msgpack.org/)

## Extracted text segment 18

- Msgpackr's DECIMAL_FIT option uses 32-bit floats for non-integers whose significant decimal digits can be recovered unambiguously through rounding during decoding. [Primary source](https://msgpack.org/)
- The source reports 84,580 unpack operations per second for msgpackr with shared structures in its Node 15 benchmark. [Primary source](https://msgpack.org/)

## Extracted text segment 19

- The encode function serializes one MessagePack object and returns its bytes as a Uint8Array. [Primary source](https://msgpack.org/)
- The library documentation reports that reusing an Encoder instance was about 20% faster than calling encode() in its benchmark. [Primary source](https://msgpack.org/)

## Extracted text segment 20

- The JavaScript MessagePack library encodes both null and undefined as nil and decodes nil as null. [Primary source](https://msgpack.org/)
- The what-the-pack dictionary feature replaces registered object keys with shorter integer codes during encoding and restores the original strings during decoding. [Primary source](https://msgpack.org/)

## Extracted text segment 21

- MoshiPack uses Moshi type adapters to serialize and deserialize MessagePack data in Kotlin projects. [Primary source](https://msgpack.org/)
- The Lua MessagePack encoder uses the MessagePack string type for valid UTF-8 and the binary type for other Lua strings. [Primary source](https://msgpack.org/)

## Extracted text segment 22

- The msgpack-nim documentation reports that 1,000 automatically generated Haskell QuickCheck tests run on every commit. [Primary source](https://msgpack.org/)
- By default, msgpack4nim serializes objects and tuples as MessagePack arrays of field values. [Primary source](https://msgpack.org/)

## Extracted text segment 23

- The msgpack4nim serializer selects the valid encoding that uses the fewest bytes. [Primary source](https://msgpack.org/)
- With automatic detection enabled, the msgpack-response middleware checks the Accept header and can encode ExpressJS JSON responses as MessagePack. [Primary source](https://msgpack.org/)

## Extracted text segment 24

- By default, the packer encodes PHP arrays with consecutive integer keys starting at zero as MessagePack arrays and encodes all other PHP arrays as MessagePack maps. [Primary source](https://msgpack.org/)
- MessagePack extensions in the library handle both encoding and decoding of extension values. [Primary source](https://msgpack.org/)

## Extracted text segment 25

- The source presents a benchmark that compares the MessagePack library with the PECL extension. [Primary source](https://msgpack.org/)
- The source reports running the library and PECL comparison for three rounds with 100,000 iterations. [Primary source](https://msgpack.org/)

## Extracted text segment 26

- The MessagePack benchmark example reports three rounds and an iteration setting of 100,000. [Primary source](https://msgpack.org/)
- The JIT benchmark example reports aggregate results of 0.9642, 1.0909, 0.8224, and 0.7213 in table order. [Primary source](https://msgpack.org/)

## Extracted text segment 27

- Data::MessagePack converts Perl data structures to MessagePack and decodes MessagePack back into Perl data structures. [Primary source](https://msgpack.org/)
- The Python MessagePack streaming unpacker can decode multiple serialized objects from a single stream. [Primary source](https://msgpack.org/)

## Extracted text segment 28

- u-msgpack-python encodes and decodes MessagePack data using a pure Python implementation. [Primary source](https://msgpack.org/)
- ormsgpack can serialize application-defined types through a default callback that converts them to supported values. [Primary source](https://msgpack.org/)

## Extracted text segment 29

- ormsgpack's OPT_NAIVE_UTC option treats datetime objects without timezone information as UTC during serialization. [Primary source](https://msgpack.org/)
- ormsgpack keeps a process-wide cache of map keys to reduce memory use by reusing strings. [Primary source](https://msgpack.org/)

## Extracted text segment 30

- ormsgpack encodes and decodes 64-bit integers by default. [Primary source](https://msgpack.org/)
- ormsgpack directly serializes Pydantic BaseModel instances. [Primary source](https://msgpack.org/)

## Extracted text segment 31

- The source reports that the ormsgpack and msgpack benchmarks ran under Python 3.7.9 on an Azure Linux virtual machine. [Primary source](https://msgpack.org/)
- txmsgpackrpc uses Twisted to support asynchronous MessagePack RPC servers and clients in Python. [Primary source](https://msgpack.org/)

## Extracted text segment 32

- The UDP multicast RPC example reports receiving replies from five peers. [Primary source](https://msgpack.org/)
- RcppMsgPack converts MessagePack extension values into R raw vectors with attributes that record the extension type. [Primary source](https://msgpack.org/)

## Extracted text segment 33

- The msgpack-cli command-line tool converts between JSON and MessagePack in both directions. [Primary source](https://msgpack.org/)
- MessagePack.swift supports both Apple platforms and Linux. [Primary source](https://msgpack.org/)

## Extracted text segment 34

- MessagePack uses one byte to encode small integers. [Primary source](https://msgpack.org/)
- In lax parsing mode, msgpack-tools accepts comments and trailing commas in JSON input. [Primary source](https://msgpack.org/)

## Extracted text segment 35

- msgpack-inspect is a command-line tool for examining data serialized with MessagePack. [Primary source](https://msgpack.org/)
- zerorpc implements remote procedure calls using ZeroMQ and MessagePack. [Primary source](https://msgpack.org/)
