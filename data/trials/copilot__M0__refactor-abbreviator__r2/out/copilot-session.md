# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `7f28baf2-a53a-4d5e-870e-a1cd4cd747fe`  
> - **Started:** 12/9/2026, 6:40:45 PM  
> - **Duration:** 3m 7s  
> - **Exported:** 12/9/2026, 6:43:53 PM  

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

Acceptance criteria: new final package-private non-instantiable `StringAbbreviator` holds all abbreviate/abbreviateMiddle logic; `StringUtils` methods are one-line delegations with unchanged signatures and Javadoc; behaviour and tests are unchanged; build and tests pass. First I'll have the explorer investigate.

---

<sub>6s</sub>

### task (Completed)

### `grep`

**abbreviate\\w\*\\(**

`"abbreviate\w*\(" (src/main/java/org/apache/commons/lang3/StringUtils.java)`

<details>
<summary>62 matches</summary>

```
[grep content: 60 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

StringUtils.java (60 match(es)):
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

**abbreviate(Middle)?\\(**

`"abbreviate(Middle)?\(" (src)`

<details>
<summary>23 matches</summary>

```
/workspace/src/changes/changes.xml:2
/workspace/src/site/xdoc/upgradeto3_0.xml:1
/workspace/src/site/xdoc/upgradeto2_0.xml:2
/workspace/src/site/resources/release-notes/RELEASE-NOTES-2.0.txt:2
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.8.1.txt:1
/workspace/src/site/xdoc/upgradeto2_5.xml:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-2.5.txt:1
/workspace/src/site/xdoc/article2_5.xml:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.txt:1
/workspace/src/site/xdoc/article2_4.xml:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.2.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.0.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.5.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.4.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.6.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.7.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.2.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.1.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.9.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.8.txt:1
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.2.1.txt:1
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:60
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:65
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 205-450)`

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

**ELLIPSIS3|static (final )?\\w+ (isEmpty|defaultString|EMPTY)\\b|String EMPTY|public static boolean isEmpty|public static String defaultString|MIN\_ABBREV|^import**

`"ELLIPSIS3|static (final )?\w+ (isEmpty|defaultString|EMPTY)\b|String EMPTY|public static boolean isEmpty|public static String defaultString|MIN_ABBREV|^import" (src/main/java/org/apache/commons/lang3/StringUtils.java)`

<details>
<summary>26 matches</summary>

```
[grep content: 24 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

StringUtils.java (24 match(es)):
  19: import java.io.UnsupportedEncodingException;
  20: import java.nio.CharBuffer;
  21: import java.nio.charset.Charset;
  22: import java.text.Normalizer;
  23: import java.util.ArrayList;
  24: import java.util.Arrays;
  25: import java.util.Iterator;
  26: import java.util.List;
  27: import java.util.Locale;
  28: import java.util.Objects;
  29: import java.util.Set;
  30: import java.util.function.Supplier;
  31: import java.util.regex.Pattern;
  32: import java.util.stream.Collectors;
  34: import org.apache.commons.lang3.function.Suppliers;
  35: import org.apache.commons.lang3.stream.LangCollectors;
  36: import org.apache.commons.lang3.stream.Streams;
  146:     private static final String ELLIPSIS3 = "...";
  159:     public static final String EMPTY = "";
  237:         return abbreviate(str, ELLIPSIS3, 0, maxWidth);
  276:         return abbreviate(str, ELLIPSIS3, offset, maxWidth);
  1556:     public static String defaultString(final String str) {
  1587:     public static String defaultString(final String str, final String nullDefault) {
  3518:     public static boolean isEmpty(final CharSequence cs) {
```

</details>


### `grep`

**abbreviate(Middle)?\\(**

`"abbreviate(Middle)?\(" in *.java (src)`

<details>
<summary>128 matches</summary>

```
[grep content: 125 matches across 2 file(s) under /workspace/src; delimited groups]

test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java (65 match(es)):
  29:  * Tests {@link StringUtils#abbreviate(String, int)} and friends.
  35:         final String message = "abbreviate(String,String,int,int) failed";
  36:         final String actual = StringUtils.abbreviate(abcdefghijklmno, abbrevMarker, offset, maxWidth);
  46:         final String message = "abbreviate(String,int,int) failed";
  47:         final String actual = StringUtils.abbreviate(abcdefghijklmno, offset, maxWidth);
  57:         assertNull(StringUtils.abbreviate(null, 10));
  58:         assertEquals("", StringUtils.abbreviate("", 10));
  59:         assertEquals("short", StringUtils.abbreviate("short", 10));
  60:         assertEquals("Now is ...", StringUtils.abbreviate("Now is the time for all good men to come to the aid of their party.", 10));
  62:         assertEquals("raspberry p...", StringUtils.abbreviate(raspberry, 14));
  63:         assertEquals("raspberry peach", StringUtils.abbreviate("raspberry peach", 15));
  64:         assertEquals("raspberry peach", StringUtils.abbreviate("raspberry peach", 16));
  65:         assertEquals("abc...", StringUtils.abbreviate("abcdefg", 6));
  66:         assertEquals("abcdefg", StringUtils.abbreviate("abcdefg", 7));
  67:         assertEquals("abcdefg", StringUtils.abbreviate("abcdefg", 8));
  68:         assertEquals("a...", StringUtils.abbreviate("abcdefg", 4));
  69:         assertEquals("", StringUtils.abbreviate("", 4));
  70:         assertIllegalArgumentException(() -> StringUtils.abbreviate("abc", 3), "StringUtils.abbreviate expecting IllegalArgumentException");
  75:         assertNull(StringUtils.abbreviate(null, 10, 12));
  76:         assertEquals("", StringUtils.abbreviate("", 0, 10));
  77:         assertEquals("", StringUtils.abbreviate("", 2, 10));
  78:         assertIllegalArgumentException(() -> StringUtils.abbreviate("abcdefghij", 0, 3),
  80:         assertIllegalArgumentException(() -> StringUtils.abbreviate("abcdefghij", 5, 6),
  83:         assertEquals("raspberry peach", StringUtils.abbreviate(raspberry, 11, 15));
  84:         assertNull(StringUtils.abbreviate(null, 7, 14));
  108:         assertNull(StringUtils.abbreviate(null, null, 10));
  109:         assertNull(StringUtils.abbreviate(null, "...", 10));
  110:         assertEquals("paranaguacu", StringUtils.abbreviate("paranaguacu", null, 10));
  111:         assertEquals("", StringUtils.abbreviate("", "...", 2));
  112:         assertEquals("wai**", StringUtils.abbreviate("waiheke", "**", 5));
  113:         assertEquals("And af,,,,", StringUtils.abbreviate("And after a long time, he finally met his son.", ",,,,", 10));
  115:         assertEquals("raspberry pe..", StringUtils.abbreviate(raspberry, "..", 14));
  116:         assertEquals("raspberry peach", StringUtils.abbreviate("raspberry peach", "---*---", 15));
  117:         assertEquals("raspberry peach", StringUtils.abbreviate("raspberry peach", ".", 16));
  118:         assertEquals("abc()(", StringUtils.abbreviate("abcdefg", "()(", 6));
  119:         assertEquals("abcdefg", StringUtils.abbreviate("abcdefg", ";", 7));
  120:         assertEquals("abcdefg", StringUtils.abbreviate("abcdefg", "_-", 8));
  121:         assertEquals("abc.", StringUtils.abbreviate("abcdefg", ".", 4));
  122:         assertEquals("", StringUtils.abbreviate("", 4));
  123:         assertIllegalArgumentException(() -> StringUtils.abbreviate("abcdefghij", "...", 3),
  129:         assertNull(StringUtils.abbreviate(null, null, 10, 12));
  130:         assertNull(StringUtils.abbreviate(null, "...", 10, 12));
  131:         assertEquals("", StringUtils.abbreviate("", null, 0, 10));
  132:         assertEquals("", StringUtils.abbreviate("", "...", 2, 10));
  133:         assertIllegalArgumentException(() -> StringUtils.abbreviate("abcdefghij", "::", 0, 2),
  135:         assertIllegalArgumentException(() -> StringUtils.abbreviate("abcdefghij", "!!!", 5, 6),
  138:         assertEquals("raspberry peach", StringUtils.abbreviate(raspberry, "--", 12, 15));
  139:         assertNull(StringUtils.abbreviate(null, ";", 7, 14));
  166:         assertEquals("much too long", StringUtils.abbreviate(greaterThanMaxTest, "", 13));
  172:         assertNull(StringUtils.abbreviateMiddle(null, null, 0));
  173:         assertEquals("abc", StringUtils.abbreviateMiddle("abc", null, 0));
  174:         assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", 0));
  175:         assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", 3));
  176:         assertEquals("ab.f", StringUtils.abbreviateMiddle("abcdef", ".", 4));
  178:         assertEquals("A very long text with un...f the text is complete.", StringUtils.abbreviateMiddle(
  182:         assertEquals("Start text->Close text", StringUtils.abbreviateMiddle(longText, "->", 22));
  184:         assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", -1));
  187:         assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", 1));
  188:         assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", 2));
  190:         assertEquals("a", StringUtils.abbreviateMiddle("a", ".", 1));
  192:         assertEquals("a.d", StringUtils.abbreviateMiddle("abcd", ".", 3));
  194:         assertEquals("a..f", StringUtils.abbreviateMiddle("abcdef", "..", 4));
  195:         assertEquals("ab.ef", StringUtils.abbreviateMiddle("abcdef", ".", 5));
  233:             final String abbreviateResult = StringUtils.abbreviate("🦊🦊🦊🦊🦊🦊🦊🦊🦊🦊🦊🦊🦊🦊", i);
  238:             final String abbreviateResult = StringUtils.abbreviate(

main/java/org/apache/commons/lang3/StringUtils.java (60 match(es)):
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

**static \\w+ (isNotEmpty|isAnyEmpty|substring)\\(**

`"static \w+ (isNotEmpty|isAnyEmpty|substring)\(" (src/main/java/org/apache/commons/lang3/StringUtils.java)`

```
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:3419:    public static boolean isAnyEmpty(final CharSequence... css) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:3657:    public static boolean isNotEmpty(final CharSequence cs) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:8156:    public static String substring(final String str, int start) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:8211:    public static String substring(final String str, int start, int end) {
```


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

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 140-162)`

<details>
<summary>19 lines</summary>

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
     * @since 3.2
     */
    public static final String SPACE = " ";

    /**
     * The empty String {@code ""}.
     * @since 2.0
     */
    public static final String EMPTY = "";

    /**
     * The null String {@code null}. Package-private only.
```

</details>


### `grep`

**^(final )?(abstract )?class \\w+|^\\s+private \\w+\\(\\)\\s\*\\{**

`"^(final )?(abstract )?class \w+|^\s+private \w+\(\)\s*\{" in *.java (src/main/java/org/apache/commons/lang3)`

<details>
<summary>26 matches</summary>

```
[grep content: 25 matches across 25 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

CachedRandomBits.java:38: final class CachedRandomBits {

event/EventListenerSupport.java:177:     private EventListenerSupport() {

time/AbstractFormatCache.java:38: abstract class AbstractFormatCache<F extends Format> {

time/FastTimeZone.java:92:     private FastTimeZone() {

time/TimeZones.java:55:     private TimeZones() {

time/GmtTimeZone.java:28: final class GmtTimeZone extends TimeZone {

ThreadUtils.java:52:         private AlwaysTruePredicate() {

builder/IDKey.java:27: final class IDKey {

compare/ComparableUtils.java:243:     private ComparableUtils() {

stream/LangCollectors.java:214:     private LangCollectors() {

CharRange.java:34: final class CharRange implements Iterable<Character>, Serializable {

function/Consumers.java:59:     private Consumers() {

Strings.java:52:         private Builder() {

Charsets.java:35: final class Charsets {

builder/Reflection.java:26: final class Reflection {

function/Failable.java:582:     private Failable() {

concurrent/FutureTasks.java:42:     private FutureTasks() {

ArrayFill.java:195:     private ArrayFill() {

function/MethodInvokers.java:255:     private MethodInvokers() {

function/Predicates.java:59:     private Predicates() {

function/Functions.java:55:     private Functions() {

concurrent/UncheckedFutureImpl.java:34: final class UncheckedFutureImpl<V> extends AbstractFutureProxy<V> implements UncheckedFuture<V> {

concurrent/ConcurrentUtils.java:357:     private ConcurrentUtils() {

reflect/MemberUtils.java:33: final class MemberUtils {

reflect/TypeUtils.java:190:         private WildcardTypeBuilder() {
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java (lines 1-56)`

<details>
<summary>49 lines</summary>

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

import static org.apache.commons.lang3.LangAssertions.assertIllegalArgumentException;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;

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

**view the file at /workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java (lines 76-250)`

<details>
<summary>165 lines</summary>

```
        assertEquals("", StringUtils.abbreviate("", 0, 10));
        assertEquals("", StringUtils.abbreviate("", 2, 10));
        assertIllegalArgumentException(() -> StringUtils.abbreviate("abcdefghij", 0, 3),
                "StringUtils.abbreviate expecting IllegalArgumentException");
        assertIllegalArgumentException(() -> StringUtils.abbreviate("abcdefghij", 5, 6),
                "StringUtils.abbreviate expecting IllegalArgumentException");
        final String raspberry = "raspberry peach";
        assertEquals("raspberry peach", StringUtils.abbreviate(raspberry, 11, 15));
        assertNull(StringUtils.abbreviate(null, 7, 14));
        assertAbbreviateWithOffset("abcdefg...", -1, 10);
        assertAbbreviateWithOffset("abcdefg...", 0, 10);
        assertAbbreviateWithOffset("abcdefg...", 1, 10);
        assertAbbreviateWithOffset("abcdefg...", 2, 10);
        assertAbbreviateWithOffset("abcdefg...", 3, 10);
        assertAbbreviateWithOffset("abcdefg...", 4, 10);
        assertAbbreviateWithOffset("...fghi...", 5, 10);
        assertAbbreviateWithOffset("...ghij...", 6, 10);
        assertAbbreviateWithOffset("...hijk...", 7, 10);
        assertAbbreviateWithOffset("...ijklmno", 8, 10);
        assertAbbreviateWithOffset("...ijklmno", 9, 10);
        assertAbbreviateWithOffset("...ijklmno", 10, 10);
        assertAbbreviateWithOffset("...ijklmno", 11, 10);
        assertAbbreviateWithOffset("...ijklmno", 12, 10);
        assertAbbreviateWithOffset("...ijklmno", 13, 10);
        assertAbbreviateWithOffset("...ijklmno", 14, 10);
        assertAbbreviateWithOffset("...ijklmno", 15, 10);
        assertAbbreviateWithOffset("...ijklmno", 16, 10);
        assertAbbreviateWithOffset("...ijklmno", Integer.MAX_VALUE, 10);
    }

    @Test
    void testAbbreviate_StringStringInt() {
        assertNull(StringUtils.abbreviate(null, null, 10));
        assertNull(StringUtils.abbreviate(null, "...", 10));
        assertEquals("paranaguacu", StringUtils.abbreviate("paranaguacu", null, 10));
        assertEquals("", StringUtils.abbreviate("", "...", 2));
        assertEquals("wai**", StringUtils.abbreviate("waiheke", "**", 5));
        assertEquals("And af,,,,", StringUtils.abbreviate("And after a long time, he finally met his son.", ",,,,", 10));
        final String raspberry = "raspberry peach";
        assertEquals("raspberry pe..", StringUtils.abbreviate(raspberry, "..", 14));
        assertEquals("raspberry peach", StringUtils.abbreviate("raspberry peach", "---*---", 15));
        assertEquals("raspberry peach", StringUtils.abbreviate("raspberry peach", ".", 16));
        assertEquals("abc()(", StringUtils.abbreviate("abcdefg", "()(", 6));
        assertEquals("abcdefg", StringUtils.abbreviate("abcdefg", ";", 7));
        assertEquals("abcdefg", StringUtils.abbreviate("abcdefg", "_-", 8));
        assertEquals("abc.", StringUtils.abbreviate("abcdefg", ".", 4));
        assertEquals("", StringUtils.abbreviate("", 4));
        assertIllegalArgumentException(() -> StringUtils.abbreviate("abcdefghij", "...", 3),
                "StringUtils.abbreviate expecting IllegalArgumentException");
    }

    @Test
    void testAbbreviate_StringStringIntInt() {
        assertNull(StringUtils.abbreviate(null, null, 10, 12));
        assertNull(StringUtils.abbreviate(null, "...", 10, 12));
        assertEquals("", StringUtils.abbreviate("", null, 0, 10));
        assertEquals("", StringUtils.abbreviate("", "...", 2, 10));
        assertIllegalArgumentException(() -> StringUtils.abbreviate("abcdefghij", "::", 0, 2),
                "StringUtils.abbreviate expecting IllegalArgumentException");
        assertIllegalArgumentException(() -> StringUtils.abbreviate("abcdefghij", "!!!", 5, 6),
                "StringUtils.abbreviate expecting IllegalArgumentException");
        final String raspberry = "raspberry peach";
        assertEquals("raspberry peach", StringUtils.abbreviate(raspberry, "--", 12, 15));
        assertNull(StringUtils.abbreviate(null, ";", 7, 14));
        assertAbbreviateWithAbbrevMarkerAndOffset("abcdefgh;;", ";;", -1, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("abcdefghi.", ".", 0, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("abcdefgh++", "++", 1, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("abcdefghi*", "*", 2, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("abcdef{{{{", "{{{{", 4, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("abcdef____", "____", 5, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("==fghijk==", "==", 5, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("___ghij___", "___", 6, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("/ghijklmno", "/", 7, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("/ghijklmno", "/", 8, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("/ghijklmno", "/", 9, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("///ijklmno", "///", 10, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("//hijklmno", "//", 10, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("//hijklmno", "//", 11, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("...ijklmno", "...", 12, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("/ghijklmno", "/", 13, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("/ghijklmno", "/", 14, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("999ijklmno", "999", 15, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("_ghijklmno", "_", 16, 10);
        assertAbbreviateWithAbbrevMarkerAndOffset("+ghijklmno", "+", Integer.MAX_VALUE, 10);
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
            "👩🏻‍...", // zero width joiner
            "👩🏻‍👨...",
            "👩🏻‍👨🏻...",
            "👩🏻‍👨🏻‍...",
            "👩🏻‍👨🏻‍👦..."
        };
        final String[] expectedResultsFamilyWithGrapheme = {
            "👩🏻‍👨🏻‍👦🏻‍👦🏻...", // 4
            "👩🏻‍👨🏻‍👦🏻‍👦🏻👩🏼‍👨🏼‍👦🏼‍👦🏼...",
            "👩🏻‍👨🏻‍👦🏻‍👦🏻👩🏼‍👨🏼‍👦🏼‍👦🏼👩🏽‍👨🏽‍👦🏽‍👦🏽...",
            "👩🏻‍👨🏻‍👦🏻‍👦🏻👩🏼‍👨🏼‍👦🏼‍👦🏼👩🏽‍👨🏽‍👦🏽‍👦🏽👩🏾‍👨🏾‍👦🏾‍👦🏾...",
            "👩🏻‍👨🏻‍👦🏻‍👦🏻👩🏼‍👨🏼‍👦🏼‍👦🏼👩🏽‍👨🏽‍👦🏽‍👦🏽👩🏾‍👨🏾‍👦🏾‍👦🏾👩🏿‍👨🏿‍👦🏿‍👦🏿...",
            "👩🏻‍👨🏻‍👦🏻‍👦🏻👩🏼‍👨🏼‍👦🏼‍👦🏼👩🏽‍👨🏽‍👦🏽‍👦🏽👩🏾‍👨🏾‍👦🏾‍👦🏾👩🏿‍👨🏿‍👦🏿‍👦🏿👩🏻‍👨🏻‍👦🏻‍👦🏻...",
            "👩🏻‍👨🏻‍👦🏻‍👦🏻👩🏼‍👨🏼‍👦🏼‍👦🏼👩🏽‍👨🏽‍👦🏽‍👦🏽👩🏾‍👨🏾‍👦🏾‍👦🏾👩🏿‍👨🏿‍👦🏿‍👦🏿👩🏻‍👨🏻‍👦🏻‍👦🏻👩🏼‍👨🏼‍👦🏼‍👦🏼..." // 10
        };
        // @formatter:on
        for (int i = 4; i <= 10; i++) {
            final String abbreviateResult = StringUtils.abbreviate("🦊🦊🦊🦊🦊🦊🦊🦊🦊🦊🦊🦊🦊🦊", i);
            assertNotNull(abbreviateResult);
            // assertEquals(expectedResultsFox[i - 4], abbreviateResult);
        }
        for (int i = 4; i <= 10; i++) {
            final String abbreviateResult = StringUtils.abbreviate(
                    "👩🏻‍👨🏻‍👦🏻‍👦🏻👩🏼‍👨🏼‍👦🏼‍👦🏼👩🏽‍👨🏽‍👦🏽‍👦🏽👩🏾‍👨🏾‍👦🏾‍👦🏾👩🏿‍👨🏿‍👦🏿‍👦🏿👩🏻‍👨🏻‍👦🏻‍👦🏻👩🏼‍👨🏼‍👦🏼‍👦🏼👩🏽‍👨🏽‍👦🏽‍👦🏽👩🏾‍👨🏾‍👦🏾‍👦🏾👩🏿‍👨🏿‍👦🏿‍👦🏿",
                    i);
            assertNotNull(abbreviateResult);
            // assertEquals(expectedResultsFamilyWithCodepoints[i - 4], abbreviateResult);
        }
    }
}
```

</details>


### `grep`

**^\\s+(private )?(Charsets|Reflection|MemberUtils|IDKey|CachedRandomBits)\\(**

`"^\s+(private )?(Charsets|Reflection|MemberUtils|IDKey|CachedRandomBits)\(" (src/main/java/org/apache/commons/lang3)`

```
/workspace/src/main/java/org/apache/commons/lang3/builder/IDKey.java:37:    IDKey(final Object value) {
/workspace/src/main/java/org/apache/commons/lang3/CachedRandomBits.java:75:    CachedRandomBits(final int cacheSize, final Random random) {
```


### `grep`

**abbreviate**

`"abbreviate" (src/changes/changes.xml)`

<details>
<summary>7 matches</summary>

```
/workspace/src/changes/changes.xml:588:    <action issue="LANG-1619" type="fix" dev="ggregory" due-to="Arturo Bernal">Refine StringUtils.abbreviate #663.</action>
/workspace/src/changes/changes.xml:726:    <action issue="LANG-1463" type="fix" dev="ggregory" due-to="bbeckercscc, Gary Gregory">StringUtils abbreviate returns String of length greater than maxWidth #477.</action>
/workspace/src/changes/changes.xml:783:    <action issue="LANG-1380" type="fix" dev="chas" due-to="Markus Jelsma">FastDateParser too strict on abbreviated short month symbols</action>
/workspace/src/changes/changes.xml:857:    <action issue="LANG-1160" type="add" dev="kinow">StringUtils#abbreviate should support 'custom ellipses' parameter</action>
/workspace/src/changes/changes.xml:1029:    <action issue="LANG-1064" type="fix" dev="djones" due-to="B.J. Herbison">StringUtils.abbreviate description doesn't agree with the examples</action>
/workspace/src/changes/changes.xml:1257:    <action type="remove" issue="LANG-673">WordUtils.abbreviate() removed.</action>
/workspace/src/changes/changes.xml:1409:    <action type="add" issue="LANG-405">StringUtils - add abbreviateMiddle() method.</action>
```

</details>


### `grep`

**defaultGoal|\<maven.compiler.(source|target|release)>|surefire|\<commons.surefire|junit|\<version>3\\.\\d+\\.\\d+-SNAPSHOT|\<argLine|\<skip**

`"defaultGoal|<maven.compiler.(source|target|release)>|surefire|<commons.surefire|junit|<version>3\.\d+\.\d+-SNAPSHOT|<argLine|<skip" (pom.xml)`

<details>
<summary>12 matches</summary>

```
/workspace/pom.xml:62:      <groupId>org.junit.jupiter</groupId>
/workspace/pom.xml:63:      <artifactId>junit-jupiter</artifactId>
/workspace/pom.xml:67:      <groupId>org.junit-pioneer</groupId>
/workspace/pom.xml:68:      <artifactId>junit-pioneer</artifactId>
/workspace/pom.xml:114:    <argLine>${heapSize} ${extraArgs} ${systemProperties}</argLine>
/workspace/pom.xml:119:    <maven.compiler.source>1.8</maven.compiler.source>
/workspace/pom.xml:120:    <maven.compiler.target>1.8</maven.compiler.target>
/workspace/pom.xml:176:   <defaultGoal>clean verify apache-rat:check checkstyle:check japicmp:cmp spotbugs:check pmd:check javadoc:javadoc</defaultGoal>
/workspace/pom.xml:244:        <artifactId>maven-surefire-plugin</artifactId>
/workspace/pom.xml:256:            <includes> <include>**/*Test.java</include> </includes> <argLine>-Djava.security.manager -Djava.security.policy=${basedir}/src/test/resources/java.policy</argLine>
/workspace/pom.xml:476:            <artifactId>maven-surefire-plugin</artifactId>
/workspace/pom.xml:490:        <skipTests>true</skipTests>
```

</details>


### `glob`

**/workspace/.mvn/\*\***

`"/workspace/.mvn/**"`

```
No files matched the pattern.
```


### `glob`

**/root/.m2/\*\*/settings.xml**

`"/root/.m2/**/settings.xml"`

```
No files matched the pattern.
```


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/Charsets.java.**

`/workspace/src/main/java/org/apache/commons/lang3/Charsets.java (lines 16-50)`

<details>
<summary>30 lines</summary>

```
 */

package org.apache.commons.lang3;

import java.nio.charset.Charset;
import java.nio.charset.UnsupportedCharsetException;

/**
 * Internal use only.
 * <p>
 * Provides utilities for {@link Charset}.
 * </p>
 * <p>
 * Package private since Apache Commons IO already provides a Charsets because {@link Charset} is in
 * {@code java.nio.charset}.
 * </p>
 *
 * @since 3.10
 */
final class Charsets {

    /**
     * Returns the given {@code charset} or the default Charset if {@code charset} is null.
     *
     * @param charset a Charset or null.
     * @return the given {@code charset} or the default Charset if {@code charset} is null.
     */
    static Charset toCharset(final Charset charset) {
        return charset == null ? Charset.defaultCharset() : charset;
    }

    /**
     * Returns the given {@code charset} or the default Charset if {@code charset} is null.
     *
     * @param charsetName a Charset or null.
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/reflect/MemberUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/reflect/MemberUtils.java (lines 16-50)`

<details>
<summary>29 lines</summary>

```
 */
package org.apache.commons.lang3.reflect;

import java.lang.reflect.AccessibleObject;
import java.lang.reflect.Constructor;
import java.lang.reflect.Member;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;

import org.apache.commons.lang3.ClassUtils;

/**
 * Contains common code for working with {@link java.lang.reflect.Method Methods}/{@link java.lang.reflect.Constructor Constructors},
 * extracted and refactored from {@link MethodUtils} when it was imported from Commons BeanUtils.
 *
 * @since 2.5
 */
final class MemberUtils {
    // TODO extract an interface to implement compareParameterSets(...)?

    /**
     *  A class providing a subset of the API of java.lang.reflect.Executable in Java 1.8,
     * providing a common representation for function signatures for Constructors and Methods.
     */
    private static final class Executable {
      private static Executable of(final Constructor<?> constructor) {
          return new Executable(constructor);
      }
      private static Executable of(final Method method) {
          return new Executable(method);
      }

      private final Class<?>[] parameterTypes;

      private final boolean  isVarArgs;
```

</details>


### `view`

**view the file at /workspace/pom.xml.**

`/workspace/pom.xml (lines 238-262)`

<details>
<summary>25 lines</summary>

```
              <phase>package</phase>
            </execution>
          </executions>
        </plugin>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-surefire-plugin</artifactId>
        <executions>
          <execution>
            <id>plain</id>
            <configuration>
              <includes>
                <include>**/*Test.java</include>
              </includes>
              <trimStackTrace>false</trimStackTrace>
            </configuration>
          </execution>
          <!-- <execution> <id>security-manager-test</id> <phase>integration-test</phase> <goals> <goal>test</goal> </goals> <configuration>
            <includes> <include>**/*Test.java</include> </includes> <argLine>-Djava.security.manager -Djava.security.policy=${basedir}/src/test/resources/java.policy</argLine>
            </configuration> </execution> -->
        </executions>
      </plugin>
      <plugin>
        <artifactId>maven-assembly-plugin</artifactId>
        <configuration>
```

</details>


### Copilot

## Summary

All of the `abbreviate` and `abbreviateMiddle` code is in `StringUtils.java`. They use no private helpers other than the constant `ELLIPSIS3`. No class other than `StringUtils` calls them, apart from the tests.

### Methods (`src/main/java/org/apache/commons/lang3/StringUtils.java`)

| Lines | Signature | `@since` |
|---|---|---|
| Javadoc 205–235, method 236–238 | `public static String abbreviate(final String str, final int maxWidth)` | 2.0 |
| Javadoc 240–274, method 275–277 | `public static String abbreviate(final String str, final int offset, final int maxWidth)` | 2.0 |
| Javadoc 279–314, method 315–317 | `public static String abbreviate(final String str, final String abbrevMarker, final int maxWidth)` | 3.6 |
| Javadoc 318–354, method 355–390 | `public static String abbreviate(final String str, final String abbrevMarker, int offset, final int maxWidth)` | 3.6 |
| Javadoc 392–419, method 420–427 | `public static String abbreviateMiddle(final String str, final String middle, final int length)` | 2.5 |

- **Deprecation:** none of them is `@Deprecated`.
- **Delegation chain:**
  - `(str, maxWidth)` calls `abbreviate(str, ELLIPSIS3, 0, maxWidth)`.
  - `(str, offset, maxWidth)` calls `abbreviate(str, ELLIPSIS3, offset, maxWidth)`.
  - `(str, abbrevMarker, maxWidth)` calls `abbreviate(str, abbrevMarker, 0, maxWidth)`.
  - The 4-argument version does the work. It calls itself, in its 3-argument form, at line 386.
- **No private overload:** there is no private `abbreviate(String,String,int,int)`. The 4-argument form is public.

### Members they call

| Member | Visibility | Declared at | Used by |
|---|---|---|---|
| `ELLIPSIS3 = "..."` | `private static final String` | 146 | the 2-argument and 3-argument `int` overloads |
| `EMPTY = ""` | `public static final String` | 159 | the 4-argument `abbreviate` (line 356) |
| `isNotEmpty(CharSequence)` | `public static boolean` | 3657 | the 4-argument `abbreviate` (line 356) |
| `substring(String,int,int)` | `public static String` | 8211 | the 4-argument `abbreviate` (line 357) |
| `isAnyEmpty(CharSequence...)` | `public static boolean` | 3419 | the 4-argument `abbreviate` (line 359) and `abbreviateMiddle` (line 421) |

- **Not used:** `isEmpty` (line 3518) and `defaultString` (lines 1556 and 1587) are not called by these methods.
- **Other JDK calls:** `String.format`, `String.substring`, `String.length`, `String.equals`.

### Behavior of the 4-argument `abbreviate` (lines 356–389)

1. If `str` is non-empty, `abbrevMarker` equals `""` and `maxWidth > 0`, it returns `substring(str, 0, maxWidth)`. This is the LANG-1463 fix.
2. If `str` or `abbrevMarker` is null or empty, it returns `str`.
3. If `maxWidth < markerLen + 1`, it throws `IllegalArgumentException` with the message `"Minimum abbreviation width is %d"`, formatted with `markerLen + 1`.
4. If `str.length() <= maxWidth`, it returns `str`.
5. It then clamps `offset` to the valid range.
6. If `offset <= markerLen + 1`, it returns the leading part of `str` followed by the marker.
7. If `maxWidth < 2*markerLen + 1`, it throws `IllegalArgumentException` with the message `"Minimum abbreviation width with offset is %d"`, formatted with `2*markerLen + 1`.
8. Otherwise it returns the marker plus the abbreviated tail, either through the recursive call (line 386) or through `str.substring(...)`.

### Javadoc contracts

**`abbreviate(String,int)`**
- Returns `str` if its length is `<= maxWidth`.
- Otherwise returns `substring(str,0,max-3) + "..."`.
- Throws `IllegalArgumentException` if `maxWidth < 4`.
- Never returns more than `maxWidth` characters.
- A null `str` returns null.
- Throws: `@throws IllegalArgumentException if the width is too small`.

**`abbreviate(String,int,int)`**
- Same as above, plus a "left edge" `offset`. The offset character appears somewhere in the result, not necessarily first.
- `maxWidth` must be at least 4.
- Throws: `@throws IllegalArgumentException if the width is too small`.

**`abbreviate(String,String,int)`**
- Same as the first overload, but with a custom marker.
- `maxWidth` must be at least `abbrevMarker.length + 1`.
- A null marker returns `str` unchanged.
- Throws: `@throws IllegalArgumentException if the width is too small`.

**`abbreviate(String,String,int,int)`**
- Combines the marker and the offset.
- The `@param maxWidth` text says "at least 4", which is not accurate for custom markers; the code uses `markerLen + 1`, or `2*markerLen + 1` when the offset matters.
- Throws: `@throws IllegalArgumentException if the width is too small`.

**`abbreviateMiddle`**
- Replaces the middle with `middle`, only if all of these hold:
  - neither `str` nor `middle` is null or empty;
  - `length \< str.length()`;
  - `length > 0`;
  - there is room for the marker plus the first and last characters.
- Otherwise it returns `str`.
- It never throws.
- Code condition: `isAnyEmpty(str, middle) || length >= str.length() || length < middle.length() + 2` returns `str`.
- Result: `str.substring(0, startOffset) + middle + str.substring(endOffset)`.

### Callers and tests

- **Callers:** a grep of `src/**/*.java` finds the calls only in `StringUtils.java` (internal) and the test below. Other hits are docs: `src/changes/changes.xml`, `src/site/xdoc/*`, and release notes.
- **Test file:** `src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java`. It is package-private, uses JUnit 5, and statically imports `LangAssertions.assertIllegalArgumentException`.
  - `testAbbreviate_StringInt` (about lines 55–71)
  - `testAbbreviate_StringIntInt` (about lines 73–104)
  - `testAbbreviate_StringStringInt` (about lines 106–126)
  - `testAbbreviate_StringStringIntInt` (about lines 127–160)
  - `testAbbreviateMarkerWithEmptyString` (about lines 163–167; LANG-1463)
  - `testAbbreviateMiddle` (about lines 169–196)
  - `testEmoji` (about lines 198–245; LANG-1770; only asserts `assertNotNull`)
- **Helpers in the test file:** `assertAbbreviateWithAbbrevMarkerAndOffset` and `assertAbbreviateWithOffset` (lines 33–52). They check that the result contains the offset character and that its length is `<= maxWidth`.
- **Exception messages:** the tests check only that `IllegalArgumentException` is thrown. They do not check the message text.
- **Change history** (`src/changes/changes.xml`):
  - line 1409: LANG-405, `abbreviateMiddle` added
  - line 857: LANG-1160, custom marker
  - line 1029: LANG-1064
  - line 726: LANG-1463
  - line 588: LANG-1619

### Package-private class and license header conventions

- **Header:** the standard ASF block comment covers lines 1–16 of each file. It is followed by a blank line, `package ...;`, imports, and then a class Javadoc.
- **Package-private final classes in `org.apache.commons.lang3`:**
  - `Charsets.java:35`, `final class Charsets`. It has "Internal use only", "Package private since…" and `@since 3.10` in its Javadoc. It has no explicit constructor, and its methods are package-private statics (`static Charset toCharset(...)`).
  - `CachedRandomBits.java:38`, `final class CachedRandomBits`. Its constructor is package-private, not private.
  - `builder/IDKey.java` and `reflect/MemberUtils.java` are final package-private classes in sub-packages. `MemberUtils` has a private nested `Executable` class.
- **Private-constructor utility convention:** this is the pattern for the public utility classes. Examples are `ArrayFill.java:195`, `function/Consumers.java:59`, `function/Predicates.java:59`, `function/Functions.java:55`, `function/Failable.java:582`, `function/MethodInvokers.java:255`, `compare/ComparableUtils.java:243`, `stream/LangCollectors.java:214`, `concurrent/ConcurrentUtils.java:357`, `concurrent/FutureTasks.java:42`, `time/FastTimeZone.java:92` and `time/TimeZones.java:55`.
- **Mixed pattern:** I found no package-private class that also has a private constructor. A new one would be mixing the two conventions.

### Running the relevant tests with Maven

- **Build config:**
  - Java source and target are 1.8 (`pom.xml:119-120`).
  - The `defaultGoal` (`pom.xml:176`) is a heavy chain: `clean verify apache-rat:check checkstyle:check japicmp:cmp spotbugs:check pmd:check javadoc:javadoc`. Pass explicit goals, such as `test`, to avoid it.
  - Surefire's `plain` execution includes `**/*Test.java` (`pom.xml:244-258`).
- **Offline setup:**
  - There is no `.mvn/` directory in the repo.
  - My glob found no `/root/.m2/**/settings.xml`, so I can't confirm a local repository exists. `-o` only works if the dependencies and plugins are already cached.
  - I have not run Maven.
- **Commands:**
  - `mvn -o -q test -Dtest=StringUtilsAbbreviateTest`
  - A single method: `mvn -o test -Dtest=StringUtilsAbbreviateTest#testAbbreviateMiddle`
  - Several methods: `-Dtest='StringUtilsAbbreviateTest#testAbbreviate*'`
  - If no tests match, add `-Dsurefire.failIfNoSpecifiedTests=false`.
  - If the build fails on rat, checkstyle or similar checks, add `-Drat.skip=true -Dcheckstyle.skip -Dpmd.skip=true -Dspotbugs.skip=true -Djapicmp.skip=true -Danimal.sniffer.skip=true`.
  - Drop `-o` if the dependencies are not cached and network access is allowed.


---

<sub>54s</sub>

### task (Completed)

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 15-440)`

<details>
<summary>406 lines</summary>

```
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
import java.util.regex.Pattern;
import java.util.stream.Collectors;

import org.apache.commons.lang3.function.Suppliers;
import org.apache.commons.lang3.stream.LangCollectors;
import org.apache.commons.lang3.stream.Streams;

/**
 * Operations on {@link String} that are
 * {@code null} safe.
 *
 * <ul>
 *  <li><strong>IsEmpty/IsBlank</strong>
 *      - checks if a String contains text</li>
 *  <li><strong>Trim/Strip</strong>
 *      - removes leading and trailing whitespace</li>
 *  <li><strong>Equals/Compare</strong>
 *      - compares two strings in a null-safe manner</li>
 *  <li><strong>startsWith</strong>
 *      - check if a String starts with a prefix in a null-safe manner</li>
 *  <li><strong>endsWith</strong>
 *      - check if a String ends with a suffix in a null-safe manner</li>
 *  <li><strong>IndexOf/LastIndexOf/Contains</strong>
 *      - null-safe index-of checks
 *  <li><strong>IndexOfAny/LastIndexOfAny/IndexOfAnyBut/LastIndexOfAnyBut</strong>
 *      - index-of any of a set of Strings</li>
 *  <li><strong>ContainsOnly/ContainsNone/ContainsAny</strong>
 *      - checks if String contains only/none/any of these characters</li>
 *  <li><strong>Substring/Left/Right/Mid</strong>
 *      - null-safe substring extractions</li>
 *  <li><strong>SubstringBefore/SubstringAfter/SubstringBetween</strong>
 *      - substring extraction relative to other strings</li>
 *  <li><strong>Split/Join</strong>
 *      - splits a String into an array of substrings and vice versa</li>
 *  <li><strong>Remove/Delete</strong>
 *      - removes part of a String</li>
 *  <li><strong>Replace/Overlay</strong>
 *      - Searches a String and replaces one String with another</li>
 *  <li><strong>Chomp/Chop</strong>
 *      - removes the last part of a String</li>
 *  <li><strong>AppendIfMissing</strong>
 *      - appends a suffix to the end of the String if not present</li>
 *  <li><strong>PrependIfMissing</strong>
 *      - prepends a prefix to the start of the String if not present</li>
 *  <li><strong>LeftPad/RightPad/Center/Repeat</strong>
 *      - pads a String</li>
 *  <li><strong>UpperCase/LowerCase/SwapCase/Capitalize/Uncapitalize</strong>
 *      - changes the case of a String</li>
 *  <li><strong>CountMatches</strong>
 *      - counts the number of occurrences of one String in another</li>
 *  <li><strong>IsAlpha/IsNumeric/IsWhitespace/IsAsciiPrintable</strong>
 *      - checks the characters in a String</li>
 *  <li><strong>DefaultString</strong>
 *      - protects against a null input String</li>
 *  <li><strong>Rotate</strong>
 *      - rotate (circular shift) a String</li>
 *  <li><strong>Reverse/ReverseDelimited</strong>
 *      - reverses a String</li>
 *  <li><strong>Abbreviate</strong>
 *      - abbreviates a string using ellipses or another given String</li>
 *  <li><strong>Difference</strong>
 *      - compares Strings and reports on their differences</li>
 *  <li><strong>LevenshteinDistance</strong>
 *      - the number of changes needed to change one String into another</li>
 * </ul>
 *
 * <p>The {@link StringUtils} class defines certain words related to
 * String handling.</p>
 *
 * <ul>
 *  <li>null - {@code null}</li>
 *  <li>empty - a zero-length string ({@code ""})</li>
 *  <li>space - the space character ({@code ' '}, char 32)</li>
 *  <li>whitespace - the characters defined by {@link Character#isWhitespace(char)}</li>
 *  <li>trim - the characters &lt;= 32 as in {@link String#trim()}</li>
 * </ul>
 *
 * <p>{@link StringUtils} handles {@code null} input Strings quietly.
 * That is to say that a {@code null} input will return {@code null}.
 * Where a {@code boolean} or {@code int} is being returned
 * details vary by method.</p>
 *
 * <p>A side effect of the {@code null} handling is that a
 * {@link NullPointerException} should be considered a bug in
 * {@link StringUtils}.</p>
 *
 * <p>Methods in this class include sample code in their Javadoc comments to explain their operation.
 * The symbol {@code *} is used to indicate any input including {@code null}.</p>
 *
 * <p>#ThreadSafe#</p>
 * @see String
 * @since 1.0
 */
//@Immutable
public class StringUtils {

    // Performance testing notes (JDK 1.4, Jul03, scolebourne)
    // Whitespace:
    // Character.isWhitespace() is faster than WHITESPACE.indexOf()
    // where WHITESPACE is a string of all whitespace characters
    //
    // Character access:
    // String.charAt(n) versus toCharArray(), then array[n]
    // String.charAt(n) is about 15% worse for a 10K string
    // They are about equal for a length 50 string
    // String.charAt(n) is about 4 times better for a length 3 string
    // String.charAt(n) is best bet overall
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
     * @since 3.2
     */
    public static final String SPACE = " ";

    /**
     * The empty String {@code ""}.
     * @since 2.0
     */
    public static final String EMPTY = "";

    /**
     * The null String {@code null}. Package-private only.
     */
    static final String NULL = null;

    /**
     * A String for linefeed LF ("\n").
     *
     * @see <a href="https://docs.oracle.com/javase/specs/jls/se8/html/jls-3.html#jls-3.10.6">JLF: Escape Sequences
     *      for Character and String Literals</a>
     * @since 3.2
     */
    public static final String LF = "\n";

    /**
     * A String for carriage return CR ("\r").
     *
     * @see <a href="https://docs.oracle.com/javase/specs/jls/se8/html/jls-3.html#jls-3.10.6">JLF: Escape Sequences
     *      for Character and String Literals</a>
     * @since 3.2
     */
    public static final String CR = "\r";

    /**
     * Represents a failed index search.
     * @since 2.1
     */
    public static final int INDEX_NOT_FOUND = -1;

    /**
     * The maximum size to which the padding constant(s) can expand.
     */
    private static final int PAD_LIMIT = 8192;

    /**
     * The default maximum depth at which recursive replacement will continue until no further search replacements are possible.
     */
    private static final int DEFAULT_TTL = 5;

    /**
     * Pattern used in {@link #stripAccents(String)}.
     */
    private static final Pattern STRIP_ACCENTS_PATTERN = Pattern.compile("\\p{InCombiningDiacriticalMarks}+"); //$NON-NLS-1$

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
```

</details>


### `grep`

**ELLIPSIS3**

`"ELLIPSIS3" (src)`

```
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:146:    private static final String ELLIPSIS3 = "...";
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:237:        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:276:        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
```


### `grep`

**\<version>|\<artifactId>commons-lang3**

`"<version>|<artifactId>commons-lang3" (pom.xml)`

<details>
<summary>6 matches</summary>

```
/workspace/pom.xml:25:    <version>85</version>
/workspace/pom.xml:28:  <artifactId>commons-lang3</artifactId>
/workspace/pom.xml:29:  <version>3.18.0</version>
/workspace/pom.xml:74:      <version>5.6.0</version>
/workspace/pom.xml:81:      <version>${commons.text.version}</version>
/workspace/pom.xml:87:      <version>${jmh.version}</version>
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 1-17)`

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


### `create`

**create a new file at /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java`

```
Created file /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java with 6310 characters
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

**cd /workspace \&\& mvn -o -q compile 2>\&1 | tail -20; echo COMPILE=\$?; mvn -o -q test -Dtest=StringUtilsAbbreviateTest -Drat.skip=true -Dcheckstyle.skip -Dpmd.skip=true -Dspotbugs.skip=true -Djapicmp.skip=true 2>\&1 | tail -30; git --no-pager diff --stat; git status --short**

`$ cd /workspace && mvn -o -q compile 2>&1 | tail -20; echo COMPILE=$?; mvn -o -q test -Dtest=StringUtilsAbbreviateTest -Drat.skip=true -Dcheckstyle.skip -Dpmd.skip=true -Dspotbugs.skip=true -Djapicmp.skip=true 2>&1 | tail -30; git --no-pager diff --stat; git status --short`

<details>
<summary>13 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
COMPILE=0
 .../java/org/apache/commons/lang3/StringUtils.java | 53 ++--------------------
 1 file changed, 5 insertions(+), 48 deletions(-)
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
<shellId: 0 completed with exit code 0>
```

</details>


### `grep`

**^ ?!|Unapproved|\\?\\?\\?**

`"^ ?!|Unapproved|\?\?\?" (target/rat.txt)`

```
/workspace/target/rat.txt: !????? .github/agents/tester.agent.md
/workspace/target/rat.txt: !????? .github/agents/reviewer.agent.md
/workspace/target/rat.txt: !????? .github/agents/implementer.agent.md
/workspace/target/rat.txt: !????? .github/agents/explorer.agent.md
/workspace/target/rat.txt: !????? .github/agents/orchestrator.agent.md
```


### `bash`

**cd /workspace \&\& mvn -o -q compile -Drat.skip=true 2>\&1 | tail -20; echo done; ls target/surefire-reports 2>/dev/null | grep Abbrev; grep -h "Tests run" target/surefire-reports/\*StringUtilsAbbreviateTest.txt**

`$ cd /workspace && mvn -o -q compile -Drat.skip=true 2>&1 | tail -20; echo done; ls target/surefire-reports 2>/dev/null | grep Abbrev; grep -h "Tests run" target/surefire-reports/*StringUtilsAbbreviateTest.txt`

```
done
org.apache.commons.lang3.StringUtilsAbbreviateTest.txt
TEST-org.apache.commons.lang3.StringUtilsAbbreviateTest.xml
Tests run: 7, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.337 s -- in org.apache.commons.lang3.StringUtilsAbbreviateTest
<shellId: 1 completed with exit code 0>
```


### Copilot

The refactor is done. `mvn -o -q compile -Drat.skip=true` passes, and `StringUtilsAbbreviateTest` passes with 7 run and 0 failures, errors or skips.

**Files changed**
- **`StringAbbreviator.java` (new):** a package-private `final class` with a private constructor and the ASF header. It has a private `ELLIPSIS3` constant and the five package-private static methods:
  - `abbreviate(String,int)`, `abbreviate(String,int,int)` and `abbreviate(String,String,int)` are the one-line delegating overloads.
  - The 4-arg `abbreviate` and `abbreviateMiddle` hold the original bodies. The recursion stays inside `StringAbbreviator`, and the calls to `StringUtils.EMPTY`, `isNotEmpty`, `substring` and `isAnyEmpty` are qualified, with the same exception messages.
  - The class Javadoc says "Abbreviation logic extracted from StringUtils" and has `@since 3.18.0`, taken from the pom version `3.18.0` (the pom has no `-SNAPSHOT` suffix).
- **`StringUtils.java`:** the five public methods keep their signatures and Javadoc, and each body is now a single `return StringAbbreviator.xxx(...);`. I also removed the private `ELLIPSIS3` constant, since nothing else in `StringUtils` used it. The diff is 5 insertions and 48 deletions.

**Rat check:** plain `mvn -o -q compile` fails on the `apache-rat-plugin` check. It flags 5 files under `.github/agents/*.agent.md`, which are not part of this change, and the new `StringAbbreviator.java` is not flagged. I ran compile and the test with `-Drat.skip=true` to get past it.

**Checkstyle, PMD, SpotBugs and japicmp:** the test run skipped these, so they were not exercised on the new file.

**Ambiguity:** the brief didn't say what Javadoc the new class's methods should have. I gave them short Javadoc with `@see` links to the public `StringUtils` methods rather than copying the full docs.


---

<sub>2m 6s</sub>

### task (Completed)

### `bash`

**Show diff and new file**

`$ cd /workspace && git status --short && git --no-pager diff && cat src/main/java/org/apache/commons/lang3/StringAbbreviator.java`

<details>
<summary>232 lines</summary>

```diff
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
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
 * Abbreviation logic extracted from {@link StringUtils}.
 *
 * @since 3.18.0
 */
final class StringAbbreviator {

    /**
     * This is a 3 character version of an ellipsis. There is a Unicode character for a HORIZONTAL ELLIPSIS, U+2026 … this isn't it.
     */
    private static final String ELLIPSIS3 = "...";

    /**
     * Abbreviates a String using ellipses.
     *
     * @param str  the String to check, may be null
     * @param maxWidth  maximum length of result String, must be at least 4
     * @return abbreviated String, {@code null} if null String input
     * @throws IllegalArgumentException if the width is too small
     * @see StringUtils#abbreviate(String, int)
     */
    static String abbreviate(final String str, final int maxWidth) {
        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
    }

    /**
     * Abbreviates a String using ellipses and a left edge offset.
     *
     * @param str  the String to check, may be null
     * @param offset  left edge of source String
     * @param maxWidth  maximum length of result String, must be at least 4
     * @return abbreviated String, {@code null} if null String input
     * @throws IllegalArgumentException if the width is too small
     * @see StringUtils#abbreviate(String, int, int)
     */
    static String abbreviate(final String str, final int offset, final int maxWidth) {
        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
    }

    /**
     * Abbreviates a String using another given String as replacement marker.
     *
     * @param str  the String to check, may be null
     * @param abbrevMarker  the String used as replacement marker
     * @param maxWidth  maximum length of result String, must be at least {@code abbrevMarker.length + 1}
     * @return abbreviated String, {@code null} if null String input
     * @throws IllegalArgumentException if the width is too small
     * @see StringUtils#abbreviate(String, String, int)
     */
    static String abbreviate(final String str, final String abbrevMarker, final int maxWidth) {
        return abbreviate(str, abbrevMarker, 0, maxWidth);
    }

    /**
     * Abbreviates a String using a given replacement marker and a left edge offset.
     *
     * @param str  the String to check, may be null
     * @param abbrevMarker  the String used as replacement marker
     * @param offset  left edge of source String
     * @param maxWidth  maximum length of result String, must be at least 4
     * @return abbreviated String, {@code null} if null String input
     * @throws IllegalArgumentException if the width is too small
     * @see StringUtils#abbreviate(String, String, int, int)
     */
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

    /**
     * Abbreviates a String to the length passed, replacing the middle characters with the supplied replacement String.
     *
     * @param str  the String to abbreviate, may be null
     * @param middle the String to replace the middle characters with, may be null
     * @param length the length to abbreviate {@code str} to.
     * @return the abbreviated String if the criteria is met, or the original String supplied for abbreviation.
     * @see StringUtils#abbreviateMiddle(String, String, int)
     */
    static String abbreviateMiddle(final String str, final String middle, final int length) {
        if (StringUtils.isAnyEmpty(str, middle) || length >= str.length() || length < middle.length() + 2) {
            return str;
        }
        final int targetSting = length - middle.length();
        final int startOffset = targetSting / 2 + targetSting % 2;
        final int endOffset = str.length() - targetSting / 2;
        return str.substring(0, startOffset) + middle + str.substring(endOffset);
    }

    /**
     * No instances.
     */
    private StringAbbreviator() {
        // no instances
    }
}
<shellId: 3 completed with exit code 0>
```

</details>


### `grep`

**ELLIPSIS3**

`"ELLIPSIS3" (src)`

```
/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java:29:    private static final String ELLIPSIS3 = "...";
/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java:41:        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java:55:        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
```


### `bash`

**Check version, style precedent, compile**

`$ cd /workspace && grep -m3 -n "<version>\|commons.release.version\|<commons.version" pom.xml | head; grep -rn "@since 3.1[78]" src/main/java | head -3; grep -n "private [A-Za-z]*()" -B3 src/main/java/org/apache/commons/lang3/CharSequenceUtils.java src/main/java/org/apache/commons/lang3/Strings.java | head -20; ls src/conf 2>/dev/null; (mvn -o -q compile -DskipTests 2>&1 | tail -15)`

<details>
<summary>22 lines</summary>

```
25:    <version>85</version>
29:  <version>3.18.0</version>
74:      <version>5.6.0</version>
src/main/java/org/apache/commons/lang3/SystemUtils.java:1108:     * @since 3.18.0
src/main/java/org/apache/commons/lang3/SystemUtils.java:1124:     * @since 3.18.0
src/main/java/org/apache/commons/lang3/SystemUtils.java:1591:     * @since 3.18.0
src/main/java/org/apache/commons/lang3/Strings.java-49-        /**
src/main/java/org/apache/commons/lang3/Strings.java-50-         * Constructs a new instance.
src/main/java/org/apache/commons/lang3/Strings.java-51-         */
src/main/java/org/apache/commons/lang3/Strings.java:52:        private Builder() {
checkstyle
pmd-exclude.properties
pmd-ruleset.xml
spotbugs-exclude-filter.xml
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
<shellId: 4 completed with exit code 0>
```

</details>


### `bash`

**Inspect rat, compile, run tests**

`$ cd /workspace && grep -n "^ !?????\|Unapproved\|^  /" target/rat.txt | head; git stash -q -u && (mvn -o -q compile -DskipTests -Drat.skip 2>&1 | tail -3); git stash pop -q; git status --short; mvn -o -q compile -Drat.skip=true -Dcheckstyle.skip=false 2>&1 | tail -15; mvn -o -q test -Drat.skip=true -Dtest='StringUtilsTest,StringUtilsSubstringTest,StringUtilsAbbreviateTest' -Djacoco.skip=true 2>&1 | tail -15`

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
<shellId: 5 completed with exit code 0>
```

</details>


### `bash`

**Run checkstyle and PMD**

`$ cd /workspace && mvn -o -q checkstyle:check pmd:check -Drat.skip=true 2>&1 | tail -15; git status --short`

<details>
<summary>10 lines</summary>

```
[ERROR] No plugin found for prefix 'pmd' in the current project and in the plugin groups [com.github.spotbugs, org.apache.commons, org.apache.felix, org.apache.rat, org.cyclonedx, org.spdx, org.jacoco, org.moditect, com.github.siom79.japicmp, org.apache.maven.plugins, org.codehaus.mojo] available from the repositories [local (/home/agent/.m2/repository), central (https://repo.maven.apache.org/maven2)] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/NoPluginFoundForPrefixException
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
<shellId: 6 completed with exit code 0>
```

</details>


### `bash`

**Run checkstyle only**

`$ cd /workspace && mvn -o -q checkstyle:check -Drat.skip=true 2>&1 | tail -15; echo rc=$?`

<details>
<summary>12 lines</summary>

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
rc=0
<shellId: 7 completed with exit code 0>
```

</details>


### Copilot

I found no concrete problems in the diff or the new `StringAbbreviator.java`. Checkstyle and PMD could not be run here, so the style conventions were checked by reading only.

**Behaviour**
- The `abbreviate` body is the same as the old `StringUtils` code line for line. That includes both `IllegalArgumentException` messages, the empty-marker shortcut, the offset clamping and the final return branches.
- The recursion still calls the 3-argument overload, which delegates to the 4-argument one with offset 0, as before.
- `abbreviateMiddle` is identical, including the `targetSting` variable name and the offset arithmetic.
- The only changes are the `StringUtils.` qualifiers on `isNotEmpty`, `isAnyEmpty`, `substring` and `EMPTY`. All four are public static members, so they resolve with the same results.
- All five `StringUtils` methods are one-line `return StringAbbreviator.xxx(...);` delegations. Signatures, Javadoc and the non-final `offset` parameter are unchanged.

**ELLIPSIS3**
- The only remaining uses are inside `StringAbbreviator`, at lines 29, 41 and 55.
- There are no uses in `src/test` or anywhere else.

**Structure and style**
- The class is `final` and package-private, with a private no-arg constructor.
- The Apache license header is present and the package declaration is correct.
- Every member has Javadoc, with `@see` pointing to the public method.
- `@since 3.18.0` matches the pom version.
- The private constructor sits at the end of the class. `Strings.Builder` puts its constructor near the top. Only a Checkstyle `DeclarationOrder` rule would flag this, and I did not see one enabled.

**What I ran**
- `mvn -o compile -Drat.skip` passes.
- `StringUtilsTest`, `StringUtilsSubstringTest` and `StringUtilsAbbreviateTest` ran with no failures reported. I ran them with `-q` and read no test-count output; one of the three may not exist in the repo.
- `mvn compile` without `-Drat.skip` fails the RAT check on five untracked `.github/agents/*.agent.md` files. This is unrelated to the diff, but it will block a full build until those files are excluded or removed.
- `checkstyle:check` could not run because the checkstyle 10.25.0 jar is not in the offline Maven repository. The PMD plugin is also unavailable offline.
- No test files were modified, and only `StringUtils.java` and `StringAbbreviator.java` are touched.


---

<sub>2m 13s</sub>

### `bash`

**Run StringUtils tests**

`$ cd /workspace && git status --short && mvn -o -q test -Dtest='StringUtils*Test' -Drat.skip=true -Dcheckstyle.skip -Dpmd.skip=true -Dspotbugs.skip=true -Djapicmp.skip=true 2>&1 | tail -20`

```
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
<shellId: 2 completed with exit code 0>
```


---

<sub>3m 7s</sub>

### Copilot

The abbreviation logic now lives in a new `StringAbbreviator` class, and the `StringUtils` tests pass. That is `StringUtils*Test` run with the rat, checkstyle, PMD, SpotBugs and japicmp checks skipped.

- **New class:** `StringAbbreviator.java` is `final`, package-private, has a private constructor, and holds all four `abbreviate` overloads and `abbreviateMiddle`. The bodies are unchanged, including exception messages and the recursion. Calls back into `StringUtils` (`isNotEmpty`, `isAnyEmpty`, `substring`, `EMPTY`) are now qualified.
- **`StringUtils`:** all five public methods keep their signatures and Javadoc, and each is a one-line `return StringAbbreviator.xxx(...);`. I also removed `ELLIPSIS3` from `StringUtils`; nothing else used it and it now lives in the new class.
- **Tests:** none changed.
- **Not run:** checkstyle and PMD could not run offline here, so style was checked by reading only. A plain `mvn compile` fails the rat check on five `.github/agents/*.agent.md` files, which this change does not touch.
- **Review:** an independent review of the diff against the original `StringUtils` found no problems.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
