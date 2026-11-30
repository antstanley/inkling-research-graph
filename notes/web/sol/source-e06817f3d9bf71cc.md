---
type: document
title: "NeuralNetworks | Android NDK | Android Developers"
resource: https://developer.android.com/ndk/reference/group/neural-networks
description: Findings from the retrieved public document.
source_sha256: 67e4fa1d5d046b7272471173eaaebde5af8edc11547a807edb755562ee20a95c
reading_scope: Full extracted publisher body
reviewed_chunks: 28
---

## Extracted text segment 1

- The NNAPI documentation describes ANeuralNetworksBurst as a way to reduce latency across a rapid sequence of model executions. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- ANeuralNetworksCompilation_createForDevices compiles a model for a caller-specified set of devices. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 2

- The NNAPI reference describes an asynchronous execution function that accepts execution dependencies. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- The NNAPI reference lists separate duration codes for time spent in the driver and on hardware, with durations reported in nanoseconds. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 3

- After Android S, the NNAPI specification can evolve between Android API releases. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI ADD sums two tensors element by element and can apply an activation function to the result. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 4

- The NNAPI bounding box transform refines axis-aligned proposals using per-class deltas. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI batched matrix multiplication can optionally transpose and conjugate input slices before multiplying them. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 5

- The NNAPI bidirectional sequence RNN processes the input sequence in both directions using a basic recurrent cell. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- The NNAPI box selection operator applies non-maximum suppression separately to each class, selecting the highest-scoring pending box at each iteration. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 6

- The NNAPI box selection operation filters out boxes below the initial score threshold before running non-maximum suppression. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI channel shuffle divides channels into equal groups and interleaves channels that occupy the same position in each group. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 7

- NNAPI depthwise 2-D convolution filters each input channel separately and concatenates the resulting channels. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI depth-to-space moves values from the depth dimension into non-overlapping spatial blocks along height and width. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 8

- For 32-bit integer tensors, NNAPI division rounds each quotient down to the nearest integer. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI embedding lookup uses a one-dimensional index tensor to select slices along the first dimension of the values tensor and concatenates them. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 9

- NNAPI grouped 2-D convolution applies a separate filter group to each input channel group and concatenates the results. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI hard-swish applies its activation independently to each element of the input tensor. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 10

- The NNAPI heatmap keypoint operation uses a quadratic Taylor expansion to approximate peak scores and locations. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- The NNAPI IF operation uses a boolean condition to select which of two referenced models to run. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 11

- For a rank-four input tensor, NNAPI local response normalization processes each vector along the last dimension independently. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- The NNAPI logarithm operation applies the natural logarithm to each element of an input tensor. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 12

- NNAPI maximum compares corresponding values in two tensors and returns the larger value at each position. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI mean can preserve the axes it averages over as dimensions of size one. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 13

- NNAPI PACK stacks tensors with identical shapes and operand types along a new axis, increasing the rank by one. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI PAD_V2 fills the specified padding on each dimension with a caller-supplied constant. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 14

- NNAPI's quantized LSTM uses asymmetric quantization for its input and output and symmetric quantization for its recurrent weights. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI's multinomial sampling operation draws independent samples for each batch row using unnormalized class log-probabilities. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 15

- NNAPI RESHAPE changes a tensor's shape while preserving its element values. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI REVERSE flips the order of elements along a specified tensor axis. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 16

- NNAPI ROI Align produces a fixed-size feature map for each region of interest by averaging bilinearly interpolated samples. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI Select uses a Boolean mask to choose the corresponding value from the first input tensor when true and the second when false. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 17

- NNAPI’s SPACE_TO_DEPTH operation moves values from the input tensor’s height and width dimensions into its depth dimension. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI’s STRIDED_SLICE operation produces a reverse slice when the stride is negative. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 18

- NNAPI TILE repeats the input tensor along each dimension by the corresponding factor in the multiples tensor. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI TOPK_V2 returns the k largest values and their indices along the final dimension, placing the higher index first when values tie. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 19

- The NNAPI WHILE operation returns the final values of its input-output operands when the loop ends. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- The NNAPI timeMajor flag selects whether the time dimension or the batch dimension comes first in the recurrent layer's input and output tensors. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 20

- NNAPI represents models as directed acyclic graphs whose nodes are operations and operands. Edge direction distinguishes operation inputs from outputs. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- An NNAPI event can signal that a model execution has finished. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 21

- NNAPI uses the ANeuralNetworksOperandType structure to describe both scalar and tensor operands. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- When multiple devices are specified, ANeuralNetworksCompilation_createForDevices automatically distributes the workload among them. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 22

- NNAPI execution priorities are relative to other executions from the same application UID on the same device. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- An NNAPI device's feature level is at most the NNAPI runtime's feature level. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 23

- An NNAPI event created from a sync fence file descriptor owns a duplicate of the descriptor. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- Multiple threads can wait on the same NNAPI event, and execution completion releases all waiting threads. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 24

- According to the NNAPI documentation, getDuration reports the latest computation's duration in nanoseconds once the execution is complete and returns UINT64_MAX when timing is unavailable. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI's setLoopTimeout sets an approximate time limit for each WHILE loop to prevent infinite execution. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 25

- NNAPI's ANeuralNetworksExecution_setOutput binds a caller-provided buffer to a model output. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- ANeuralNetworksExecution_startCompute schedules execution asynchronously and returns an event that signals when the outputs are ready. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 26

- NNAPI starts asynchronous evaluation after every dependency event is signaled. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- In an NNAPI memory descriptor's dimensions array, a zero entry represents an axis of unknown size. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 27

- NNAPI copies data between memory objects and converts the layout when the source and destination use different layouts. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI uses mmap to back a shared memory object with a file descriptor. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)

## Extracted text segment 28

- When queried across multiple devices, an NNAPI model operation is reported as supported if at least one selected device supports it. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
- NNAPI requires every model to have at least one input operand and at least one output operand. [Primary source](https://developer.android.com/ndk/reference/group/neural-networks)
