---
type: document
title: "C16. Send Requests Through a Proxy - cpp-httplib"
resource: https://yhirose.github.io/cpp-httplib/en/cookbook/c16-proxy/
description: Findings from the retrieved public document.
source_sha256: 8302eeb6ab7d2ad34fd1e1e6d1807216c1a62b68908b22037a70533be8e6bf60
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- For HTTPS requests sent through a proxy, cpp-httplib establishes a tunnel using the CONNECT method. [Primary source](https://yhirose.github.io/cpp-httplib/en/cookbook/c16-proxy/)
- When a host matches the proxy bypass list, cpp-httplib omits the Proxy-Authorization header. [Primary source](https://yhirose.github.io/cpp-httplib/en/cookbook/c16-proxy/)
