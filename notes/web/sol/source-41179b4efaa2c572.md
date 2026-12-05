---
type: document
title: "HTML Standard"
resource: https://html.spec.whatwg.org/multipage/nav-history-apis.html
description: Findings from the retrieved public document.
source_sha256: df92482bc8419cb6bb703d712b1c62e2b8eb74d12c9cde8eef723fd70697ec1d
reading_scope: Full extracted publisher body
reviewed_chunks: 16
---

## Extracted text segment 1

- The web platform preserves limited exceptions to cross-origin object access restrictions for compatibility with existing web content. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- Window and Location objects cache cross-origin property descriptors and populate the cache as properties are looked up. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 2

- The specification says a Window object receives its associated Document when the Window object is created. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- The window.open method can navigate an existing browsing context or open and navigate a new auxiliary browsing context. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 3

- The specification defines window.length as the number of child navigables in the associated document tree. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- The specification states that setting window.opener to null clears the reference to the opener browsing context. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 4

- Each browsing context has a WindowProxy that forwards most operations to its wrapped Window object. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- Each Window receives its own Location object when the Window is created. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 5

- A Location object represents its associated document’s URL and provides methods for navigation and reloading. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- The Location replace method navigates to the supplied URL and removes the current page’s entry from session history. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 6

- The History API reloads the current page when history.go receives a delta of zero. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- Calling history.pushState without a URL adds a session history entry that uses the active entry’s URL. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 7

- The Navigation API exposes session history entries for the current navigable and origin. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- The navigate event’s intercept() method can turn an eligible navigation into a same-document navigation. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 8

- In the Navigation API example, the committed promise fulfills as soon as the URL changes. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- When a document is reactivated from the back-forward cache, the Navigation API defers dispose events until after pageshow. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 9

- navigation.entries() returns a new JavaScript array on every call. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- navigation.updateCurrentEntry() updates the current session history entry's Navigation API state in place. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 10

- The Navigation API keeps a prior navigation's finished promise available so it can reject it if a later navigation supersedes it. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- When the Navigation API records the destination history entry, it resolves the tracker’s committed promise with that entry. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 11

- The navigation transition's committed promise fulfills when the current history entry and URL change, after all precommit handlers fulfill. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- The navigate event exposes an AbortSignal that aborts when the navigation is canceled. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 12

- A precommit handler can abort navigation and prevent the corresponding URL and session history updates by returning a rejected promise. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- The NavigationDestination sameDocument flag describes the original navigation, even if interception converts it into a same-document navigation. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 13

- The Navigation API fires navigatesuccess after all interception handler promises fulfill, provided the document is still fully active and the event signal has not been aborted. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- The Navigation API clears the navigate event's source element when the element's document and the navigating document fail the same-origin-domain check. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 14

- The Navigation API temporarily adds a JavaScript execution context to defer promise handlers until after currententrychange and intercept handlers have run. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- Developers can intercept same-document navigations to defer the browser’s usual scrolling and focus behavior. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 15

- PageRevealEvent exposes the ViewTransition object for an inbound cross-document transition when that transition is active as the event fires. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- NotRestoredReasonDetails exposes a string explaining why a document could not be served from the back/forward cache. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)

## Extracted text segment 16

- The source identifies shutdown of an open WebTransport connection during unloading as a reason a page is ineligible for the back/forward cache. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
- When the backing struct supplies children, the resulting NotRestoredReasons object stores them as a frozen array of child NotRestoredReasons objects. [Primary source](https://html.spec.whatwg.org/multipage/nav-history-apis.html)
