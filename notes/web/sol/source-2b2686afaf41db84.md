---
type: document
title: "curl - How To Use"
resource: https://curl.se/docs/manpage.html
description: Findings from the retrieved public document.
source_sha256: f441245c4c32257db283435d18c9f4231e9e1a3a013942158c7b98413dc8b77a
reading_scope: Full extracted publisher body
reviewed_chunks: 20
---

## Extracted text segment 1

- curl uses libcurl to handle data transfers to and from servers. [Primary source](https://curl.se/docs/manpage.html)
- By default, curl fetches multiple URLs one at a time in the order given. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 2

- With the compressed option enabled, curl requests a supported compression format and automatically decompresses the response body. [Primary source](https://curl.se/docs/manpage.html)
- The cacert option lets curl verify a TLS peer using a specified file that can contain multiple PEM-encoded CA certificates. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 3

- Curl can read arguments from a configuration file and process them as command-line arguments. [Primary source](https://curl.se/docs/manpage.html)
- Curl's connection timeout applies to the connection phase, which typically includes DNS resolution and any required TCP, TLS, or QUIC handshakes. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 4

- The curl manual says --data-binary preserves newlines and carriage returns in the posted data. [Primary source](https://curl.se/docs/manpage.html)
- The curl manual says --doh-url selects the DNS-over-HTTPS server curl uses to resolve hostnames. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 5

- curl can make a conditional HTTP request by reading a stored ETag from a file and sending it in an If-None-Match header. [Primary source](https://curl.se/docs/manpage.html)
- The curl documentation states that the default wait for an HTTP 100-continue response is one second. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 6

- curl's Happy Eyeballs algorithm gives IPv6 a configurable head start on dual-stack hosts before starting a parallel IPv4 connection attempt. [Primary source](https://curl.se/docs/manpage.html)
- By default, curl reuses the FTP control connection's IP address for the data connection negotiated with PASV. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 7

- curl upgrades an HTTP transfer to HTTPS when the hostname has a valid entry in its HSTS cache. [Primary source](https://curl.se/docs/manpage.html)
- When HTTP/3 is requested, curl starts a separate attempt using an older HTTP version after a short delay so the transfer can proceed if HTTP/3 is slow or fails. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 8

- Curl sets the IPv4 Type of Service or IPv6 Traffic Class through its ip-tos option. [Primary source](https://curl.se/docs/manpage.html)
- The curl documentation describes local verification of retrieved data as the safeguard offered by a trustless IPFS gateway. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 9

- The curl manual says the per-transfer time limit resets on each retry. [Primary source](https://curl.se/docs/manpage.html)
- Multipath TCP lets a connection use multiple TCP streams over different network paths between the same endpoints. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 10

- The curl manual documents a default limit of 50 simultaneous transfers in parallel mode. [Primary source](https://curl.se/docs/manpage.html)
- Curl's --out-null option completes the transfer and checks the received data while discarding the response output. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 11

- With public key pinning enabled, curl extracts the public key from the server certificate and aborts the connection before exchanging data if the key differs from the configured pin. [Primary source](https://curl.se/docs/manpage.html)
- Curl's --proto-redir option limits the protocols it can use when following redirects. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 12

- By default, curl verifies that an HTTPS proxy's TLS certificate matches the proxy hostname and was signed by a CA in its certificate store. [Primary source](https://curl.se/docs/manpage.html)
- When HTTPS proxy public key pinning is enabled, curl closes the connection before exchanging data if the certificate's public key differs from the configured pin. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 13

- Curl uses HTTP CONNECT to establish a tunnel through an HTTP proxy. [Primary source](https://curl.se/docs/manpage.html)
- Curl's rate option limits the frequency at which transfers start. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 14

- When saving to a regular file, curl can remove the partial output if a transfer fails. [Primary source](https://curl.se/docs/manpage.html)
- Curl’s retry time limit is checked before each retry, so a transfer already in progress can finish after the limit expires. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 15

- Curl's --show-headers option writes response headers to the same output stream as the transferred data. [Primary source](https://curl.se/docs/manpage.html)
- Curl's --skip-existing option skips a download when the destination file already exists, even if that file is incomplete. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 16

- When curl requires TLS, it ends the connection if the transfer cannot be upgraded to TLS. [Primary source](https://curl.se/docs/manpage.html)
- TLS 1.3 early data in curl is encrypted and remains vulnerable to replay. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 17

- The curl documentation says --tlsv1.2 sets TLS 1.2 as the minimum version for connections to a remote TLS server. [Primary source](https://curl.se/docs/manpage.html)
- Curl's --trace-ids option adds transfer and connection identifiers to every trace or verbose output line. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 18

- A curl build with MultiSSL support can select a TLS backend at startup for each invocation. [Primary source](https://curl.se/docs/manpage.html)
- Curl’s write-out option displays transfer information on standard output by default after the transfer completes. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 19

- Curl resets its response header count at each redirect so the count reflects the most recent request. [Primary source](https://curl.se/docs/manpage.html)
- Curl assigns each transfer an ID that is unique among transfers using the same connection cache. [Primary source](https://curl.se/docs/manpage.html)

## Extracted text segment 20

- When curl saves output to a file, its xattr option records metadata such as the source URL in extended file attributes. [Primary source](https://curl.se/docs/manpage.html)
- Curl uses exit code 18 when a transfer completes with only part of the file. [Primary source](https://curl.se/docs/manpage.html)
