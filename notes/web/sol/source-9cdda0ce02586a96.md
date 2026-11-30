---
type: document
title: "Chris Brumme's Weblog - Apartments and Pumping in the CLR"
resource: https://cbrumme.dev/apartments-and-pumping
description: Findings from the retrieved public document.
source_sha256: de4dc9bf68a2a18147061ee86252e33d84bb51e09a1d518f6e56fc704bd134b8
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Objects in a neutral apartment accept calls from any thread in the process. Calls that cross the apartment boundary pass through a proxy. [Primary source](https://cbrumme.dev/apartments-and-pumping)
- Logical calls in a single-threaded apartment share the owning thread’s stack. An outbound call can resume in the apartment only after the stack unwinds to that call’s frame. [Primary source](https://cbrumme.dev/apartments-and-pumping)

## Extracted text segment 2

- An idle single-threaded apartment uses the Windows message pump to receive calls marshaled from other threads. [Primary source](https://cbrumme.dev/apartments-and-pumping)
- The source reports that ASP.NET compatibility mode uses a pool of single-threaded apartments to run legacy COM components on the server. [Primary source](https://cbrumme.dev/apartments-and-pumping)

## Extracted text segment 3

- The ADO team added managed references from field wrappers to their owning row wrappers so the garbage collector would keep rows alive while their fields remained reachable. [Primary source](https://cbrumme.dev/apartments-and-pumping)
- The source explains that a COM apartment proxy can cause a managed cast to fail when an improperly registered type library prevents the proxy from marshaling a supported interface. [Primary source](https://cbrumme.dev/apartments-and-pumping)

## Extracted text segment 4

- The source describes a CLR race in which the finalizer thread joins too late to preserve the original multithreaded apartment. [Primary source](https://cbrumme.dev/apartments-and-pumping)
- The CLR restricts WaitHandle.WaitAll on single-threaded apartment threads because the underlying pumping wait requires both all handles to be signaled and a queued message. [Primary source](https://cbrumme.dev/apartments-and-pumping)

## Extracted text segment 5

- A GUI STA thread can deadlock while waiting for pending finalizers if the finalizer thread needs the GUI thread to service a synchronous call before it can finish. [Primary source](https://cbrumme.dev/apartments-and-pumping)
- Avalon aimed to let developers build some GUI applications without single-threaded apartments. [Primary source](https://cbrumme.dev/apartments-and-pumping)
