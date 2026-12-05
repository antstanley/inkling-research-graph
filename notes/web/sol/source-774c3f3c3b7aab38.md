---
type: document
title: "RFC 707: High-level framework for network-based resource sharing | RFC Editor Expand sidebar"
resource: https://www.rfc-editor.org/info/rfc707/
description: Findings from the retrieved public document.
source_sha256: df30a8e2da0c4096993df08da8e12959cda0acc0c60659cd5df7a4ef4f040aa3
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- RFC 707 proposes moving the shared command and response protocol into a single module maintained at each installation so applications can reuse it. [Primary source](https://www.rfc-editor.org/info/rfc707/)
- TELNET uses a standard character set to transmit commands and responses, while each remote system determines their syntax and meaning. [Primary source](https://www.rfc-editor.org/info/rfc707/)

## Extracted text segment 2

- The paper proposes standardizing the command and response rules shared by many application protocols to make remote resources easier for programs to use. [Primary source](https://www.rfc-editor.org/info/rfc707/)
- When a command includes a transaction identifier, its response must echo that identifier so the caller can match the response to the command. [Primary source](https://www.rfc-editor.org/info/rfc707/)

## Extracted text segment 3

- The paper describes a non-blocking mode that lets the caller resume once the runtime sends or queues the call message. [Primary source](https://www.rfc-editor.org/info/rfc707/)
- The paper reports that the research team implemented a prototype runtime on a PDP-10 running Tenex. [Primary source](https://www.rfc-editor.org/info/rfc707/)

## Extracted text segment 4

- James E. White proposes an application-independent protocol and software framework that lets programs use modules on other computers in a resource-sharing network. [Primary source](https://www.rfc-editor.org/info/rfc707/)
- The proposed remote procedure call protocol lets callers select a procedure, pass arguments, check the outcome, and retrieve the results. [Primary source](https://www.rfc-editor.org/info/rfc707/)
