---
type: document
title: "Media | Android NDK | Android Developers"
resource: https://developer.android.com/ndk/reference/group/media
description: Findings from the retrieved public document.
source_sha256: b6258bbedbb0b1434c9e24979a21683b376f6ff83b6a891b97b54da3d7912b39
reading_scope: Full extracted publisher body
reviewed_chunks: 18
---

## Extracted text segment 1

- NdkMediaCodec defines per-buffer flags for key frames, codec configuration data, and end-of-stream markers. [Primary source](https://developer.android.com/ndk/reference/group/media)
- The AMediaCodecOnAsyncOutputAvailable callback signals that an output buffer is ready. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 2

- The media format API provides an optional key for low-latency decoding mode. [Primary source](https://developer.android.com/ndk/reference/group/media)
- The video codec capabilities API reports the achievable frame rate range for a given video size. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 3

- AImageReader_acquireNextImageAsync acquires the next image from the reader's queue asynchronously. [Primary source](https://developer.android.com/ndk/reference/group/media)
- AImage_getHardwareBuffer exposes the input image's hardware buffer handle for GPU or other hardware access. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 4

- The Android NDK lets custom media data sources supply random-access reads through a callback. [Primary source](https://developer.android.com/ndk/reference/group/media)
- SecureStop lets a media service limit how many streams a subscriber can play simultaneously across devices. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 5

- AMediaMuxer_append creates a media muxer that adds data to an existing MPEG4 file. [Primary source](https://developer.android.com/ndk/reference/group/media)
- Each Android DEPTH16 pixel packs a depth measurement and its confidence value into a single 16-bit sample. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 6

- Android's YUV_420_888 format stores the Y, U, and V planes in three separate buffers in that order. [Primary source](https://developer.android.com/ndk/reference/group/media)
- Starting at API level 37, AImageReader can return an image whose format differs from the reader's configured format. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 7

- AMediaCodecOnAsyncInputAvailable notifies the client when an input buffer is ready and supplies its index. [Primary source](https://developer.android.com/ndk/reference/group/media)
- Closing an NDK media data source releases its resources and unblocks pending reads. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 8

- The NDK media format provides an optional low-latency setting for decoders. The integer value 1 enables it, and it defaults to 0. [Primary source](https://developer.android.com/ndk/reference/group/media)
- The NDK adaptive playback feature indicates that a video decoder supports seamless resolution changes. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 9

- Video encoders that support HDR editing can generate required HDR metadata for YUV and RGB input when it is missing. [Primary source](https://developer.android.com/ndk/reference/group/media)
- Region-of-interest encoding lets a video encoder spend more bits on important areas within each frame. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 10

- The Android NDK documentation says achievable frame-rate ranges for a given video size come from manufacturer measurements for the specific device and codec. [Primary source](https://developer.android.com/ndk/reference/group/media)
- AImageReader_acquireLatestImage acquires the newest queued image and needs at least two free acquisition slots to discard older images as intended. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 11

- AImageReader_acquireLatestImageAsync retrieves the newest image asynchronously and discards older queued images. [Primary source](https://developer.android.com/ndk/reference/group/media)
- AImageReader_new uses maxImages to cap how many images callers can hold from the reader at once. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 12

- AImageReader_newWithUsage adds a parameter that specifies how the consumer will access the images. [Primary source](https://developer.android.com/ndk/reference/group/media)
- AImage_getCropRect identifies the valid pixel region in coordinates of the image's highest-resolution plane. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 13

- AImage_getPlaneRowStride reports the distance from the start of one pixel row to the start of the next in the selected image plane. [Primary source](https://developer.android.com/ndk/reference/group/media)
- The Android NDK reference states that AImage_getTimestamp reports image timestamps in nanoseconds and that the timebase depends on the image source. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 14

- AMediaCodecStore_findNextDecoderForFormat enumerates decoders that support a supplied media format. [Primary source](https://developer.android.com/ndk/reference/group/media)
- AMediaCodec_dequeueOutputBuffer returns the index of the next available processed output buffer along with its metadata. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 15

- AMediaCodec_setOnFrameRenderedCallback provides precise render timing samples, and callback delivery can be delayed and batched. [Primary source](https://developer.android.com/ndk/reference/group/media)
- AMediaDataSource_setGetAvailableSize registers a callback that estimates how many bytes can be read from a given offset without blocking for I/O. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 16

- SecureStop tracks playback sessions to help enforce per-subscriber limits on simultaneous streams across devices. [Primary source](https://developer.android.com/ndk/reference/group/media)
- The Android NDK DRM API can load previously saved offline keys into a new session. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 17

- The Android NDK documentation states that AMediaExtractor_getSampleTime reports the current sample's presentation timestamp in microseconds. [Primary source](https://developer.android.com/ndk/reference/group/media)
- The Android NDK documentation states that AMediaFormat_setBuffer copies the supplied buffer data into the media format. [Primary source](https://developer.android.com/ndk/reference/group/media)

## Extracted text segment 18

- For MPEG-4 output, AMediaMuxer_setOrientationHint stores the rotation angle in a composition matrix that players can use to orient the video during playback. [Primary source](https://developer.android.com/ndk/reference/group/media)
- AMediaMuxer_writeSampleData requires the application to write encoded samples in chronological order within each track. [Primary source](https://developer.android.com/ndk/reference/group/media)
