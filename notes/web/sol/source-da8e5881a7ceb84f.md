---
type: document
title: "curl - Changes"
resource: https://curl.se/changes.html
description: Findings from the retrieved public document.
source_sha256: 7114062135a7eb9f3194a9c512d508016a8f1fbbfdaab00f1643de2107a3ba4a
reading_scope: Full extracted publisher body
reviewed_chunks: 65
---

## Extracted text segment 1

- The curl changelog reports that implicit FTPS now requires TLS on the data connection. [Primary source](https://curl.se/changes.html)
- The curl changelog reports that HTTP/2 limits the number of headers and trailers. [Primary source](https://curl.se/changes.html)

## Extracted text segment 2

- The curl 8.22.0 release notes list support for HTTP Message Signatures as defined by RFC 9421. [Primary source](https://curl.se/changes.html)
- The curl release notes describe adding directory listing support for the file protocol on Windows. [Primary source](https://curl.se/changes.html)

## Extracted text segment 3

- The curl 8.21.0 changelog lists HTTP/3 proxy support for CONNECT and MASQUE CONNECT-UDP with ngtcp2. [Primary source](https://curl.se/changes.html)
- The changelog records a privacy fix that masks OAuth bearer tokens in trace logs. [Primary source](https://curl.se/changes.html)

## Extracted text segment 4

- The curl 8.20.0 release notes say the Alt-Svc list is capped at 5,000 entries. [Primary source](https://curl.se/changes.html)
- The curl 8.20.0 release notes say the build requires CMake 3.18 or newer. [Primary source](https://curl.se/changes.html)

## Extracted text segment 5

- The curl 8.19.0 release notes list initial support for MQTT over TLS. [Primary source](https://curl.se/changes.html)
- The curl 8.19.0 release notes describe a Windows build option that lets curl use the native certificate authority store. [Primary source](https://curl.se/changes.html)

## Extracted text segment 6

- The curl 8.18.0 release notes list OpenSSL 3.0.0 as the new minimum supported version. [Primary source](https://curl.se/changes.html)
- The release notes record a fix for curl's progress meter when transfers run in parallel. [Primary source](https://curl.se/changes.html)

## Extracted text segment 7

- The curl changelog records a fix for SFTP range downloads that applies to both SSH backends. [Primary source](https://curl.se/changes.html)
- The curl changelog lists support for Apple SecTrust configurations among the changes in version 8.17.0. [Primary source](https://curl.se/changes.html)

## Extracted text segment 8

- Curl's CMake build generates the source list for the "all" examples target dynamically. [Primary source](https://curl.se/changes.html)
- Curl's OpenSSL backend skips TLS session resumption when certificate status verification is enabled. [Primary source](https://curl.se/changes.html)

## Extracted text segment 9

- The curl 8.16.0 release notes specify TLS 1.2 as the default minimum version. [Primary source](https://curl.se/changes.html)
- Curl can retain a partially downloaded file after a failure so a retry can resume the transfer automatically. [Primary source](https://curl.se/changes.html)

## Extracted text segment 10

- The curl 8.15.0 release notes record the removal of TLS support for Secure Transport and BearSSL. [Primary source](https://curl.se/changes.html)
- The curl release notes report that the command-line tool can read standard input without blocking on Windows. [Primary source](https://curl.se/changes.html)

## Extracted text segment 11

- The curl 8.14.0 release notes list a WebSocket option that lets callers disable automatic pong replies. [Primary source](https://curl.se/changes.html)
- The curl 8.14.1 release notes describe a test change that waits for the port file to be complete. [Primary source](https://curl.se/changes.html)

## Extracted text segment 12

- The curl 8.13.0 release notes list support for reading URLs from a file with the --url option. [Primary source](https://curl.se/changes.html)
- The changelog records a fix to prevent integer overflow when calculating the total transfer size. [Primary source](https://curl.se/changes.html)

## Extracted text segment 13

- The curl 8.12.0 release notes say the --variable option gained byte range support when reading from a file. [Primary source](https://curl.se/changes.html)
- The curl 8.12.1 release notes say the project added CMake integration tests and runs them in CI. [Primary source](https://curl.se/changes.html)

## Extracted text segment 14

- The curl changelog lists libpsl as a required dependency by default in CMake builds. [Primary source](https://curl.se/changes.html)
- The curl 8.11.1 changelog says cookie names are treated as case-sensitive. [Primary source](https://curl.se/changes.html)

## Extracted text segment 15

- The curl 8.11.0 release notes list WebSocket support as an official feature. [Primary source](https://curl.se/changes.html)
- The release notes report that CMake can build curl's tests in unity mode. [Primary source](https://curl.se/changes.html)

## Extracted text segment 16

- The curl 8.10.0 release notes say the progress bar adjusts when the terminal width changes. [Primary source](https://curl.se/changes.html)
- The curl 8.10.1 release notes document a fix for end-of-stream forwarding during HTTP/2 uploads from standard input. [Primary source](https://curl.se/changes.html)

## Extracted text segment 17

- The release notes report an OpenSSL fix for a data race when threads share an SSL session. [Primary source](https://curl.se/changes.html)
- The curl 8.9.1 release notes list a fix for transfer speed limiting on 32-bit systems. [Primary source](https://curl.se/changes.html)

## Extracted text segment 18

- curl 8.8.0 added support for directory listings in the file protocol. [Primary source](https://curl.se/changes.html)
- curl's continuous integration checks that release tarballs can be reproduced. [Primary source](https://curl.se/changes.html)

## Extracted text segment 19

- The curl 8.7.1 release notes report a fix for an empty tool_hugehelp.c file. [Primary source](https://curl.se/changes.html)
- The curl 8.7.0 release notes say CURLINFO_USED_PROXY returns a boolean indicating whether a proxy was used. [Primary source](https://curl.se/changes.html)

## Extracted text segment 20

- The curl 8.5.0 release notes mark ngtcp2-based HTTP/3 builds as stable. [Primary source](https://curl.se/changes.html)
- The changelog reports a fix for upload rate limiting and the addition of test cases. [Primary source](https://curl.se/changes.html)

## Extracted text segment 21

- The curl 8.4.0 release notes describe added support for IPFS protocols through an HTTP gateway. [Primary source](https://curl.se/changes.html)
- The curl 8.3.0 release notes list support for loading system CA certificates with wolfSSL. [Primary source](https://curl.se/changes.html)

## Extracted text segment 22

- The curl 8.2.1 release notes report a fix for a regression in how HTTP/2 handles the end of an upload. [Primary source](https://curl.se/changes.html)
- The curl changelog reports that Schannel verifies the hostname independently of certificate verification. [Primary source](https://curl.se/changes.html)

## Extracted text segment 23

- The curl 8.1.1 release notes report that the HTTP/2 stream window increased to 10 MB. [Primary source](https://curl.se/changes.html)
- The curl 8.1.0 release notes describe an upper limit on DNS cache size that applies independently of the configured timeout. [Primary source](https://curl.se/changes.html)

## Extracted text segment 24

- The curl 7.88.0 release notes record support for sharing an HSTS cache across multiple handles. [Primary source](https://curl.se/changes.html)
- The changelog records test coverage for secure mail protocols using explicit SSL requests. [Primary source](https://curl.se/changes.html)

## Extracted text segment 25

- The curl changelog records new HTTP/2 and HTTP/3 tests that verify the header API. [Primary source](https://curl.se/changes.html)
- The curl 7.87.0 changelog says the OpenSSL backend caches CA certificate bundles to reduce repeated parsing. [Primary source](https://curl.se/changes.html)

## Extracted text segment 26

- The curl 7.85.0 release notes list TLS 1.3 support for the Schannel backend. [Primary source](https://curl.se/changes.html)
- Curl's single-transfer code uses libcurl's URL parser to append query parts. [Primary source](https://curl.se/changes.html)

## Extracted text segment 27

- The curl 7.84.0 release notes describe a new option for limiting the number of requests per time unit. [Primary source](https://curl.se/changes.html)
- The curl 7.83.1 release notes report that curl checks additional TLS details before reusing a connection. [Primary source](https://curl.se/changes.html)

## Extracted text segment 28

- curl 7.83.0 added support for QUIC and HTTP/3 through the msh3 backend. [Primary source](https://curl.se/changes.html)
- curl 7.83.0 updated its HTTP parser to reject header contents containing NUL bytes. [Primary source](https://curl.se/changes.html)

## Extracted text segment 29

- The curl 7.81.0 release notes describe a change to percent-escape multipart form field names and filenames. [Primary source](https://curl.se/changes.html)
- The curl 7.80.0 release notes list Windows UNC path support in file URLs as a URL API change. [Primary source](https://curl.se/changes.html)

## Extracted text segment 30

- A failure to save an ETag now affects only the associated transfer. [Primary source](https://curl.se/changes.html)
- Curl 7.78.0 fixed a heap over-read in its X.509 certificate parser. [Primary source](https://curl.se/changes.html)

## Extracted text segment 31

- The change log reports that curl now reads a pending TLS close notification before closing the connection. [Primary source](https://curl.se/changes.html)
- The curl 7.77.0 change log lists a fix for a resource leak in HTTP/2 push promise handling. [Primary source](https://curl.se/changes.html)

## Extracted text segment 32

- The curl 7.76.0 release notes report a fix for CVE-2021-22876 that removes credentials from the automatically generated Referer header. [Primary source](https://curl.se/changes.html)
- The curl 7.75.0 release notes list Hyper as a newly supported optional HTTP backend. [Primary source](https://curl.se/changes.html)

## Extracted text segment 33

- curl 7.74.0 introduced experimental support for HTTP Strict Transport Security. [Primary source](https://curl.se/changes.html)
- curl 7.73.0 added an API for retrieving metadata about libcurl easy options. [Primary source](https://curl.se/changes.html)

## Extracted text segment 34

- curl 7.72.0 added support for decoding content compressed with Zstandard. [Primary source](https://curl.se/changes.html)
- curl 7.71.0 added CMake build support for HTTP/3 with ngtcp2 and nghttp3 or with quiche. [Primary source](https://curl.se/changes.html)

## Extracted text segment 35

- curl 7.70.0 added experimental support for the MQTT protocol. [Primary source](https://curl.se/changes.html)
- curl 7.69.0 made saving the Alt-Svc cache an atomic operation. [Primary source](https://curl.se/changes.html)

## Extracted text segment 36

- curl 7.68.0 added BearSSL as a TLS backend. [Primary source](https://curl.se/changes.html)
- curl 7.67.0 added HTTP 429 as a trigger for retries when the retry option is enabled. [Primary source](https://curl.se/changes.html)

## Extracted text segment 37

- The curl 7.66.0 release notes list parallel transfers as a new command-line feature enabled with -Z. [Primary source](https://curl.se/changes.html)
- The curl 7.66.0 release notes say HTTP/0.9 was disabled by default in both the command-line tool and libcurl. [Primary source](https://curl.se/changes.html)

## Extracted text segment 38

- The curl 7.65.0 release notes list a new option that limits how old a connection can be before it is ineligible for reuse. [Primary source](https://curl.se/changes.html)
- The curl 7.64.1 release notes report that the test suite gained support for comparing standard error output. [Primary source](https://curl.se/changes.html)

## Extracted text segment 39

- The curl 7.64.0 release notes report support for trailing headers in chunked HTTP transfers. [Primary source](https://curl.se/changes.html)
- The curl 7.63.0 release notes say OpenSSL-backed connections gained TLS 1.3 session resumption. [Primary source](https://curl.se/changes.html)

## Extracted text segment 40

- The curl 7.61.0 release notes report microsecond-resolution timing for seven intervals. [Primary source](https://curl.se/changes.html)
- Curl 7.60.0 added an option to shuffle the IP addresses returned by DNS lookups. [Primary source](https://curl.se/changes.html)

## Extracted text segment 41

- The curl 7.59.0 release notes report that a single CURLOPT_RESOLVE entry can specify multiple IP addresses. [Primary source](https://curl.se/changes.html)
- The curl 7.58.0 release notes report the addition of a libssh backend for SCP and SFTP transfers. [Primary source](https://curl.se/changes.html)

## Extracted text segment 42

- The curl 7.57.0 release added Brotli support for HTTP content encoding. [Primary source](https://curl.se/changes.html)
- The release notes list hostname validation that rejects ASCII control characters and spaces. [Primary source](https://curl.se/changes.html)

## Extracted text segment 43

- In curl 7.55.0, the progress display reports current speed as the sum of upload and download speeds. [Primary source](https://curl.se/changes.html)
- The curl 7.54.1 release added public key pinning to the SecureTransport and DarwinSSL backend. [Primary source](https://curl.se/changes.html)

## Extracted text segment 44

- The curl 7.53.0 release notes report that CURLOPT_BUFFERSIZE gained support for increasing the receive buffer size. [Primary source](https://curl.se/changes.html)
- The curl 7.52.0 release notes report that timing counters in the command-line write-out feature gained additional decimal digits. [Primary source](https://curl.se/changes.html)

## Extracted text segment 45

- The curl 7.50.1 release notes say TLS connection reuse was restricted to connections using the same client certificate. [Primary source](https://curl.se/changes.html)
- The curl 7.50.0 release notes report that static analysis identified memory leaks that were fixed in the library. [Primary source](https://curl.se/changes.html)

## Extracted text segment 46

- Curl 7.47.0 added an option to use HTTP/2 only for HTTPS connections. [Primary source](https://curl.se/changes.html)
- The curl 7.46.0 release notes report a 40% speedup for Curl_raw_toupper. [Primary source](https://curl.se/changes.html)

## Extracted text segment 47

- The curl 7.43.0 release notes list support for multiplexing transfers over HTTP/2. [Primary source](https://curl.se/changes.html)
- The curl 7.45.0 release notes list the addition of a command-line option for setting the default protocol. [Primary source](https://curl.se/changes.html)

## Extracted text segment 48

- Curl 7.42.0 creates an output file when a download succeeds and the downloaded file is empty. [Primary source](https://curl.se/changes.html)
- Curl 7.40.0 added support for making HTTP requests over Unix domain sockets. [Primary source](https://curl.se/changes.html)

## Extracted text segment 49

- The curl 7.39.0 release notes report that SSLv3 was disabled by default. [Primary source](https://curl.se/changes.html)
- The changelog records the addition of support for building curl with nghttp2 on both MinGW and NetWare. [Primary source](https://curl.se/changes.html)

## Extracted text segment 50

- The curl 7.37.0 release notes report that the URL parser gained support for IPv6 zone identifiers. [Primary source](https://curl.se/changes.html)
- The curl 7.36.0 release notes report that the Windows SSL backend enabled TLS 1.1 and TLS 1.2 by default. [Primary source](https://curl.se/changes.html)

## Extracted text segment 51

- curl 7.34.0 added Happy Eyeballs for connection attempts involving both IPv4 and IPv6. [Primary source](https://curl.se/changes.html)
- curl 7.32.0 added support for decimal timeout values. [Primary source](https://curl.se/changes.html)

## Extracted text segment 52

- The curl 7.28.1 release notes say the OpenSSL backend disabled SSL/TLS compression to mitigate the CRIME attack. [Primary source](https://curl.se/changes.html)
- The curl 7.28.0 release notes report added support for IPv6 connections through SOCKSv5 proxies. [Primary source](https://curl.se/changes.html)

## Extracted text segment 53

- The curl 7.23.0 release notes report that libcurl added support for sharing SSL sessions through curl_share_setopt(). [Primary source](https://curl.se/changes.html)
- The curl 7.21.4 release notes report that CURLINFO_FTP_ENTRY_PATH gained support for SFTP transfers. [Primary source](https://curl.se/changes.html)

## Extracted text segment 54

- The curl 7.21.2 release notes report that curl added support for the Gopher protocol. [Primary source](https://curl.se/changes.html)
- The curl 7.21.0 release notes report that curl added wildcard matching for FTP downloads. [Primary source](https://curl.se/changes.html)

## Extracted text segment 55

- In libcurl 7.19.5, attempting to open a new connection closes all dead connections. [Primary source](https://curl.se/changes.html)
- Curl 7.18.2 added support for running on Symbian OS. [Primary source](https://curl.se/changes.html)

## Extracted text segment 56

- The curl 7.18.1 release notes say SSLv2 became disabled by default for SSL operations. [Primary source](https://curl.se/changes.html)
- The curl 7.18.0 release notes say SFTP and SCP gained support for persistent connections. [Primary source](https://curl.se/changes.html)

## Extracted text segment 57

- curl 7.16.1 added SCP and SFTP support through libssh2. [Primary source](https://curl.se/changes.html)
- In curl 7.16.0, multi handles gained a shared connection cache. [Primary source](https://curl.se/changes.html)

## Extracted text segment 58

- Curl 7.14.0 added an option to include timestamps in trace logs. [Primary source](https://curl.se/changes.html)
- The curl 7.12.1 release notes report that multipart form uploads can handle files larger than available system memory. [Primary source](https://curl.se/changes.html)

## Extracted text segment 59

- curl 7.11.1 began sending QUIT before closing an FTP connection. [Primary source](https://curl.se/changes.html)
- In curl 7.10.8, easy handles added to a multi handle automatically share the DNS cache. [Primary source](https://curl.se/changes.html)

## Extracted text segment 60

- The libcurl 7.10 release notes say peer certificate verification is enabled by default. [Primary source](https://curl.se/changes.html)
- The curl 7.9.7 release notes describe pruning old DNS cache entries to limit cache growth. [Primary source](https://curl.se/changes.html)

## Extracted text segment 61

- Curl 7.9.5 replaced its HTTP test server with one written in C. [Primary source](https://curl.se/changes.html)
- Libcurl 7.9.3 introduced a DNS lookup cache. [Primary source](https://curl.se/changes.html)

## Extracted text segment 62

- The curl 7.4.2 release notes say libcurl gained the option to verify peer certificates on HTTPS connections. [Primary source](https://curl.se/changes.html)
- The curl 7.4 release notes say the client began sending each HTTP request in a single write call. [Primary source](https://curl.se/changes.html)

## Extracted text segment 63

- The curl 5.7 notes describe handling longer HTTP headers by enlarging the destination buffer whenever it is too small. [Primary source](https://curl.se/changes.html)
- The curl 5.9 notes say the cookie parser gained support for CRLF line endings. [Primary source](https://curl.se/changes.html)

## Extracted text segment 64

- Curl 4.9 changed the project's license from the GPL to the Mozilla Public License. [Primary source](https://curl.se/changes.html)
- Curl 4.7 added an option to abort downloads that stay below a configured transfer speed for a configured duration. [Primary source](https://curl.se/changes.html)

## Extracted text segment 65

- The release notes report that version 1.2 added HTTP proxy support. [Primary source](https://curl.se/changes.html)
- The release notes report that version 1.1 began accepting hostnames on the command line. [Primary source](https://curl.se/changes.html)
