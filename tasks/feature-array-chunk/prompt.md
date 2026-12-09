## Feature request: `ArrayUtils.chunk`

Add to `org.apache.commons.lang3.ArrayUtils` methods that split an array into consecutive
chunks of at most `size` elements:

```java
public static <T> T[][] chunk(T[] array, int size)
public static int[][] chunk(int[] array, int size)
public static long[][] chunk(long[] array, int size)
```

- `chunk(["a","b","c"], 2)` → `[["a","b"], ["c"]]`
- The generic overload must preserve the runtime component type (a `String[]` input yields a `String[][]`).
- Chunks are copies, never the input array itself.
- `null` array → `null`; empty array → empty result.
- `size <= 0` → `IllegalArgumentException` (also when the array is `null`).

Include Javadoc (`@since 3.19.0`) and unit tests in the project's existing style.
