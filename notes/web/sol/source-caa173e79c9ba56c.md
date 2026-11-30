---
type: document
title: "Input | Android NDK | Android Developers"
resource: https://developer.android.com/ndk/reference/group/input
description: Findings from the retrieved public document.
source_sha256: 8eb493a44711d43e14264802a997d0efbabd02499335201f7272890ce647b774
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- Input state queries can return the current state of a key code, scan code, or switch. [Primary source](https://developer.android.com/ndk/reference/group/input)
- The input API defines constants to identify individual axes of a motion event. [Primary source](https://developer.android.com/ndk/reference/group/input)

## Extracted text segment 2

- AInputQueue_getEvent retrieves the next input event available in the queue. [Primary source](https://developer.android.com/ndk/reference/group/input)
- AMotionEvent_getClassification identifies the gesture category of a motion event. [Primary source](https://developer.android.com/ndk/reference/group/input)

## Extracted text segment 3

- Android motion events can flag when another visible window partially or fully covers the window receiving the event. [Primary source](https://developer.android.com/ndk/reference/group/input)
- Android reports touchpad pinch scaling as the ratio of the current distance between the fingers to the distance at the previous gesture report. [Primary source](https://developer.android.com/ndk/reference/group/input)

## Extracted text segment 4

- The touchpad’s horizontal gesture offset reports swipe movement since the previous event as a fraction of the pad’s width. [Primary source](https://developer.android.com/ndk/reference/group/input)
- The documentation defines zero radians of stylus tilt as perpendicular to the surface and pi over two radians as flat against it. [Primary source](https://developer.android.com/ndk/reference/group/input)

## Extracted text segment 5

- Android defines constants for retrieving the motion range of individual coordinates in a motion event. [Primary source](https://developer.android.com/ndk/reference/group/input)
- Android's AKEYCODE_BUTTON_THUMBR indicates that a game controller's right joystick has been pressed. [Primary source](https://developer.android.com/ndk/reference/group/input)

## Extracted text segment 6

- Android's native input API represents input events as opaque structures whose properties are read through accessor functions. [Primary source](https://developer.android.com/ndk/reference/group/input)
- Android classifies a two-finger touchpad pinch as a gesture centered on the current cursor position. [Primary source](https://developer.android.com/ndk/reference/group/input)

## Extracted text segment 7

- AInputEvent_toJava creates a Java copy of a native motion or key event. [Primary source](https://developer.android.com/ndk/reference/group/input)
- AInputQueue_fromJava returns the native queue associated with a Java InputQueue and holds only a weak reference to the Java object. [Primary source](https://developer.android.com/ndk/reference/group/input)

## Extracted text segment 8

- Android indexes historical motion samples in chronological order, starting with the earliest sample. [Primary source](https://developer.android.com/ndk/reference/group/input)
- AMotionEvent_getToolType identifies the contact tool, such as a finger or stylus, when the tool type is known. [Primary source](https://developer.android.com/ndk/reference/group/input)
