---
type: document
title: "WSASocketA function (winsock2.h) - Win32 apps | Microsoft Learn"
resource: https://learn.microsoft.com/en-us/windows/win32/api/winsock2/nf-winsock2-wsasocketa
description: Findings from the retrieved public document.
source_sha256: a34c4ecd22d592822295bbd4e289cc096cec56981aaf314404f3823dfa99fe61
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- WSASocket creates a socket and binds it to a particular transport service provider. [Primary source](https://learn.microsoft.com/en-us/windows/win32/api/winsock2/nf-winsock2-wsasocketa)
- Overlapped I/O allows multiple operations on a socket to be in progress at the same time. [Primary source](https://learn.microsoft.com/en-us/windows/win32/api/winsock2/nf-winsock2-wsasocketa)

## Extracted text segment 2

- When lpProtocolInfo is null, Winsock selects the first available transport provider that supports the requested address family, socket type, and protocol. [Primary source](https://learn.microsoft.com/en-us/windows/win32/api/winsock2/nf-winsock2-wsasocketa)
- A constrained Winsock socket group contains only connection-oriented sockets, and every connection must target the same address on the same host. [Primary source](https://learn.microsoft.com/en-us/windows/win32/api/winsock2/nf-winsock2-wsasocketa)

## Extracted text segment 3

- The example uses WSASocket to open a socket with a caller-supplied address family, socket type, protocol, and flags. [Primary source](https://learn.microsoft.com/en-us/windows/win32/api/winsock2/nf-winsock2-wsasocketa)
- The winsock2.h header maps WSASocket to the ANSI or Unicode version according to the UNICODE preprocessor definition. [Primary source](https://learn.microsoft.com/en-us/windows/win32/api/winsock2/nf-winsock2-wsasocketa)
