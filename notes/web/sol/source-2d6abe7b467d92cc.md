---
type: document
title: "decimal — Decimal fixed-point and floating-point arithmetic — Python 3.15.2 documentation"
resource: https://docs.python.org/3/library/decimal.html
description: Findings from the retrieved public document.
source_sha256: f4b752314af46595af475cc612a1ff37ccf04e7aa34985e04685f879e86829ec
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- Python’s decimal module supports correctly rounded base-10 floating-point arithmetic. [Primary source](https://docs.python.org/3/library/decimal.html)
- Decimal contexts keep signal flags set until they are explicitly cleared, allowing programs to inspect conditions after a series of calculations. [Primary source](https://docs.python.org/3/library/decimal.html)

## Extracted text segment 2

- The Decimal constructor preserves every digit supplied in a numeric string, including trailing zeros, regardless of the context precision. [Primary source](https://docs.python.org/3/library/decimal.html)
- Decimal's as_integer_ratio method returns an exact fraction in lowest terms with a positive denominator. [Primary source](https://docs.python.org/3/library/decimal.html)

## Extracted text segment 3

- On success, Decimal.quantize returns the first operand rounded to the exponent of the second operand. [Primary source](https://docs.python.org/3/library/decimal.html)
- Decimal.localcontext temporarily applies a decimal context and restores the previous context when the with block exits. [Primary source](https://docs.python.org/3/library/decimal.html)

## Extracted text segment 4

- With clamp set to 1, the decimal context can lower a large normal number’s exponent and append zeros to its coefficient while preserving its value. [Primary source](https://docs.python.org/3/library/decimal.html)
- When a decimal computation encounters a signal, it sets the corresponding context flag and raises a Python exception if the signal’s trap is enabled. [Primary source](https://docs.python.org/3/library/decimal.html)

## Extracted text segment 5

- Decimal arithmetic can represent 0.1 exactly and can incur round-off error when nonzero digits exceed the configured precision. [Primary source](https://docs.python.org/3/library/decimal.html)
- Python's decimal module gives each thread its own context, so a thread can change its precision independently. [Primary source](https://docs.python.org/3/library/decimal.html)

## Extracted text segment 6

- Decimal’s normalize() method converts different representations of the same numeric value to a common representation. [Primary source](https://docs.python.org/3/library/decimal.html)
- Decimal arithmetic uses the full precision of its inputs and applies context rounding to each operation’s result. [Primary source](https://docs.python.org/3/library/decimal.html)
