---
type: document
title: "PICS Signed Labels (DSig) 1.0 Specification"
resource: https://www.w3.org/TR/1998/REC-DSig-label-19980527/
description: Findings from the retrieved public document.
source_sha256: 69ecbc8314b767137281e6c3515bbb3a79fa2270434eae7cac18548c36eb261a
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The W3C specification extends PICS 1.1 labels so they can be digitally signed. [Primary source](https://www.w3.org/TR/1998/REC-DSig-label-19980527/)
- DSig 1.0 commonly uses cryptographic hashes to link a signature label to the resource it describes. [Primary source](https://www.w3.org/TR/1998/REC-DSig-label-19980527/)

## Extracted text segment 2

- The DSig 1.0 resinfo extension lets recipients use hashes to verify that their copy of a resource matches the resource described by the label. [Primary source](https://www.w3.org/TR/1998/REC-DSig-label-19980527/)
- A PICS 1.1 label qualifies as a DSig 1.0 Signature Label when it includes the sigblock extension. [Primary source](https://www.w3.org/TR/1998/REC-DSig-label-19980527/)

## Extracted text segment 3

- The DSig 1.0 Signature Block Extension uses digital signatures to protect labels and records which parts of a label were signed. [Primary source](https://www.w3.org/TR/1998/REC-DSig-label-19980527/)
- A DSig 1.0 signature block can carry multiple parallel signatures in separate Signature sections. [Primary source](https://www.w3.org/TR/1998/REC-DSig-label-19980527/)

## Extracted text segment 4

- Signing and verifying applications use the same canonical form because equivalent PICS labels can otherwise produce different hashes. [Primary source](https://www.w3.org/TR/1998/REC-DSig-label-19980527/)
- DSig supports multiple parallel signatures on a single PICS 1.1 label by storing several Signature fields in its sigblock extension. [Primary source](https://www.w3.org/TR/1998/REC-DSig-label-19980527/)

## Extracted text segment 5

- Truncating a DSig 1.0 label after signing invalidates its signature. [Primary source](https://www.w3.org/TR/1998/REC-DSig-label-19980527/)
- DSig 1.0 labels are compatible with the transport methods defined for PICS 1.1 labels. [Primary source](https://www.w3.org/TR/1998/REC-DSig-label-19980527/)
