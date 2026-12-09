# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `645bfe08-ef88-4965-a9d2-4dd9da969108`  
> - **Started:** 12/9/2026, 6:53:59 PM  
> - **Duration:** 2m 56s  
> - **Exported:** 12/9/2026, 6:56:56 PM  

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

Starting with the explorer to map the abbreviation code.

---

<sub>6s</sub>

### task (Completed)

### `grep`

**abbreviate|ELLIPSIS**

`"abbreviate|ELLIPSIS" (src/main)`

<details>
<summary>100 matches</summary>

```
[grep content: 97 matches across 3 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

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

ClassUtils.java (23 match(es)):
  218:      * Gets the abbreviated name of a {@link Class}.
  220:      * @param cls the class to get the abbreviated name for, may be {@code null}
  221:      * @param lengthHint the desired length of the abbreviated name
  222:      * @return the abbreviated name or an empty string
  235:      * Gets the abbreviated class name from a {@link String}.
  246:      * The abbreviated class name will always include the complete package hierarchy. If enough space is available,
  247:      * rightmost sub-packages will be displayed in full length. The abbreviated package names will be shortened to a single
  300:      * @param className the className to get the abbreviated name for, may be {@code null}
  301:      * @param lengthHint the desired length of the abbreviated name
  302:      * @return the abbreviated name or an empty string if the specified class name is {@code null} or empty string. The
  303:      *         abbreviated name may be longer than the desired length if it cannot be abbreviated to the desired length.
  317:         final char[] abbreviated = className.toCharArray();
  320:         while (source < abbreviated.length) {
  323:             while (source < abbreviated.length && abbreviated[source] != '.') {
  324:                 abbreviated[runAheadTarget++] = abbreviated[source++];
  328:             if (useFull(runAheadTarget, source, abbreviated.length, lengthHint) || target > runAheadTarget) {
  333:             if (source < abbreviated.length) {
  334:                 abbreviated[target++] = abbreviated[source++];
  337:         return new String(abbreviated, 0, target);
  1553:      * or must be abbreviated. It must be kept when the part is the last one, which is the simple name of the class. In this
  1567:      * @param originalLength the original length of the class full name, which is abbreviated
  1568:      * @param desiredLength the desired length of the abbreviated class name
  1569:      * @return {@code true} if it can be kept in its original length {@code false} if the current part has to be abbreviated

CharUtils.java:56:      * {@code \u0000} null control character ('\0'), abbreviated NUL.
```

</details>


### `glob`

**\*\*/{module-info.java,package-info.java,japicmp\*,clirr\*,revapi\*}**

`"**/{module-info.java,package-info.java,japicmp*,clirr*,revapi*}"`

<details>
<summary>18 matches</summary>

```
./src/main/java/org/apache/commons/lang3/package-info.java
./src/main/java/org/apache/commons/lang3/event/package-info.java
./src/main/java/org/apache/commons/lang3/exception/package-info.java
./src/main/java/org/apache/commons/lang3/arch/package-info.java
./src/main/java/org/apache/commons/lang3/tuple/package-info.java
./src/main/java/org/apache/commons/lang3/builder/package-info.java
./src/main/java/org/apache/commons/lang3/time/package-info.java
./src/main/java/org/apache/commons/lang3/util/package-info.java
./src/main/java/org/apache/commons/lang3/text/package-info.java
./src/main/java/org/apache/commons/lang3/mutable/package-info.java
./src/main/java/org/apache/commons/lang3/math/package-info.java
./src/main/java/org/apache/commons/lang3/text/translate/package-info.java
./src/main/java/org/apache/commons/lang3/function/package-info.java
./src/main/java/org/apache/commons/lang3/compare/package-info.java
./src/main/java/org/apache/commons/lang3/reflect/package-info.java
./src/main/java/org/apache/commons/lang3/concurrent/package-info.java
./src/main/java/org/apache/commons/lang3/stream/package-info.java
./src/main/java/org/apache/commons/lang3/concurrent/locks/package-info.java
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 17-60)`

<details>
<summary>41 lines</summary>

```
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
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 135-450)`

<details>
<summary>300 lines</summary>

```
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

**ELLIPSIS3|public static (boolean|String) (isNotEmpty|isAnyEmpty|substring)\\(|static boolean (isEmpty|isNotEmpty)\\(**

`"ELLIPSIS3|public static (boolean|String) (isNotEmpty|isAnyEmpty|substring)\(|static boolean (isEmpty|isNotEmpty)\(" (src/main/java/org/apache/commons/lang3/StringUtils.java)`

<details>
<summary>8 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:146:    private static final String ELLIPSIS3 = "...";
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:237:        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:276:        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:3419:    public static boolean isAnyEmpty(final CharSequence... css) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:3518:    public static boolean isEmpty(final CharSequence cs) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:3657:    public static boolean isNotEmpty(final CharSequence cs) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:8156:    public static String substring(final String str, int start) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:8211:    public static String substring(final String str, int start, int end) {
```

</details>


### `grep`

**abbreviate|ELLIPSIS**

`"abbreviate|ELLIPSIS" in *.java (src/test)`

<details>
<summary>22 matches</summary>

```
[grep content: 20 matches across 1 file(s) under /workspace/src/test/java/org/apache/commons/lang3; delimited groups]

StringUtilsAbbreviateTest.java (20 match(es)):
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
```

</details>


### `grep`

**japicmp|clirr|revapi|\<defaultGoal>|moditect|Automatic-Module|module-info|surefire|\<commons.(release|japicmp|module|automatic|surefire)\[^>\]\*>|checkstyle|pmd|spotbugs**

`"japicmp|clirr|revapi|<defaultGoal>|moditect|Automatic-Module|module-info|surefire|<commons.(release|japicmp|module|automatic|surefire)[^>]*>|checkstyle|pmd|spotbugs" (pom.xml)`

<details>
<summary>32 matches</summary>

```
[grep content: 30 matches across 1 file(s) under /workspace; delimited groups]

pom.xml (30 match(es)):
  134:     <commons.module.name>org.apache.commons.lang3</commons.module.name>
  136:     <commons.release.version>3.18.0</commons.release.version>
  137:     <commons.release.next>3.18.1</commons.release.next>
  138:     <commons.release.desc>(Java 8+)</commons.release.desc>
  140:     <commons.release.2.version>2.6</commons.release.2.version>
  141:     <commons.release.2.desc>(Requires Java 1.2 or later)</commons.release.2.desc>
  143:     <commons.release.2.name>commons-lang-${commons.release.2.version}</commons.release.2.name>
  152:     <checkstyle.configdir>src/site/resources/checkstyle</checkstyle.configdir>
  154:     <japicmp.skip>false</japicmp.skip>
  162:     <commons.release.isDistModule>true</commons.release.isDistModule>
  176:    <defaultGoal>clean verify apache-rat:check checkstyle:check japicmp:cmp spotbugs:check pmd:check javadoc:javadoc</defaultGoal>
  181:           <artifactId>maven-pmd-plugin</artifactId>
  182:           <version>${commons.pmd.version}</version>
  185:             <excludeFromFailureFile>src/conf/pmd-exclude.properties</excludeFromFailureFile>
  187:               <ruleset>src/conf/pmd-ruleset.xml</ruleset>
  244:         <artifactId>maven-surefire-plugin</artifactId>
  283:               <Automatic-Module-Name>${commons.module.name}</Automatic-Module-Name>
  298:         <artifactId>maven-checkstyle-plugin</artifactId>
  300:           <configLocation>${checkstyle.configdir}/checkstyle.xml</configLocation>
  306:         <groupId>com.github.spotbugs</groupId>
  307:         <artifactId>spotbugs-maven-plugin</artifactId>
  309:           <excludeFilterFile>${basedir}/src/conf/spotbugs-exclude-filter.xml</excludeFilterFile>
  338:         <artifactId>maven-checkstyle-plugin</artifactId>
  340:           <configLocation>${checkstyle.configdir}/checkstyle.xml</configLocation>
  347:               <report>checkstyle</report>
  354:         <groupId>com.github.spotbugs</groupId>
  355:         <artifactId>spotbugs-maven-plugin</artifactId>
  357:           <excludeFilterFile>${basedir}/src/conf/spotbugs-exclude-filter.xml</excludeFilterFile>
  362:         <artifactId>maven-pmd-plugin</artifactId>
  476:             <artifactId>maven-surefire-plugin</artifactId>
```

</details>


### `glob`

**src/{test/java/org/apache/commons/lang3/StringUtils\*Test.java,conf/\*\*,site/\*\*/\*.xml,main/resources/\*\*}**

`"src/{test/java/org/apache/commons/lang3/StringUtils*Test.java,conf/**,site/**/*.xml,main/resources/**}"`

<details>
<summary>43 matches</summary>

```
[glob: 38 path(s) under ./src; grouped by directory]

./src/site/ (23 path(s))
  resources/checkstyle/checkstyle-suppressions.xml
  resources/checkstyle/checkstyle.xml
  site.xml
  xdoc/article2_4.xml
  xdoc/article2_5.xml
  xdoc/article3_0.xml
  xdoc/building.xml
  xdoc/developerguide.xml
  xdoc/download_lang.xml
  xdoc/index.xml
  xdoc/issue-tracking.xml
  xdoc/mail-lists.xml
  xdoc/proposal.xml
  xdoc/security.xml
  xdoc/upgradeto2_0.xml
  xdoc/upgradeto2_1.xml
  xdoc/upgradeto2_2.xml
  xdoc/upgradeto2_3.xml
  xdoc/upgradeto2_4.xml
  xdoc/upgradeto2_5.xml
  xdoc/upgradeto2_6.xml
  xdoc/upgradeto3_0.xml
  xdoc/userguide.xml

./src/test/ (11 path(s))
  java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java
  java/org/apache/commons/lang3/StringUtilsContainsTest.java
  java/org/apache/commons/lang3/StringUtilsEmptyBlankTest.java
  java/org/apache/commons/lang3/StringUtilsEqualsIndexOfTest.java
  java/org/apache/commons/lang3/StringUtilsIsMixedCaseTest.java
  java/org/apache/commons/lang3/StringUtilsIsTest.java
  java/org/apache/commons/lang3/StringUtilsStartsEndsWithTest.java
  java/org/apache/commons/lang3/StringUtilsSubstringTest.java
  java/org/apache/commons/lang3/StringUtilsTest.java
  java/org/apache/commons/lang3/StringUtilsTrimStripTest.java
  java/org/apache/commons/lang3/StringUtilsValueOfTest.java

./src/conf/ (4 path(s))
  checkstyle/import-control.xml
  pmd-exclude.properties
  pmd-ruleset.xml
  spotbugs-exclude-filter.xml

[extensions: .xml=26, .java=11, .properties=1]
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java (lines 17-60)`

<details>
<summary>37 lines</summary>

```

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
        assertNull(StringUtils.abbreviate(null, 10));
        assertEquals("", StringUtils.abbreviate("", 10));
        assertEquals("short", StringUtils.abbreviate("short", 10));
        assertEquals("Now is ...", StringUtils.abbreviate("Now is the time for all good men to come to the aid of their party.", 10));
```

</details>


### `grep`

**void test|@Test**

`"void test|@Test" (src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java)`

<details>
<summary>14 matches</summary>

```
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:55:    @Test
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:56:    void testAbbreviate_StringInt() {
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:73:    @Test
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:74:    void testAbbreviate_StringIntInt() {
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:106:    @Test
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:107:    void testAbbreviate_StringStringInt() {
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:127:    @Test
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:128:    void testAbbreviate_StringStringIntInt() {
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:163:    @Test
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:164:    void testAbbreviateMarkerWithEmptyString() {
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:169:    @Test
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:170:    void testAbbreviateMiddle() {
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:201:    @Test
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java:202:    void testEmoji() {
```

</details>


### `grep`

**abbreviate**

`"abbreviate" (src/test/java/org/apache/commons/lang3/StringUtilsTest.java)`

```
No matches found.
```


### `view`

**view the file at /workspace/pom.xml.**

`/workspace/pom.xml (lines 148-180)`

<details>
<summary>29 lines</summary>

```
    <commons.scmPubUrl>https://svn.apache.org/repos/infra/websites/production/commons/content/proper/commons-lang</commons.scmPubUrl>
    <commons.scmPubCheckoutDirectory>site-content</commons.scmPubCheckoutDirectory>
    <commons.encoding>utf-8</commons.encoding>

    <checkstyle.configdir>src/site/resources/checkstyle</checkstyle.configdir>

    <japicmp.skip>false</japicmp.skip>
    <!-- JMH Benchmark related properties, version, target compiler and name of the benchmarking uber jar. -->
    <jmh.version>1.37</jmh.version>
    <uberjar.name>benchmarks</uberjar.name>

    <!-- Commons Release Plugin -->
    <commons.bc.version>3.17.0</commons.bc.version>
    <commons.rc.version>RC2</commons.rc.version>
    <commons.release.isDistModule>true</commons.release.isDistModule>
    <commons.distSvnStagingUrl>scm:svn:https://dist.apache.org/repos/dist/dev/commons/lang</commons.distSvnStagingUrl>
    <!-- JaCoCo: Don't make code coverage worse than: -->
    <commons.jacoco.haltOnFailure>true</commons.jacoco.haltOnFailure>
    <commons.jacoco.classRatio>0.99</commons.jacoco.classRatio>
    <commons.jacoco.instructionRatio>0.96</commons.jacoco.instructionRatio>
    <commons.jacoco.methodRatio>0.96</commons.jacoco.methodRatio>
    <commons.jacoco.branchRatio>0.92</commons.jacoco.branchRatio>
    <commons.jacoco.lineRatio>0.96</commons.jacoco.lineRatio>
    <commons.jacoco.complexityRatio>0.91</commons.jacoco.complexityRatio>
    <commons.text.version>1.13.1</commons.text.version>
  </properties>

  <build>
   <defaultGoal>clean verify apache-rat:check checkstyle:check japicmp:cmp spotbugs:check pmd:check javadoc:javadoc</defaultGoal>
   <pluginManagement>
      <plugins>
        <plugin>
          <groupId>org.apache.maven.plugins</groupId>
```

</details>


### `view`

**view the file at /workspace/pom.xml.**

`/workspace/pom.xml (lines 240-296)`

<details>
<summary>57 lines</summary>

```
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
          <descriptors>
            <descriptor>src/assembly/bin.xml</descriptor>
            <descriptor>src/assembly/src.xml</descriptor>
          </descriptors>
          <tarLongFileMode>gnu</tarLongFileMode>
        </configuration>
      </plugin>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-jar-plugin</artifactId>
        <executions>
          <execution>
            <goals>
              <goal>test-jar</goal>
            </goals>
          </execution>
        </executions>
        <configuration>
          <archive combine.children="append">
            <manifestEntries>
              <Automatic-Module-Name>${commons.module.name}</Automatic-Module-Name>
            </manifestEntries>
          </archive>
        </configuration>
      </plugin>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-scm-publish-plugin</artifactId>
        <configuration>
          <ignorePathsToDelete>
            <ignorePathToDelete>javadocs</ignorePathToDelete>
          </ignorePathsToDelete>
        </configuration>
      </plugin>
```

</details>


### `grep`

**StringUtils|lang3**

`"StringUtils|lang3" (src/conf /workspace/src/site/resources/checkstyle)`

<details>
<summary>34 matches</summary>

```
[grep content: 31 matches across 3 file(s) under /workspace/src/conf; delimited groups]

pmd-exclude.properties (5 match(es)):
  17: org.apache.commons.lang3.ThreadUtils = AvoidThreadGroup
  20: # violation beginline="2900" endline="2900" begincolumn="13" endcolumn="21" rule="AvoidBranchingStatementAsLastInLoop" ruleset="Error Prone" package="org.apache.commons.lang3" class="StringUtils" method="indexOfAnyBut"
  21: org.apache.commons.lang3.StringUtils = AvoidBranchingStatementAsLastInLoop
  24: # Unnecessary use of fully qualified name 'org.apache.commons.lang3.function.FailableRunnable' due to existing same package import 'org.apache.commons.lang3.*'
  25: org.apache.commons.lang3.Functions = UnnecessaryFullyQualifiedName

spotbugs-exclude-filter.xml (25 match(es)):
  46:     <Class name="org.apache.commons.lang3.reflect.FieldUtils" />
  52:     <Class name="org.apache.commons.lang3.tuple.MutablePair" />
  58:     <Class name="org.apache.commons.lang3.tuple.MutableTriple" />
  64:   <Class name="org.apache.commons.lang3.ThreadUtils$ThreadIdPredicate" />
  69:     <Class name="org.apache.commons.lang3.ArrayUtils" />
  76:     <Class name="org.apache.commons.lang3.BooleanUtils" />
  84:     <Class name="org.apache.commons.lang3.BooleanUtils" />
  91:     <Class name="org.apache.commons.lang3.BooleanUtils" />
  101:     <Class name="org.apache.commons.lang3.text.ExtendedMessageFormat" />
  108:     <Class name="org.apache.commons.lang3.StringUtils" />
  117:     <Class name="org.apache.commons.lang3.Strings$CiStrings" />
  122:     <Class name="org.apache.commons.lang3.Strings$CsStrings" />
  129:     <Class name="org.apache.commons.lang3.math.NumberUtils" />
  136:     <Class name="org.apache.commons.lang3.time.DateUtils" />
  143:     <Class name="org.apache.commons.lang3.math.Fraction" />
  150:     <Class name="org.apache.commons.lang3.text.StrTokenizer" />
  158:     <Class name="org.apache.commons.lang3.math.NumberUtils"/>
  165:     <Class name="org.apache.commons.lang3.time.FastDateParser"/>
  176:     <Class name="org.apache.commons.lang3.time.FastDatePrinter"/>
  183:     <Class name="org.apache.commons.lang3.time.FastDatePrinter"/>
  192:     <Class name="org.apache.commons.lang3.time.FormatCache$MultipartKey" />
  197:     <Class name="org.apache.commons.lang3.time.FormatCache$MultipartKey" />
  204:     <Class name="org.apache.commons.lang3.compare.ObjectToStringComparator" />
  212:     <Class name="org.apache.commons.lang3.function.Objects" />
  218:     <Class name="org.apache.commons.lang3.event.EventListenerSupport" />

checkstyle/import-control.xml:21: <import-control pkg="org.apache.commons.lang3" strategyOnMismatch="allowed">
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 3416-3430)`

<details>
<summary>14 lines</summary>

```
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

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 3655-3660)`

<details>
<summary>5 lines</summary>

```
     * @since 3.0 Changed signature from isNotEmpty(String) to isNotEmpty(CharSequence)
     */
    public static boolean isNotEmpty(final CharSequence cs) {
        return !isEmpty(cs);
    }
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 8208-8240)`

<details>
<summary>28 lines</summary>

```
     * @return substring from start position to end position,
     *  {@code null} if null String input
     */
    public static String substring(final String str, int start, int end) {
        if (str == null) {
            return null;
        }

        // handle negatives
        if (end < 0) {
            end = str.length() + end; // remember end is negative
        }
        if (start < 0) {
            start = str.length() + start; // remember start is negative
        }

        // check length next
        if (end > str.length()) {
            end = str.length();
        }

        // if start is greater than end, return ""
        if (start > end) {
            return EMPTY;
        }

        if (start < 0) {
            start = 0;
        }
        if (end < 0) {
            end = 0;
        }
```

</details>


### `glob`

**src/main/java/org/apache/commons/lang3/Strings\*.java**

`"src/main/java/org/apache/commons/lang3/Strings*.java"`

```
./src/main/java/org/apache/commons/lang3/Strings.java
```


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


### Copilot

All `abbreviate` and `abbreviateMiddle` code is in `StringUtils.java`, and I made no edits. There is no `module-info.java`, and no japicmp, clirr or revapi config file outside `pom.xml`.

## Methods in `src/main/java/org/apache/commons/lang3/StringUtils.java`

Class-level constant, lines 143-146:
```java
/** This is a 3 character version of an ellipsis. There is a Unicode character for a HORIZONTAL ELLIPSIS, U+2026 … this isn't it. */
private static final String ELLIPSIS3 = "...";
```
It is used only at lines 237 and 276, in the two overloads that default the marker. Nothing else in `src/main` references it.

| Method | Javadoc + body lines | Signature |
|---|---|---|
| `abbreviate` | 198-238 (Javadoc 198-233, `@since 2.0`) | `public static String abbreviate(final String str, final int maxWidth)` |
| `abbreviate` | 240-277 (`@since 2.0`) | `public static String abbreviate(final String str, final int offset, final int maxWidth)` |
| `abbreviate` | 279-317 (`@since 3.6`) | `public static String abbreviate(final String str, final String abbrevMarker, final int maxWidth)` |
| `abbreviate` | 318-390 (Javadoc 318-354, body 355-390, `@since 3.6`) | `public static String abbreviate(final String str, final String abbrevMarker, int offset, final int maxWidth)` |
| `abbreviateMiddle` | 392-427 (`@since 2.5`) | `public static String abbreviateMiddle(final String str, final String middle, final int length)` |

The `abbreviate` start lines (198, 240, 279) come from the Javadoc openings I saw. I did not pin them to the exact line. The signature lines are 236, 275, 315, 355 and 420.

### Bodies
- `abbreviate(str, maxWidth)` returns `abbreviate(str, ELLIPSIS3, 0, maxWidth)`.
- `abbreviate(str, offset, maxWidth)` returns `abbreviate(str, ELLIPSIS3, offset, maxWidth)`.
- `abbreviate(str, abbrevMarker, maxWidth)` returns `abbreviate(str, abbrevMarker, 0, maxWidth)`.
- The 4-arg version (lines 355-390) is the core:
```java
if (isNotEmpty(str) && EMPTY.equals(abbrevMarker) && maxWidth > 0) {
    return substring(str, 0, maxWidth);
}
if (isAnyEmpty(str, abbrevMarker)) { return str; }
final int abbrevMarkerLength = abbrevMarker.length();
final int minAbbrevWidth = abbrevMarkerLength + 1;
final int minAbbrevWidthOffset = abbrevMarkerLength + abbrevMarkerLength + 1;
if (maxWidth < minAbbrevWidth) {
    throw new IllegalArgumentException(String.format("Minimum abbreviation width is %d", minAbbrevWidth));
}
final int strLen = str.length();
if (strLen <= maxWidth) { return str; }
if (offset > strLen) { offset = strLen; }
if (strLen - offset < maxWidth - abbrevMarkerLength) { offset = strLen - (maxWidth - abbrevMarkerLength); }
if (offset <= abbrevMarkerLength + 1) { return str.substring(0, maxWidth - abbrevMarkerLength) + abbrevMarker; }
if (maxWidth < minAbbrevWidthOffset) {
    throw new IllegalArgumentException(String.format("Minimum abbreviation width with offset is %d", minAbbrevWidthOffset));
}
if (offset + maxWidth - abbrevMarkerLength < strLen) {
    return abbrevMarker + abbreviate(str.substring(offset), abbrevMarker, maxWidth - abbrevMarkerLength);  // recursive, 3-arg overload (line 386)
}
return abbrevMarker + str.substring(strLen - (maxWidth - abbrevMarkerLength));
```
- `abbreviateMiddle` (lines 420-428):
```java
if (isAnyEmpty(str, middle) || length >= str.length() || length < middle.length() + 2) { return str; }
final int targetSting = length - middle.length();
final int startOffset = targetSting / 2 + targetSting % 2;
final int endOffset = str.length() - targetSting / 2;
return str.substring(0, startOffset) + middle + str.substring(endOffset);
```

### Documented contracts
- **`abbreviate(String, int)`**: abbreviates with `"..."`.
  - Returns `str` if its length is at most `maxWidth`.
  - Otherwise returns `substring(str,0,max-3)+"..."`.
  - Throws `IllegalArgumentException` if `maxWidth \< 4`.
  - Never returns more than `maxWidth` characters.
  - Returns `null` for null input.
  - Examples: `("abcdefg",6)="abc..."` and `("abcdefg",3)=IAE`.
- **`abbreviate(String, int, int)`**: same, with a left-edge `offset`.
  - The offset character appears somewhere in the result.
  - Negative or oversized offsets are tolerated.
  - Throws `IllegalArgumentException` if the width is too small.
  - `maxWidth` "must be at least 4".
- **`abbreviate(String, String, int)`**: same, with a custom marker.
  - A null marker returns `str`.
  - Throws `IllegalArgumentException` if `maxWidth \< abbrevMarker.length + 1`.
  - `("abcdefg","..",3)="a.."` and `("abcdefg","...",3)=IAE`.
- **`abbreviate(String, String, int, int)`**: marker plus offset.
  - The result never exceeds `maxWidth`.
  - Null `str` returns `null`.
  - Null or empty marker returns `str`.
  - The `@param maxWidth` text says "at least 4", but the code actually requires `marker.length+1`, or `2*marker.length+1` when an offset truncation applies.
- **`abbreviateMiddle`**: replaces the middle with `middle`. It only abbreviates when all of these hold:
  - Neither `str` nor `middle` is null or empty.
  - `length \< str.length()`.
  - `length > 0`.
  - `length` leaves room for `middle` plus the first and last characters. The code enforces this as `length >= middle.length()+2`.
  - Otherwise it returns `str` unchanged. Null `str` returns `null`.
  - The `length > 0` criterion is implied by the code, not checked on its own.

## Helpers used and their visibility

| Helper | Where | Visibility | Used by these methods | Other users |
|---|---|---|---|---|
| `ELLIPSIS3` | line 146 | `private static final` | 2 overloads | none |
| `EMPTY` | StringUtils | `public static final` | 4-arg `abbreviate` and `substring` | many |
| `isNotEmpty(CharSequence)` | 3657 | public, `!isEmpty(cs)` | 4-arg `abbreviate` | many |
| `isAnyEmpty(CharSequence...)` | 3419 | public (uses `ArrayUtils.isEmpty` and `isEmpty`) | 4-arg `abbreviate`, `abbreviateMiddle` | many |
| `substring(String,int,int)` | 8211 | public | 4-arg `abbreviate` (empty-marker branch) | many |
| `isEmpty(CharSequence)` | 3518 | public | indirect | many |

- Not used by these methods: `Validate`, `Math.*`, `isBlank`, and any `defaultString`-like helper.
- The only other call to `abbreviate` in `src/main` is `ClassUtils.java`. It has its own `getAbbreviatedName`, which is unrelated and does not call `StringUtils.abbreviate`.
- No private helper is used exclusively by these methods except `ELLIPSIS3`. Nothing else calls `ELLIPSIS3`.
- To move the logic into a new package-private class in `org.apache.commons.lang3`:
  - **No access change needed**: `isNotEmpty`, `isAnyEmpty`, `substring`, `isEmpty` and `EMPTY` are already public. They can be called as `StringUtils.xxx`.
  - **One constant to relocate**: `ELLIPSIS3` is private. Either move it to the new class (if only the two overloads use it), or relax it to package-private `static final` in `StringUtils`.
  - **Keep the public API**: the five public `abbreviate*` methods should stay as delegating wrappers. Recursion goes through the 3-arg overload, so the new class needs equivalent recursion.
- There is precedent for a package-private type in the package: `StringUtils.NULL` is documented "Package-private only." (line 156). `Strings.java` also exists, with the nested classes `Strings$CiStrings` and `Strings$CsStrings`.

## Existing tests
- `src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java` is the relevant test class. `StringUtilsTest.java` has no `abbreviate` references.
- Its tests:
  - `testAbbreviate_StringInt` (line 56)
  - `testAbbreviate_StringIntInt` (74)
  - `testAbbreviate_StringStringInt` (107)
  - `testAbbreviate_StringStringIntInt` (128)
  - `testAbbreviateMarkerWithEmptyString` (164, LANG-1463)
  - `testAbbreviateMiddle` (170)
  - `testEmoji` (202, LANG-1770)
- The helpers `assertAbbreviateWithAbbrevMarkerAndOffset` and `assertAbbreviateWithOffset` check that the result contains the offset character and is no longer than `maxWidth`.
- The class is package-private, uses JUnit 5, and uses `LangAssertions.assertIllegalArgumentException`.
- A new package-private class's test can live in the same package under `src/test/java/org/apache/commons/lang3/`.

## Build and config
- **Run the relevant tests:**
  - `mvn -q -Dtest=StringUtilsAbbreviateTest test` is the right command.
  - `-Dtest=StringUtilsTest` would not exercise `abbreviate`.
  - `-Dtest='StringUtils*Test'` runs all the StringUtils test classes.
  - The surefire config in `pom.xml` (~line 244) includes `**/*Test.java`.
  - I did not run Maven.
- **Default goal** (`pom.xml` line 176): `clean verify apache-rat:check checkstyle:check japicmp:cmp spotbugs:check pmd:check javadoc:javadoc`.
- **japicmp**: enabled via `<japicmp.skip>false</japicmp.skip>` (line 154). The baseline is `commons.bc.version` 3.17.0. A package-private class is not part of the public API, so it is unaffected. Changing public signatures would be flagged.
- **No `module-info.java`**: the project uses the manifest entry `Automatic-Module-Name = org.apache.commons.lang3` (`pom.xml` line 283).
- **`package-info.java`** exists at `src/main/java/org/apache/commons/lang3/package-info.java`, and nothing needs to change in it for a package-private class.
- **checkstyle**: config is in `src/site/resources/checkstyle/checkstyle.xml`, and `src/conf/checkstyle/import-control.xml` allows mismatches. Check both for the new file.
- **PMD**: `src/conf/pmd-ruleset.xml`, with `StringUtils` excluded for `AvoidBranchingStatementAsLastInLoop` in `pmd-exclude.properties`.
- **SpotBugs**: `src/conf/spotbugs-exclude-filter.xml`, which has a `StringUtils` entry at line 108.
- **Apache RAT**: a new file needs the Apache licence header.
- **JaCoCo** thresholds are enforced (class ratio 0.99, branch ratio 0.92), so a new class needs test coverage.


---

<sub>53s</sub>

### task (Completed)

### `grep`

**ELLIPSIS3|public static String abbreviate|abbreviateMiddle**

`"ELLIPSIS3|public static String abbreviate|abbreviateMiddle" (src/main)`

<details>
<summary>13 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:146:    private static final String ELLIPSIS3 = "...";
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:236:    public static String abbreviate(final String str, final int maxWidth) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:237:        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:275:    public static String abbreviate(final String str, final int offset, final int maxWidth) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:276:        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:315:    public static String abbreviate(final String str, final String abbrevMarker, final int maxWidth) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:355:    public static String abbreviate(final String str, final String abbrevMarker, int offset, final int maxWidth) {
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:407:     * StringUtils.abbreviateMiddle(null, null, 0)    = null
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:408:     * StringUtils.abbreviateMiddle("abc", null, 0)   = "abc"
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:409:     * StringUtils.abbreviateMiddle("abc", ".", 0)    = "abc"
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:410:     * StringUtils.abbreviateMiddle("abc", ".", 3)    = "abc"
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:411:     * StringUtils.abbreviateMiddle("abcdef", ".", 4) = "ab.f"
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:420:    public static String abbreviateMiddle(final String str, final String middle, final int length) {
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 1-40)`

<details>
<summary>37 lines</summary>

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
import java.util.regex.Pattern;
import java.util.stream.Collectors;

import org.apache.commons.lang3.function.Suppliers;
import org.apache.commons.lang3.stream.LangCollectors;
import org.apache.commons.lang3.stream.Streams;

/**
 * Operations on {@link String} that are
 * {@code null} safe.
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 140-450)`

<details>
<summary>295 lines</summary>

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


### `create`

**create a new file at /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java`

```
Created file /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java with 6303 characters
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

**cd /workspace \&\& mvn -o -q compile; echo compile=\$?; mvn -o -q -Dtest=StringUtilsAbbreviateTest test; echo test=\$?; mvn -o -q checkstyle:check; echo cs=\$?; mvn -o -q -DskipTests apache-rat:check; echo rat=\$?; git status --short; grep -rn ELLIPSIS3 src/main**

`$ cd /workspace && mvn -o -q compile; echo compile=$?; mvn -o -q -Dtest=StringUtilsAbbreviateTest test; echo test=$?; mvn -o -q checkstyle:check; echo cs=$?; mvn -o -q -DskipTests apache-rat:check; echo rat=$?; git status --short; grep -rn ELLIPSIS3 src/main`

<details>
<summary>41 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
compile=1
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
test=1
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
cs=1
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (default-cli) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
rat=1
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:27:    private static final String ELLIPSIS3 = "...";
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:39:        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:53:        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
<shellId: 0 completed with exit code 0>
```

</details>


### Copilot

RAT fails in the build itself. I'll check which files it is complaining about.

### `bash`

**cd /workspace \&\& grep -n "^ \*!\\?\\(\\?\\?\\)\\|Unapproved\\|UNAPPROVED" target/rat.txt | head -20; git stash -q -u; mvn -o -q compile; echo baseline\_compile=\$?; git stash pop -q; git status --short**

`$ cd /workspace && grep -n "^ *!\?\(\?\?\)\|Unapproved\|UNAPPROVED" target/rat.txt | head -20; git stash -q -u; mvn -o -q compile; echo baseline_compile=$?; git stash pop -q; git status --short`

<details>
<summary>31 lines</summary>

```
1:
2:*****************************************************
3:Summary
4:-------
5:Generated at: 2026-12-09T18:55:40Z
6:
7:Notes: 3
8:Binaries: 2
9:Archives: 0
10:Standards: 565
11:
12:Apache Licensed: 560
13:Generated Documents: 0
14:
15:JavaDocs are generated, thus a license header is optional.
16:Generated files do not require license headers.
17:
18:5 Unknown Licenses
19:
20:*****************************************************
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
baseline_compile=1
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
<shellId: 1 completed with exit code 0>
```

</details>


### `bash`

**cd /workspace \&\& sed -n 20,40p target/rat.txt; mvn -o -q -Drat.skip=true compile; echo compile=\$?; mvn -o -q -Drat.skip=true -Dtest=StringUtilsAbbreviateTest test; echo test=\$?**

`$ cd /workspace && sed -n 20,40p target/rat.txt; mvn -o -q -Drat.skip=true compile; echo compile=$?; mvn -o -q -Drat.skip=true -Dtest=StringUtilsAbbreviateTest test; echo test=$?`

<details>
<summary>20 lines</summary>

```
*****************************************************

Files with unapproved licenses:

  .github/agents/tester.agent.md
  .github/agents/reviewer.agent.md
  .github/agents/implementer.agent.md
  .github/agents/explorer.agent.md
  .github/agents/orchestrator.agent.md

*****************************************************

*****************************************************
  Files with Apache License headers will be marked AL
  Binary files (which do not require any license headers) will be marked B
  Compressed archives will be marked A
  Notices, licenses etc. will be marked N
  AL    CODE_OF_CONDUCT.md
  N     RELEASE-NOTES.txt
  AL    pom.xml
  AL    README.md
compile=0
test=0
<shellId: 2 completed with exit code 0>
```

</details>


### Copilot

The refactor is in and compiles. `StringUtilsAbbreviateTest` passes, but only with RAT skipped (`-Drat.skip=true`). Checkstyle couldn't run.

**Changes**
- **New `StringAbbreviator.java`:** a package-private `final class` with a private constructor and the same ASF license header as `StringUtils`.
  - It holds the private `ELLIPSIS3` constant and package-private static `abbreviate(String,int)`, `abbreviate(String,int,int)`, `abbreviate(String,String,int)`, `abbreviate(String,String,int,int)` and `abbreviateMiddle(String,String,int)`.
  - The logic and both exception messages are copied exactly, and the 4-arg version still recurses into the 3-arg version inside the new class.
  - `StringUtils.isNotEmpty`, `isAnyEmpty`, `substring` and `EMPTY` are called with the `StringUtils.` prefix.
  - I added short Javadoc with `@see` links back to the `StringUtils` methods, which the brief didn't ask for.
- **`StringUtils.java`:** the five public methods keep their signatures, Javadoc and `@since` tags. Each body is now a single `return StringAbbreviator.xxx(...);` line. `ELLIPSIS3` is removed, and a grep of `src/main` shows it is now only used in `StringAbbreviator`.
- Tests and the public API are untouched.

**Verification**
- `mvn -o -q compile` and `mvn -o -q -Dtest=StringUtilsAbbreviateTest test` both fail by default because the RAT check fails. It reports unapproved licenses in five files under `.github/agents/*.agent.md`. The same failure happens on a clean stash of the original tree, so it predates my change. With `-Drat.skip=true`, compile and the test both exit 0.
- `mvn -o -q -DskipTests apache-rat:check` fails for the same five `.github/agents` files. `StringAbbreviator.java` is not flagged.
- `mvn checkstyle:check` could not run, because the checkstyle 10.25.0 jar isn't in the offline Maven cache.

**Ambiguities**
- In the public 4-arg `StringUtils.abbreviate`, the `offset` parameter is still non-final, as in the original signature. It is now unreassigned in that body.


---

<sub>2m 32s</sub>

### task (Completed)

### `bash`

**Show status, diff and new file**

`$ cd /workspace && git status --short && git --no-pager diff && cat src/main/java/org/apache/commons/lang3/StringAbbreviator.java`

<details>
<summary>227 lines</summary>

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
 * Abbreviation operations on {@link String} that are {@code null} safe, used by {@link StringUtils}.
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
     * Abbreviates a String using ellipses with a "left edge" offset.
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
     * Abbreviates a String using a given replacement marker with a "left edge" offset.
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

    private StringAbbreviator() {
        // no instances
    }
}
<shellId: 3 completed with exit code 0>
```

</details>


### `bash`

**Check ELLIPSIS3 usage and compile**

`$ cd /workspace && grep -n "ELLIPSIS3" -r src | head; grep -n "String EMPTY" src/main/java/org/apache/commons/lang3/StringUtils.java; (mvn -o -q compile -Drat.skip -Dcheckstyle.skip -Dspotbugs.skip -Dpmd.skip -Djapicmp.skip 2>&1 | tail -15); git status --short`

<details>
<summary>7 lines</summary>

```
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:27:    private static final String ELLIPSIS3 = "...";
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:39:        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:53:        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
154:    public static final String EMPTY = "";
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
<shellId: 4 completed with exit code 0>
```

</details>


### `bash`

**Find abbreviate tests**

`$ cd /workspace && grep -rn "StringUtilsAbbreviate\|abbreviat" src/test -il | head`

```
src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java
src/test/java/org/apache/commons/lang3/ClassUtilsTest.java
<shellId: 5 completed with exit code 0>
```


### `bash`

**Run abbreviate tests**

`$ cd /workspace && mvn -o -q test -Dtest=StringUtilsAbbreviateTest,StringUtilsTest -Drat.skip -Dcheckstyle.skip -Dspotbugs.skip -Dpmd.skip -Djapicmp.skip -Djacoco.skip 2>&1 | tail -20; git status --short`

```
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
<shellId: 6 completed with exit code 0>
```


### Copilot

I found no problems. The refactoring is behaviour-preserving, and the review turned up nothing at any severity.

**Equivalence**
- The bodies of the 4-argument `abbreviate` and of `abbreviateMiddle` are the same as at HEAD, apart from qualifying calls with `StringUtils.`.
- The qualified calls are `isNotEmpty`, `EMPTY`, `substring` and `isAnyEmpty`, and each is accessible from package scope. `EMPTY` is public.
- In the recursive call, HEAD called `StringUtils.abbreviate(String, String, int)`. The new code calls `StringAbbreviator.abbreviate(String, String, int)`, which goes to `abbreviate(str, marker, 0, w)`. That is the same path, with the same results and exceptions.
- The 2-argument and 3-argument `abbreviate(String, int)` / `abbreviate(String, int, int)` overloads pass `ELLIPSIS3` (`"..."`) exactly as before.

**Class shape**
- `StringAbbreviator` is `final` and package-private.
- It has a private constructor, so it can't be instantiated.
- It has no unused imports, and the Apache licence header is present.

**StringUtils**
- The only changes are the five method bodies, each now a one-line `return StringAbbreviator.xxx(...)`, and the removal of `ELLIPSIS3`.
- `ELLIPSIS3` is no longer referenced anywhere in `StringUtils`; it now lives in `StringAbbreviator`. It was private, so the public API is unaffected.
- Signatures are unchanged, the diff has no Javadoc hunks, and no imports changed.

**Repository state**
- `git status` shows only the modified `StringUtils.java` and the untracked `StringAbbreviator.java`. No tests were touched.
- `mvn -o compile` succeeds.
- `StringUtilsAbbreviateTest` and `StringUtilsTest` pass.

**Nit, no change needed**
- The Javadoc in `StringAbbreviator` is a condensed copy of the public docs, with `@see StringUtils#...` pointers. That's acceptable for a package-private class.


---

<sub>2m 56s</sub>

### Copilot

I moved the abbreviation logic out of `StringUtils` into a new `StringAbbreviator`, and the existing abbreviation tests pass. Checkstyle could not run, because its jar isn't in the offline Maven cache.

- **New class:** `StringAbbreviator` is `final`, package-private and has a private constructor. It holds all four `abbreviate` overloads and `abbreviateMiddle`, with the logic and exception messages copied unchanged. The `ELLIPSIS3` constant moved there too, since nothing else used it.
- **`StringUtils`:** the five public methods keep their signatures and Javadoc. Each body is now a one-line `return StringAbbreviator.xxx(...);`.
- **Tests:** no existing tests were touched.

**Verification:**
- `StringUtilsAbbreviateTest` passes. `StringUtilsTest` also passed in the reviewer's run.
- The reviewer compared the new code against the original and found it identical in behaviour.
- The default Maven build fails the RAT licence check on five `.github/agents/*.agent.md` files. It fails the same way on the untouched tree, so I ran the tests with `-Drat.skip=true`. `StringAbbreviator.java` is not flagged by RAT.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
