---
type: document
title: "Audio and voice notes - OpenClaw"
resource: https://docs.openclaw.ai/nodes/audio
description: Findings from the retrieved public document.
source_sha256: 52dc8b22e442913d7035c2867a589fc2f2054cc415830c8af4e6ff62eb4ff77b
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- With audio understanding enabled, OpenClaw selects the first audio attachment in a message and downloads it if needed. [Primary source](https://docs.openclaw.ai/nodes/audio)
- OpenClaw defaults to a 20 MB audio size limit and allows individual model entries to override it. [Primary source](https://docs.openclaw.ai/nodes/audio)

## Extracted text segment 2

- On channels that support audio preflight, a voice note without a caption can pass a group chat's mention check if its transcript matches a configured mention pattern. [Primary source](https://docs.openclaw.ai/nodes/audio)
- For mention detection, preflight transcribes only the first untranscribed audio attachment. The main media processing phase applies the configured policy to additional attachments. [Primary source](https://docs.openclaw.ai/nodes/audio)
