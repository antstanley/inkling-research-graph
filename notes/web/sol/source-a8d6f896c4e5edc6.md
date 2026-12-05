---
type: document
title: "Integration and Migration of COM+ services to WCF | Microsoft Learn"
resource: https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN
description: Findings from the retrieved public document.
source_sha256: 507312a33c8f76d36fbe5f463060232d5bc837c8962628e41fbd1996ee291a73
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- The white paper describes three ways to move from COM+ to WCF: integrate existing applications as-is, migrate them, or combine partial integration and migration. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)
- The COM+ integration tool can expose existing components as WCF web services without code changes, while the COM+ components continue to execute the service operations. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)

## Extracted text segment 2

- COM+ serializes calls into an Activity using that Activity's lock. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)
- In WCF PerSession mode, each new client session gets its own InstanceContext. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)

## Extracted text segment 3

- WCF's Multiple concurrency mode allows several threads to execute in the same instance context and requires a thread-safe service. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)
- WCF's PerCall instancing creates a fresh instance context for each client call and destroys it when the method ends. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)

## Extracted text segment 4

- The source provides guidance on migrating authentication and authorization from COM+ to Windows Communication Foundation. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)
- The source describes how WCF audit logging can record successful security checks, failed checks, or both. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)

## Extracted text segment 5

- The source describes using ASP.NET role providers to authorize WCF clients outside the Windows domain. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)
- Calling Complete on a TransactionScope signals a vote to commit the transaction. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)

## Extracted text segment 6

- WCF uses the TransactionFlow binding property to control whether a service endpoint accepts incoming transaction flow. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)
- COM+ implements its queued component service on top of Microsoft Message Queuing. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)

## Extracted text segment 7

- WCF uses WS-Reliable Messaging to provide reliable sessions. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)
- In WCF, NetMsmqBinding supports queued communication between two WCF endpoints. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)

## Extracted text segment 8

- The white paper covers integrating existing COM+ services with WCF and migrating COM+ applications fully to WCF. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)
- Before WCF, .NET components accessed COM+ services through managed wrappers supplied by Enterprise Services. [Primary source](https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/bb978523(v=msdn.10)?redirectedfrom=MSDN)
