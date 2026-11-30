---
type: document
title: "Neural Networks API | Android NDK | Android Developers"
resource: https://developer.android.com/ndk/guides/neuralnetworks
description: Findings from the retrieved public document.
source_sha256: e2e9cf09fb12e37e6bcf6f0d81589acdce9fed3ddd1c1098d5b9470e241b8e58
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Android deprecated NNAPI in Android 15. [Primary source](https://developer.android.com/ndk/guides/neuralnetworks)
- On Android devices without a specialized vendor driver, NNAPI runs inference on the CPU. [Primary source](https://developer.android.com/ndk/guides/neuralnetworks)

## Extracted text segment 2

- NNAPI uses dependencies between operands and operations in the computation graph to determine execution order. [Primary source](https://developer.android.com/ndk/guides/neuralnetworks)
- NNAPI compilation selects the processors that will run the model and asks their drivers to prepare for execution. [Primary source](https://developer.android.com/ndk/guides/neuralnetworks)

## Extracted text segment 3

- NNAPI assigns each model operation to a device that supports it, using the device’s reported execution time or power consumption according to the app’s preference. [Primary source](https://developer.android.com/ndk/guides/neuralnetworks)
- On Android 11 and later, NNAPI can schedule asynchronous inference that starts only after all dependency events have been signaled. [Primary source](https://developer.android.com/ndk/guides/neuralnetworks)

## Extracted text segment 4

- Starting in Android 11, NNAPI memory domains let applications reuse device-native tensor memory across runs on the same driver, avoiding unnecessary copies and conversions. [Primary source](https://developer.android.com/ndk/guides/neuralnetworks)
- Starting in Android 10, NNAPI automatically emits systrace events that applications can use for profiling. [Primary source](https://developer.android.com/ndk/guides/neuralnetworks)

## Extracted text segment 5

- Applications can set deadlines for both compiling a model and running inference. [Primary source](https://developer.android.com/ndk/guides/neuralnetworks)
- The NNAPI benchmark measures latency and accuracy by comparing NNAPI drivers with TensorFlow Lite on the CPU using identical models and datasets. [Primary source](https://developer.android.com/ndk/guides/neuralnetworks)
