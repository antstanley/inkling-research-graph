---
type: document
title: "MD5 considered harmful today"
resource: https://marc-stevens.nl/research/hashclash/rogue-ca/
description: Findings from the retrieved public document.
source_sha256: 889fd6dbde95dd8649d0aa58b02e6b1dd67dd13d4a76c4e1d145ff331a5f2b47
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- The researchers report that their proof of concept produced a rogue certification authority certificate trusted by all common web browsers at the time. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)
- The researchers recommend retiring MD5 for digital signatures to address the certificate infrastructure vulnerability. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)

## Extracted text segment 2

- An X.509 certificate binds a public key to its owner's identity through a signature that can be verified with the issuing CA's public key. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)
- The source reports that two X.509 certificates with different identities and public keys shared a CA signature because their signed portions had the same MD5 digest. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)

## Extracted text segment 3

- The researchers report collecting more than 100,000 SSL certificates in a week, about 30,000 of which were signed by certificate authorities trusted by Firefox. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)
- The researchers report that about 9,000 certificates in the Firefox-trusted sample were signed using MD5 and that RapidSSL issued 97% of those. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)

## Extracted text segment 4

- The authors report that the demonstration certificate was backdated so common browsers would reject it as expired under normal clock settings. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)
- The source explains that the X.509 path length constraint caps the number of intermediate certificate authority levels below a CA. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)

## Extracted text segment 5

- The source reports that the two certificates shared the same MD5 digest for their signed portions even though those portions differed. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)
- The researchers say they backdated the demonstration certificate so browsers would treat it as expired. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)

## Extracted text segment 6

- The researchers made their colliding certificates available for download so others could verify the reported result. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)
- The researchers recommended that certification authorities stop using MD5 to issue new certificates. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)

## Extracted text segment 7

- The researchers say their certificate collision result applies specifically to digital certificates signed using MD5. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)
- The researchers recommend that certificate authorities replace MD5 with a stronger hash function such as SHA-2. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)

## Extracted text segment 8

- The bibliography cites research on using randomized hashing to strengthen digital signatures. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)
- The bibliography lists a CRYPTO 2009 paper reporting the creation of a rogue certificate authority certificate. [Primary source](https://marc-stevens.nl/research/hashclash/rogue-ca/)
