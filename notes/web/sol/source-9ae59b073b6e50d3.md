---
type: document
title: "MTNN 开发者指南 | 摩尔线程文档中心"
resource: https://docs.mthreads.com/mtnn/version-1.6.0/mtnn-doc-online/introduction/
description: Findings from the retrieved public document.
source_sha256: 662c45a1db12461dd3dbe7b6d2b3c0adfcb609a66b06493f43c06ffa563a4ebb
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The mtc compiler converts ONNX models into .mtnn models. [Primary source](https://docs.mthreads.com/mtnn/version-1.6.0/mtnn-doc-online/introduction/)
- The guide covers C/C++ and Python APIs for loading models, running inference, and processing outputs. [Primary source](https://docs.mthreads.com/mtnn/version-1.6.0/mtnn-doc-online/introduction/)

## Extracted text segment 2

- The MTNN C API directly exposes model output tensor memory through mtnn_outputs_get. [Primary source](https://docs.mthreads.com/mtnn/version-1.6.0/mtnn-doc-online/introduction/)
- The MTNN C API supports runtime crop updates for inputs whose preprocessing node and crop were enabled during model generation. [Primary source](https://docs.mthreads.com/mtnn/version-1.6.0/mtnn-doc-online/introduction/)

## Extracted text segment 3

- The MTNN Python API returns NumPy arrays in model output index order. [Primary source](https://docs.mthreads.com/mtnn/version-1.6.0/mtnn-doc-online/introduction/)
- When VSINPU is configured ahead of the CPU provider, ONNX Runtime sends supported operations to the NPU and runs unsupported nodes on the CPU. [Primary source](https://docs.mthreads.com/mtnn/version-1.6.0/mtnn-doc-online/introduction/)
