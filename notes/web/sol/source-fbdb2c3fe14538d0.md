---
type: document
title: "RFC 5058: Explicit Multicast (Xcast) Concepts and Options | RFC Editor Expand sidebar"
resource: https://www.rfc-editor.org/info/rfc5058/
description: Findings from the retrieved public document.
source_sha256: 29b8695896ad33c3d7a858cd08887d81868eb76337ef356d95551f483b8da361
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- RFC 5058 describes Xcast as a multicast scheme designed to support many small sessions. [Primary source](https://www.rfc-editor.org/info/rfc5058/)
- In Xcast, the sender puts the destination list in the packet header. [Primary source](https://www.rfc-editor.org/info/rfc5058/)

## Extracted text segment 2

- RFC 5058 describes Xcast as a multicast option that can support many concurrent sessions with few participants each. [Primary source](https://www.rfc-editor.org/info/rfc5058/)
- Xcast carries the remaining destinations in each packet, and the router performs a routing table lookup for each destination. [Primary source](https://www.rfc-editor.org/info/rfc5058/)

## Extracted text segment 3

- An Xcast sender transmits the data once in a packet that lists the intended destinations. [Primary source](https://www.rfc-editor.org/info/rfc5058/)
- Xcast leaves multicast session definition to the application, which can choose how participants join. [Primary source](https://www.rfc-editor.org/info/rfc5058/)

## Extracted text segment 4

- The Xcast destination bitmap uses one bit per destination to indicate whether it is still valid on the current branch of the distribution tree. [Primary source](https://www.rfc-editor.org/info/rfc5058/)
- RFC 5058 specifies that the Xcast6 Routing Extension can list up to 127 destinations. [Primary source](https://www.rfc-editor.org/info/rfc5058/)

## Extracted text segment 5

- Semi-permeable tunneling lets intermediate Xcast routers split traffic when destinations require different next hops. [Primary source](https://www.rfc-editor.org/info/rfc5058/)
- In the simplest Xcast deployment, recipients receive standard unicast UDP packets and can use an unmodified TCP/IP stack. [Primary source](https://www.rfc-editor.org/info/rfc5058/)

## Extracted text segment 6

- RFC 5058 covers Xcast concepts and options and was published in November 2007. [Primary source](https://www.rfc-editor.org/info/rfc5058/)
- RFC 5058 cites a June 2002 work in progress on a security framework for explicit multicast. [Primary source](https://www.rfc-editor.org/info/rfc5058/)
