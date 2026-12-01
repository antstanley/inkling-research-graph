---
type: document
title: "GitHub - Kotlin/kotlinx-datetime: KotlinX multiplatform date/time library · GitHub"
resource: https://github.com/Kotlin/kotlinx-datetime
description: Findings from the retrieved public document.
source_sha256: 92a543b1ea218c5abaeafa120a375322881f2528f4625f5f5a88987eabf837bd
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- kotlinx-datetime is a multiplatform Kotlin library for working with dates and times. [Primary source](https://github.com/Kotlin/kotlinx-datetime)
- Calendar-based adjustments to an instant require an explicit time zone because the result depends on that zone’s civil time rules. [Primary source](https://github.com/Kotlin/kotlinx-datetime)

## Extracted text segment 2

- The library omits LocalDateTime arithmetic because it could produce times that fall in daylight saving gaps. The documentation recommends doing arithmetic on Instant values. [Primary source](https://github.com/Kotlin/kotlinx-datetime)
- kotlinx-datetime ordinarily reads time zone data from the host system. The zoneinfo artifact provides a bundled database that applications can use instead. [Primary source](https://github.com/Kotlin/kotlinx-datetime)
