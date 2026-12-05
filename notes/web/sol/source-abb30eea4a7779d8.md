---
type: document
title: "Encoding Standard"
resource: https://encoding.spec.whatwg.org/
description: Findings from the retrieved public document.
source_sha256: 7cce512ba8bb444166d0bfa5076fa4a12d72f030315e3763211a52cb13466bbb
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- The specification requires UTF-8 for new protocols and formats and for existing formats deployed in new contexts. [Primary source](https://encoding.spec.whatwg.org/)
- The specification defines a JavaScript API that exposes part of the encoding algorithms. [Primary source](https://encoding.spec.whatwg.org/)

## Extracted text segment 2

- The standard treats Latin1 and ASCII as aliases for windows-1252, so a conforming decoder maps byte 0x80 to the euro sign under either label. [Primary source](https://encoding.spec.whatwg.org/)
- An encoding index can assign the same Unicode code point to multiple pointers, while each pointer appears only once. [Primary source](https://encoding.spec.whatwg.org/)

## Extracted text segment 3

- The specification defines UTF-8 encoding and decoding algorithms for use by other standards. [Primary source](https://encoding.spec.whatwg.org/)
- TextDecoder preserves its decoder state between streaming calls so it can decode input supplied in chunks. [Primary source](https://encoding.spec.whatwg.org/)

## Extracted text segment 4

- TextEncoder.encodeInto reports progress as the number of input code units consumed and the number of bytes written to the destination. [Primary source](https://encoding.spec.whatwg.org/)
- TextEncoderStream can reassemble a surrogate pair split across input chunks before encoding it as UTF-8. [Primary source](https://encoding.spec.whatwg.org/)

## Extracted text segment 5

- The source states that its UTF-8 encoding algorithm produces the same output as the algorithm in the Unicode standard. [Primary source](https://encoding.spec.whatwg.org/)
- Legacy single-byte encodings use a shared decoder and encoder, with the lookup index determined by the selected encoding. [Primary source](https://encoding.spec.whatwg.org/)

## Extracted text segment 6

- The decode algorithm gives the byte order mark precedence over the encoding label. [Primary source](https://encoding.spec.whatwg.org/)
- The ISO-2022-JP encoder starts in ASCII and can also use Roman and jis0208 states. [Primary source](https://encoding.spec.whatwg.org/)

## Extracted text segment 7

- The standard recommends disabling encoding overrides for resources decoded as UTF-16BE or UTF-16LE. [Primary source](https://encoding.spec.whatwg.org/)
- The standard describes a decoder implementation that can put the current byte back for reprocessing. [Primary source](https://encoding.spec.whatwg.org/)
