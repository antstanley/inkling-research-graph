---
type: document
title: "miniaudio - A single file audio playback and capture library."
resource: https://miniaud.io/docs/manual/
description: Findings from the retrieved public document.
source_sha256: 3f97274960cf63b0c1142da95dcf5bf749cffe832573b98df96f580a8d1ce35c
reading_scope: Full extracted publisher body
reviewed_chunks: 13
---

## Extracted text segment 1

- Miniaudio’s low-level API transfers audio to and from devices asynchronously through a callback supplied during device initialization. [Primary source](https://miniaud.io/docs/manual/)
- Miniaudio stores multichannel audio in interleaved order, with all channel samples for each frame adjacent in memory. [Primary source](https://miniaud.io/docs/manual/)

## Extracted text segment 2

- Miniaudio’s resource manager can load sounds entirely into memory or stream them. [Primary source](https://miniaud.io/docs/manual/)
- Miniaudio schedules sound starts and stops against an absolute timer controlled by the engine. [Primary source](https://miniaud.io/docs/manual/)

## Extracted text segment 3

- In miniaudio, each PCM frame contains one sample per channel. [Primary source](https://miniaud.io/docs/manual/)
- Miniaudio defines sample rate in hertz as the number of PCM frames processed per second. [Primary source](https://miniaud.io/docs/manual/)

## Extracted text segment 4

- The miniaudio engine represents both individual sounds and mixing groups as nodes in its audio graph. [Primary source](https://miniaud.io/docs/manual/)
- Miniaudio supports offline audio processing by running the engine without a playback device. [Primary source](https://miniaud.io/docs/manual/)

## Extracted text segment 5

- The miniaudio documentation states that audio streaming keeps two seconds of audio data in memory. [Primary source](https://miniaud.io/docs/manual/)
- Miniaudio supports configuring the distance attenuation model separately for each sound. [Primary source](https://miniaud.io/docs/manual/)

## Extracted text segment 6

- Miniaudio's resource manager supports additional audio formats through custom decoders. [Primary source](https://miniaud.io/docs/manual/)
- The documentation states that miniaudio decodes streamed audio in one-second pages. [Primary source](https://miniaud.io/docs/manual/)

## Extracted text segment 7

- The resource manager can start playback while asynchronous decoding continues in the background. [Primary source](https://miniaud.io/docs/manual/)
- Each audio stream stores two pages of data, limiting memory use for long sounds such as music tracks. [Primary source](https://miniaud.io/docs/manual/)

## Extracted text segment 8

- When miniaudio reads from a node graph, the endpoint pulls audio from its upstream nodes, which recursively pull from their own inputs. [Primary source](https://miniaud.io/docs/manual/)
- Miniaudio mixes the outputs connected to the same input bus before the receiving node processes the audio. [Primary source](https://miniaud.io/docs/manual/)

## Extracted text segment 9

- Miniaudio schedules node starts and stops using absolute times on the graph-wide clock. [Primary source](https://miniaud.io/docs/manual/)
- Miniaudio decoders can read audio files independently of audio devices. [Primary source](https://miniaud.io/docs/manual/)

## Extracted text segment 10

- Miniaudio's audio encoder supports WAV as its sole output format. [Primary source](https://miniaud.io/docs/manual/)
- Miniaudio's channel converter duplicates the mono input signal across all output channels. [Primary source](https://miniaud.io/docs/manual/)

## Extracted text segment 11

- The linear resampler applies a low-pass filter before downsampling and after upsampling. [Primary source](https://miniaud.io/docs/manual/)
- Miniaudio's data converter combines sample format conversion, channel conversion, and resampling in a single operation. [Primary source](https://miniaud.io/docs/manual/)

## Extracted text segment 12

- Miniaudio uses a linear congruential generator to produce noise and accepts a custom seed for reproducible tests. [Primary source](https://miniaud.io/docs/manual/)
- Miniaudio ring buffers support both interleaved and deinterleaved audio streams. [Primary source](https://miniaud.io/docs/manual/)

## Extracted text segment 13

- On UWP, miniaudio supports the default playback and capture devices. [Primary source](https://miniaud.io/docs/manual/)
- Miniaudio creates a global device factory when it initializes its first Emscripten context. [Primary source](https://miniaud.io/docs/manual/)
