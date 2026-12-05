---
type: document
title: "Chapter 6. Special Considerations | FreeBSD Documentation Portal"
resource: https://docs.freebsd.org/en/books/porters-handbook/special/
description: Findings from the retrieved public document.
source_sha256: 93ff3b85d4960bd43f840454886a16bfe80e8ff25fdaa2789b9f669437d006b1
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- FreeBSD ports install files into a staging directory, which supplies the files for the package. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)
- The FreeBSD Ports guide recommends declaring a LIB_DEPENDS dependency on an unbundled library when possible. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)

## Extracted text segment 2

- The FreeBSD ports framework builds ports in parallel by default using multiple make subprocesses. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)
- FreeBSD ports that use CMake build outside the source directory by default. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)

## Extracted text segment 3

- FreeBSD ports use MESON_BUILD_DIR to specify the Meson build directory relative to WRKSRC. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)
- In Go modules mode, the FreeBSD ports framework fetches go.mod and runs go mod download during the fetch phase. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)

## Extracted text segment 4

- For builds that need an X11 display, the Ports Collection starts a virtual framebuffer X server and passes its DISPLAY value to the build. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)
- The USE_GNOME framework automatically adds the dependencies required by the selected GNOME components. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)

## Extracted text segment 5

- The FreeBSD Ports Collection supports both Qt 5 and Qt 6. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)
- A Qt component listed without a dependency suffix is required at both build time and runtime. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)

## Extracted text segment 6

- The qmake ports integration automatically adds qmake as a build dependency. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)
- The configure log can identify required KDE components and other dependencies for a port. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)

## Extracted text segment 7

- Setting JAVA_BUILD adds the selected JDK port as a build dependency. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)
- The ports framework provides a default build target that runs Ant when an Ant-based port defines no do-build target. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)

## Extracted text segment 8

- The Ports Collection allows multiple Python versions to be installed side by side. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)
- The ports tree uses version-number suffixes to give each wxWidgets version a distinct installation name and avoid file conflicts. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)

## Extracted text segment 9

- The ports framework uses the default Lua version when it falls within the requested range. Otherwise, it selects the requested version closest to the default. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)
- The ports tree uses version-number suffixes to give Guile versions distinct installation names and prevent file conflicts. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)

## Extracted text segment 10

- FreeBSD includes an iconv implementation in its base system. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)
- FreeBSD rc.d scripts start services at boot and give administrators a standard way to stop, start, and restart them. [Primary source](https://docs.freebsd.org/en/books/porters-handbook/special/)
