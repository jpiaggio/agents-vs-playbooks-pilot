## Bug report: `Range.isOverlappedBy` misses fully-contained ranges

```java
Range<Integer> outer = Range.of(0, 100);
Range<Integer> inner = Range.of(10, 20);
outer.isOverlappedBy(inner); // false  <-- expected true
inner.isOverlappedBy(outer); // true
```

Overlap should be symmetric: two ranges overlap if they share at least one element.
The same problem shows up in `IntegerRange`, `LongRange` and `DoubleRange`.

Please fix the bug and make sure the existing test suite passes.
