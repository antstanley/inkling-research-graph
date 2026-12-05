---
type: document
title: "RFC 8878 - Zstandard Compression and the 'application/zstd' Media Type"
resource: https://datatracker.ietf.org/doc/html/rfc8878
description: Findings from the retrieved public document.
source_sha256: 78ddf6be681b48be46c33476eec64aaeee28c6e46c02115eae89e35343839e7b
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- RFC 8878 describes Zstandard lossless compression and registers a media type, content encoding, and structured syntax suffix for transporting compressed content via MIME. [Primary source](https://datatracker.ietf.org/doc/html/rfc8878)
- Zstandard frames can be decompressed independently. When frames are concatenated, decoding them yields their uncompressed contents in frame order. [Primary source](https://datatracker.ietf.org/doc/html/rfc8878)

## Extracted text segment 2

- The optional Dictionary_ID field identifies the dictionary needed to decode the frame. [Primary source](https://datatracker.ietf.org/doc/html/rfc8878)
- Each frame uses the same size limit for both compressed and decompressed blocks. The limit is the smaller of the window size and 128 KB. [Primary source](https://datatracker.ietf.org/doc/html/rfc8878)

## Extracted text segment 3

- Each compressed-block sequence copies literal bytes first, then copies matching bytes from previously decoded data. [Primary source](https://datatracker.ietf.org/doc/html/rfc8878)
- The zstd decoder reads FSE bitstreams in the opposite direction from the compressor's write order. [Primary source](https://datatracker.ietf.org/doc/html/rfc8878)

## Extracted text segment 4

- Zstandard skippable frames carry user-defined metadata within a stream of concatenated frames. [Primary source](https://datatracker.ietf.org/doc/html/rfc8878)
- Zstandard decodes FSE bitstreams from end to beginning because the decoder carries state across symbols. [Primary source](https://datatracker.ietf.org/doc/html/rfc8878)

## Extracted text segment 5

- Zstandard decoders read Huffman-coded bitstreams from the end to recover symbols in their original order. [Primary source](https://datatracker.ietf.org/doc/html/rfc8878)
- Zstandard dictionaries are supplied separately from compressed data, and the dictionary ID identifies which dictionary to use. [Primary source](https://datatracker.ietf.org/doc/html/rfc8878)

## Extracted text segment 6

- Appendix A provides predefined FSE decoding tables for literal lengths, match lengths, and offsets so implementers can verify the tables their code generates. [Primary source](https://datatracker.ietf.org/doc/html/rfc8878)
- The revision to RFC 8478 clarifies that the Zstandard content checksum is always four bytes long. [Primary source](https://datatracker.ietf.org/doc/html/rfc8878)
