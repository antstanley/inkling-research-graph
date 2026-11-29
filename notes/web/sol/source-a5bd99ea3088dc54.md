---
type: document
title: "RFC 5321: Simple Mail Transfer Protocol | RFC Editor Expand sidebar"
resource: https://www.rfc-editor.org/info/rfc5321/
description: Findings from the retrieved public document.
source_sha256: 635d186740af5c0c965204f3848f35a2dbf39ab9b9af6e6a03f5bf528636ac7b
reading_scope: Full extracted publisher body
reviewed_chunks: 16
---

## Extracted text segment 1

- RFC 5321 specifies SMTP as the basic protocol for transporting email over the Internet. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- SMTP can carry email between networks through a relay or gateway that both networks can reach. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 2

- An SMTP client opens a bidirectional channel to the server to transfer mail. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- IANA maintains a registry of SMTP service extensions, each associated with an EHLO keyword. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 3

- SMTP carries the message headers and body in the DATA protocol unit. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- RFC 5321 requires SMTP implementations to preserve the letter case of mailbox local parts. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 4

- An SMTP client uses EHLO to ask the server which service extensions it supports. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- An SMTP server sends a 354 reply when it accepts the DATA command and is ready to receive the message text. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 5

- RFC 5321 requires a successful multiline EXPN reply to list exactly one mailbox per line. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- An SMTP relay that accepts a message for onward delivery acts as a client and connects to the next SMTP server identified through DNS. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 6

- RFC 5321 identifies debugging mail delivery faults as the primary purpose of Received header fields. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- RFC 5321 specifies that expanding a mailing list changes the envelope return address so delivery errors go to a list administrator. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 7

- RFC 5321 requires an SMTP client to send HELO or EHLO before beginning a mail transaction. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- RFC 5321 specifies that an SMTP client lists multiple recipients by issuing a separate RCPT command for each one. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 8

- The SMTP HELP command asks the server to send guidance to the client. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- An SMTP mail transaction starts with MAIL, continues with one or more RCPT commands, and ends with DATA. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 9

- RFC 5321 requires the SMTP server to send exactly one reply per command. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- RFC 5321 defines SMTP reply codes beginning with 4 as temporary failures and advises clients to retry. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 10

- RFC 5321 specifies that SMTP servers prepend Received headers to messages. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- RFC 5321 defines the Return-path header as the address for non-delivery reports and other mail system failure notices. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 11

- RFC 5321 requires SMTP delivery failure notifications to use the MAIL command with a null return path. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- RFC 5321 requires an SMTP server to return reply code 452 when it reaches its implementation limit on RCPT commands. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 12

- RFC 5321 requires SMTP senders to queue outgoing mail that cannot be sent immediately and retry it periodically. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- RFC 5321 ranks mail exchangers with lower MX preference values ahead of those with higher values. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 13

- Under RFC 5321, an SMTP receiver assumes responsibility for delivering or relaying a message when it accepts it after DATA. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- RFC 5321 recommends a rejection threshold of at least 100 Received header entries when SMTP servers detect mail loops by counting those entries. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 14

- RFC 5321 requires SMTP servers to return reply code 252 when they disable VRFY or EXPN for security reasons. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- RFC 5321 explains that SMTP Received headers can reveal internal host names when mail originates on a private network. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 15

- RFC 5321 specifies that each base SMTP character travels in an 8-bit byte with its highest bit set to zero. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- RFC 5321 recommends that the mail submission client provide an envelope separately from the message. [Primary source](https://www.rfc-editor.org/info/rfc5321/)

## Extracted text segment 16

- RFC 5321 illustrates SMTP relay fallback by showing a source host connect to a lower-preference mail exchanger after its connection to the preferred host fails. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
- RFC 5321 requires SMTP servers to accept and process HELO to support older clients. [Primary source](https://www.rfc-editor.org/info/rfc5321/)
