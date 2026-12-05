---
type: document
title: "ARCHIVED PUBLICATION"
resource: https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf
description: Findings from the retrieved public document.
source_sha256: c1af110c7b6b733fd6f486024da7a47fe865d85c221718141a879b768cafa71c
reading_scope: Full extracted publisher body
reviewed_chunks: 14
---

## Extracted text segment 1

- FIPS 180-2 specifies hash algorithms that produce message digests, which the standard says range from 160 to 512 bits depending on the algorithm. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- The standard requires NIST validation for hash algorithm implementations to qualify as compliant. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 2

- The standard describes message digests as a way to check integrity because a change to the message is highly likely to change its digest. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- The standard divides each hash algorithm into preprocessing, which prepares the message and initializes values, and hash computation, which uses the prepared message to derive the digest. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 3

- SHA-256 uses six logical functions that operate on 32-bit words and each return a 32-bit word. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- SHA-384 uses the same computation as SHA-512 with a different initial hash value and truncates the final result to 384 bits. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 4

- The specification defines the SHA-512 message schedule as 80 words of 64 bits each. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- The specification defines the SHA-384 digest as the leftmost 384 bits of its final hash value. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 5

- The long-message SHA-1 example uses one million copies of the ASCII lowercase letter a as input. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- The SHA-256 example pads the 24-bit ASCII message abc to a single block. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 6

- The SHA-256 example shows that padding a 448-bit ASCII message produces two message blocks. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- The source reports a 256-bit SHA-256 digest for a message made up of one million lowercase a characters. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 7

- The source’s SHA-512 example pads a 24-bit message to a single block. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- The source tabulates the eight SHA-512 working variables in hexadecimal after each compression round. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 8

- The SHA-512 example shows that padding the 896-bit message produces two blocks. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- The example computes the intermediate hash after the first block by adding each final working value to its corresponding initial hash word. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 9

- The source uses one million copies of the lowercase letter a as the input for its long-message SHA-512 example. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- In the source’s SHA-384 example, the 24-bit ASCII input becomes a single block after padding. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 10

- The single-block SHA-384 example keeps the leftmost 384 bits of the final hash value as the message digest. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- The multi-block SHA-384 example uses a 896-bit ASCII message that occupies two blocks after padding. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 11

- The source reports the intermediate hash H(1) after processing the first message block. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- The source assigns the 16 words of the second padded message block to message schedule entries W0 through W15. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 12

- SHA-384 produces its message digest by retaining the leftmost 384 bits of the final hash value. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- The FIPS 180-2 change notice adds SHA-224 to the Secure Hash Standard. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 13

- The standard supports interoperability by defining a consistent way to shorten a hash digest using its leftmost bits. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- The SHA-224 worked example shows that padding the 448-bit input produces two message blocks. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)

## Extracted text segment 14

- The second padded message block supplies the first 16 words of the message schedule. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
- The source gives a SHA-224 digest for a message consisting of one million copies of the ASCII character a. [Primary source](https://csrc.nist.gov/files/pubs/fips/180-2/upd1/final/docs/fips180-2withchangenotice.pdf)
