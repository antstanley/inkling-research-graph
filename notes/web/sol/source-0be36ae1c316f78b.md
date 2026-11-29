---
type: document
title: "codec package - github.com/ugorji/go/codec - Go Packages"
resource: https://pkg.go.dev/github.com/ugorji/go/codec
description: Findings from the retrieved public document.
source_sha256: 70cd619670ceb3849a7c67f4fd754a5087944f251246a4f812d89cef69e139d0
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The Go codec package supports serialization in Binc, MessagePack, CBOR, and JSON. [Primary source](https://pkg.go.dev/github.com/ugorji/go/codec)
- The package documentation reports a 20–50% performance improvement over v1.2. [Primary source](https://pkg.go.dev/github.com/ugorji/go/codec)

## Extracted text segment 2

- Canonical encoding produces the same byte sequence for a given value, including maps whose iteration order can vary. [Primary source](https://pkg.go.dev/github.com/ugorji/go/codec)
- The documentation reports 20–50% performance improvements over v1.2 from generated fast paths and explicit monomorphization. [Primary source](https://pkg.go.dev/github.com/ugorji/go/codec)

## Extracted text segment 3

- The documentation says NewDecoderBytes reads directly from a byte slice without copying the input. [Primary source](https://pkg.go.dev/github.com/ugorji/go/codec)
- Canonical encoding sorts map keys to produce a consistent byte sequence for the same map. [Primary source](https://pkg.go.dev/github.com/ugorji/go/codec)

## Extracted text segment 4

- A configured encoding handle can be shared across multiple encoders and decoders. [Primary source](https://pkg.go.dev/github.com/ugorji/go/codec)
- NewEncoderBytes creates an encoder that writes directly into a byte slice. [Primary source](https://pkg.go.dev/github.com/ugorji/go/codec)

## Extracted text segment 5

- Types that implement Selfer provide their own encoding and decoding methods. [Primary source](https://pkg.go.dev/github.com/ugorji/go/codec)
- The SimpleHandle format starts each encoded value with a descriptor byte. [Primary source](https://pkg.go.dev/github.com/ugorji/go/codec)
