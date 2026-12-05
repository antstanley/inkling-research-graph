---
type: document
title: "RFC 5246 - The Transport Layer Security (TLS) Protocol Version 1.2"
resource: https://datatracker.ietf.org/doc/html/rfc5246
description: Findings from the retrieved public document.
source_sha256: 6a47692cee90757ff9158c4bf41a8264ab390b64382f2b233b9e8c426becaafd
reading_scope: Full extracted publisher body
reviewed_chunks: 15
---

## Extracted text segment 1

- RFC 5246 specifies TLS 1.2, which aims to protect the privacy and integrity of data exchanged between applications. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- The TLS Handshake Protocol lets clients and servers authenticate each other and agree on encryption algorithms and cryptographic keys before exchanging application data. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 2

- The TLS 1.2 specification is written primarily for protocol implementers and cryptographic analysts. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- TLS 1.2 encodes multibyte numeric values in big-endian order. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 3

- The TLS record layer protects message integrity with a keyed message authentication code. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- TLS 1.2 limits the data carried in a TLSPlaintext record to 16,384 bytes. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 4

- RFC 5246 includes a sequence number in the TLS record MAC to help detect missing, extra, or repeated records. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- RFC 5246 uses ChangeCipherSpec to signal that subsequent TLS records will use the newly negotiated cipher settings and keys. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 5

- RFC 5246 specifies that a fatal TLS alert immediately terminates the connection and requires invalidation of the session identifier. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- RFC 5246 defines close_notify as a TLS alert that tells the recipient the sender has finished sending messages on the connection. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 6

- In TLS 1.2, the handshake negotiates a session’s security parameters, including the protocol version and cipher suite. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- In TLS 1.2, a server that accepts a request to resume a cached session returns the original session ID in its ServerHello. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 7

- RFC 5246 requires a resumed TLS session to reuse the cipher suite negotiated for the original session. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- The TLS 1.2 signature_algorithms extension lists the hash and signature algorithm pairs the client is willing to verify, in descending order of preference. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 8

- RFC 5246 specifies that the TLS 1.2 server sends its certificate chain to the client in the Certificate message. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- RFC 5246 requires each subsequent certificate in the chain to directly certify the certificate immediately before it. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 9

- RFC 5246 requires the client to send an empty Certificate message when the server requests a certificate and the client has no suitable one. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- In TLS 1.2, the CertificateVerify message explicitly verifies a signing-capable client certificate and immediately follows ClientKeyExchange. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 10

- In TLS 1.2, the Finished message is the first message protected by the newly negotiated algorithms, keys, and secrets. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- RFC 5246 specifies a 48-byte TLS master secret for every key exchange method. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 11

- RFC 5246 specifies that the TLS handshake determines the security parameters the record layer uses to initialize a connection state. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- RFC 5246 defines authenticated encryption with additional data as symmetric encryption that provides both confidentiality and message integrity. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 12

- TLS sessions let multiple connections reuse cryptographic security parameters, avoiding the need to negotiate new parameters for each connection. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- RFC 5246 directs TLS implementations to verify that certificates are signed by a trusted certificate authority. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 13

- TLS is designed to secure communication between a client and a server over an insecure channel. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- The TLS handshake selects the cipher specification and generates the master secret for the session. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 14

- RFC 5246 describes TLS application data protection as using the negotiated cipher suite's symmetric encryption and authentication to preserve confidentiality and integrity. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- RFC 5246 explains that TLS record sequence numbers allow recipients to detect deleted or reordered messages. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)

## Extracted text segment 15

- RFC 5246 cites RFC 5081 for the use of OpenPGP keys in TLS authentication. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
- RFC 5246 cites a 2003 USENIX Security Symposium paper that reports remote timing attacks are practical. [Primary source](https://datatracker.ietf.org/doc/html/rfc5246)
