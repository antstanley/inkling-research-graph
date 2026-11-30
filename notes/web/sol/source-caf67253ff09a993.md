---
type: document
title: "<uses-feature> | App architecture | Android Developers"
resource: https://developer.android.com/guide/topics/manifest/uses-feature-element
description: Findings from the retrieved public document.
source_sha256: a20142aa5a90a1b3536066ce770571ba00c974bc1a0ee14589d17a87165747c0
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Google Play filters app visibility by comparing the app’s required hardware and software features with the features available on the user’s device. [Primary source](https://developer.android.com/guide/topics/manifest/uses-feature-element)
- Google Play treats an explicitly declared feature as required when its declaration omits the android:required attribute. [Primary source](https://developer.android.com/guide/topics/manifest/uses-feature-element)

## Extracted text segment 2

- Declaring Bluetooth as an optional feature disables Bluetooth-based device filtering on Google Play. [Primary source](https://developer.android.com/guide/topics/manifest/uses-feature-element)
- The Android SDK's aapt2 tool analyzes an app's manifest and applies Google Play's rules to identify required features. [Primary source](https://developer.android.com/guide/topics/manifest/uses-feature-element)

## Extracted text segment 3

- Android's network location feature indicates that an app obtains coarse coordinates from a network-based geolocation system. [Primary source](https://developer.android.com/guide/topics/manifest/uses-feature-element)
- The android.hardware.usb.host feature indicates that the Android device acts as the USB host for connected accessories. [Primary source](https://developer.android.com/guide/topics/manifest/uses-feature-element)

## Extracted text segment 4

- Android apps that declare the SIP-based VoIP feature implicitly declare the base SIP feature unless they explicitly mark it as optional. [Primary source](https://developer.android.com/guide/topics/manifest/uses-feature-element)
- Google Play treats certain hardware permissions as feature requirements by default. An explicit manifest declaration can mark the implied feature as optional and disable filtering based on it. [Primary source](https://developer.android.com/guide/topics/manifest/uses-feature-element)
