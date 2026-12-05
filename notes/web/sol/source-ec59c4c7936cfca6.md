---
type: document
title: "Pipelines · Hugging Face"
resource: https://huggingface.co/docs/transformers/main/en/main_classes/pipelines
description: Findings from the retrieved public document.
source_sha256: 70eb09af921235b97a107a0796b065f0c9b4c443cbd8e1669d0aa687484ffdd6
reading_scope: Full extracted publisher body
reviewed_chunks: 13
---

## Extracted text segment 1

- The general Transformers pipeline wraps the available task-specific pipelines. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- Transformers pipelines automatically select the first available accelerator and fall back to CPU when no accelerator is available. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)

## Extracted text segment 2

- Transformers pipelines support batching when streaming inputs from lists, datasets, or generators. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- The audio classification pipeline predicts a class from a raw waveform or an audio file. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)

## Extracted text segment 3

- The automatic speech recognition pipeline accepts raw waveforms or audio files and transcribes speech into text. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- Whisper estimates word-level timestamps by applying dynamic time warping to cross-attention weights. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)

## Extracted text segment 4

- The documentation’s depth estimation example returns a depth value in meters for each image pixel. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- The image segmentation pipeline predicts object masks and their associated class labels. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)

## Extracted text segment 5

- The keypoint matching pipeline finds corresponding keypoints in a pair of images. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- The video classification pipeline selects the video processor when both processor types are available. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)

## Extracted text segment 6

- The zero-shot object detection pipeline uses an image and user-supplied candidate labels to predict object bounding boxes. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- The decision pipeline answers typed questions about an input state and assigns a probability to each option in one forward pass per prompt. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)

## Extracted text segment 7

- The fill-mask pipeline predicts replacement tokens for masked text. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- The table question answering pipeline uses the supplied table to answer queries. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)

## Extracted text segment 8

- By default, the text classification pipeline applies a sigmoid to the model output for single-label classification. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- The text generation pipeline formats chat inputs with the model’s chat template before passing them to the model. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)

## Extracted text segment 9

- The stride parameter sets how many tokens adjacent chunks share during token classification. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- The zero-shot classification pipeline uses the entailment logit as the score for each candidate label. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)

## Extracted text segment 10

- The document question answering pipeline accepts individual images and batches of images. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- The feature extraction pipeline returns hidden states from the base transformer for use in downstream tasks. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)

## Extracted text segment 11

- The image feature extraction pipeline uses the base transformer's hidden states as features for downstream tasks. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- The image-to-text generation pipeline produces text from an image and a text prompt. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)

## Extracted text segment 12

- The multimodal generation pipeline can extend an existing chat with a response when it uses a conversational model. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- The automatic mask generation pipeline computes the image embedding once while processing points in mini-batches. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)

## Extracted text segment 13

- The segmentation pipeline returns an all-zero mask when it detects no object. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- With the device unset, the pipeline normally uses the first available accelerator and falls back to the CPU if none is available. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
