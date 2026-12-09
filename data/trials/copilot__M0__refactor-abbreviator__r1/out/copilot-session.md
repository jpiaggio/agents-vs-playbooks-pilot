# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `0ea00dcb-a78c-4a68-83b9-59e3631c564a`  
> - **Started:** 12/9/2026, 6:50:46 PM  
> - **Duration:** 2m 56s  
> - **Exported:** 12/9/2026, 6:53:43 PM  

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

<sub>5s</sub>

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

**abbreviate\\(|abbreviateMiddle\\(|ELLIPSIS**

`"abbreviate\(|abbreviateMiddle\(|ELLIPSIS" in !**/StringUtils.java (src)`

<details>
<summary>22 matches</summary>

```
/workspace/src/site/xdoc/upgradeto3_0.xml
/workspace/src/changes/changes.xml
/workspace/src/site/xdoc/upgradeto2_0.xml
/workspace/src/site/xdoc/article2_5.xml
/workspace/src/site/xdoc/article2_4.xml
/workspace/src/site/xdoc/upgradeto2_5.xml
/workspace/src/site/resources/release-notes/RELEASE-NOTES-2.0.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.8.1.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-2.5.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.2.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.0.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.5.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.4.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.6.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.7.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.2.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.3.1.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.9.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.8.txt
/workspace/src/site/resources/release-notes/RELEASE-NOTES-3.2.1.txt
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java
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

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 135-240)`

<details>
<summary>94 lines</summary>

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
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 270-445)`

<details>
<summary>172 lines</summary>

```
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
```

</details>


### `grep`

**public static (boolean (isNotEmpty|isAnyEmpty|isEmpty)|String substring)\\(|public StringUtils\\(|@Deprecated**

`"public static (boolean (isNotEmpty|isAnyEmpty|isEmpty)|String substring)\(|public StringUtils\(|@Deprecated" (src/main/java/org/apache/commons/lang3/StringUtils.java)`

<details>
<summary>62 matches</summary>

```
[grep content: 60 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

StringUtils.java (60 match(es)):
  465:     @Deprecated
  503:     @Deprecated
  728:     @Deprecated
  806:     @Deprecated
  896:     @Deprecated
  976:     @Deprecated
  1115:     @Deprecated
  1147:     @Deprecated
  1177:     @Deprecated
  1586:     @Deprecated
  1693:     @Deprecated
  1720:     @Deprecated
  1749:     @Deprecated
  1777:     @Deprecated
  1802:     @Deprecated
  1827:     @Deprecated
  1854:     @Deprecated
  2077:     @Deprecated
  2230:     @Deprecated
  2283:     @Deprecated
  2374:     @Deprecated
  2534:     @Deprecated
  2573:     @Deprecated
  3044:     @Deprecated
  3082:     @Deprecated
  3419:     public static boolean isAnyEmpty(final CharSequence... css) {
  3518:     public static boolean isEmpty(final CharSequence cs) {
  3657:     public static boolean isNotEmpty(final CharSequence cs) {
  4743:     @Deprecated
  4784:     @Deprecated
  4949:     @Deprecated
  4987:     @Deprecated
  5594:     @Deprecated
  5633:     @Deprecated
  5695:     @Deprecated
  5744:     @Deprecated
  5774:     @Deprecated
  5806:     @Deprecated
  5854:     @Deprecated
  5891:     @Deprecated
  5926:     @Deprecated
  5986:     @Deprecated
  6017:     @Deprecated
  6160:     @Deprecated
  6194:     @Deprecated
  6248:     @Deprecated
  6643:     @Deprecated
  6673:     @Deprecated
  6708:     @Deprecated
  6737:     @Deprecated
  6768:     @Deprecated
  6813:     @Deprecated
  7776:     @Deprecated
  7804:     @Deprecated
  7832:     @Deprecated
  8156:     public static String substring(final String str, int start) {
  8211:     public static String substring(final String str, int start, int end) {
  8765:     @Deprecated
  9310:     @Deprecated
  9311:     public StringUtils() {
```

</details>


### `grep`

**abbreviate|ELLIPSIS3|getDeclared**

`"abbreviate|ELLIPSIS3|getDeclared" in *StringUtils*.java (src/test)`

<details>
<summary>43 matches</summary>

```
[grep content: 41 matches across 2 file(s) under /workspace/src/test/java/org/apache/commons/lang3; delimited groups]

StringUtilsAbbreviateTest.java (40 match(es)):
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
  79:                 "StringUtils.abbreviate expecting IllegalArgumentException");
  80:         assertIllegalArgumentException(() -> StringUtils.abbreviate("abcdefghij", 5, 6),
  81:                 "StringUtils.abbreviate expecting IllegalArgumentException");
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

StringUtilsTest.java:413:         final Constructor<?>[] cons = StringUtils.class.getDeclaredConstructors();
```

</details>


### `grep`

**StringUtils\\.abbreviate**

`"StringUtils\.abbreviate" in !StringUtils.java (src/main/java)`

```
No matches found.
```


### `glob`

**\*\*/\*{checkstyle,pmd,japicmp,spotbugs,revapi,module-info,bnd}\***

`"**/*{checkstyle,pmd,japicmp,spotbugs,revapi,module-info,bnd}*"`

```
/workspace/src/conf/pmd-exclude.properties
/workspace/src/conf/spotbugs-exclude-filter.xml
/workspace/src/conf/pmd-ruleset.xml
/workspace/src/site/resources/checkstyle/checkstyle.xml
/workspace/src/site/resources/checkstyle/checkstyle-suppressions.xml
```


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 9295-9320)`

<details>
<summary>19 lines</summary>

```
            builder.append(wrapWith);
        }
        return builder.toString();
    }

    /**
     * {@link StringUtils} instances should NOT be constructed in
     * standard programming. Instead, the class should be used as
     * {@code StringUtils.trim(" foo ");}.
     *
     * <p>This constructor is public to permit tools that require a JavaBean
     * instance to operate.</p>
     *
     * @deprecated TODO Make private in 4.0.
     */
    @Deprecated
    public StringUtils() {
        // empty
    }

}
```

</details>


### `grep`

**getDeclaredConstructors**

`"getDeclaredConstructors" (src/test/java/org/apache/commons/lang3/StringUtilsTest.java)`

<details>
<summary>9 matches</summary>

```
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java:413:        final Constructor<?>[] cons = StringUtils.class.getDeclaredConstructors();
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-414-        assertEquals(1, cons.length);
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-415-        assertTrue(Modifier.isPublic(cons[0].getModifiers()));
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-416-        assertTrue(Modifier.isPublic(StringUtils.class.getModifiers()));
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-417-        assertFalse(Modifier.isFinal(StringUtils.class.getModifiers()));
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-418-    }
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-419-
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-420-    @Test
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-421-    void testDefault_String() {
```

</details>


### `grep`

**abbreviateMiddle|void test|import**

`"abbreviateMiddle|void test|import" (src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java)`

<details>
<summary>30 matches</summary>

```
[grep content: 28 matches across 1 file(s) under /workspace/src/test/java/org/apache/commons/lang3; delimited groups]

StringUtilsAbbreviateTest.java (28 match(es)):
  20: import static org.apache.commons.lang3.LangAssertions.assertIllegalArgumentException;
  21: import static org.junit.jupiter.api.Assertions.assertEquals;
  22: import static org.junit.jupiter.api.Assertions.assertNotNull;
  23: import static org.junit.jupiter.api.Assertions.assertNull;
  24: import static org.junit.jupiter.api.Assertions.assertTrue;
  26: import org.junit.jupiter.api.Test;
  56:     void testAbbreviate_StringInt() {
  74:     void testAbbreviate_StringIntInt() {
  107:     void testAbbreviate_StringStringInt() {
  128:     void testAbbreviate_StringStringIntInt() {
  164:     void testAbbreviateMarkerWithEmptyString() {
  170:     void testAbbreviateMiddle() {
  172:         assertNull(StringUtils.abbreviateMiddle(null, null, 0));
  173:         assertEquals("abc", StringUtils.abbreviateMiddle("abc", null, 0));
  174:         assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", 0));
  175:         assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", 3));
  176:         assertEquals("ab.f", StringUtils.abbreviateMiddle("abcdef", ".", 4));
  178:         assertEquals("A very long text with un...f the text is complete.", StringUtils.abbreviateMiddle(
  179:                 "A very long text with unimportant stuff in the middle but interesting start and " + "end to see if the text is complete.", "...", 50));
  182:         assertEquals("Start text->Close text", StringUtils.abbreviateMiddle(longText, "->", 22));
  184:         assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", -1));
  187:         assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", 1));
  188:         assertEquals("abc", StringUtils.abbreviateMiddle("abc", ".", 2));
  190:         assertEquals("a", StringUtils.abbreviateMiddle("a", ".", 1));
  192:         assertEquals("a.d", StringUtils.abbreviateMiddle("abcd", ".", 3));
  194:         assertEquals("a..f", StringUtils.abbreviateMiddle("abcdef", "..", 4));
  195:         assertEquals("ab.ef", StringUtils.abbreviateMiddle("abcdef", ".", 5));
  202:     void testEmoji() {
```

</details>


### `grep`

**StringUtils|HideUtilityClassConstructor|UseUtilityClass|ClassWithOnlyPrivateConstructors|japicmp|Automatic-Module|Export-Package|\<module**

`"StringUtils|HideUtilityClassConstructor|UseUtilityClass|ClassWithOnlyPrivateConstructors|japicmp|Automatic-Module|Export-Package|<module" (src/conf /workspace/src/site/resources/checkstyle /workspace/pom.xml)`

<details>
<summary>54 matches</summary>

```
[grep content: 50 matches across 4 file(s) under /workspace; delimited groups]

pom.xml (3 match(es)):
  154:     <japicmp.skip>false</japicmp.skip>
  176:    <defaultGoal>clean verify apache-rat:check checkstyle:check japicmp:cmp spotbugs:check pmd:check javadoc:javadoc</defaultGoal>
  283:               <Automatic-Module-Name>${commons.module.name}</Automatic-Module-Name>

src/site/resources/checkstyle/checkstyle.xml (44 match(es)):
  22: <module name="Checker">
  24:   <module name="FileTabCharacter">
  27:   <module name="JavadocPackage"/>
  28:   <module name="RegexpSingleline">
  34:   <module name="RegexpSingleline">
  39:   <module name="SuppressionFilter">
  42:   <module name="TreeWalker">
  43:     <module name="ArrayTypeStyle"/>
  44:     <module name="AvoidStarImport"/>
  45:     <module name="CovariantEquals" />
  46:     <module name="ExplicitInitializationCheck" />
  47:     <module name="DefaultComesLast" />
  48:     <module name="EmptyBlock">
  51:     <module name="EqualsHashCode" />
  52:     <module name="ExplicitInitialization" />
  53:     <module name="FallThrough" />
  54:     <module name="FinalLocalVariable" />
  55:     <module name="GenericWhitespace"/>
  56:     <module name="IllegalImport"/>
  57:     <module name="IllegalInstantiation" />
  58:     <module name="ImportOrder">
  64:     <module name="JavadocMethod">
  67:     <module name="LeftCurly"/>
  68:     <module name="MissingOverride"/>
  69:     <module name="ModifierOrder"/>
  70:     <module name="MultipleVariableDeclarations" />
  71:     <module name="NeedBraces"/>
  72:     <module name="NoWhitespaceBefore"/>
  73:     <module name="ParenPad"/>
  74:     <module name="RedundantImport"/>
  75:     <module name="RedundantModifier"/>
  76:     <module name="RightCurly"/>
  77:     <module name="SimplifyBooleanExpression" />
  78:     <module name="SimplifyBooleanReturn" />
  79:     <module name="StringLiteralEquality" />
  80:     <!-- <module name="SuperClone" /> -->
  81:     <module name="SuperFinalize" />
  82:     <module name="TypecastParenPad" />
  83:     <module name="UnnecessaryParentheses" />
  84:     <module name="UnusedImports"/>
  85:     <module name="UpperEll" />
  86:     <module name="WhitespaceAfter"/>
  87:     <module name="WhitespaceAround"/>
  88:     <module name="ImportControl">

src/conf/pmd-exclude.properties (2 match(es)):
  20: # violation beginline="2900" endline="2900" begincolumn="13" endcolumn="21" rule="AvoidBranchingStatementAsLastInLoop" ruleset="Error Prone" package="org.apache.commons.lang3" class="StringUtils" method="indexOfAnyBut"
  21: org.apache.commons.lang3.StringUtils = AvoidBranchingStatementAsLastInLoop

src/conf/spotbugs-exclude-filter.xml:108:     <Class name="org.apache.commons.lang3.StringUtils" />
```

</details>


### `grep`

**^\\s+(private|public|protected)?\\s\*(Strings|ArrayUtils|Validate|ObjectUtils|Streams|Suppliers|CharSequenceUtils|SystemProperties|Functions|ClassUtils)\\(\\) \\{**

`"^\s+(private|public|protected)?\s*(Strings|ArrayUtils|Validate|ObjectUtils|Streams|Suppliers|CharSequenceUtils|SystemProperties|Functions|ClassUtils)\(\) \{" (src/main/java/org/apache/commons/lang3)`

<details>
<summary>56 matches</summary>

```
[grep content: 11 matches across 11 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

Functions.java (1 match(es)):
  659-     /**
  660-      * Constructs a new instance.
  661-      */
  662:     public Functions() {

ArrayUtils.java (1 match(es)):
  9573-      * @deprecated TODO Make private in 4.0.
  9574-      */
  9575-     @Deprecated
  9576:     public ArrayUtils() {

Streams.java (1 match(es)):
  552-     /**
  553-      * Constructs a new instance.
  554-      */
  555:     public Streams() {

ClassUtils.java (1 match(es)):
  1629-      * @deprecated TODO Make private in 4.0.
  1630-      */
  1631-     @Deprecated
  1632:     public ClassUtils() {

stream/Streams.java (1 match(es)):
  848-      * @deprecated Will be private in 4.0.0.
  849-      */
  850-     @Deprecated
  851:     public Streams() {

function/Functions.java (1 match(es)):
  52-         return function;
  53-     }
  54- 
  55:     private Functions() {

function/Suppliers.java (1 match(es)):
  67-      * @deprecated TODO Make private in 4.0.
  68-      */
  69-     @Deprecated
  70:     public Suppliers() {

Validate.java (1 match(es)):
  1276-     /**
  1277-      * Constructs a new instance. This class should not normally be instantiated.
  1278-      */
  1279:     public Validate() {

ObjectUtils.java (1 match(es)):
  1411-      * @deprecated TODO Make private in 4.0.
  1412-      */
  1413-     @Deprecated
  1414:     public ObjectUtils() {

CharSequenceUtils.java (1 match(es)):
  391-      * @deprecated TODO Make private in 4.0.
  392-      */
  393-     @Deprecated
  394:     public CharSequenceUtils() {

SystemProperties.java (1 match(es)):
  4099-      * @deprecated TODO Make private in 4.0.
  4100-      */
  4101-     @Deprecated
  4102:     public SystemProperties() {
```

</details>


### `view`

**view the file at /workspace/src/conf/spotbugs-exclude-filter.xml.**

`/workspace/src/conf/spotbugs-exclude-filter.xml (lines 100-116)`

<details>
<summary>16 lines</summary>

```
  <Match>
    <Class name="org.apache.commons.lang3.text.ExtendedMessageFormat" />
    <Method name="applyPattern" />
    <Bug pattern="UR_UNINIT_READ_CALLED_FROM_SUPER_CONSTRUCTOR" />
  </Match>

  <!-- Reason: Optimization to use == -->
  <Match>
    <Class name="org.apache.commons.lang3.StringUtils" />
    <Or>
      <Method name="indexOfDifference"/>
      <Method name="compare" params="java.lang.String,java.lang.String,boolean"/>
      <Method name="compareIgnoreCase" params="java.lang.String,java.lang.String,boolean"/>
    </Or>
    <Bug pattern="ES_COMPARING_PARAMETER_STRING_WITH_EQ" />
  </Match>
  <Match>
```

</details>


### Copilot

## Report: `abbreviate*` in `StringUtils.java`

File: `/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`. All five methods are `public static`. Javadoc starts a few lines above each line number given.

### Methods (signature, line, contract)

| Line | Signature | `@since` | Behaviour |
|---|---|---|---|
| 236–238 | `abbreviate(final String str, final int maxWidth)` | 2.0 | Delegates to `abbreviate(str, ELLIPSIS3, 0, maxWidth)`. |
| 275–277 | `abbreviate(final String str, final int offset, final int maxWidth)` | 2.0 | Delegates to `abbreviate(str, ELLIPSIS3, offset, maxWidth)`. |
| 315–317 | `abbreviate(final String str, final String abbrevMarker, final int maxWidth)` | 3.6 | Delegates to `abbreviate(str, abbrevMarker, 0, maxWidth)`. |
| 355–390 | `abbreviate(final String str, final String abbrevMarker, int offset, final int maxWidth)` | 3.6 | Main implementation. `offset` is non-final because it is reassigned. |
| 420–428 | `abbreviateMiddle(final String str, final String middle, final int length)` | 2.5 | Standalone. It doesn't call any `abbreviate` overload. |

**Javadoc contract**
- Result is never longer than `maxWidth`.
- `null` input returns `null`.
- A `null` or empty marker returns `str` unchanged (documented as `abbreviate("abcdefg", null, *) = "abcdefg"`).
- `maxWidth` below `markerLen+1` throws `IllegalArgumentException`. For the 2-arg and 3-arg `int` overloads, that means below 4.
- `abbreviateMiddle` returns `str` unchanged unless all of these hold:
  - `str` and `middle` are non-empty.
  - `length \< str.length()`.
  - `length >= middle.length() + 2`.
- Otherwise it returns `first + middle + last`.

**Main implementation, 355–390**
1. `isNotEmpty(str) && EMPTY.equals(abbrevMarker) && maxWidth > 0` returns `substring(str, 0, maxWidth)`. This branch handles an empty marker.
2. `isAnyEmpty(str, abbrevMarker)` returns `str`.
3. `maxWidth < markerLen+1` throws `IllegalArgumentException("Minimum abbreviation width is %d")`.
4. `strLen <= maxWidth` returns `str`.
5. `offset` is clamped to `strLen`, then adjusted by `strLen - (maxWidth - markerLen)` when too close to the end.
6. `offset <= markerLen+1` returns `str.substring(0, maxWidth-markerLen) + marker`.
7. `maxWidth < 2*markerLen+1` throws `IllegalArgumentException("Minimum abbreviation width with offset is %d")`.
8. If `offset + maxWidth - markerLen < strLen`, it recurses with the 3-arg overload (line 386): `marker + abbreviate(str.substring(offset), marker, maxWidth - markerLen)`.
9. Otherwise it returns `marker + str.substring(strLen - (maxWidth - markerLen))`.

`abbreviateMiddle` (420–428) uses `isAnyEmpty(str, middle)` and plain `String.substring`. The local variable `targetSting` is misspelled in the source.

### Helpers and constants

- **`ELLIPSIS3`**
  - Declared at line 146: `private static final String ELLIPSIS3 = "...";`
  - The Javadoc is at 143–145.
  - It is used only at lines 237 and 276, in the two overloads that default the marker.
  - Nothing else in `src/main` or `src/test` references it.
- **`EMPTY`**
  - Line 156, `public static final String EMPTY = ""`.
  - Used at line 356.
- **`isNotEmpty(CharSequence)`**
  - Line 3657, public static.
  - Used at line 356.
- **`isAnyEmpty(CharSequence...)`**
  - Line 3419, public static.
  - Used at lines 359 and 421.
- **`substring(String, int, int)`**
  - Line 8211, public static, null-safe, with negative-index handling.
  - Used at line 357.
  - A 2-arg version exists at 8156.
- **Not used:** `defaultString`, `isEmpty`, `repeat`. None of the `abbreviate` methods call them.
- **Private helpers:** there are none beyond `ELLIPSIS3`. Every other helper is a public `StringUtils` method shared with the rest of the class.

### Imports

- No new imports are needed. `String.format` is `java.lang` and the other helpers are in the same class.
- Existing imports are at lines 19–34.
- Checkstyle enforces `UnusedImports`, `AvoidStarImport`, `RedundantImport` and `ImportOrder`.

### Other usages in the repo

- **`src/main`:** no other class calls `StringUtils.abbreviate*`.
- **Docs only:** `src/site/xdoc/*` and `src/site/resources/release-notes/*` mention `abbreviate`, and so does `src/changes/changes.xml`.
- **Tests:**
  - `src/test/java/org/apache/commons/lang3/StringUtilsAbbreviateTest.java` is the dedicated test class and uses JUnit 5.
    - `testAbbreviate_StringInt` (line 56)
    - `testAbbreviate_StringIntInt` (74)
    - `testAbbreviate_StringStringInt` (107)
    - `testAbbreviate_StringStringIntInt` (128)
    - `testAbbreviateMarkerWithEmptyString` (164)
    - `testAbbreviateMiddle` (170)
    - `testEmoji` (202)
    - The private helpers at lines 34–52 call the 4-arg and 3-arg `(String,int,int)` overloads.
  - No test uses reflection on `abbreviate` or `ELLIPSIS3`.
  - The only reflection test on `StringUtils` is `StringUtilsTest.java:413` (`getDeclaredConstructors`). It asserts:
    - There is exactly 1 constructor.
    - The constructor is public.
    - The class is public.
    - The class is not final.

### Build and config

- **Checkstyle** (`src/site/resources/checkstyle/checkstyle.xml`):
  - Relevant rules include `FinalLocalVariable`, `NeedBraces`, `WhitespaceAround`, `RedundantModifier` and `UnnecessaryParentheses`.
  - There is no `HideUtilityClassConstructor` rule, so nothing blocks a public constructor.
  - `ImportControl` is enabled.
- **PMD:** `src/conf/pmd-ruleset.xml` and `src/conf/pmd-exclude.properties`. The only `StringUtils` exclusion is `AvoidBranchingStatementAsLastInLoop` for `indexOfAnyBut`. Nothing relates to `abbreviate`.
- **SpotBugs:** `src/conf/spotbugs-exclude-filter.xml:108` excludes `ES_COMPARING_PARAMETER_STRING_WITH_EQ` for `indexOfDifference` and `compare*`. Nothing relates to `abbreviate`.
- **japicmp:** `pom.xml:154` has `japicmp.skip=false`, and the default goal runs `japicmp:cmp`. Changing the signature of any public `abbreviate*` overload would be flagged as binary-incompatible. Adding methods or a new package-private class is fine. Making `ELLIPSIS3` non-private would add an API surface.
- **OSGi / JPMS:**
  - There is no `module-info`.
  - `pom.xml:283` sets `Automatic-Module-Name` only.
  - There are no `bnd` files in the repo.

### Convention for non-instantiable utility classes

- `StringUtils` has a deprecated public constructor (lines 9301–9312):
  ```java
  @deprecated TODO Make private in 4.0.
  @Deprecated public StringUtils() { // empty }
  ```
  - The Javadoc says "This constructor is public to permit tools that require a JavaBean instance to operate."
  - The class is public and non-final.
- The same pattern appears in `ArrayUtils:9576`, `ClassUtils:1632`, `ObjectUtils:1414`, `CharSequenceUtils:394`, `SystemProperties:4102` and `function/Suppliers:70`.
- Other classes have a public constructor with no deprecation: `Validate:1279`, `Functions:662` and `Streams:555`.
- `stream/Streams:851` has a deprecated public constructor with the note "Will be private in 4.0.0".
- `function/Functions:55` has a private constructor.
- New, non-legacy utility classes should therefore follow the `function/Functions` style: a private constructor with the class not extended.


---

<sub>46s</sub>

### task (Completed)

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 225-440)`

<details>
<summary>211 lines</summary>

```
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

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 1-20)`

<details>
<summary>19 lines</summary>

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
```

</details>


### `create`

**create a new file at /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java`

```
Created file /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java with 5894 characters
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

**cd /workspace \&\& mvn -o -q compile 2>\&1 | tail -20; echo COMPILE=\$?; mvn -o -q test -Dtest='StringUtils\*Test' 2>\&1 | tail -40**

`$ cd /workspace && mvn -o -q compile 2>&1 | tail -20; echo COMPILE=$?; mvn -o -q test -Dtest='StringUtils*Test' 2>&1 | tail -40`

<details>
<summary>16 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
COMPILE=0
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
<shellId: 0 completed with exit code 0>
```

</details>


### `bash`

**cd /workspace \&\& git --no-pager diff --stat; git status --short**

`$ cd /workspace && git --no-pager diff --stat; git status --short`

```
 .../java/org/apache/commons/lang3/StringUtils.java | 53 ++--------------------
 1 file changed, 5 insertions(+), 48 deletions(-)
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
<shellId: 1 completed with exit code 0>
```


### Copilot

Rat fails; check whether it's from my file.

### `bash`

**cd /workspace \&\& grep -n "^ \*!\\|Unapproved\\|UNAPPROVED" target/rat.txt | head;**

`$ cd /workspace && grep -n "^ *!\|Unapproved\|UNAPPROVED" target/rat.txt | head; `

<details>
<summary>6 lines</summary>

```
49: !????? .github/agents/tester.agent.md
50: !????? .github/agents/reviewer.agent.md
51: !????? .github/agents/implementer.agent.md
52: !????? .github/agents/explorer.agent.md
53: !????? .github/agents/orchestrator.agent.md
<shellId: 2 completed with exit code 0>
```

</details>


### Copilot

Rat failures are pre-existing (unrelated `.github/agents` files); skipping rat.

### `bash`

**cd /workspace \&\& mvn -o -q compile -Drat.skip 2>\&1 | tail -20; echo ---; mvn -o test -Drat.skip -Dtest='StringUtils\*Test' 2>\&1 | tail -30**

`$ cd /workspace && mvn -o -q compile -Drat.skip 2>&1 | tail -20; echo ---; mvn -o test -Drat.skip -Dtest='StringUtils*Test' 2>&1 | tail -30`

```
---
<shellId: 3 completed with exit code 0>
```


### `bash`

**cd /workspace \&\& mvn -o test -Drat.skip -Dtest='StringUtils\*Test' > /tmp/t.log 2>\&1; echo rc=\$?; grep -E "Tests run|BUILD|ERROR" /tmp/t.log | tail -15**

`$ cd /workspace && mvn -o test -Drat.skip -Dtest='StringUtils*Test' > /tmp/t.log 2>&1; echo rc=$?; grep -E "Tests run|BUILD|ERROR" /tmp/t.log | tail -15`

```
rc=0
<shellId: 4 completed with exit code 0>
```


### `bash`

**cd /workspace \&\& wc -c /tmp/t.log; tail -20 /tmp/t.log; ls target/surefire-reports 2>/dev/null | head**

`$ cd /workspace && wc -c /tmp/t.log; tail -20 /tmp/t.log; ls target/surefire-reports 2>/dev/null | head`

<details>
<summary>12 lines</summary>

```
0 /tmp/t.log
org.apache.commons.lang3.StringUtilsAbbreviateTest.txt
org.apache.commons.lang3.StringUtilsContainsTest.txt
org.apache.commons.lang3.StringUtilsEmptyBlankTest.txt
org.apache.commons.lang3.StringUtilsEqualsIndexOfTest.txt
org.apache.commons.lang3.StringUtilsIsTest.txt
org.apache.commons.lang3.StringUtilsStartsEndsWithTest.txt
org.apache.commons.lang3.StringUtilsSubstringTest.txt
org.apache.commons.lang3.StringUtilsTest.txt
org.apache.commons.lang3.StringUtilsTrimStripTest.txt
org.apache.commons.lang3.StringUtilsValueOfTest.txt
<shellId: 5 completed with exit code 0>
```

</details>


### `bash`

**cd /workspace \&\& ls -l --time-style=full-iso target/surefire-reports/\*.txt | head -3; date; grep -h "Tests run" target/surefire-reports/\*StringUtils\*.txt**

`$ cd /workspace && ls -l --time-style=full-iso target/surefire-reports/*.txt | head -3; date; grep -h "Tests run" target/surefire-reports/*StringUtils*.txt`

<details>
<summary>15 lines</summary>

```
-rw-r--r-- 1 agent agent 350 2026-12-09 18:52:58.004660144 +0000 target/surefire-reports/org.apache.commons.lang3.StringUtilsAbbreviateTest.txt
-rw-r--r-- 1 agent agent 347 2026-12-09 18:52:57.959551441 +0000 target/surefire-reports/org.apache.commons.lang3.StringUtilsContainsTest.txt
-rw-r--r-- 1 agent agent 351 2026-12-09 18:52:57.889699645 +0000 target/surefire-reports/org.apache.commons.lang3.StringUtilsEmptyBlankTest.txt
Wed Dec  9 06:53:02 PM UTC 2026
Tests run: 7, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.012 s -- in org.apache.commons.lang3.StringUtilsAbbreviateTest
Tests run: 23, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.019 s -- in org.apache.commons.lang3.StringUtilsContainsTest
Tests run: 12, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.011 s -- in org.apache.commons.lang3.StringUtilsEmptyBlankTest
Tests run: 69, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.217 s -- in org.apache.commons.lang3.StringUtilsEqualsIndexOfTest
Tests run: 8, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.146 s -- in org.apache.commons.lang3.StringUtilsIsTest
Tests run: 6, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.023 s -- in org.apache.commons.lang3.StringUtilsStartsEndsWithTest
Tests run: 17, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.040 s -- in org.apache.commons.lang3.StringUtilsSubstringTest
Tests run: 164, Failures: 0, Errors: 0, Skipped: 1, Time elapsed: 0.306 s -- in org.apache.commons.lang3.StringUtilsTest
Tests run: 16, Failures: 0, Errors: 0, Skipped: 1, Time elapsed: 0.016 s -- in org.apache.commons.lang3.StringUtilsTrimStripTest
Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.003 s -- in org.apache.commons.lang3.StringUtilsValueOfTest
<shellId: 6 completed with exit code 0>
```

</details>


### Copilot

The abbreviate logic now lives in a new `StringAbbreviator` class, and the `StringUtils` methods are one-line delegates. Compile and the `StringUtils*Test` run both pass, but only with `-Drat.skip`.

**Build results**
- Plain `mvn -o -q compile` and `mvn -o -q test` fail at the `apache-rat-plugin` check. It flags 5 files, all `.github/agents/*.agent.md`, which are not part of this change.
- `mvn -o -q compile -Drat.skip` is clean.
- `mvn -o test -Drat.skip -Dtest='StringUtils*Test'` shows 0 failures and 0 errors in every report. Two tests were skipped, one in `StringUtilsTest` and one in `StringUtilsTrimStripTest`. Maven printed nothing to the terminal, so I read the counts from `target/surefire-reports`.

**Changes**
- **`src/main/java/org/apache/commons/lang3/StringAbbreviator.java`** (new):
  - It has the licence header and is a package-private `final class` with a private constructor.
  - It holds the private `ELLIPSIS3` constant and package-private static methods `abbreviate(String,int)`, `abbreviate(String,int,int)`, `abbreviate(String,String,int)`, `abbreviate(String,String,int,int)` and `abbreviateMiddle(String,String,int)`.
  - The code is copied verbatim, with `StringUtils.isNotEmpty`, `StringUtils.EMPTY`, `StringUtils.substring` and `StringUtils.isAnyEmpty` now called explicitly. Exception types and messages and the recursion are unchanged.
- **`StringUtils.java`**:
  - Each of the five public methods keeps its signature and Javadoc, and its body is a single `return StringAbbreviator.xxx(...)`. The 2- and 3-arg overloads call the matching `StringAbbreviator` overload.
  - I removed `ELLIPSIS3`, since nothing else used it. The diff is 5 insertions and 48 deletions.

The 4-arg `abbreviate` keeps its non-final `int offset` parameter in both classes, because the original reassigns it and the signature had to stay identical. The new class has short Javadoc on each method that points back to the `StringUtils` method. You didn't ask for that, so drop it if you'd rather not have it.


---

<sub>2m 24s</sub>

### task (Completed)

### `bash`

**Show status and diff**

`$ cd /workspace && git status --short && git --no-pager diff`

<details>
<summary>97 lines</summary>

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
<shellId: 7 completed with exit code 0>
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java`

<details>
<summary>125 lines</summary>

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
 * Abbreviation logic for {@link StringUtils}.
 */
final class StringAbbreviator {

    /**
     * This is a 3 character version of an ellipsis. There is a Unicode character for a HORIZONTAL ELLIPSIS, U+2026 … this isn't it.
     */
    private static final String ELLIPSIS3 = "...";

    /**
     * See {@link StringUtils#abbreviate(String, int)}.
     *
     * @param str  the String to check, may be null
     * @param maxWidth  maximum length of result String, must be at least 4
     * @return abbreviated String, {@code null} if null String input
     * @throws IllegalArgumentException if the width is too small
     */
    static String abbreviate(final String str, final int maxWidth) {
        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
    }

    /**
     * See {@link StringUtils#abbreviate(String, int, int)}.
     *
     * @param str  the String to check, may be null
     * @param offset  left edge of source String
     * @param maxWidth  maximum length of result String, must be at least 4
     * @return abbreviated String, {@code null} if null String input
     * @throws IllegalArgumentException if the width is too small
     */
    static String abbreviate(final String str, final int offset, final int maxWidth) {
        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
    }

    /**
     * See {@link StringUtils#abbreviate(String, String, int)}.
     *
     * @param str  the String to check, may be null
     * @param abbrevMarker  the String used as replacement marker
     * @param maxWidth  maximum length of result String, must be at least {@code abbrevMarker.length + 1}
     * @return abbreviated String, {@code null} if null String input
     * @throws IllegalArgumentException if the width is too small
     */
    static String abbreviate(final String str, final String abbrevMarker, final int maxWidth) {
        return abbreviate(str, abbrevMarker, 0, maxWidth);
    }

    /**
     * See {@link StringUtils#abbreviate(String, String, int, int)}.
     *
     * @param str  the String to check, may be null
     * @param abbrevMarker  the String used as replacement marker
     * @param offset  left edge of source String
     * @param maxWidth  maximum length of result String, must be at least 4
     * @return abbreviated String, {@code null} if null String input
     * @throws IllegalArgumentException if the width is too small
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
     * See {@link StringUtils#abbreviateMiddle(String, String, int)}.
     *
     * @param str  the String to abbreviate, may be null
     * @param middle the String to replace the middle characters with, may be null
     * @param length the length to abbreviate {@code str} to.
     * @return the abbreviated String if the above criteria is met, or the original String supplied for abbreviation.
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
```

</details>


### `grep`

**ELLIPSIS3|String EMPTY =**

`"ELLIPSIS3|String EMPTY =" (src)`

```
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:154:    public static final String EMPTY = "";
/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java:27:    private static final String ELLIPSIS3 = "...";
/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java:38:        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java:51:        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
```


### `bash`

**Compile and run checkstyle offline**

`$ cd /workspace && (mvn -o -q compile checkstyle:check -Dcheckstyle.failOnViolation=true 2>&1 | tail -30); git status --short --ignored | grep -v '^!! target' | head`

<details>
<summary>10 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 5 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
<shellId: 8 completed with exit code 0>
```

</details>


### `bash`

**Check rat report and rerun skipping rat**

`$ cd /workspace && grep -n "^ *!\|UNAPPROVED\|Unapproved" target/rat.txt | head; (mvn -o -q compile checkstyle:check -Drat.skip=true 2>&1 | tail -20)`

<details>
<summary>16 lines</summary>

```
49: !????? .github/agents/tester.agent.md
50: !????? .github/agents/reviewer.agent.md
51: !????? .github/agents/implementer.agent.md
52: !????? .github/agents/explorer.agent.md
53: !????? .github/agents/orchestrator.agent.md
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
<shellId: 9 completed with exit code 0>
```

</details>


### `bash`

**Run related tests**

`$ cd /workspace && git check-ignore -v .github/agents/tester.agent.md; (mvn -o -q test -Drat.skip=true -Dtest='StringUtilsTest,StringUtilsAbbreviateTest' -Dcheckstyle.skip -Djacoco.skip -Danimal.sniffer.skip -Dspotbugs.skip -Dpmd.skip -Dcyclonedx.skip -Drevapi.skip -Djapicmp.skip 2>&1 | tail -20)`

```

<shellId: 10 completed with exit code 0>
```


### Copilot

**Result: I found no problems.** Tests pass and the code compiles. I could not run checkstyle, so style is checked by reading only.

**Behaviour**
- The `abbreviate` and `abbreviateMiddle` bodies in `StringAbbreviator` match `HEAD` line for line. The only changes are `StringUtils.` qualifiers on `isNotEmpty`, `EMPTY`, `substring` and `isAnyEmpty`. All four are accessible: `EMPTY` is public and the others are public static.
- The recursive call in the offset branch now goes to `StringAbbreviator.abbreviate(String, String, int)`. That is the 3-argument overload with offset 0, which is what the old `StringUtils.abbreviate(str, marker, width)` did, so the result is the same.
- The exception messages and the `ELLIPSIS3` constant are unchanged.
- `ELLIPSIS3` has been removed from `StringUtils`. A search of `src/` shows no other references, so it was only used by the moved code.
- The overload resolution `abbreviate(str, ELLIPSIS3, 0, maxWidth)` is unchanged.

**Signatures and Javadoc**
- The five public `StringUtils` methods keep the same signatures, including the non-final `offset` parameter. Their Javadoc is untouched, since the diff only changes method bodies plus the `ELLIPSIS3` removal. Each body is now a single delegating line.
- `StringAbbreviator` is package-private and `final`, with a private constructor, so it cannot be instantiated. It has the license header and Javadoc on every method.

**Checks I ran**
- `mvn -o compile` succeeded.
- `StringUtilsTest` and `StringUtilsAbbreviateTest` passed.
- `git diff` touches only `StringUtils.java`, so no test files were changed.
- `git status` shows only the modified `StringUtils.java` and the new `StringAbbreviator.java`. There are no stray files.
- The checkstyle plugin needs `checkstyle` 10.25.0, which isn't in the offline Maven cache. By reading, I saw nothing likely to fail: the style matches `StringUtils`, with `final` parameters and Javadoc on all methods.

**Notes, none caused by this change**
- The RAT license check fails on `.github/agents/*.agent.md` (5 files). These files are not in `git status`, not ignored by `git check-ignore`, and not part of this diff. Run without `-Drat.skip=true`, the build would fail on them regardless of this change.
- Nit, optional: the `targetSting` typo in `abbreviateMiddle` is carried over unchanged from `HEAD`. Leaving it is correct for a pure move.


---

<sub>2m 56s</sub>

### Copilot

The abbreviation logic now lives in a new package-private `StringAbbreviator`. The five public `StringUtils` methods keep their signatures and Javadoc and are one-line delegations.

- **New class:** `StringAbbreviator` is `final`, has a private constructor, and holds all four `abbreviate` overloads plus `abbreviateMiddle`. The code is copied unchanged, except that helper calls now carry an explicit `StringUtils.` qualifier. `ELLIPSIS3` moved there too, since nothing else used it.
- **Verification:** `mvn -o -q compile -Drat.skip` passes. `StringUtils*Test` shows 0 failures and 0 errors. I did not change any tests.
- **Checkstyle:** it could not run offline, so style was checked by reading only.
- **RAT:** without `-Drat.skip` the build fails on five `.github/agents/*.agent.md` files that this change doesn't touch.
- **Review:** an independent review compared the moved code with the original and found no behavioural differences.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
