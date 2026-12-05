---
type: document
title: "Appendix: Tools and Interface Reference — Multi-Process Service"
resource: https://docs.nvidia.com/deploy/mps/latest/appendix-tools-and-interface-reference.html
description: Findings from the retrieved public document.
source_sha256: 199085e26fc2a40bf3b18061e1d7335088b0c82657df4c33c9d96b7eb6106deb
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The MPS server owns the GPU's CUDA context and uses it to execute GPU operations on behalf of its clients. [Primary source](https://docs.nvidia.com/deploy/mps/latest/appendix-tools-and-interface-reference.html)
- The MPS control daemon, server, and clients communicate through named pipes and UNIX domain sockets. [Primary source](https://docs.nvidia.com/deploy/mps/latest/appendix-tools-and-interface-reference.html)

## Extracted text segment 2

- An MPS client sets its active thread limit at startup, and a lower control daemon limit takes precedence. [Primary source](https://docs.nvidia.com/deploy/mps/latest/appendix-tools-and-interface-reference.html)
- With non-uniform partitioning enabled, CUDA contexts within one MPS client process can use different active thread percentages. [Primary source](https://docs.nvidia.com/deploy/mps/latest/appendix-tools-and-interface-reference.html)
