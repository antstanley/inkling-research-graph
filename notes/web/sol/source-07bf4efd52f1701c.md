---
type: document
title: "Audio | Android NDK | Android Developers"
resource: https://developer.android.com/ndk/reference/group/audio
description: Findings from the retrieved public document.
source_sha256: 12f08b74358380a49582148953fa489f7ae09f69cbdc9bd0dc9670a4c49e7617
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- AAudio's capture policy controls whether other apps or the system can capture audio. [Primary source](https://developer.android.com/ndk/reference/group/audio)
- AAudio's MMAP data path lets apps and audio hardware access the same memory directly. [Primary source](https://developer.android.com/ndk/reference/group/audio)

## Extracted text segment 2

- AAudio opens a stream using the options configured in its stream builder. [Primary source](https://developer.android.com/ndk/reference/group/audio)
- AAudio reports how many frames have been read since the stream was created. [Primary source](https://developer.android.com/ndk/reference/group/audio)

## Extracted text segment 3

- AAudio can adjust buffer latency by changing the threshold at which stream operations block. [Primary source](https://developer.android.com/ndk/reference/group/audio)
- AAudio channel masks describe how channel samples are arranged within an audio frame. [Primary source](https://developer.android.com/ndk/reference/group/audio)

## Extracted text segment 4

- AAudio’s offloaded power-saving mode queues audio in a hardware buffer so the CPU can sleep while playback continues. [Primary source](https://developer.android.com/ndk/reference/group/audio)
- AAudio’s optional content type describes the category of audio being played and can help the framework enforce audio focus. [Primary source](https://developer.android.com/ndk/reference/group/audio)

## Extracted text segment 5

- AAudio's partial data callback returns the number of audio frames it processed. [Primary source](https://developer.android.com/ndk/reference/group/audio)
- AAudio invokes the routing change callback when a stream's routed devices change and supplies their current IDs. [Primary source](https://developer.android.com/ndk/reference/group/audio)

## Extracted text segment 6

- AAudio uses an output stream's content type to optimize how the stream behaves, including whether it pauses when a notification occurs. [Primary source](https://developer.android.com/ndk/reference/group/audio)
- AAudio's data callback runs on a real-time thread owned by AAudio. [Primary source](https://developer.android.com/ndk/reference/group/audio)

## Extracted text segment 7

- AAudio delivers stream routing change callbacks on a dedicated audio framework thread. [Primary source](https://developer.android.com/ndk/reference/group/audio)
- AAudio streams can share audio effects by using the same session ID. [Primary source](https://developer.android.com/ndk/reference/group/audio)

## Extracted text segment 8

- AAudioStream_getHardwareSampleRate reports the hardware sample rate in hertz. [Primary source](https://developer.android.com/ndk/reference/group/audio)
- AAudioStream_getXRunCount reports the number of underruns or overruns on supported streams. [Primary source](https://developer.android.com/ndk/reference/group/audio)

## Extracted text segment 9

- AAudioStream_requestFlush asynchronously discards pending stream data. [Primary source](https://developer.android.com/ndk/reference/group/audio)
- AAudioStream_read can return zero frames or a partial frame count when it times out. [Primary source](https://developer.android.com/ndk/reference/group/audio)

## Extracted text segment 10

- AAudio_getPlatformMMapPolicy reports the platform's MMAP policy for a given device type and audio direction. [Primary source](https://developer.android.com/ndk/reference/group/audio)
- AAudio_setMMapPolicy controls whether new streams use the MMAP or legacy data path in the current process. [Primary source](https://developer.android.com/ndk/reference/group/audio)
