---
type: document
title: "GPU Device — OpenVINO™ documentation"
resource: https://docs.openvino.ai/2026/openvino-workflow/running-inference/inference-devices-and-modes/gpu-device.html
description: Findings from the retrieved public document.
source_sha256: ca609f39dd57a3bdb959c332b224f411c8c682da034e1447edf77197675b436d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- OpenVINO's GPU plugin uses OpenCL to run deep neural network inference on integrated and discrete Intel GPUs. [Primary source](https://docs.openvino.ai/2026/openvino-workflow/running-inference/inference-devices-and-modes/gpu-device.html)
- In multistream execution, the GPU plugin assigns each stream a separate host thread and OpenCL queue. [Primary source](https://docs.openvino.ai/2026/openvino-workflow/running-inference/inference-devices-and-modes/gpu-device.html)

## Extracted text segment 2

- OpenVINO model caching reduces application startup delays by automatically exporting and reusing compiled models. [Primary source](https://docs.openvino.ai/2026/openvino-workflow/running-inference/inference-devices-and-modes/gpu-device.html)
- The OpenVINO GPU plugin can execute some operations on the CPU, which may increase CPU utilization. [Primary source](https://docs.openvino.ai/2026/openvino-workflow/running-inference/inference-devices-and-modes/gpu-device.html)
