## Feature request: `Range#span`

Add a method to `org.apache.commons.lang3.Range`:

```java
public Range<T> span(Range<T> other)
```

It returns the smallest range that contains both `this` and `other` (the ranges do not need
to overlap). Requirements:

- The result uses **this** range's comparator.
- If `this` already contains `other`, return `this` (same instance).
- `null` throws `NullPointerException`.

Include Javadoc (`@since 3.19.0`) and unit tests in the project's existing style.


---
You are working autonomously in a sandboxed checkout of this repository. Nobody will answer questions: make reasonable decisions, complete the task end-to-end, and finish with a short summary of what you changed and how you verified it. Maven runs in quiet mode: it prints only warnings, errors and test failures, so a build with no output and exit code 0 succeeded.