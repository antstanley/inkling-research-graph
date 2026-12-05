---
type: document
title: "os — Miscellaneous operating system interfaces — Python 3.15.2 documentation"
resource: https://docs.python.org/3/library/os.html
description: Findings from the retrieved public document.
source_sha256: 6f80c8b1c453dd8c1f5bc5c80043bb9aa76b6b855f77c57f6b9231ee390ce92e
reading_scope: Full extracted publisher body
reviewed_chunks: 15
---

## Extracted text segment 1

- Python's os module provides a portable interface to operating system features. [Primary source](https://docs.python.org/3/library/os.html)
- Python's surrogateescape handler preserves undecodable bytes so they can be recovered when the text is encoded again. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 2

- Python's os.getlogin() returns the login name of the user on the process's controlling terminal. [Primary source](https://docs.python.org/3/library/os.html)
- Python's os.fdopen() wraps an integer file descriptor in an open file object. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 3

- Python's os.copy_file_range copies bytes between file descriptors within the kernel, avoiding a round trip through user space. [Primary source](https://docs.python.org/3/library/os.html)
- Python's os.pread reads up to a specified number of bytes at a given position while preserving the file descriptor's current offset. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 4

- Python's os.preadv reads into multiple mutable buffers from a specified position while preserving the file descriptor's current offset. [Primary source](https://docs.python.org/3/library/os.html)
- Python's os.get_terminal_size returns the terminal window's dimensions as a tuple of column and line counts. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 5

- Starting with Python 3.4, Python creates file descriptors with inheritance disabled by default. [Primary source](https://docs.python.org/3/library/os.html)
- On some Unix platforms, supported Python os functions can use a directory file descriptor as the base for a relative path. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 6

- On Windows, Python's os.listvolumes() lists system volumes, which are typically represented by GUID paths. [Primary source](https://docs.python.org/3/library/os.html)
- A successful os.rename() call changes the file or directory name atomically, as POSIX requires. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 7

- The Python documentation states that os.replace renames a file or directory atomically when the operation succeeds. [Primary source](https://docs.python.org/3/library/os.html)
- The Python documentation says os.scandir can speed up directory scans that also need file types or attributes when the operating system supplies that information during enumeration. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 8

- Python exposes stat_result as a tuple of at least 10 integers for backward compatibility. [Primary source](https://docs.python.org/3/library/os.html)
- The stx_mask field in an os.statx() result identifies which file metadata the call returned. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 9

- Python’s os.statvfs() reports filesystem statistics for a given path, including the number of free blocks available to unprivileged users. [Primary source](https://docs.python.org/3/library/os.html)
- During a top-down os.walk() traversal, callers can prune subtrees by removing directory names from the dirnames list in place. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 10

- Python’s os.memfd_create() creates an anonymous file and returns a descriptor for it. [Primary source](https://docs.python.org/3/library/os.html)
- Reading a Linux timer file descriptor after the timer expires returns the number of expirations in the host’s byte order. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 11

- Python's extended filesystem attribute functions are available only on Linux. [Primary source](https://docs.python.org/3/library/os.html)
- On Unix, Python's exec functions replace the current program while preserving the caller's process ID. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 12

- Python’s os.pidfd_open returns a file descriptor that refers to the process identified by the supplied PID. [Primary source](https://docs.python.org/3/library/os.html)
- Python’s os.register_at_fork runs callbacks registered for the pre-fork stage in reverse registration order. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 13

- On Windows, Python’s os.startfile() returns as soon as the associated application launches. [Primary source](https://docs.python.org/3/library/os.html)
- The WNOWAIT flag lets a later wait call retrieve the same child process status again after os.waitid() reports it. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 14

- On Windows, os.waitstatus_to_exitcode computes the exit code by shifting the wait status eight bits to the right. [Primary source](https://docs.python.org/3/library/os.html)
- The SCHED_BATCH scheduling policy is intended for CPU-intensive processes and aims to keep the rest of the system responsive. [Primary source](https://docs.python.org/3/library/os.html)

## Extracted text segment 15

- The Python documentation says that version 3.11 switched to BCryptGenRandom() on Windows. [Primary source](https://docs.python.org/3/library/os.html)
- With GRND_NONBLOCK set, getrandom() immediately raises BlockingIOError when it would otherwise block. [Primary source](https://docs.python.org/3/library/os.html)
