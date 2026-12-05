---
type: document
title: "HTML Standard"
resource: https://html.spec.whatwg.org/multipage/workers.html
description: Findings from the retrieved public document.
source_sha256: bfbecbd7d7c0176bb1e776804337ca0a4cd4ab04a0bdbb2122323fd7f3bc712e
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- The HTML standard defines a Web Workers API that runs background scripts independently of user interface scripts. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)
- In the standard’s shared worker example, one worker coordinates map updates across multiple viewer windows. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)

## Extracted text segment 2

- The shared worker sets up a direct channel so two viewers can exchange private chat messages. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)
- The multicore example divides a computation over the numbers 1 through 10,000,000 among ten subworkers. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)

## Extracted text segment 3

- Dedicated workers communicate through an implicit MessagePort that supports sending structured data and transferring binary data or other ports. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)
- A script running in the same origin as a shared worker can obtain a reference to it and communicate with it. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)

## Extracted text segment 4

- Shared workers receive a message port through a connect event for each connection. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)
- Once a worker's closing flag is set, its event loop discards newly submitted tasks. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)

## Extracted text segment 5

- The worker startup algorithm fetches a module script graph when the worker type is module. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)
- Terminating a worker aborts its running script and discards pending tasks in its event loop. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)

## Extracted text segment 6

- The Worker constructor runs the specified script in the background in a new global environment. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)
- SharedWorker exposes a MessagePort for communicating with its global environment. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)

## Extracted text segment 7

- WorkerGlobalScope.navigator returns a WorkerNavigator object that represents the user agent’s identity and state. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)
- The WorkerLocation pathname getter returns the serialized path of the worker’s URL. [Primary source](https://html.spec.whatwg.org/multipage/workers.html)
