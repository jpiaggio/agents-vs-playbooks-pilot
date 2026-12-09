# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `94ddada8-034b-42af-b19e-462b2937d41b`  
> - **Started:** 12/9/2026, 6:49:49 PM  
> - **Duration:** 2m 35s  
> - **Exported:** 12/9/2026, 6:52:25 PM  

---

<sub>1s</sub>

### User

## Refactoring: extract abbreviation logic out of `StringUtils`

`StringUtils.java` is over 9,000 lines. As a first step to split it up, move the
implementation of the abbreviation methods into a new class:

- Create `org.apache.commons.lang3.StringAbbreviator`, `final`, package-private, not instantiable.
- Move the logic of every `StringUtils.abbreviate(...)` overload and `StringUtils.abbreviateMiddle(...)` there.
- The public methods in `StringUtils` stay (same signatures and Javadoc) but each becomes a
  one-line delegation (`return StringAbbreviator.xxx(...);`).
- Behaviour must not change at all. Do not change any existing tests.


---
You are working autonomously in a sandboxed checkout of this repository. Nobody will answer questions: make reasonable decisions, complete the task end-to-end, and finish with a short summary of what you changed and how you verified it. Maven runs in quiet mode: it prints only warnings, errors and test failures, so a build with no output and exit code 0 succeeded.

---

<sub>3s</sub>

### Copilot

Restated criteria: new final, package-private `StringAbbreviator` with a private constructor. It holds the logic for all `abbreviate` overloads and `abbreviateMiddle`. `StringUtils` methods keep their signatures and Javadoc and become one-line delegations. Behaviour and existing tests are unchanged. Starting with the explorer.

---

<sub>6s</sub>

### task (Completed)

### `grep`

**abbreviate|ELLIPSIS**

`"abbreviate|ELLIPSIS" (src/main/java/org/apache/commons/lang3/StringUtils.java)`

<details>
<summary>75 matches</summary>

```
[grep content: 73 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

StringUtils.java (73 match(es)):
  90:  *      - abbreviates a string using ellipses or another given String</li>
  144:      * This is a 3 character version of an ellipsis. There is a Unicode character for a HORIZONTAL ELLIPSIS, U+2026 … this isn't it.
  146:     private static final String ELLIPSIS3 = "...";
  213:      *   <li>Else abbreviate it to {@code (substring(str, 0, max-3) + "...")}.</li>
  221:      * StringUtils.abbreviate(null, *)      = null
  222:      * StringUtils.abbreviate("", 4)        = ""
  223:      * StringUtils.abbreviate("abcdefg", 6) = "abc..."
  224:      * StringUtils.abbreviate("abcdefg", 7) = "abcdefg"
  225:      * StringUtils.abbreviate("abcdefg", 8) = "abcdefg"
  226:      * StringUtils.abbreviate("abcdefg", 4) = "a..."
  227:      * StringUtils.abbreviate("abcdefg", 3) = IllegalArgumentException
  232:      * @return abbreviated String, {@code null} if null String input
  236:     public static String abbreviate(final String str, final int maxWidth) {
  237:         return abbreviate(str, ELLIPSIS3, 0, maxWidth);
  244:      * <p>Works like {@code abbreviate(String, int)}, but allows you to specify
  253:      * StringUtils.abbreviate(null, *, *)                = null
  254:      * StringUtils.abbreviate("", 0, 4)                  = ""
  255:      * StringUtils.abbreviate("abcdefghijklmno", -1, 10) = "abcdefg..."
  256:      * StringUtils.abbreviate("abcdefghijklmno", 0, 10)  = "abcdefg..."
  257:      * StringUtils.abbreviate("abcdefghijklmno", 1, 10)  = "abcdefg..."
  258:      * StringUtils.abbreviate("abcdefghijklmno", 4, 10)  = "abcdefg..."
  259:      * StringUtils.abbreviate("abcdefghijklmno", 5, 10)  = "...fghi..."
  260:      * StringUtils.abbreviate("abcdefghijklmno", 6, 10)  = "...ghij..."
  261:      * StringUtils.abbreviate("abcdefghijklmno", 8, 10)  = "...ijklmno"
  262:      * StringUtils.abbreviate("abcdefghijklmno", 10, 10) = "...ijklmno"
  263:      * StringUtils.abbreviate("abcdefghijklmno", 12, 10) = "...ijklmno"
  264:      * StringUtils.abbreviate("abcdefghij", 0, 3)        = IllegalArgumentException
  265:      * StringUtils.abbreviate("abcdefghij", 5, 6)        = IllegalArgumentException
  271:      * @return abbreviated String, {@code null} if null String input
  275:     public static String abbreviate(final String str, final int offset, final int maxWidth) {
  276:         return abbreviate(str, ELLIPSIS3, offset, maxWidth);
  288:      *   <li>Else abbreviate it to {@code (substring(str, 0, max-abbrevMarker.length) + abbrevMarker)}.</li>
  296:      * StringUtils.abbreviate(null, "...", *)      = null
  297:      * StringUtils.abbreviate("abcdefg", null, *)  = "abcdefg"
  298:      * StringUtils.abbreviate("", "...", 4)        = ""
  299:      * StringUtils.abbreviate("abcdefg", ".", 5)   = "abcd."
  300:      * StringUtils.abbreviate("abcdefg", ".", 7)   = "abcdefg"
  301:      * StringUtils.abbreviate("abcdefg", ".", 8)   = "abcdefg"
  302:      * StringUtils.abbreviate("abcdefg", "..", 4)  = "ab.."
  303:      * StringUtils.abbreviate("abcdefg", "..", 3)  = "a.."
  304:      * StringUtils.abbreviate("abcdefg", "..", 2)  = IllegalArgumentException
  305:      * StringUtils.abbreviate("abcdefg", "...", 3) = IllegalArgumentException
  311:      * @return abbreviated String, {@code null} if null String input
  315:     public static String abbreviate(final String str, final String abbrevMarker, final int maxWidth) {
  316:         return abbreviate(str, abbrevMarker, 0, maxWidth);
  323:      * <p>Works like {@code abbreviate(String, String, int)}, but allows you to specify
  331:      * StringUtils.abbreviate(null, null, *, *)                 = null
  332:      * StringUtils.abbreviate("abcdefghijklmno", null, *, *)    = "abcdefghijklmno"
  333:      * StringUtils.abbreviate("", "...", 0, 4)                  = ""
  334:      * StringUtils.abbreviate("abcdefghijklmno", "---", -1, 10) = "abcdefg---"
  335:      * StringUtils.abbreviate("abcdefghijklmno", ",", 0, 10)    = "abcdefghi,"
  336:      * StringUtils.abbreviate("abcdefghijklmno", ",", 1, 10)    = "abcdefghi,"
  337:      * StringUtils.abbreviate("abcdefghijklmno", ",", 2, 10)    = "abcdefghi,"
  338:      * StringUtils.abbreviate("abcdefghijklmno", "::", 4, 10)   = "::efghij::"
  339:      * StringUtils.abbreviate("abcdefghijklmno", "...", 6, 10)  = "...ghij..."
  340:      * StringUtils.abbreviate("abcdefghijklmno", "*", 9, 10)    = "*ghijklmno"
  341:      * StringUtils.abbreviate("abcdefghijklmno", "'", 10, 10)   = "'ghijklmno"
  342:      * StringUtils.abbreviate("abcdefghijklmno", "!", 12, 10)   = "!ghijklmno"
  343:      * StringUtils.abbreviate("abcdefghij", "abra", 0, 4)       = IllegalArgumentException
  344:      * StringUtils.abbreviate("abcdefghij", "...", 5, 6)        = IllegalArgumentException
  351:      * @return abbreviated String, {@code null} if null String input
  355:     public static String abbreviate(final String str, final String abbrevMarker, int offset, final int maxWidth) {
  386:             return abbrevMarker + abbreviate(str.substring(offset), abbrevMarker, maxWidth - abbrevMarkerLength);
  400:      * <li>The abbreviated String will have enough room for the length supplied replacement String
  407:      * StringUtils.abbreviateMiddle(null, null, 0)    = null
  408:      * StringUtils.abbreviateMiddle("abc", null, 0)   = "abc"
  409:      * StringUtils.abbreviateMiddle("abc", ".", 0)    = "abc"
  410:      * StringUtils.abbreviateMiddle("abc", ".", 3)    = "abc"
  411:      * StringUtils.abbreviateMiddle("abcdef", ".", 4) = "ab.f"
  414:      * @param str  the String to abbreviate, may be null
  416:      * @param length the length to abbreviate {@code str} to.
  417:      * @return the abbreviated String if the above criteria is met, or the original String supplied for abbreviation.
  420:     public static String abbreviateMiddle(final String str, final String middle, final int length) {
```

</details>


### `grep`

**^import**

`"^import " (src/main/java/org/apache/commons/lang3/StringUtils.java)`

<details>
<summary>17 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:19:import java.io.UnsupportedEncodingException;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:20:import java.nio.CharBuffer;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:21:import java.nio.charset.Charset;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:22:import java.text.Normalizer;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:23:import java.util.ArrayList;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:24:import java.util.Arrays;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:25:import java.util.Iterator;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:26:import java.util.List;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:27:import java.util.Locale;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:28:import java.util.Objects;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:29:import java.util.Set;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:30:import java.util.function.Supplier;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:31:import java.util.regex.Pattern;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:32:import java.util.stream.Collectors;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:34:import org.apache.commons.lang3.function.Suppliers;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:35:import org.apache.commons.lang3.stream.LangCollectors;
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:36:import org.apache.commons.lang3.stream.Streams;
```

</details>


### `grep`

**abbreviate|ELLIPSIS**

`"abbreviate|ELLIPSIS" (src)`

<details>
<summary>26 matches</summary>

```
/workspace/src/site/xdoc/upgradeto3_0.xml:1
/workspace/src/changes/changes.xml:7
/workspace/src/site/xdoc/upgradeto2_0.xml:2
/workspace/src/site/xdoc/article2_5.xml:1
/workspace/src/site/xdoc/article2_4.xml:1
/workspace/src/site/xdoc/upgradeto2_5.xml:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-2.0.txt:2
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.8.1.txt:4
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.6.txt:3
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.7.txt:3
/workspace/src/site/resources/release-notes/RELEASE-NOTES-2.5.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.2.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.1.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.9.txt:4
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.2.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.8.txt:4
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.0.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.2.1.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.10.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.5.txt:2
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.4.txt:2
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:23
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:73
/workspace/src/main/java/org/apache/commons/lang3/CharUtils.java:1
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:74
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 138-150)`

<details>
<summary>11 lines</summary>

```
    //
    // Append:
    // String.concat about twice as fast as StringBuffer.append
    // (not sure who tested this)

    /**
     * This is a 3 character version of an ellipsis. There is a Unicode character for a HORIZONTAL ELLIPSIS, U+2026 … this isn't it.
     */
    private static final String ELLIPSIS3 = "...";

    /**
     * A String for a space character.
     *
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 204-450)`

<details>
<summary>241 lines</summary>

```

    /**
     * Abbreviates a String using ellipses. This will turn
     * "Now is the time for all good men" into "Now is the time for..."
     *
     * <p>Specifically:</p>
     * <ul>
     *   <li>If the number of characters in {@code str} is less than or equal to
     *       {@code maxWidth}, return {@code str}.</li>
     *   <li>Else abbreviate it to {@code (substring(str, 0, max-3) + "...")}.</li>
     *   <li>If {@code maxWidth} is less than {@code 4}, throw an
     *       {@link IllegalArgumentException}.</li>
     *   <li>In no case will it return a String of length greater than
     *       {@code maxWidth}.</li>
     * </ul>
     *
     * <pre>
     * StringUtils.abbreviate(null, *)      = null
     * StringUtils.abbreviate("", 4)        = ""
     * StringUtils.abbreviate("abcdefg", 6) = "abc..."
     * StringUtils.abbreviate("abcdefg", 7) = "abcdefg"
     * StringUtils.abbreviate("abcdefg", 8) = "abcdefg"
     * StringUtils.abbreviate("abcdefg", 4) = "a..."
     * StringUtils.abbreviate("abcdefg", 3) = IllegalArgumentException
     * </pre>
     *
     * @param str  the String to check, may be null
     * @param maxWidth  maximum length of result String, must be at least 4
     * @return abbreviated String, {@code null} if null String input
     * @throws IllegalArgumentException if the width is too small
     * @since 2.0
     */
    public static String abbreviate(final String str, final int maxWidth) {
        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
    }

    /**
     * Abbreviates a String using ellipses. This will turn
     * "Now is the time for all good men" into "...is the time for..."
     *
     * <p>Works like {@code abbreviate(String, int)}, but allows you to specify
     * a "left edge" offset.  Note that this left edge is not necessarily going to
     * be the leftmost character in the result, or the first character following the
     * ellipses, but it will appear somewhere in the result.
     *
     * <p>In no case will it return a String of length greater than
     * {@code maxWidth}.</p>
     *
     * <pre>
     * StringUtils.abbreviate(null, *, *)                = null
     * StringUtils.abbreviate("", 0, 4)                  = ""
     * StringUtils.abbreviate("abcdefghijklmno", -1, 10) = "abcdefg..."
     * StringUtils.abbreviate("abcdefghijklmno", 0, 10)  = "abcdefg..."
     * StringUtils.abbreviate("abcdefghijklmno", 1, 10)  = "abcdefg..."
     * StringUtils.abbreviate("abcdefghijklmno", 4, 10)  = "abcdefg..."
     * StringUtils.abbreviate("abcdefghijklmno", 5, 10)  = "...fghi..."
     * StringUtils.abbreviate("abcdefghijklmno", 6, 10)  = "...ghij..."
     * StringUtils.abbreviate("abcdefghijklmno", 8, 10)  = "...ijklmno"
     * StringUtils.abbreviate("abcdefghijklmno", 10, 10) = "...ijklmno"
     * StringUtils.abbreviate("abcdefghijklmno", 12, 10) = "...ijklmno"
     * StringUtils.abbreviate("abcdefghij", 0, 3)        = IllegalArgumentException
     * StringUtils.abbreviate("abcdefghij", 5, 6)        = IllegalArgumentException
     * </pre>
     *
     * @param str  the String to check, may be null
     * @param offset  left edge of source String
     * @param maxWidth  maximum length of result String, must be at least 4
     * @return abbreviated String, {@code null} if null String input
     * @throws IllegalArgumentException if the width is too small
     * @since 2.0
     */
    public static String abbreviate(final String str, final int offset, final int maxWidth) {
        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
    }

    /**
     * Abbreviates a String using another given String as replacement marker. This will turn
     * "Now is the time for all good men" into "Now is the time for..." if "..." was defined
     * as the replacement marker.
     *
     * <p>Specifically:</p>
     * <ul>
     *   <li>If the number of characters in {@code str} is less than or equal to
     *       {@code maxWidth}, return {@code str}.</li>
     *   <li>Else abbreviate it to {@code (substring(str, 0, max-abbrevMarker.length) + abbrevMarker)}.</li>
     *   <li>If {@code maxWidth} is less than {@code abbrevMarker.length + 1}, throw an
     *       {@link IllegalArgumentException}.</li>
     *   <li>In no case will it return a String of length greater than
     *       {@code maxWidth}.</li>
     * </ul>
     *
     * <pre>
     * StringUtils.abbreviate(null, "...", *)      = null
     * StringUtils.abbreviate("abcdefg", null, *)  = "abcdefg"
     * StringUtils.abbreviate("", "...", 4)        = ""
     * StringUtils.abbreviate("abcdefg", ".", 5)   = "abcd."
     * StringUtils.abbreviate("abcdefg", ".", 7)   = "abcdefg"
     * StringUtils.abbreviate("abcdefg", ".", 8)   = "abcdefg"
     * StringUtils.abbreviate("abcdefg", "..", 4)  = "ab.."
     * StringUtils.abbreviate("abcdefg", "..", 3)  = "a.."
     * StringUtils.abbreviate("abcdefg", "..", 2)  = IllegalArgumentException
     * StringUtils.abbreviate("abcdefg", "...", 3) = IllegalArgumentException
     * </pre>
     *
     * @param str  the String to check, may be null
     * @param abbrevMarker  the String used as replacement marker
     * @param maxWidth  maximum length of result String, must be at least {@code abbrevMarker.length + 1}
     * @return abbreviated String, {@code null} if null String input
     * @throws IllegalArgumentException if the width is too small
     * @since 3.6
     */
    public static String abbreviate(final String str, final String abbrevMarker, final int maxWidth) {
        return abbreviate(str, abbrevMarker, 0, maxWidth);
    }
    /**
     * Abbreviates a String using a given replacement marker. This will turn
     * "Now is the time for all good men" into "...is the time for..." if "..." was defined
     * as the replacement marker.
     *
     * <p>Works like {@code abbreviate(String, String, int)}, but allows you to specify
     * a "left edge" offset.  Note that this left edge is not necessarily going to
     * be the leftmost character in the result, or the first character following the
     * replacement marker, but it will appear somewhere in the result.
     *
     * <p>In no case will it return a String of length greater than {@code maxWidth}.</p>
     *
     * <pre>
     * StringUtils.abbreviate(null, null, *, *)                 = null
     * StringUtils.abbreviate("abcdefghijklmno", null, *, *)    = "abcdefghijklmno"
     * StringUtils.abbreviate("", "...", 0, 4)                  = ""
     * StringUtils.abbreviate("abcdefghijklmno", "---", -1, 10) = "abcdefg---"
     * StringUtils.abbreviate("abcdefghijklmno", ",", 0, 10)    = "abcdefghi,"
     * StringUtils.abbreviate("abcdefghijklmno", ",", 1, 10)    = "abcdefghi,"
     * StringUtils.abbreviate("abcdefghijklmno", ",", 2, 10)    = "abcdefghi,"
     * StringUtils.abbreviate("abcdefghijklmno", "::", 4, 10)   = "::efghij::"
     * StringUtils.abbreviate("abcdefghijklmno", "...", 6, 10)  = "...ghij..."
     * StringUtils.abbreviate("abcdefghijklmno", "*", 9, 10)    = "*ghijklmno"
     * StringUtils.abbreviate("abcdefghijklmno", "'", 10, 10)   = "'ghijklmno"
     * StringUtils.abbreviate("abcdefghijklmno", "!", 12, 10)   = "!ghijklmno"
     * StringUtils.abbreviate("abcdefghij", "abra", 0, 4)       = IllegalArgumentException
     * StringUtils.abbreviate("abcdefghij", "...", 5, 6)        = IllegalArgumentException
     * </pre>
     *
     * @param str  the String to check, may be null
     * @param abbrevMarker  the String used as replacement marker
     * @param offset  left edge of source String
     * @param maxWidth  maximum length of result String, must be at least 4
     * @return abbreviated String, {@code null} if null String input
     * @throws IllegalArgumentException if the width is too small
     * @since 3.6
     */
    public static String abbreviate(final String str, final String abbrevMarker, int offset, final int maxWidth) {
        if (isNotEmpty(str) && EMPTY.equals(abbrevMarker) && maxWidth > 0) {
            return substring(str, 0, maxWidth);
        }
        if (isAnyEmpty(str, abbrevMarker)) {
            return str;
        }
        final int abbrevMarkerLength = abbrevMarker.length();
        final int minAbbrevWidth = abbrevMarkerLength + 1;
        final int minAbbrevWidthOffset = abbrevMarkerLength + abbrevMarkerLength + 1;

        if (maxWidth < minAbbrevWidth) {
            throw new IllegalArgumentException(String.format("Minimum abbreviation width is %d", minAbbrevWidth));
        }
        final int strLen = str.length();
        if (strLen <= maxWidth) {
            return str;
        }
        if (offset > strLen) {
            offset = strLen;
        }
        if (strLen - offset < maxWidth - abbrevMarkerLength) {
            offset = strLen - (maxWidth - abbrevMarkerLength);
        }
        if (offset <= abbrevMarkerLength + 1) {
            return str.substring(0, maxWidth - abbrevMarkerLength) + abbrevMarker;
        }
        if (maxWidth < minAbbrevWidthOffset) {
            throw new IllegalArgumentException(String.format("Minimum abbreviation width with offset is %d", minAbbrevWidthOffset));
        }
        if (offset + maxWidth - abbrevMarkerLength < strLen) {
            return abbrevMarker + abbreviate(str.substring(offset), abbrevMarker, maxWidth - abbrevMarkerLength);
        }
        return abbrevMarker + str.substring(strLen - (maxWidth - abbrevMarkerLength));
    }

    /**
     * Abbreviates a String to the length passed, replacing the middle characters with the supplied
     * replacement String.
     *
     * <p>This abbreviation only occurs if the following criteria is met:</p>
     * <ul>
     * <li>Neither the String for abbreviation nor the replacement String are null or empty </li>
     * <li>The length to truncate to is less than the length of the supplied String</li>
     * <li>The length to truncate to is greater than 0</li>
     * <li>The abbreviated String will have enough room for the length supplied replacement String
     * and the first and last characters of the supplied String for abbreviation</li>
     * </ul>
     * <p>Otherwise, the returned String will be the same as the supplied String for abbreviation.
     * </p>
     *
     * <pre>
     * StringUtils.abbreviateMiddle(null, null, 0)    = null
     * StringUtils.abbreviateMiddle("abc", null, 0)   = "abc"
     * StringUtils.abbreviateMiddle("abc", ".", 0)    = "abc"
     * StringUtils.abbreviateMiddle("abc", ".", 3)    = "abc"
     * StringUtils.abbreviateMiddle("abcdef", ".", 4) = "ab.f"
     * </pre>
     *
     * @param str  the String to abbreviate, may be null
     * @param middle the String to replace the middle characters with, may be null
     * @param length the length to abbreviate {@code str} to.
     * @return the abbreviated String if the above criteria is met, or the original String supplied for abbreviation.
     * @since 2.5
     */
    public static String abbreviateMiddle(final String str, final String middle, final int length) {
        if (isAnyEmpty(str, middle) || length >= str.length() || length < middle.length() + 2) {
            return str;
        }
        final int targetSting = length - middle.length();
        final int startOffset = targetSting / 2 + targetSting % 2;
        final int endOffset = str.length() - targetSting / 2;
        return str.substring(0, startOffset) + middle + str.substring(endOffset);
    }

    /**
     * Appends the suffix to the end of the string if the string does not already end with any of the suffixes.
     *
     * <pre>
     * StringUtils.appendIfMissing(null, null)      = null
     * StringUtils.appendIfMissing("abc", null)     = "abc"
     * StringUtils.appendIfMissing("", "xyz"        = "xyz"
     * StringUtils.appendIfMissing("abc", "xyz")    = "abcxyz"
     * StringUtils.appendIfMissing("abcxyz", "xyz") = "abcxyz"
     * StringUtils.appendIfMissing("abcXYZ", "xyz") = "abcXYZxyz"
     * </pre>
     * <p>
     * With additional suffixes,
     * </p>
     *
     * <pre>
     * StringUtils.appendIfMissing(null, null, null)       = null
     * StringUtils.appendIfMissing("abc", null, null)      = "abc"
     * StringUtils.appendIfMissing("", "xyz", null)        = "xyz"
     * StringUtils.appendIfMissing("abc", "xyz", new CharSequence[]{null}) = "abcxyz"
     * StringUtils.appendIfMissing("abc", "xyz", "")       = "abc"
```

</details>


### `grep`

**ELLIPSIS3|abbreviate(Middle)?\\(**

`"ELLIPSIS3|abbreviate(Middle)?\(" in *.java (src/main/java/org/apache/commons/lang3/StringUtils.java)`

<details>
<summary>63 matches</summary>

```
[grep content: 61 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

StringUtils.java (61 match(es)):
  146:     private static final String ELLIPSIS3 = "...";
  221:      * StringUtils.abbreviate(null, *)      = null
  222:      * StringUtils.abbreviate("", 4)        = ""
  223:      * StringUtils.abbreviate("abcdefg", 6) = "abc..."
  224:      * StringUtils.abbreviate("abcdefg", 7) = "abcdefg"
  225:      * StringUtils.abbreviate("abcdefg", 8) = "abcdefg"
  226:      * StringUtils.abbreviate("abcdefg", 4) = "a..."
  227:      * StringUtils.abbreviate("abcdefg", 3) = IllegalArgumentException
  236:     public static String abbreviate(final String str, final int maxWidth) {
  237:         return abbreviate(str, ELLIPSIS3, 0, maxWidth);
  244:      * <p>Works like {@code abbreviate(String, int)}, but allows you to specify
  253:      * StringUtils.abbreviate(null, *, *)                = null
  254:      * StringUtils.abbreviate("", 0, 4)                  = ""
  255:      * StringUtils.abbreviate("abcdefghijklmno", -1, 10) = "abcdefg..."
  256:      * StringUtils.abbreviate("abcdefghijklmno", 0, 10)  = "abcdefg..."
  257:      * StringUtils.abbreviate("abcdefghijklmno", 1, 10)  = "abcdefg..."
  258:      * StringUtils.abbreviate("abcdefghijklmno", 4, 10)  = "abcdefg..."
  259:      * StringUtils.abbreviate("abcdefghijklmno", 5, 10)  = "...fghi..."
  260:      * StringUtils.abbreviate("abcdefghijklmno", 6, 10)  = "...ghij..."
  261:      * StringUtils.abbreviate("abcdefghijklmno", 8, 10)  = "...ijklmno"
  262:      * StringUtils.abbreviate("abcdefghijklmno", 10, 10) = "...ijklmno"
  263:      * StringUtils.abbreviate("abcdefghijklmno", 12, 10) = "...ijklmno"
  264:      * StringUtils.abbreviate("abcdefghij", 0, 3)        = IllegalArgumentException
  265:      * StringUtils.abbreviate("abcdefghij", 5, 6)        = IllegalArgumentException
  275:     public static String abbreviate(final String str, final int offset, final int maxWidth) {
  276:         return abbreviate(str, ELLIPSIS3, offset, maxWidth);
  296:      * StringUtils.abbreviate(null, "...", *)      = null
  297:      * StringUtils.abbreviate("abcdefg", null, *)  = "abcdefg"
  298:      * StringUtils.abbreviate("", "...", 4)        = ""
  299:      * StringUtils.abbreviate("abcdefg", ".", 5)   = "abcd."
  300:      * StringUtils.abbreviate("abcdefg", ".", 7)   = "abcdefg"
  301:      * StringUtils.abbreviate("abcdefg", ".", 8)   = "abcdefg"
  302:      * StringUtils.abbreviate("abcdefg", "..", 4)  = "ab.."
  303:      * StringUtils.abbreviate("abcdefg", "..", 3)  = "a.."
  304:      * StringUtils.abbreviate("abcdefg", "..", 2)  = IllegalArgumentException
  305:      * StringUtils.abbreviate("abcdefg", "...", 3) = IllegalArgumentException
  315:     public static String abbreviate(final String str, final String abbrevMarker, final int maxWidth) {
  316:         return abbreviate(str, abbrevMarker, 0, maxWidth);
  323:      * <p>Works like {@code abbreviate(String, String, int)}, but allows you to specify
  331:      * StringUtils.abbreviate(null, null, *, *)                 = null
  332:      * StringUtils.abbreviate("abcdefghijklmno", null, *, *)    = "abcdefghijklmno"
  333:      * StringUtils.abbreviate("", "...", 0, 4)                  = ""
  334:      * StringUtils.abbreviate("abcdefghijklmno", "---", -1, 10) = "abcdefg---"
  335:      * StringUtils.abbreviate("abcdefghijklmno", ",", 0, 10)    = "abcdefghi,"
  336:      * StringUtils.abbreviate("abcdefghijklmno", ",", 1, 10)    = "abcdefghi,"
  337:      * StringUtils.abbreviate("abcdefghijklmno", ",", 2, 10)    = "abcdefghi,"
  338:      * StringUtils.abbreviate("abcdefghijklmno", "::", 4, 10)   = "::efghij::"
  339:      * StringUtils.abbreviate("abcdefghijklmno", "...", 6, 10)  = "...ghij..."
  340:      * StringUtils.abbreviate("abcdefghijklmno", "*", 9, 10)    = "*ghijklmno"
  341:      * StringUtils.abbreviate("abcdefghijklmno", "'", 10, 10)   = "'ghijklmno"
  342:      * StringUtils.abbreviate("abcdefghijklmno", "!", 12, 10)   = "!ghijklmno"
  343:      * StringUtils.abbreviate("abcdefghij", "abra", 0, 4)       = IllegalArgumentException
  344:      * StringUtils.abbreviate("abcdefghij", "...", 5, 6)        = IllegalArgumentException
  355:     public static String abbreviate(final String str, final String abbrevMarker, int offset, final int maxWidth) {
  386:             return abbrevMarker + abbreviate(str.substring(offset), abbrevMarker, maxWidth - abbrevMarkerLength);
  407:      * StringUtils.abbreviateMiddle(null, null, 0)    = null
  408:      * StringUtils.abbreviateMiddle("abc", null, 0)   = "abc"
  409:      * StringUtils.abbreviateMiddle("abc", ".", 0)    = "abc"
  410:      * StringUtils.abbreviateMiddle("abc", ".", 3)    = "abc"
  411:      * StringUtils.abbreviateMiddle("abcdef", ".", 4) = "ab.f"
  420:     public static String abbreviateMiddle(final String str, final String middle, final int length) {
```

</details>


### `grep`

**StringUtils\\.abbreviate|ELLIPSIS**

`"StringUtils\.abbreviate|ELLIPSIS" (src/main/java)`

<details>
<summary>55 matches</summary>

```
[grep content: 53 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

StringUtils.java (53 match(es)):
  144:      * This is a 3 character version of an ellipsis. There is a Unicode character for a HORIZONTAL ELLIPSIS, U+2026 … this isn't it.
  146:     private static final String ELLIPSIS3 = "...";
  221:      * StringUtils.abbreviate(null, *)      = null
  222:      * StringUtils.abbreviate("", 4)        = ""
  223:      * StringUtils.abbreviate("abcdefg", 6) = "abc..."
  224:      * StringUtils.abbreviate("abcdefg", 7) = "abcdefg"
  225:      * StringUtils.abbreviate("abcdefg", 8) = "abcdefg"
  226:      * StringUtils.abbreviate("abcdefg", 4) = "a..."
  227:      * StringUtils.abbreviate("abcdefg", 3) = IllegalArgumentException
  237:         return abbreviate(str, ELLIPSIS3, 0, maxWidth);
  253:      * StringUtils.abbreviate(null, *, *)                = null
  254:      * StringUtils.abbreviate("", 0, 4)                  = ""
  255:      * StringUtils.abbreviate("abcdefghijklmno", -1, 10) = "abcdefg..."
  256:      * StringUtils.abbreviate("abcdefghijklmno", 0, 10)  = "abcdefg..."
  257:      * StringUtils.abbreviate("abcdefghijklmno", 1, 10)  = "abcdefg..."
  258:      * StringUtils.abbreviate("abcdefghijklmno", 4, 10)  = "abcdefg..."
  259:      * StringUtils.abbreviate("abcdefghijklmno", 5, 10)  = "...fghi..."
  260:      * StringUtils.abbreviate("abcdefghijklmno", 6, 10)  = "...ghij..."
  261:      * StringUtils.abbreviate("abcdefghijklmno", 8, 10)  = "...ijklmno"
  262:      * StringUtils.abbreviate("abcdefghijklmno", 10, 10) = "...ijklmno"
  263:      * StringUtils.abbreviate("abcdefghijklmno", 12, 10) = "...ijklmno"
  264:      * StringUtils.abbreviate("abcdefghij", 0, 3)        = IllegalArgumentException
  265:      * StringUtils.abbreviate("abcdefghij", 5, 6)        = IllegalArgumentException
  276:         return abbreviate(str, ELLIPSIS3, offset, maxWidth);
  296:      * StringUtils.abbreviate(null, "...", *)      = null
  297:      * StringUtils.abbreviate("abcdefg", null, *)  = "abcdefg"
  298:      * StringUtils.abbreviate("", "...", 4)        = ""
  299:      * StringUtils.abbreviate("abcdefg", ".", 5)   = "abcd."
  300:      * StringUtils.abbreviate("abcdefg", ".", 7)   = "abcdefg"
  301:      * StringUtils.abbreviate("abcdefg", ".", 8)   = "abcdefg"
  302:      * StringUtils.abbreviate("abcdefg", "..", 4)  = "ab.."
  303:      * StringUtils.abbreviate("abcdefg", "..", 3)  = "a.."
  304:      * StringUtils.abbreviate("abcdefg", "..", 2)  = IllegalArgumentException
  305:      * StringUtils.abbreviate("abcdefg", "...", 3) = IllegalArgumentException
  331:      * StringUtils.abbreviate(null, null, *, *)                 = null
  332:      * StringUtils.abbreviate("abcdefghijklmno", null, *, *)    = "abcdefghijklmno"
  333:      * StringUtils.abbreviate("", "...", 0, 4)                  = ""
  334:      * StringUtils.abbreviate("abcdefghijklmno", "---", -1, 10) = "abcdefg---"
  335:      * StringUtils.abbreviate("abcdefghijklmno", ",", 0, 10)    = "abcdefghi,"
  336:      * StringUtils.abbreviate("abcdefghijklmno", ",", 1, 10)    = "abcdefghi,"
  337:      * StringUtils.abbreviate("abcdefghijklmno", ",", 2, 10)    = "abcdefghi,"
  338:      * StringUtils.abbreviate("abcdefghijklmno", "::", 4, 10)   = "::efghij::"
  339:      * StringUtils.abbreviate("abcdefghijklmno", "...", 6, 10)  = "...ghij..."
  340:      * StringUtils.abbreviate("abcdefghijklmno", "*", 9, 10)    = "*ghijklmno"
  341:      * StringUtils.abbreviate("abcdefghijklmno", "'", 10, 10)   = "'ghijklmno"
  342:      * StringUtils.abbreviate("abcdefghijklmno", "!", 12, 10)   = "!ghijklmno"
  343:      * StringUtils.abbreviate("abcdefghij", "abra", 0, 4)       = IllegalArgumentException
  344:      * StringUtils.abbreviate("abcdefghij", "...", 5, 6)        = IllegalArgumentException
  407:      * StringUtils.abbreviateMiddle(null, null, 0)    = null
  408:      * StringUtils.abbreviateMiddle("abc", null, 0)   = "abc"
  409:      * StringUtils.abbreviateMiddle("abc", ".", 0)    = "abc"
  410:      * StringUtils.abbreviateMiddle("abc", ".", 3)    = "abc"
  411:      * StringUtils.abbreviateMiddle("abcdef", ".", 4) = "ab.f"
```

</details>


### `grep`

**void test|@Test|^import|^public class**

`"void test|@Test|^import|^public class" (src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java)`

<details>
<summary>22 matches</summary>

```
[grep content: 20 matches across 1 file(s) under /workspace/src/test/java/org/apache/commons/lang3; delimited groups]

StringUtilsAbbreviateTest.java (20 match(es)):
  20: import static org.apache.commons.lang3.LangAssertions.assertIllegalArgumentException;
  21: import static org.junit.jupiter.api.Assertions.assertEquals;
  22: import static org.junit.jupiter.api.Assertions.assertNotNull;
  23: import static org.junit.jupiter.api.Assertions.assertNull;
  24: import static org.junit.jupiter.api.Assertions.assertTrue;
  26: import org.junit.jupiter.api.Test;
  55:     @Test
  56:     void testAbbreviate_StringInt() {
  73:     @Test
  74:     void testAbbreviate_StringIntInt() {
  106:     @Test
  107:     void testAbbreviate_StringStringInt() {
  127:     @Test
  128:     void testAbbreviate_StringStringIntInt() {
  163:     @Test
  164:     void testAbbreviateMarkerWithEmptyString() {
  169:     @Test
  170:     void testAbbreviateMiddle() {
  201:     @Test
  202:     void testEmoji() {
```

</details>


### `grep`

**abbreviate|ELLIPSIS**

`"abbreviate|ELLIPSIS" in {ClassUtils,CharUtils}.java (src/main/java/org/apache/commons/lang3)`

<details>
<summary>13 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:218:     * Gets the abbreviated name of a {@link Class}.
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:220:     * @param cls the class to get the abbreviated name for, may be {@code null}
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:221:     * @param lengthHint the desired length of the abbreviated name
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:222:     * @return the abbreviated name or an empty string
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:235:     * Gets the abbreviated class name from a {@link String}.
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:246:     * The abbreviated class name will always include the complete package hierarchy. If enough space is available,
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:247:     * rightmost sub-packages will be displayed in full length. The abbreviated package names will be shortened to a single
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:300:     * @param className the className to get the abbreviated name for, may be {@code null}
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:301:     * @param lengthHint the desired length of the abbreviated name
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:302:     * @return the abbreviated name or an empty string if the specified class name is {@code null} or empty string. The
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:303:     *         abbreviated name may be longer than the desired length if it cannot be abbreviated to the desired length.
/workspace/src/main/java/org/apache/commons/lang3/ClassUtils.java:317:        final char[] abbreviated = className.toCharArray();
/workspace/src/main/java/org/apache/commons/lang3/CharUtils.java:56:     * {@code \u0000} null control character ('\0'), abbreviated NUL.
```

</details>


### `grep`

**public static (boolean (isAnyEmpty|isNotEmpty)|String substring)\\(|String EMPTY =|boolean isEmpty\\(**

`"public static (boolean (isAnyEmpty|isNotEmpty)|String substring)\(|String EMPTY =|boolean isEmpty\(" (src/main/java/org/apache/commons/lang3/StringUtils.java)`

<details>
<summary>6 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:159:    public static final String EMPTY = "";
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:3419:    public static boolean isAnyEmpty(final CharSequence... css) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:3518:    public static boolean isEmpty(final CharSequence cs) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:3657:    public static boolean isNotEmpty(final CharSequence cs) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:8156:    public static String substring(final String str, int start) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:8211:    public static String substring(final String str, int start, int end) {
```

</details>


### `glob`

**\*\*/{checkstyle\*,pmd\*,japicmp\*,spotbugs\*,\*animal\*,package-info.java}**

`"**/{checkstyle*,pmd*,japicmp*,spotbugs*,*animal*,package-info.java}" in src`

<details>
<summary>23 matches</summary>

```
/workspace/src/conf/pmd-exclude.properties
/workspace/src/conf/spotbugs-exclude-filter.xml
/workspace/src/conf/pmd-ruleset.xml
/workspace/src/main/java/org/apache/commons/lang3/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/event/package-info.java
/workspace/src/site/resources/checkstyle/checkstyle.xml
/workspace/src/site/resources/checkstyle/checkstyle-suppressions.xml
/workspace/src/main/java/org/apache/commons/lang3/time/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/exception/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/stream/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/math/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/tuple/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/builder/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/function/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/util/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/text/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/reflect/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/mutable/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/concurrent/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/text/translate/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/arch/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/concurrent/locks/package-info.java
/workspace/src/main/java/org/apache/commons/lang3/compare/package-info.java
```

</details>


### `grep`

**checkstyle|pmd|japicmp|animal|spotbugs|rat|commons\\.(release|module|japicmp)|maven\\.compiler|\<parent>|commons-parent|\<version>\[0-9.\]+-SNAPSHOT**

`"checkstyle|pmd|japicmp|animal|spotbugs|rat|commons\.(release|module|japicmp)|maven\.compiler|<parent>|commons-parent|<version>[0-9.]+-SNAPSHOT" (pom.xml)`

<details>
<summary>77 matches</summary>

```
[grep content: 75 matches across 1 file(s) under /workspace; delimited groups]

pom.xml (75 match(es)):
  22:   <parent>
  24:     <artifactId>commons-parent</artifactId>
  92:       <artifactId>jmh-generator-annprocess</artifactId>
  119:     <maven.compiler.source>1.8</maven.compiler.source>
  120:     <maven.compiler.target>1.8</maven.compiler.target>
  122:        This is also  used to generate download_xxx file name.
  123:        To override this when generating the download page:
  134:     <commons.module.name>org.apache.commons.lang3</commons.module.name>
  136:     <commons.release.version>3.18.0</commons.release.version>
  137:     <commons.release.next>3.18.1</commons.release.next>
  138:     <commons.release.desc>(Java 8+)</commons.release.desc>
  140:     <commons.release.2.version>2.6</commons.release.2.version>
  141:     <commons.release.2.desc>(Requires Java 1.2 or later)</commons.release.2.desc>
  142:     <!-- Override generated name -->
  143:     <commons.release.2.name>commons-lang-${commons.release.2.version}</commons.release.2.name>
  152:     <checkstyle.configdir>src/site/resources/checkstyle</checkstyle.configdir>
  154:     <japicmp.skip>false</japicmp.skip>
  162:     <commons.release.isDistModule>true</commons.release.isDistModule>
  176:    <defaultGoal>clean verify apache-rat:check checkstyle:check japicmp:cmp spotbugs:check pmd:check javadoc:javadoc</defaultGoal>
  181:           <artifactId>maven-pmd-plugin</artifactId>
  182:           <version>${commons.pmd.version}</version>
  183:           <configuration>
  184:             <targetJdk>${maven.compiler.target}</targetJdk>
  185:             <excludeFromFailureFile>src/conf/pmd-exclude.properties</excludeFromFailureFile>
  187:               <ruleset>src/conf/pmd-ruleset.xml</ruleset>
  189:           </configuration>
  192:           <groupId>org.apache.rat</groupId>
  193:           <artifactId>apache-rat-plugin</artifactId>
  194:           <configuration>
  202:           </configuration>
  209:           <configuration>
  210:             <source>${maven.compiler.source}</source>
  230:           </configuration>
  248:             <configuration>
  253:             </configuration>
  255:           <!-- <execution> <id>security-manager-test</id> <phase>integration-test</phase> <goals> <goal>test</goal> </goals> <configuration>
  257:             </configuration> </execution> -->
  262:         <configuration>
  268:         </configuration>
  280:         <configuration>
  283:               <Automatic-Module-Name>${commons.module.name}</Automatic-Module-Name>
  286:         </configuration>
  291:         <configuration>
  295:         </configuration>
  298:         <artifactId>maven-checkstyle-plugin</artifactId>
  299:         <configuration>
  300:           <configLocation>${checkstyle.configdir}/checkstyle.xml</configLocation>
  303:         </configuration>
  306:         <groupId>com.github.spotbugs</groupId>
  307:         <artifactId>spotbugs-maven-plugin</artifactId>
  308:         <configuration>
  309:           <excludeFilterFile>${basedir}/src/conf/spotbugs-exclude-filter.xml</excludeFilterFile>
  310:         </configuration>
  319:         <configuration>
  320:           <source>${maven.compiler.source}</source>
  335:         </configuration>
  338:         <artifactId>maven-checkstyle-plugin</artifactId>
  339:         <configuration>
  340:           <configLocation>${checkstyle.configdir}/checkstyle.xml</configLocation>
  343:         </configuration>
  347:               <report>checkstyle</report>
  354:         <groupId>com.github.spotbugs</groupId>
  355:         <artifactId>spotbugs-maven-plugin</artifactId>
  356:         <configuration>
  357:           <excludeFilterFile>${basedir}/src/conf/spotbugs-exclude-filter.xml</excludeFilterFile>
  358:         </configuration>
  362:         <artifactId>maven-pmd-plugin</artifactId>
  367:         <configuration>
  406:         </configuration>
  430:                 <configuration>
  447:                 </configuration>
  477:             <configuration>
  481:             </configuration>
  505:                 <configuration>
  518:                 </configuration>
```

</details>


### `view`

**view the file at /workspace/src/site/resources/checkstyle/checkstyle.xml.**

`/workspace/src/site/resources/checkstyle/checkstyle.xml`

<details>
<summary>91 lines</summary>

```
<?xml version="1.0"?>
<!--
Licensed to the Apache Software Foundation (ASF) under one or more
contributor license agreements.  See the NOTICE file distributed with
this work for additional information regarding copyright ownership.
The ASF licenses this file to You under the Apache License, Version 2.0
(the "License"); you may not use this file except in compliance with
the License.  You may obtain a copy of the License at

     https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-->
<!DOCTYPE module PUBLIC
    "-//Checkstyle//DTD Checkstyle Configuration 1.3//EN"
    "https://checkstyle.org/dtds/configuration_1_3.dtd">
<!-- Apache Commons Lang customization of default Checkstyle behavior -->
<module name="Checker">
  <property name="localeLanguage" value="en"/>
  <module name="FileTabCharacter">
    <property name="fileExtensions" value="java,xml"/>
  </module>
  <module name="JavadocPackage"/>
  <module name="RegexpSingleline">
    <property name="format" value="^\s+\*\s+@author\s" />
    <property name="message" value="Deprecated @author tag" />
    <property name="fileExtensions" value="java" />
    <property name="severity" value="warning" />
  </module>
  <module name="RegexpSingleline">
    <!-- \s matches whitespace character, $ matches end of line. -->
    <property name="format" value="\s+$"/>
    <property name="message" value="Line has trailing spaces."/>
  </module>
  <module name="SuppressionFilter">
    <property name="file" value="src/site/resources/checkstyle/checkstyle-suppressions.xml"/>
  </module>
  <module name="TreeWalker">
    <module name="ArrayTypeStyle"/>
    <module name="AvoidStarImport"/>
    <module name="CovariantEquals" />
    <module name="ExplicitInitializationCheck" />
    <module name="DefaultComesLast" />
    <module name="EmptyBlock">
      <property name="option" value="text" />
    </module>
    <module name="EqualsHashCode" />
    <module name="ExplicitInitialization" />
    <module name="FallThrough" />
    <module name="FinalLocalVariable" />
    <module name="GenericWhitespace"/>
    <module name="IllegalImport"/>
    <module name="IllegalInstantiation" />
    <module name="ImportOrder">
      <property name="option" value="top"/>
      <property name="groups" value="java,javax,org"/>
      <property name="ordered" value="true"/>
      <property name="separated" value="true"/>
    </module>
    <module name="JavadocMethod">
      <property name="accessModifiers" value="public" />
    </module>
    <module name="LeftCurly"/>
    <module name="MissingOverride"/>
    <module name="ModifierOrder"/>
    <module name="MultipleVariableDeclarations" />
    <module name="NeedBraces"/>
    <module name="NoWhitespaceBefore"/>
    <module name="ParenPad"/>
    <module name="RedundantImport"/>
    <module name="RedundantModifier"/>
    <module name="RightCurly"/>
    <module name="SimplifyBooleanExpression" />
    <module name="SimplifyBooleanReturn" />
    <module name="StringLiteralEquality" />
    <!-- <module name="SuperClone" /> -->
    <module name="SuperFinalize" />
    <module name="TypecastParenPad" />
    <module name="UnnecessaryParentheses" />
    <module name="UnusedImports"/>
    <module name="UpperEll" />
    <module name="WhitespaceAfter"/>
    <module name="WhitespaceAround"/>
    <module name="ImportControl">
      <property name="file" value="src/conf/checkstyle/import-control.xml"/>
      <property name="path" value="^.*[\\/]src[\\/]main[\\/].*$"/>
    </module>
 </module>
</module>
```

</details>


### `view`

**view the file at /workspace/src/conf/pmd-ruleset.xml.**

`/workspace/src/conf/pmd-ruleset.xml`

<details>
<summary>25 lines</summary>

```
<?xml version="1.0"?>
<!--
Licensed to the Apache Software Foundation (ASF) under one or more
contributor license agreements.  See the NOTICE file distributed with
this work for additional information regarding copyright ownership.
The ASF licenses this file to You under the Apache License, Version 2.0
(the "License"); you may not use this file except in compliance with
the License.  You may obtain a copy of the License at

     https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-->
<ruleset name="mybraces" xmlns="http://pmd.sourceforge.net/ruleset/2.0.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
  xsi:schemaLocation="http://pmd.sourceforge.net/ruleset/2.0.0 https://pmd.sourceforge.net/ruleset_2_0_0.xsd">
  <description>Excludes from default PMD rules.</description>
  <rule ref="category/java/errorprone.xml/EmptyCatchBlock">
    <properties>
      <property name="allowCommentedBlocks" value="true" />
      <property name="allowExceptionNameRegex" value="^(ignored|expected)$" />
    </properties>
  </rule>
</ruleset>
```

</details>


### `view`

**view the file at /workspace/src/site/resources/checkstyle/checkstyle-suppressions.xml.**

`/workspace/src/site/resources/checkstyle/checkstyle-suppressions.xml`

<details>
<summary>27 lines</summary>

```
<?xml version="1.0"?>
<!--
   Licensed to the Apache Software Foundation (ASF) under one or more
   contributor license agreements.  See the NOTICE file distributed with
   this work for additional information regarding copyright ownership.
   The ASF licenses this file to You under the Apache License, Version 2.0
   (the "License"); you may not use this file except in compliance with
   the License.  You may obtain a copy of the License at

       https://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
-->
<!DOCTYPE suppressions PUBLIC
    "-//Checkstyle//DTD SuppressionFilter Configuration 1.2//EN"
    "https://checkstyle.org/dtds/suppressions_1_2.dtd">
<suppressions>
  <suppress checks="JavadocMethod" files=".*[/\\]test[/\\].*"/>
  <suppress checks="JavadocPackage" files=".*[/\\]test[/\\].*"/>
  <!-- exclude generated JMH classes from all checks -->
  <suppress checks="[a-zA-Z0-9]*" files=".*[/\\]generated-test-sources[/\\].*"/>
  <suppress checks="RedundantModifier" files="ConstructorUtilsTest" lines="0-99999"/>
  <!-- Windows-only workaround -->
  <suppress checks="NewlineAtEndOfFile" files="target[/\\]maven-archiver[/\\]pom.properties"/>
</suppressions>
```

</details>


### `view`

**view the file at /workspace/pom.xml.**

`/workspace/pom.xml (lines 188-205)`

<details>
<summary>18 lines</summary>

```
            </rulesets>
          </configuration>
        </plugin>
        <plugin>
          <groupId>org.apache.rat</groupId>
          <artifactId>apache-rat-plugin</artifactId>
          <configuration>
            <excludes>
              <exclude>site-content/**</exclude>
              <exclude>src/site/resources/.htaccess</exclude>
              <exclude>src/site/resources/download_lang.cgi</exclude>
              <exclude>src/site/resources/release-notes/RELEASE-NOTES-*.txt</exclude>
              <exclude>src/test/resources/lang-708-input.txt</exclude>
            </excludes>
          </configuration>
        </plugin>
      </plugins>
    </pluginManagement>
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java (lines 160-215)`

<details>
<summary>53 lines</summary>

```
    }

    // Fixed LANG-1463
    @Test
    void testAbbreviateMarkerWithEmptyString() {
        final String greaterThanMaxTest = "much too long text";
        assertEquals("much too long", StringUtils.abbreviate(greaterThanMaxTest, "", 13));
    }

    @Test
    void testAbbreviateMiddle() {
        // javadoc examples
        assertNull(StringUtils.abbreviateMiddle(null, null, 0));
        assertEquals("abc", StringUtils.abbreviateMiddle("abc", null, 0));
        assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", 0));
        assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", 3));
        assertEquals("ab.f", StringUtils.abbreviateMiddle("abcdef", ".", 4));
        // JIRA issue (LANG-405) example (slightly different than actual expected result)
        assertEquals("A very long text with un...f the text is complete.", StringUtils.abbreviateMiddle(
                "A very long text with unimportant stuff in the middle but interesting start and " + "end to see if the text is complete.", "...", 50));
        // Test a much longer text :)
        final String longText = "Start text" + StringUtils.repeat("x", 10000) + "Close text";
        assertEquals("Start text->Close text", StringUtils.abbreviateMiddle(longText, "->", 22));
        // Test negative length
        assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", -1));
        // Test boundaries
        // Fails to change anything as method ensures first and last char are kept
        assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", 1));
        assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", 2));
        // Test length of n=1
        assertEquals("a", StringUtils.abbreviateMiddle("a", ".", 1));
        // Test smallest length that can lead to success
        assertEquals("a.d", StringUtils.abbreviateMiddle("abcd", ".", 3));
        // More from LANG-405
        assertEquals("a..f", StringUtils.abbreviateMiddle("abcdef", "..", 4));
        assertEquals("ab.ef", StringUtils.abbreviateMiddle("abcdef", ".", 5));
    }

    /**
     * Tests <a href="LANG-1770">https://issues.apache.org/jira/projects/LANG/issues/LANG-1770</a>.
     */
    @Test
    void testEmoji() {
        // @formatter:off
        final String[] expectedResultsFox = {
            "🦊...", // 4
            "🦊🦊...",
            "🦊🦊🦊...",
            "🦊🦊🦊🦊...",
            "🦊🦊🦊🦊🦊...",
            "🦊🦊🦊🦊🦊🦊...",
            "🦊🦊🦊🦊🦊🦊🦊...", // 10
        };
        final String[] expectedResultsFamilyWithCodepoints = {
            "👩...",
            "👩🏻...",
```

</details>


### `glob`

**src/conf/checkstyle/\***

`"src/conf/checkstyle/*"`

```
/workspace/src/conf/checkstyle/import-control.xml
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java (lines 27-56)`

<details>
<summary>26 lines</summary>

```

/**
 * Tests {@link StringUtils#abbreviate(String, int)} and friends.
 */
class StringUtilsAbbreviateTest {

    private void assertAbbreviateWithAbbrevMarkerAndOffset(final String expected, final String abbrevMarker, final int offset, final int maxWidth) {
        final String abcdefghijklmno = "abcdefghijklmno";
        final String message = "abbreviate(String,String,int,int) failed";
        final String actual = StringUtils.abbreviate(abcdefghijklmno, abbrevMarker, offset, maxWidth);
        if (offset >= 0 && offset < abcdefghijklmno.length()) {
            assertTrue(actual.indexOf((char) ('a' + offset)) != -1, message + " -- should contain offset character");
        }
        assertTrue(actual.length() <= maxWidth, () -> message + " -- should not be greater than maxWidth");
        assertEquals(expected, actual, message);
    }

    private void assertAbbreviateWithOffset(final String expected, final int offset, final int maxWidth) {
        final String abcdefghijklmno = "abcdefghijklmno";
        final String message = "abbreviate(String,int,int) failed";
        final String actual = StringUtils.abbreviate(abcdefghijklmno, offset, maxWidth);
        if (offset >= 0 && offset < abcdefghijklmno.length()) {
            assertTrue(actual.indexOf((char) ('a' + offset)) != -1, message + " -- should contain offset character");
        }
        assertTrue(actual.length() <= maxWidth, () -> message + " -- should not be greater than maxWidth");
        assertEquals(expected, actual, message);
    }

    @Test
    void testAbbreviate_StringInt() {
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 1-18)`

<details>
<summary>17 lines</summary>

```
/*
 * Licensed to the Apache Software Foundation (ASF) under one or more
 * contributor license agreements.  See the NOTICE file distributed with
 * this work for additional information regarding copyright ownership.
 * The ASF licenses this file to You under the Apache License, Version 2.0
 * (the "License"); you may not use this file except in compliance with
 * the License.  You may obtain a copy of the License at
 *
 *      https://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
package org.apache.commons.lang3;
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 3410-3430)`

<details>
<summary>20 lines</summary>

```
     * StringUtils.isAnyEmpty("foo", "bar")     = false
     * StringUtils.isAnyEmpty(new String[]{})   = false
     * StringUtils.isAnyEmpty(new String[]{""}) = true
     * </pre>
     *
     * @param css  the CharSequences to check, may be null or empty
     * @return {@code true} if any of the CharSequences are empty or null
     * @since 3.2
     */
    public static boolean isAnyEmpty(final CharSequence... css) {
        if (ArrayUtils.isEmpty(css)) {
            return false;
        }
        for (final CharSequence cs : css) {
            if (isEmpty(cs)) {
                return true;
            }
        }
        return false;
    }
```

</details>


### `view`

**view the file at /workspace/src/conf/checkstyle/import-control.xml.**

`/workspace/src/conf/checkstyle/import-control.xml (lines 17-60)`

<details>
<summary>8 lines</summary>

```
-->
<!DOCTYPE import-control PUBLIC
    "-//Checkstyle//DTD ImportControl Configuration 1.4//EN"
    "https://checkstyle.org/dtds/import_control_1_4.dtd">
<import-control pkg="org.apache.commons.lang3" strategyOnMismatch="allowed">
  <disallow pkg="java.sql" />
  <disallow pkg="javax.sql" />
</import-control>
```

</details>


### `grep`

**ELLIPSIS3**

`"ELLIPSIS3" (src/main/java/org/apache/commons/lang3/StringUtils.java)`

```
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:146:    private static final String ELLIPSIS3 = "...";
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:237:        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:276:        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
```


### Copilot

All line numbers below are in `src/main/java/org/apache/commons/lang3/StringUtils.java` unless stated otherwise.

## Overloads and helpers

**Constant (private)**
- Line 146: `private static final String ELLIPSIS3 = "...";`
- Its Javadoc is at lines 143-145.
- It is used only at lines 237 and 276, by the two overloads that default the marker. No other class or method uses it.
- There is no plain `ELLIPSIS` constant.

**Helpers called by the abbreviate methods**

All of these are public static methods of `StringUtils`. The abbreviate methods use no private helpers other than `ELLIPSIS3`, and they don't use `Validate` or `defaultString`.
- `EMPTY`: `public static final String EMPTY = ""` at line 159.
- `isNotEmpty(CharSequence)`: line 3657.
- `isEmpty(CharSequence)`: line 3518.
- `isAnyEmpty(CharSequence...)`: lines 3419-3429. It returns false for null or empty varargs, and true if any element is null or empty. It uses `ArrayUtils.isEmpty`, which is in the same package.
- `substring(String, int, int)`: line 8211.
- `String.format` is used for the exception messages.

**Imports**
- The file's imports are at lines 19-36. They are `java.io.UnsupportedEncodingException`, `java.nio.CharBuffer`, `java.nio.charset.Charset`, `java.text.Normalizer`, `java.util.{ArrayList, Arrays, Iterator, List, Locale, Objects, Set}`, `java.util.function.Supplier`, `java.util.regex.Pattern`, `java.util.stream.Collectors`, `org.apache.commons.lang3.function.Suppliers`, `org.apache.commons.lang3.stream.LangCollectors` and `org.apache.commons.lang3.stream.Streams`.
- The abbreviate and abbreviateMiddle code needs no imports of its own.
- A new class in package `org.apache.commons.lang3` would need none for this code either. It would need `isEmpty`, `isAnyEmpty` and `substring` to be called as `StringUtils.xxx(...)`, or `EMPTY` and `ELLIPSIS3` to be redefined locally.

**Callers outside these methods**
- In `src/main`, `abbreviate` and `ELLIPSIS3` appear only in `StringUtils.java`.
- Matches in `ClassUtils.java` (`getAbbreviatedName`) and `CharUtils.java:56` are unrelated Javadoc text and a local variable.
- No other `StringUtils` method calls these methods. Only they call each other.
- In `src/test`, only `StringUtilsAbbreviateTest.java` references them.

## Overload signatures and bodies

All Javadoc `<pre>` examples are in the file at the lines noted. Each method is `@since` as shown.

**1. Lines 236-238** (`@since 2.0`)
```java
public static String abbreviate(final String str, final int maxWidth) {
    return abbreviate(str, ELLIPSIS3, 0, maxWidth);
}
```
Contract (Javadoc lines 204-235):
- If `str.length() <= maxWidth`, return `str`.
- Otherwise return `substring(str, 0, max-3) + "..."`.
- If `maxWidth < 4`, throw `IllegalArgumentException`.
- The result is never longer than `maxWidth`.
- A null input gives null.
- Example: `abbreviate("abcdefg", 3)` throws `IllegalArgumentException`.

**2. Lines 275-277** (`@since 2.0`)
```java
public static String abbreviate(final String str, final int offset, final int maxWidth) {
    return abbreviate(str, ELLIPSIS3, offset, maxWidth);
}
```
Contract (lines 240-274):
- Same as overload 1, but with a "left edge" `offset`.
- The offset character will appear somewhere in the result, but not necessarily first.
- The result is never longer than `maxWidth`.
- `@throws IllegalArgumentException` if the width is too small.

**3. Lines 315-317** (`@since 3.6`)
```java
public static String abbreviate(final String str, final String abbrevMarker, final int maxWidth) {
    return abbreviate(str, abbrevMarker, 0, maxWidth);
}
```
Contract (lines 279-314):
- Same as overload 1, but with a custom marker.
- It returns `substring(str, 0, max-abbrevMarker.length) + abbrevMarker`.
- If `maxWidth < abbrevMarker.length + 1`, it throws `IllegalArgumentException`.
- A null `str` gives null. A null `abbrevMarker` returns `str` unchanged.

**4. Lines 355-390** (`@since 3.6`). This is the core implementation.
```java
public static String abbreviate(final String str, final String abbrevMarker, int offset, final int maxWidth) {
    if (isNotEmpty(str) && EMPTY.equals(abbrevMarker) && maxWidth > 0) {
        return substring(str, 0, maxWidth);
    }
    if (isAnyEmpty(str, abbrevMarker)) {
        return str;
    }
    final int abbrevMarkerLength = abbrevMarker.length();
    final int minAbbrevWidth = abbrevMarkerLength + 1;
    final int minAbbrevWidthOffset = abbrevMarkerLength + abbrevMarkerLength + 1;

    if (maxWidth < minAbbrevWidth) {
        throw new IllegalArgumentException(String.format("Minimum abbreviation width is %d", minAbbrevWidth));
    }
    final int strLen = str.length();
    if (strLen <= maxWidth) {
        return str;
    }
    if (offset > strLen) {
        offset = strLen;
    }
    if (strLen - offset < maxWidth - abbrevMarkerLength) {
        offset = strLen - (maxWidth - abbrevMarkerLength);
    }
    if (offset <= abbrevMarkerLength + 1) {
        return str.substring(0, maxWidth - abbrevMarkerLength) + abbrevMarker;
    }
    if (maxWidth < minAbbrevWidthOffset) {
        throw new IllegalArgumentException(String.format("Minimum abbreviation width with offset is %d", minAbbrevWidthOffset));
    }
    if (offset + maxWidth - abbrevMarkerLength < strLen) {
        return abbrevMarker + abbreviate(str.substring(offset), abbrevMarker, maxWidth - abbrevMarkerLength);
    }
    return abbrevMarker + str.substring(strLen - (maxWidth - abbrevMarkerLength));
}
```
- Javadoc is at lines 319-354: the "Works like `abbreviate(String, String, int)`" text plus the offset semantics.
- The `@param maxWidth` text says "must be at least 4". That is inaccurate, because the real minimum is `abbrevMarker.length + 1`.
- Line 386 recurses into overload 3, so overloads 3 and 4 are mutually recursive.
- The empty-marker branch (lines 356-358) was added for LANG-1463.
- Offsets are `char` based. `substring` and `String.substring` are used, so there is no code-point handling.
- Line 353 sits directly after the closing brace at line 317 with no blank line. It is a cosmetic quirk only.

**5. `abbreviateMiddle`, lines 420-428** (`@since 2.5`)
```java
public static String abbreviateMiddle(final String str, final String middle, final int length) {
    if (isAnyEmpty(str, middle) || length >= str.length() || length < middle.length() + 2) {
        return str;
    }
    final int targetSting = length - middle.length();
    final int startOffset = targetSting / 2 + targetSting % 2;
    final int endOffset = str.length() - targetSting / 2;
    return str.substring(0, startOffset) + middle + str.substring(endOffset);
}
```
Contract (Javadoc lines 392-419):
- Abbreviation happens only if all of these hold:
  - Neither `str` nor `middle` is null or empty.
  - `length \< str.length()`.
  - `length > 0`.
  - `length` leaves room for `middle` plus the first and last characters.
- Otherwise `str` is returned unchanged.
- The local variable `targetSting` is a typo in the source.

## Existing tests

All are in `src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java`. It is a package-private JUnit 5 class (`class StringUtilsAbbreviateTest`) with the class Javadoc "Tests {@link StringUtils#abbreviate(String, int)} and friends."

- Private helpers:
  - `assertAbbreviateWithAbbrevMarkerAndOffset` (line 29)
  - `assertAbbreviateWithOffset` (line 42)
- Test methods:
  - `testAbbreviate_StringInt` (line 56)
  - `testAbbreviate_StringIntInt` (line 74)
  - `testAbbreviate_StringStringInt` (line 107)
  - `testAbbreviate_StringStringIntInt` (line 128)
  - `testAbbreviateMarkerWithEmptyString` (line 164, LANG-1463)
  - `testAbbreviateMiddle` (line 170)
  - `testEmoji` (line 202, LANG-1770). It documents the current char-based behaviour with surrogate pairs and ZWJ sequences, so any change to the code-point handling would affect it.

No other test file references these methods.

## Build and quality rules that affect a new package-private class

- **Parent and Java level**
  - The pom parent is `commons-parent`, and `maven.compiler.source` and `target` are 1.8 (pom lines 119-120).
  - Code must be Java 8 compatible.
  - The default goal at pom line 176 is `clean verify apache-rat:check checkstyle:check japicmp:cmp spotbugs:check pmd:check javadoc:javadoc`.
- **Apache RAT** (pom lines 191-203)
  - The ASF license header is required on every new file, including a `package-info.java`.
  - The header is the block comment at the top of `StringUtils.java`, lines 1-16.
  - Excludes cover only release notes and a few site and test resources.
- **Checkstyle** (`src/site/resources/checkstyle/checkstyle.xml`, `configLocation` in pom lines 300 and 340)
  - `JavadocPackage` requires a `package-info.java` per package. `org.apache.commons.lang3` already has one, so a new class in the same package is fine. A new sub-package would need its own.
  - `JavadocMethod` has `accessModifiers=public`, so it checks only public methods.
  - `FinalLocalVariable` requires locals to be `final`, which the existing code follows.
  - `ImportOrder` is `top`, with groups java, javax, org, ordered and separated.
  - `AvoidStarImport`, `UnusedImports`, `RedundantImport`, `RedundantModifier` and `NeedBraces` apply.
  - `FileTabCharacter` forbids tabs. `RegexpSingleline` forbids trailing whitespace and emits a warning for `@author`.
  - `ImportControl` (`src/conf/checkstyle/import-control.xml`) disallows `java.sql` and `javax.sql` only.
- **PMD** (`src/conf/pmd-ruleset.xml`, `src/conf/pmd-exclude.properties`)
  - It uses the default rules, with `EmptyCatchBlock` customised.
  - I did not open `pmd-exclude.properties`.
- **SpotBugs**: configured by `src/conf/spotbugs-exclude-filter.xml`, which I did not open.
- **japicmp**
  - It is enabled (`japicmp.skip=false`, pom line 154).
  - It compares public API against the previous release (`commons.release.version` 3.18.0), and `commons.release.next` is 3.18.1.
  - A package-private class is not part of the public API, so it should not trigger japicmp.
  - Public signatures of `StringUtils.abbreviate*` must stay unchanged.
  - Any new public member needs an `@since` tag. The next version in the pom is 3.18.1, though the code may be 3.19.0 depending on the branch.
- **Animal-sniffer**: no explicit configuration in the pom or `src/conf`. It would come from the parent pom if at all, so the Java 8 API restriction is the practical constraint.
- **Changelog**: user-visible changes are recorded in `src/changes/changes.xml`. It mentions abbreviate 7 times.
- **`@since` convention**: the existing public methods carry `@since`. A package-private class doesn't need one for the tools above, but following the convention is harmless.


---

<sub>1m 1s</sub>

### task (Completed)

### `grep`

**ELLIPSIS3|abbreviate\\w\*\\(**

`"ELLIPSIS3|abbreviate\w*\(" (src/main/java/org/apache/commons/lang3/StringUtils.java)`

<details>
<summary>63 matches</summary>

```
[grep content: 61 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

StringUtils.java (61 match(es)):
  146:     private static final String ELLIPSIS3 = "...";
  221:      * StringUtils.abbreviate(null, *)      = null
  222:      * StringUtils.abbreviate("", 4)        = ""
  223:      * StringUtils.abbreviate("abcdefg", 6) = "abc..."
  224:      * StringUtils.abbreviate("abcdefg", 7) = "abcdefg"
  225:      * StringUtils.abbreviate("abcdefg", 8) = "abcdefg"
  226:      * StringUtils.abbreviate("abcdefg", 4) = "a..."
  227:      * StringUtils.abbreviate("abcdefg", 3) = IllegalArgumentException
  236:     public static String abbreviate(final String str, final int maxWidth) {
  237:         return abbreviate(str, ELLIPSIS3, 0, maxWidth);
  244:      * <p>Works like {@code abbreviate(String, int)}, but allows you to specify
  253:      * StringUtils.abbreviate(null, *, *)                = null
  254:      * StringUtils.abbreviate("", 0, 4)                  = ""
  255:      * StringUtils.abbreviate("abcdefghijklmno", -1, 10) = "abcdefg..."
  256:      * StringUtils.abbreviate("abcdefghijklmno", 0, 10)  = "abcdefg..."
  257:      * StringUtils.abbreviate("abcdefghijklmno", 1, 10)  = "abcdefg..."
  258:      * StringUtils.abbreviate("abcdefghijklmno", 4, 10)  = "abcdefg..."
  259:      * StringUtils.abbreviate("abcdefghijklmno", 5, 10)  = "...fghi..."
  260:      * StringUtils.abbreviate("abcdefghijklmno", 6, 10)  = "...ghij..."
  261:      * StringUtils.abbreviate("abcdefghijklmno", 8, 10)  = "...ijklmno"
  262:      * StringUtils.abbreviate("abcdefghijklmno", 10, 10) = "...ijklmno"
  263:      * StringUtils.abbreviate("abcdefghijklmno", 12, 10) = "...ijklmno"
  264:      * StringUtils.abbreviate("abcdefghij", 0, 3)        = IllegalArgumentException
  265:      * StringUtils.abbreviate("abcdefghij", 5, 6)        = IllegalArgumentException
  275:     public static String abbreviate(final String str, final int offset, final int maxWidth) {
  276:         return abbreviate(str, ELLIPSIS3, offset, maxWidth);
  296:      * StringUtils.abbreviate(null, "...", *)      = null
  297:      * StringUtils.abbreviate("abcdefg", null, *)  = "abcdefg"
  298:      * StringUtils.abbreviate("", "...", 4)        = ""
  299:      * StringUtils.abbreviate("abcdefg", ".", 5)   = "abcd."
  300:      * StringUtils.abbreviate("abcdefg", ".", 7)   = "abcdefg"
  301:      * StringUtils.abbreviate("abcdefg", ".", 8)   = "abcdefg"
  302:      * StringUtils.abbreviate("abcdefg", "..", 4)  = "ab.."
  303:      * StringUtils.abbreviate("abcdefg", "..", 3)  = "a.."
  304:      * StringUtils.abbreviate("abcdefg", "..", 2)  = IllegalArgumentException
  305:      * StringUtils.abbreviate("abcdefg", "...", 3) = IllegalArgumentException
  315:     public static String abbreviate(final String str, final String abbrevMarker, final int maxWidth) {
  316:         return abbreviate(str, abbrevMarker, 0, maxWidth);
  323:      * <p>Works like {@code abbreviate(String, String, int)}, but allows you to specify
  331:      * StringUtils.abbreviate(null, null, *, *)                 = null
  332:      * StringUtils.abbreviate("abcdefghijklmno", null, *, *)    = "abcdefghijklmno"
  333:      * StringUtils.abbreviate("", "...", 0, 4)                  = ""
  334:      * StringUtils.abbreviate("abcdefghijklmno", "---", -1, 10) = "abcdefg---"
  335:      * StringUtils.abbreviate("abcdefghijklmno", ",", 0, 10)    = "abcdefghi,"
  336:      * StringUtils.abbreviate("abcdefghijklmno", ",", 1, 10)    = "abcdefghi,"
  337:      * StringUtils.abbreviate("abcdefghijklmno", ",", 2, 10)    = "abcdefghi,"
  338:      * StringUtils.abbreviate("abcdefghijklmno", "::", 4, 10)   = "::efghij::"
  339:      * StringUtils.abbreviate("abcdefghijklmno", "...", 6, 10)  = "...ghij..."
  340:      * StringUtils.abbreviate("abcdefghijklmno", "*", 9, 10)    = "*ghijklmno"
  341:      * StringUtils.abbreviate("abcdefghijklmno", "'", 10, 10)   = "'ghijklmno"
  342:      * StringUtils.abbreviate("abcdefghijklmno", "!", 12, 10)   = "!ghijklmno"
  343:      * StringUtils.abbreviate("abcdefghij", "abra", 0, 4)       = IllegalArgumentException
  344:      * StringUtils.abbreviate("abcdefghij", "...", 5, 6)        = IllegalArgumentException
  355:     public static String abbreviate(final String str, final String abbrevMarker, int offset, final int maxWidth) {
  386:             return abbrevMarker + abbreviate(str.substring(offset), abbrevMarker, maxWidth - abbrevMarkerLength);
  407:      * StringUtils.abbreviateMiddle(null, null, 0)    = null
  408:      * StringUtils.abbreviateMiddle("abc", null, 0)   = "abc"
  409:      * StringUtils.abbreviateMiddle("abc", ".", 0)    = "abc"
  410:      * StringUtils.abbreviateMiddle("abc", ".", 3)    = "abc"
  411:      * StringUtils.abbreviateMiddle("abcdef", ".", 4) = "ab.f"
  420:     public static String abbreviateMiddle(final String str, final String middle, final int length) {
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 1-30)`

<details>
<summary>29 lines</summary>

```
/*
 * Licensed to the Apache Software Foundation (ASF) under one or more
 * contributor license agreements.  See the NOTICE file distributed with
 * this work for additional information regarding copyright ownership.
 * The ASF licenses this file to You under the Apache License, Version 2.0
 * (the "License"); you may not use this file except in compliance with
 * the License.  You may obtain a copy of the License at
 *
 *      https://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
package org.apache.commons.lang3;

import java.io.UnsupportedEncodingException;
import java.nio.CharBuffer;
import java.nio.charset.Charset;
import java.text.Normalizer;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Iterator;
import java.util.List;
import java.util.Locale;
import java.util.Objects;
import java.util.Set;
import java.util.function.Supplier;
```

</details>


### Copilot

ELLIPSIS3 is used only in the two overloads (lines 237, 276), which will delegate, so it moves.

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 140-150)`

<details>
<summary>9 lines</summary>

```
    // String.concat about twice as fast as StringBuffer.append
    // (not sure who tested this)

    /**
     * This is a 3 character version of an ellipsis. There is a Unicode character for a HORIZONTAL ELLIPSIS, U+2026 … this isn't it.
     */
    private static final String ELLIPSIS3 = "...";

    /**
     * A String for a space character.
     *
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 352-460)`

<details>
<summary>106 lines</summary>

```
     * @throws IllegalArgumentException if the width is too small
     * @since 3.6
     */
    public static String abbreviate(final String str, final String abbrevMarker, int offset, final int maxWidth) {
        if (isNotEmpty(str) && EMPTY.equals(abbrevMarker) && maxWidth > 0) {
            return substring(str, 0, maxWidth);
        }
        if (isAnyEmpty(str, abbrevMarker)) {
            return str;
        }
        final int abbrevMarkerLength = abbrevMarker.length();
        final int minAbbrevWidth = abbrevMarkerLength + 1;
        final int minAbbrevWidthOffset = abbrevMarkerLength + abbrevMarkerLength + 1;

        if (maxWidth < minAbbrevWidth) {
            throw new IllegalArgumentException(String.format("Minimum abbreviation width is %d", minAbbrevWidth));
        }
        final int strLen = str.length();
        if (strLen <= maxWidth) {
            return str;
        }
        if (offset > strLen) {
            offset = strLen;
        }
        if (strLen - offset < maxWidth - abbrevMarkerLength) {
            offset = strLen - (maxWidth - abbrevMarkerLength);
        }
        if (offset <= abbrevMarkerLength + 1) {
            return str.substring(0, maxWidth - abbrevMarkerLength) + abbrevMarker;
        }
        if (maxWidth < minAbbrevWidthOffset) {
            throw new IllegalArgumentException(String.format("Minimum abbreviation width with offset is %d", minAbbrevWidthOffset));
        }
        if (offset + maxWidth - abbrevMarkerLength < strLen) {
            return abbrevMarker + abbreviate(str.substring(offset), abbrevMarker, maxWidth - abbrevMarkerLength);
        }
        return abbrevMarker + str.substring(strLen - (maxWidth - abbrevMarkerLength));
    }

    /**
     * Abbreviates a String to the length passed, replacing the middle characters with the supplied
     * replacement String.
     *
     * <p>This abbreviation only occurs if the following criteria is met:</p>
     * <ul>
     * <li>Neither the String for abbreviation nor the replacement String are null or empty </li>
     * <li>The length to truncate to is less than the length of the supplied String</li>
     * <li>The length to truncate to is greater than 0</li>
     * <li>The abbreviated String will have enough room for the length supplied replacement String
     * and the first and last characters of the supplied String for abbreviation</li>
     * </ul>
     * <p>Otherwise, the returned String will be the same as the supplied String for abbreviation.
     * </p>
     *
     * <pre>
     * StringUtils.abbreviateMiddle(null, null, 0)    = null
     * StringUtils.abbreviateMiddle("abc", null, 0)   = "abc"
     * StringUtils.abbreviateMiddle("abc", ".", 0)    = "abc"
     * StringUtils.abbreviateMiddle("abc", ".", 3)    = "abc"
     * StringUtils.abbreviateMiddle("abcdef", ".", 4) = "ab.f"
     * </pre>
     *
     * @param str  the String to abbreviate, may be null
     * @param middle the String to replace the middle characters with, may be null
     * @param length the length to abbreviate {@code str} to.
     * @return the abbreviated String if the above criteria is met, or the original String supplied for abbreviation.
     * @since 2.5
     */
    public static String abbreviateMiddle(final String str, final String middle, final int length) {
        if (isAnyEmpty(str, middle) || length >= str.length() || length < middle.length() + 2) {
            return str;
        }
        final int targetSting = length - middle.length();
        final int startOffset = targetSting / 2 + targetSting % 2;
        final int endOffset = str.length() - targetSting / 2;
        return str.substring(0, startOffset) + middle + str.substring(endOffset);
    }

    /**
     * Appends the suffix to the end of the string if the string does not already end with any of the suffixes.
     *
     * <pre>
     * StringUtils.appendIfMissing(null, null)      = null
     * StringUtils.appendIfMissing("abc", null)     = "abc"
     * StringUtils.appendIfMissing("", "xyz"        = "xyz"
     * StringUtils.appendIfMissing("abc", "xyz")    = "abcxyz"
     * StringUtils.appendIfMissing("abcxyz", "xyz") = "abcxyz"
     * StringUtils.appendIfMissing("abcXYZ", "xyz") = "abcXYZxyz"
     * </pre>
     * <p>
     * With additional suffixes,
     * </p>
     *
     * <pre>
     * StringUtils.appendIfMissing(null, null, null)       = null
     * StringUtils.appendIfMissing("abc", null, null)      = "abc"
     * StringUtils.appendIfMissing("", "xyz", null)        = "xyz"
     * StringUtils.appendIfMissing("abc", "xyz", new CharSequence[]{null}) = "abcxyz"
     * StringUtils.appendIfMissing("abc", "xyz", "")       = "abc"
     * StringUtils.appendIfMissing("abc", "xyz", "mno")    = "abcxyz"
     * StringUtils.appendIfMissing("abcxyz", "xyz", "mno") = "abcxyz"
     * StringUtils.appendIfMissing("abcmno", "xyz", "mno") = "abcmno"
     * StringUtils.appendIfMissing("abcXYZ", "xyz", "mno") = "abcXYZxyz"
     * StringUtils.appendIfMissing("abcMNO", "xyz", "mno") = "abcMNOxyz"
     * </pre>
     *
     * @param str      The string.
     * @param suffix   The suffix to append to the end of the string.
     * @param suffixes Additional suffixes that are valid terminators.
```

</details>


### `create`

**create a new file at /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java`

```
Created file /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java with 3852 characters
```


### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java updated with changes.
```


### `bash`

**cd /workspace \&\& mvn -q -o compile 2>\&1 | tail -20; echo COMPILE=\$?; grep -rn "ELLIPSIS3" src/main | head**

`$ cd /workspace && mvn -q -o compile 2>&1 | tail -20; echo COMPILE=$?; grep -rn "ELLIPSIS3" src/main | head`

<details>
<summary>12 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
COMPILE=0
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:27:    private static final String ELLIPSIS3 = "...";
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:30:        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:34:        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
<shellId: 0 completed with exit code 0>
```

</details>


### `bash`

**cd /workspace \&\& grep -n "Unapproved\\|!?????" target/rat.txt | head; git status --short**

`$ cd /workspace && grep -n "Unapproved\|!?????" target/rat.txt | head; git status --short`

<details>
<summary>8 lines</summary>

```
49: !????? .github/agents/tester.agent.md
50: !????? .github/agents/reviewer.agent.md
51: !????? .github/agents/implementer.agent.md
52: !????? .github/agents/explorer.agent.md
53: !????? .github/agents/orchestrator.agent.md
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
<shellId: 1 completed with exit code 0>
```

</details>


### `bash`

**cd /workspace \&\& mvn -q -o compile -Drat.skip=true 2>\&1 | tail -20; echo done; mvn -q -o test -Drat.skip=true -Dtest=StringUtilsAbbreviateTest 2>\&1 | tail -30; echo TEST\_DONE**

`$ cd /workspace && mvn -q -o compile -Drat.skip=true 2>&1 | tail -20; echo done; mvn -q -o test -Drat.skip=true -Dtest=StringUtilsAbbreviateTest 2>&1 | tail -30; echo TEST_DONE`

```
done
TEST_DONE
<shellId: 2 completed with exit code 0>
```


### `bash`

**cd /workspace \&\& ls target/surefire-reports | grep -i abbrev; grep -h "Tests run" target/surefire-reports/\*StringUtilsAbbreviateTest.txt; mvn -q -o checkstyle:check -Drat.skip=true 2>\&1 | tail -20; echo CS=\$?; git --no-pager diff --stat**

`$ cd /workspace && ls target/surefire-reports | grep -i abbrev; grep -h "Tests run" target/surefire-reports/*StringUtilsAbbreviateTest.txt; mvn -q -o checkstyle:check -Drat.skip=true 2>&1 | tail -20; echo CS=$?; git --no-pager diff --stat`

<details>
<summary>17 lines</summary>

```
org.apache.commons.lang3.StringUtilsAbbreviateTest.txt
TEST-org.apache.commons.lang3.StringUtilsAbbreviateTest.xml
Tests run: 7, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.073 s -- in org.apache.commons.lang3.StringUtilsAbbreviateTest
[ERROR] Failed to execute goal org.apache.maven.plugins:maven-checkstyle-plugin:3.6.0:check (default-cli) on project commons-lang3: Execution default-cli of goal org.apache.maven.plugins:maven-checkstyle-plugin:3.6.0:check failed: Plugin org.apache.maven.plugins:maven-checkstyle-plugin:3.6.0 or one of its dependencies could not be resolved:
[ERROR] 	Cannot access central (https://repo.maven.apache.org/maven2) in offline mode and the artifact com.puppycrawl.tools:checkstyle:jar:10.25.0 has not been downloaded from it before.
[ERROR] 
[ERROR] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/PluginResolutionException
CS=0
 .../java/org/apache/commons/lang3/StringUtils.java | 53 ++--------------------
 1 file changed, 5 insertions(+), 48 deletions(-)
<shellId: 3 completed with exit code 0>
```

</details>


### Copilot

The refactor is done: the abbreviation logic now lives in a new `StringAbbreviator` class, and the five public `StringUtils` methods delegate to it. It compiles, and `StringUtilsAbbreviateTest` passes (7 tests, 0 failures). I couldn't run checkstyle offline, so the style rules are unchecked.

**Changes**
- **New file `StringAbbreviator.java`:** it has the same license header, a package-private `final class`, a private constructor and a short class Javadoc. It holds the five static methods with the same signatures and logic copied verbatim, including the `targetSting` name. The 4-arg method recurses into the new class's own 3-arg overload.
- **`ELLIPSIS3`:** the 2- and 3-arg `(String, int[, int])` overloads were its only users in `StringUtils`, so I moved it to `StringAbbreviator` and removed it from `StringUtils`.
- **`StringUtils.java`:** all five public methods keep their signatures and Javadoc. Each body is now a one-line `return StringAbbreviator.abbreviate…(…)` or `abbreviateMiddle(…)`, and the 2- and 3-arg overloads delegate to the matching overload. The diff is 5 insertions and 48 deletions in this file.
- **Tests:** none touched.

**Verification**
- **Compile:** a plain `mvn -o -q compile` fails at `apache-rat-plugin` (`rat-check`), before any of my code is involved. RAT flags five untracked files, `.github/agents/*.agent.md`, which are not part of this change. I ran everything with `-Drat.skip=true` instead.
- **Checkstyle:** `mvn -o checkstyle:check` can't resolve `com.puppycrawl.tools:checkstyle:10.25.0` offline. I followed the style by hand (final locals, braces, no tabs or trailing whitespace), but it is unconfirmed.

**Ambiguity**
- **Javadoc on the new class:** you said "add no other comments", so the package-private methods have no Javadoc. The private constructor has an empty body with no comment.


---

<sub>2m 4s</sub>

### Copilot

Now the review and a broader test run in parallel.

---

<sub>2m 7s</sub>

### task (Completed)

### `bash`

**Show git status and diff**

`$ cd /workspace && git status --short && git --no-pager diff --stat && git --no-pager diff`

<details>
<summary>99 lines</summary>

```diff
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
 .../java/org/apache/commons/lang3/StringUtils.java | 53 ++--------------------
 1 file changed, 5 insertions(+), 48 deletions(-)
diff --git a/src/main/java/org/apache/commons/lang3/StringUtils.java b/src/main/java/org/apache/commons/lang3/StringUtils.java
index 056656c..8398339 100644
--- a/src/main/java/org/apache/commons/lang3/StringUtils.java
+++ b/src/main/java/org/apache/commons/lang3/StringUtils.java
@@ -140,11 +140,6 @@ public class StringUtils {
     // String.concat about twice as fast as StringBuffer.append
     // (not sure who tested this)
 
-    /**
-     * This is a 3 character version of an ellipsis. There is a Unicode character for a HORIZONTAL ELLIPSIS, U+2026 … this isn't it.
-     */
-    private static final String ELLIPSIS3 = "...";
-
     /**
      * A String for a space character.
      *
@@ -234,7 +229,7 @@ public class StringUtils {
      * @since 2.0
      */
     public static String abbreviate(final String str, final int maxWidth) {
-        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
+        return StringAbbreviator.abbreviate(str, maxWidth);
     }
 
     /**
@@ -273,7 +268,7 @@ public static String abbreviate(final String str, final int maxWidth) {
      * @since 2.0
      */
     public static String abbreviate(final String str, final int offset, final int maxWidth) {
-        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
+        return StringAbbreviator.abbreviate(str, offset, maxWidth);
     }
 
     /**
@@ -313,7 +308,7 @@ public static String abbreviate(final String str, final int offset, final int ma
      * @since 3.6
      */
     public static String abbreviate(final String str, final String abbrevMarker, final int maxWidth) {
-        return abbreviate(str, abbrevMarker, 0, maxWidth);
+        return StringAbbreviator.abbreviate(str, abbrevMarker, maxWidth);
     }
     /**
      * Abbreviates a String using a given replacement marker. This will turn
@@ -353,39 +348,7 @@ public static String abbreviate(final String str, final String abbrevMarker, fin
      * @since 3.6
      */
     public static String abbreviate(final String str, final String abbrevMarker, int offset, final int maxWidth) {
-        if (isNotEmpty(str) && EMPTY.equals(abbrevMarker) && maxWidth > 0) {
-            return substring(str, 0, maxWidth);
-        }
-        if (isAnyEmpty(str, abbrevMarker)) {
-            return str;
-        }
-        final int abbrevMarkerLength = abbrevMarker.length();
-        final int minAbbrevWidth = abbrevMarkerLength + 1;
-        final int minAbbrevWidthOffset = abbrevMarkerLength + abbrevMarkerLength + 1;
-
-        if (maxWidth < minAbbrevWidth) {
-            throw new IllegalArgumentException(String.format("Minimum abbreviation width is %d", minAbbrevWidth));
-        }
-        final int strLen = str.length();
-        if (strLen <= maxWidth) {
-            return str;
-        }
-        if (offset > strLen) {
-            offset = strLen;
-        }
-        if (strLen - offset < maxWidth - abbrevMarkerLength) {
-            offset = strLen - (maxWidth - abbrevMarkerLength);
-        }
-        if (offset <= abbrevMarkerLength + 1) {
-            return str.substring(0, maxWidth - abbrevMarkerLength) + abbrevMarker;
-        }
-        if (maxWidth < minAbbrevWidthOffset) {
-            throw new IllegalArgumentException(String.format("Minimum abbreviation width with offset is %d", minAbbrevWidthOffset));
-        }
-        if (offset + maxWidth - abbrevMarkerLength < strLen) {
-            return abbrevMarker + abbreviate(str.substring(offset), abbrevMarker, maxWidth - abbrevMarkerLength);
-        }
-        return abbrevMarker + str.substring(strLen - (maxWidth - abbrevMarkerLength));
+        return StringAbbreviator.abbreviate(str, abbrevMarker, offset, maxWidth);
     }
 
     /**
@@ -418,13 +381,7 @@ public static String abbreviate(final String str, final String abbrevMarker, int
      * @since 2.5
      */
     public static String abbreviateMiddle(final String str, final String middle, final int length) {
-        if (isAnyEmpty(str, middle) || length >= str.length() || length < middle.length() + 2) {
-            return str;
-        }
-        final int targetSting = length - middle.length();
-        final int startOffset = targetSting / 2 + targetSting % 2;
-        final int endOffset = str.length() - targetSting / 2;
-        return str.substring(0, startOffset) + middle + str.substring(endOffset);
+        return StringAbbreviator.abbreviateMiddle(str, middle, length);
     }
 
     /**
<shellId: 4 completed with exit code 0>
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java`

<details>
<summary>80 lines</summary>

```
/*
 * Licensed to the Apache Software Foundation (ASF) under one or more
 * contributor license agreements.  See the NOTICE file distributed with
 * this work for additional information regarding copyright ownership.
 * The ASF licenses this file to You under the Apache License, Version 2.0
 * (the "License"); you may not use this file except in compliance with
 * the License.  You may obtain a copy of the License at
 *
 *      https://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
package org.apache.commons.lang3;

/**
 * Implements the String abbreviation logic behind {@link StringUtils}.
 */
final class StringAbbreviator {

    /**
     * This is a 3 character version of an ellipsis. There is a Unicode character for a HORIZONTAL ELLIPSIS, U+2026 … this isn't it.
     */
    private static final String ELLIPSIS3 = "...";

    static String abbreviate(final String str, final int maxWidth) {
        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
    }

    static String abbreviate(final String str, final int offset, final int maxWidth) {
        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
    }

    static String abbreviate(final String str, final String abbrevMarker, final int maxWidth) {
        return abbreviate(str, abbrevMarker, 0, maxWidth);
    }

    static String abbreviate(final String str, final String abbrevMarker, int offset, final int maxWidth) {
        if (StringUtils.isNotEmpty(str) && StringUtils.EMPTY.equals(abbrevMarker) && maxWidth > 0) {
            return StringUtils.substring(str, 0, maxWidth);
        }
        if (StringUtils.isAnyEmpty(str, abbrevMarker)) {
            return str;
        }
        final int abbrevMarkerLength = abbrevMarker.length();
        final int minAbbrevWidth = abbrevMarkerLength + 1;
        final int minAbbrevWidthOffset = abbrevMarkerLength + abbrevMarkerLength + 1;

        if (maxWidth < minAbbrevWidth) {
            throw new IllegalArgumentException(String.format("Minimum abbreviation width is %d", minAbbrevWidth));
        }
        final int strLen = str.length();
        if (strLen <= maxWidth) {
            return str;
        }
        if (offset > strLen) {
            offset = strLen;
        }
        if (strLen - offset < maxWidth - abbrevMarkerLength) {
            offset = strLen - (maxWidth - abbrevMarkerLength);
        }
        if (offset <= abbrevMarkerLength + 1) {
            return str.substring(0, maxWidth - abbrevMarkerLength) + abbrevMarker;
        }
        if (maxWidth < minAbbrevWidthOffset) {
            throw new IllegalArgumentException(String.format("Minimum abbreviation width with offset is %d", minAbbrevWidthOffset));
        }
        if (offset + maxWidth - abbrevMarkerLength < strLen) {
            return abbrevMarker + abbreviate(str.substring(offset), abbrevMarker, maxWidth - abbrevMarkerLength);
        }
        return abbrevMarker + str.substring(strLen - (maxWidth - abbrevMarkerLength));
    }

    static String abbreviateMiddle(final String str, final String middle, final int length) {
        if (StringUtils.isAnyEmpty(str, middle) || length >= str.length() || length < middle.length() + 2) {
            return str;
        }
        final int targetSting = length - middle.length();
        final int startOffset = targetSting / 2 + targetSting % 2;
        final int endOffset = str.length() - targetSting / 2;
        return str.substring(0, startOffset) + middle + str.substring(endOffset);
    }

    private StringAbbreviator() {
    }
}
```

</details>


### `bash`

**Check constants, whitespace, tests**

`$ cd /workspace && grep -n "ELLIPSIS3" -r src | head; grep -n "String EMPTY\|static boolean isAnyEmpty\|static boolean isNotEmpty\|static String substring(final String str, int start, int end" src/main/java/org/apache/commons/lang3/StringUtils.java; grep -nP "\t| +$" src/main/java/org/apache/commons/lang3/StringAbbreviator.java | head; file src/main/java/org/apache/commons/lang3/StringAbbreviator.java; git --no-pager diff HEAD --stat -- src/test; grep -rn "private.*Constructor\|private [A-Z][A-Za-z]*()" src/main/java/org/apache/commons/lang3/Strings.java | head -3; ls ~/.m2 >/dev/null 2>&1 && echo m2`

<details>
<summary>11 lines</summary>

```
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:27:    private static final String ELLIPSIS3 = "...";
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:30:        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:34:        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
154:    public static final String EMPTY = "";
3376:    public static boolean isAnyEmpty(final CharSequence... css) {
3614:    public static boolean isNotEmpty(final CharSequence cs) {
8168:    public static String substring(final String str, int start, int end) {
/bin/bash: line 1: file: command not found
52:        private Builder() {
m2
<shellId: 6 completed with exit code 0>
```

</details>


### `bash`

**Run tests and checkstyle offline**

`$ cd /workspace && (mvn -o -q test -Dtest='StringUtilsTest,StringUtilsAbbreviateTest,StringUtilsSubstringTest' -Drat.skip -Djapicmp.skip -Danimal.sniffer.skip 2>&1 | tail -30); (mvn -o -q checkstyle:check 2>&1 | tail -15)`

<details>
<summary>11 lines</summary>

```
[ERROR] Failed to execute goal org.apache.maven.plugins:maven-checkstyle-plugin:3.6.0:check (default-cli) on project commons-lang3: Execution default-cli of goal org.apache.maven.plugins:maven-checkstyle-plugin:3.6.0:check failed: Plugin org.apache.maven.plugins:maven-checkstyle-plugin:3.6.0 or one of its dependencies could not be resolved:
[ERROR] 	Cannot access central (https://repo.maven.apache.org/maven2) in offline mode and the artifact com.puppycrawl.tools:checkstyle:jar:10.25.0 has not been downloaded from it before.
[ERROR] 
[ERROR] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/PluginResolutionException
<shellId: 7 completed with exit code 0>
```

</details>


### Copilot

Tests passed (no output from quiet mode); checkstyle could not run offline.

**Findings: no blocking problems.**

Checked against the criteria:
- **Class shape:** `StringAbbreviator` is `final` and package-private. It has a private no-arg constructor, so it can't be instantiated. The license header is present.
- **Moved logic:** the `abbreviate` overloads and `abbreviateMiddle` match `HEAD` line for line. The only changes are `StringUtils.` qualifiers on `isNotEmpty`, `isAnyEmpty`, `substring` and `EMPTY`. All of these are public in `StringUtils`, so it compiles. The `ELLIPSIS3` constant, including its Javadoc, moved with the code. It has no remaining uses in `StringUtils`, so nothing is left unused there.
- **Behaviour:** the recursive call in the 4-argument `abbreviate` now resolves to the 3-argument overload in `StringAbbreviator`. That is the same overload as before, so behaviour is unchanged. The typo `targetSting` is kept verbatim.
- **`StringUtils` delegations:** the diff shows only the method bodies changed. Signatures and Javadoc are untouched. Each of the five methods is a one-line delegation.
- **Tests:** no files under `src/test` changed. I ran `StringUtilsTest`, `StringUtilsAbbreviateTest` and `StringUtilsSubstringTest` offline with Maven. The run printed no errors, and I read that as passing.
- **Whitespace:** I found no tabs and no trailing whitespace in the new file.
- **Imports:** the new file has no imports, and `StringUtils` has none unused.
- **Checkstyle:** I could not run it because the plugin dependency isn't available offline. By inspection, locals and parameters are `final`, except the reassigned `offset`, which is the same as the original.

Minor, non-blocking nits:
1. `StringAbbreviator.java:29-47` — the package-private methods have no Javadoc. A class-level Javadoc exists. Checkstyle or PMD might flag the missing method Javadoc, but package-private methods usually aren't required to have it. If the build enforces it, add a short `@param`/`@return` block or `/** See {@link StringUtils#abbreviate(...)}. */`.
2. `StringAbbreviator.java:75` — the private constructor is at the bottom of the class and has an empty body without a comment. Commons-lang usually puts constructors before the methods. This is purely stylistic. Consider moving it up, or adding a comment such as `// no instances`.


---

<sub>2m 7s</sub>

### task (Completed)

### `bash`

**Run requested maven tests**

`$ cd /workspace && mvn -o -q test -Drat.skip=true -Dtest='StringUtils*Test,StringUtilsAbbreviateTest' 2>&1 | tail -60`

```

<shellId: 5 completed with exit code 0>
```


### `bash`

**Summarize surefire reports**

```
$ cd /workspace/target/surefire-reports && ls -la --time-style=full-iso *.txt | head -30; grep -h "Tests run" *StringUtils*.txt; python3 - <<'E'
import glob,re
t=f=e=s=0
for p in glob.glob('TEST-*StringUtils*.xml'):
    h=open(p).read(2000+0)
    m=re.search(r'<testsuite [^>]*',open(p).read())
    a=m.group(0)
    g=lambda k:int(re.search(k+r'="(\d+)"',a).group(1))
    t+=g('tests');f+=g('failures');e+=g('errors');s+=g('skipped')
print(t,f,e,s)
E
date
```

<details>
<summary>23 lines</summary>

```
-rw-r--r-- 1 agent agent 350 2026-12-09 18:52:06.979687415 +0000 org.apache.commons.lang3.StringUtilsAbbreviateTest.txt
-rw-r--r-- 1 agent agent 347 2026-12-09 18:52:06.865966143 +0000 org.apache.commons.lang3.StringUtilsContainsTest.txt
-rw-r--r-- 1 agent agent 351 2026-12-09 18:52:06.734485208 +0000 org.apache.commons.lang3.StringUtilsEmptyBlankTest.txt
-rw-r--r-- 1 agent agent 357 2026-12-09 18:52:05.853422631 +0000 org.apache.commons.lang3.StringUtilsEqualsIndexOfTest.txt
-rw-r--r-- 1 agent agent 334 2026-12-09 18:52:05.546930977 +0000 org.apache.commons.lang3.StringUtilsIsTest.txt
-rw-r--r-- 1 agent agent 358 2026-12-09 18:52:05.620548202 +0000 org.apache.commons.lang3.StringUtilsStartsEndsWithTest.txt
-rw-r--r-- 1 agent agent 349 2026-12-09 18:52:06.037517463 +0000 org.apache.commons.lang3.StringUtilsSubstringTest.txt
-rw-r--r-- 1 agent agent 332 2026-12-09 18:52:06.404954999 +0000 org.apache.commons.lang3.StringUtilsTest.txt
-rw-r--r-- 1 agent agent 349 2026-12-09 18:52:06.692196401 +0000 org.apache.commons.lang3.StringUtilsTrimStripTest.txt
-rw-r--r-- 1 agent agent 344 2026-12-09 18:52:06.798952075 +0000 org.apache.commons.lang3.StringUtilsValueOfTest.txt
Tests run: 7, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.019 s -- in org.apache.commons.lang3.StringUtilsAbbreviateTest
Tests run: 23, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.045 s -- in org.apache.commons.lang3.StringUtilsContainsTest
Tests run: 12, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.011 s -- in org.apache.commons.lang3.StringUtilsEmptyBlankTest
Tests run: 69, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.276 s -- in org.apache.commons.lang3.StringUtilsEqualsIndexOfTest
Tests run: 8, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.179 s -- in org.apache.commons.lang3.StringUtilsIsTest
Tests run: 6, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.023 s -- in org.apache.commons.lang3.StringUtilsStartsEndsWithTest
Tests run: 17, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.050 s -- in org.apache.commons.lang3.StringUtilsSubstringTest
Tests run: 164, Failures: 0, Errors: 0, Skipped: 1, Time elapsed: 0.493 s -- in org.apache.commons.lang3.StringUtilsTest
Tests run: 16, Failures: 0, Errors: 0, Skipped: 1, Time elapsed: 0.043 s -- in org.apache.commons.lang3.StringUtilsTrimStripTest
Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.001 s -- in org.apache.commons.lang3.StringUtilsValueOfTest
325 0 0 2
Wed Dec  9 06:52:11 PM UTC 2026
<shellId: 8 completed with exit code 0>
```

</details>


### Copilot

All 325 tests across the 10 matched classes passed, with 0 failures and 0 errors. 2 were skipped. I didn't modify any files.

**Command:** `mvn -o -q test -Drat.skip=true -Dtest='StringUtils*Test,StringUtilsAbbreviateTest'`. The offline flag worked, so I didn't need to drop it. Maven exited with code 0 and printed nothing because of `-q`.

**Evidence:** The Surefire reports in `target/surefire-reports` were written during this run (timestamps 18:52:05–18:52:06). I totalled the counts from their XML files.

| Class | Run | Fail | Err | Skip |
|---|---|---|---|---|
| StringUtilsAbbreviateTest | 7 | 0 | 0 | 0 |
| StringUtilsContainsTest | 23 | 0 | 0 | 0 |
| StringUtilsEmptyBlankTest | 12 | 0 | 0 | 0 |
| StringUtilsEqualsIndexOfTest | 69 | 0 | 0 | 0 |
| StringUtilsIsTest | 8 | 0 | 0 | 0 |
| StringUtilsStartsEndsWithTest | 6 | 0 | 0 | 0 |
| StringUtilsSubstringTest | 17 | 0 | 0 | 0 |
| StringUtilsTest | 164 | 0 | 0 | 1 |
| StringUtilsTrimStripTest | 16 | 0 | 0 | 1 |
| StringUtilsValueOfTest | 3 | 0 | 0 | 0 |
| **Total** | **325** | **0** | **0** | **2** |

**Environmental failures:** None. The two skips are in `StringUtilsTest` and `StringUtilsTrimStripTest`. I didn't check why they were skipped. They are probably conditional or `@Disabled` tests, but that is a guess.


---

<sub>2m 35s</sub>

### Copilot

I moved the abbreviation logic into a new package-private `StringAbbreviator`, and the five public `StringUtils` methods now delegate to it. The `StringUtils*` test classes (325 tests, 0 failures, 2 skipped) pass. Checkstyle couldn't run because its plugin isn't available offline. A plain `mvn compile` fails at the Apache RAT check, which flags untracked `.github/agents/*.agent.md` files, so I ran with `-Drat.skip=true`.

- **New class:** `StringAbbreviator` is `final` with a private constructor, and holds all four `abbreviate` overloads and `abbreviateMiddle`. The code is copied verbatim. Its calls to `isNotEmpty`, `isAnyEmpty`, `substring` and `EMPTY` now go through `StringUtils`.
- **`ELLIPSIS3`:** the constant moved too, since nothing else in `StringUtils` used it.
- **`StringUtils`:** signatures and Javadoc are untouched, and each method is a one-line `return StringAbbreviator.xxx(...)`.
- **Tests:** none changed.
- **Review:** the reviewer found no blocking problems and compared the moved code against `HEAD`, line by line.

The new methods have no Javadoc, in line with the "no extra comments" rule. If a build ever enforces it for package-private methods, short Javadoc blocks would be needed.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
