---
type: document
title: "JSSE Reference Guide for Java SE"
resource: https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html
description: Findings from the retrieved public document.
source_sha256: f2f2c485b4d3b3fdbfe425d937f12f33cf227f83daf7518dbd57a07d32bbce5d
reading_scope: Full extracted publisher body
reviewed_chunks: 16
---

## Extracted text segment 1

- JSSE provides a Java framework and implementation for SSL and TLS to protect network communications. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- JDK 5.0 introduced the nonblocking SSLEngine API so implementations could choose their own I/O methods. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 2

- The handshake derives connection-specific encryption and integrity keys from the session's key agreement secrets. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- A message authentication code uses a secret key to check the integrity of data in transit or in storage. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 3

- The SSL client advertises its supported cipher suites, and the server selects a suite that both endpoints support. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- A certificate authority digitally signs a public key certificate that identifies the subject and provides the subject’s public key. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 4

- During TLS renegotiation, handshake messages and application data share the existing encrypted session until a new session is established. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- Applications using raw SSLSocket or SSLEngine connections are responsible for verifying that the expected hostname matches the peer’s certificate. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 5

- SSLEngine encapsulates an SSL/TLS state machine and processes inbound and outbound byte buffers supplied by the application. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- During the initial handshake, SSLEngine generates and consumes handshake data while the application transports that data. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 6

- An orderly TLS shutdown requires sending close messages before closing the underlying transport. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- An SSLSession represents the security context negotiated by the two peers of an SSLSocket or SSLEngine connection. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 7

- A TrustManager decides whether to trust a secure socket peer’s authentication credentials. A rejection terminates the connection. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- Java SE 7 introduced X509ExtendedTrustManager with connection-sensitive trust checks and endpoint verification at the TLS layer. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 8

- In Java SE 7, both the PKIX and SunX509 TrustManagerFactory algorithms return an X509ExtendedTrustManager instance. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- X509ExtendedKeyManager supports connection-specific client and server key selection using the key type, allowed issuers, and current SSLEngine. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 9

- X.509 public key certificates are the default authentication mechanism for SSL and TLS. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- Java SE 7 introduced AlgorithmConstraints to check whether an algorithm or key is permitted for a given cryptographic function. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 10

- When an application requests an algorithm without naming a provider, Java searches providers in preference order and uses the first matching implementation. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- The default SSLContext in the JSSE reference implementation initializes with a default KeyManager and a TrustManager. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 11

- The JSSE reference implementation associates its default SSL socket factories with a default SSLContext initialized with a KeyManager and a TrustManager. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- SunJSSE enables secure renegotiation by default when both the client and server support RFC 5746. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 12

- RFC 5746 lets TLS clients signal support for secure renegotiation in the initial ClientHello using either the Signaling Cipher Suite Value or the Renegotiation Info extension. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- In Java SE 6, SunJSSE delegates all cryptographic operations to the Java Cryptography Extension. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 13

- According to the JSSE documentation, an SSL handshake can fail when the client and server have no enabled cipher suite in common. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- The JSSE documentation identifies an incorrect system clock as a possible cause of a certificate exception because it can make a certificate appear to fall outside its validity period. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 14

- Starting with Java SE 7, the JSSE client includes the requested virtual host name in the first message of the SSL handshake. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- The javax.net.debug system property controls JSSE-specific dynamic debug tracing, with options for handshake messages and session activity. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 15

- The JSSE examples cover two ways to establish secure connections in Java, using the socket-level API or the standard URL API for HTTPS. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- SSLEngineSimpleDemo uses one loop to drive two TLS engines through a handshake, application data transfer, and connection shutdown. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)

## Extracted text segment 16

- The JSSE example places the server’s private key in a JKS keystore and its self-signed certificate in the client’s truststore. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
- The example configures the client to authenticate the server. [Primary source](https://docs.oracle.com/javase/7/docs/technotes/guides/security/jsse/JSSERefGuide.html)
