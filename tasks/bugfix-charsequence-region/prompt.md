## Bug report: `StringIndexOutOfBoundsException` from `StringUtils.startsWith` with a StringBuilder

We pass `StringBuilder`s into `StringUtils` and some calls blow up instead of returning `false`:

```java
StringUtils.startsWith(new StringBuilder("abc"), "abcd");
// java.lang.StringIndexOutOfBoundsException: index 3,length 3
```

With plain `String` arguments the same call correctly returns `false`. We have seen similar
crashes from the `...IgnoreCase` variants.

Please fix the root cause, add a regression test, and make sure the existing test suite passes.
