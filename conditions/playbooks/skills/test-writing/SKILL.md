---
name: test-writing
description: "Workflow for writing high-quality unit tests for an existing class in this repository (coverage of every branch, mutation-resistant assertions). Use when asked to write or improve tests."
---
# Test-writing playbook

1. **Read the class under test completely**, listing every public method and every branch
   (each `if`, loop boundary, early return, and null/empty guard).
2. For each method cover: `null` inputs (each parameter separately), empty values, a typical
   case, boundary cases (single element, first/last position), and every documented example
   in the Javadoc (`<pre>` blocks are a spec: turn each line into an assertion).
3. **Assert exact values**, not just non-null or "contains". A mutated `!=`, `<`/`<=`, or
   off-by-one in a loop bound must make some assertion fail.
4. Include cases that distinguish similar operations (e.g. keep vs delete, count of 0 vs 1 vs many).
5. Follow conventions: JUnit 5, `extends AbstractLangTest`, package-private class and methods.
6. Run the test class; all tests must pass against the current production code. Do not modify production code.
