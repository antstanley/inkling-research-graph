---
type: document
title: "XML Support in Microsoft SQL Server 2005 | Microsoft Learn"
resource: https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN
description: Findings from the retrieved public document.
source_sha256: 0cf093283af7a569673ef18e679e77190010a47db8a4a5c4795d6ea8929cccb1
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- SQL Server 2005 introduced a native XML type that lets a table hold XML columns alongside relational columns. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)
- A primary XML index in SQL Server 2005 uses a B+tree to index the tags, values, and paths of XML stored in a column. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)

## Extracted text segment 2

- The TYPE directive makes FOR XML return an XML-typed value that can be assigned to a column, variable, or parameter. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)
- SQL Server 2005 can store relational data and XML data in the same database. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)

## Extracted text segment 3

- SQL Server checks XML for well-formedness when it converts an input string to XML during insertion. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)
- The source identifies a 2 GB storage limit per XML instance. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)

## Extracted text segment 4

- SQL Server 2005 extends XQuery with operations that modify XML data. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)
- The primary XML index stores paths in node-to-root order so queries can match a known path suffix. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)

## Extracted text segment 5

- Full-text indexing on XML columns uses element tags to mark token boundaries. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)
- The query optimizer uses estimated costs to choose secondary XML indexes. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)

## Extracted text segment 6

- The TYPE directive returns an XML instance that SQL Server can assign to an XML column, variable, or parameter. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)
- SQL Server preserves XML document order by sorting on XML node identifiers. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)

## Extracted text segment 7

- SQLXML turns XPath queries against mapped XML views into FOR XML EXPLICIT statements for SQL Server. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)
- The sql:overflow annotation designates a database column for storing and retrieving XML content that has no dedicated column mapping. [Primary source](https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2005/administrator/ms345117(v=sql.90)?redirectedfrom=MSDN)
