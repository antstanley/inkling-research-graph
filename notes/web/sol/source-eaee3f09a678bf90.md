---
type: document
title: "Instant (Java Platform SE 8 )"
resource: https://docs.oracle.com/javase/8/docs/api/java/time/Instant.html
description: Findings from the retrieved public document.
source_sha256: 9f20ad466700ca97483e4aa435e79afee26d6d86caad0d912e087c51163a696f
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Java Instant represents a point in time using a long for seconds relative to the Java epoch and an int for the nanosecond within that second. [Primary source](https://docs.oracle.com/javase/8/docs/api/java/time/Instant.html)
- The Java 8 API documentation defines each calendar day on the Java Time-Scale as exactly 86,400 subdivisions called seconds. [Primary source](https://docs.oracle.com/javase/8/docs/api/java/time/Instant.html)

## Extracted text segment 2

- Instant.from converts a TemporalAccessor to an Instant by extracting its INSTANT_SECONDS and NANO_OF_SECOND fields. [Primary source](https://docs.oracle.com/javase/8/docs/api/java/time/Instant.html)
- Truncating an Instant to minutes rounds it down to the start of the minute and clears its seconds and nanoseconds. [Primary source](https://docs.oracle.com/javase/8/docs/api/java/time/Instant.html)

## Extracted text segment 3

- Instant.until returns the number of complete units between two instants in the requested unit. [Primary source](https://docs.oracle.com/javase/8/docs/api/java/time/Instant.html)
- Instant.toEpochMilli converts an instant to milliseconds since the Unix epoch and discards sub-millisecond precision. [Primary source](https://docs.oracle.com/javase/8/docs/api/java/time/Instant.html)

## Extracted text segment 4

- The documentation states that toString returns a non-null ISO-8601 representation of the instant. [Primary source](https://docs.oracle.com/javase/8/docs/api/java/time/Instant.html)
- The documentation specifies that toString uses the same format as DateTimeFormatter.ISO_INSTANT. [Primary source](https://docs.oracle.com/javase/8/docs/api/java/time/Instant.html)
