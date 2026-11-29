---
type: document
title: "zlib 1.4 Manual"
resource: http://www.zlib.net/manual.html
description: Findings from the retrieved public document.
source_sha256: 67d327911df9491328c92fa792e65742e68db8124e4d8b6240771e100922b215
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- zlib compresses and decompresses data in memory. [Primary source](http://www.zlib.net/manual.html)
- zlib's default in-memory format encloses a deflate stream in a wrapper specified by RFC 1950. [Primary source](http://www.zlib.net/manual.html)

## Extracted text segment 2

- The inflate function decompresses data until the input buffer is empty or the output buffer is full. [Primary source](http://www.zlib.net/manual.html)
- For gzip streams, inflate checks the CRC-32 of the decompressed output against the checksum stored in the gzip trailer. [Primary source](http://www.zlib.net/manual.html)

## Extracted text segment 3

- In zlib, memLevel controls how much memory is allocated to the internal compression state. [Primary source](http://www.zlib.net/manual.html)
- When using a preset dictionary, the compressor and decompressor must use identical dictionary data. [Primary source](http://www.zlib.net/manual.html)

## Extracted text segment 4

- The zlib documentation says deflateSetHeader supplies gzip header metadata when deflateInit2 requests a gzip stream. [Primary source](http://www.zlib.net/manual.html)
- The zlib documentation says inflateCopy duplicates a decompression stream's state, which can support random access in a large stream. [Primary source](http://www.zlib.net/manual.html)

## Extracted text segment 5

- inflateBack() decompresses a raw deflate stream in one call using callbacks for input and output. [Primary source](http://www.zlib.net/manual.html)
- compressBound() gives an upper bound on compressed output size for a given input length, which callers can use to allocate the destination buffer. [Primary source](http://www.zlib.net/manual.html)

## Extracted text segment 6

- The library provides a stdio-like interface for reading and writing gzip files. [Primary source](http://www.zlib.net/manual.html)
- gzread decompresses every gzip stream in a file containing concatenated streams. [Primary source](http://www.zlib.net/manual.html)

## Extracted text segment 7

- The zlib function gzread() can read concatenated gzip streams. [Primary source](http://www.zlib.net/manual.html)
- The zlib function adler32_combine() computes the Adler-32 checksum of two concatenated byte sequences from their individual checksums and the length of the second sequence. [Primary source](http://www.zlib.net/manual.html)
