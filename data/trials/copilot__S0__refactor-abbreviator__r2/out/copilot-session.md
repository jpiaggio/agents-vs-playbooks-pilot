# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `e4ad493f-81b9-40ce-97ca-c3b775ce9591`  
> - **Started:** 12/9/2026, 6:44:08 PM  
> - **Duration:** 1m 6s  
> - **Exported:** 12/9/2026, 6:45:14 PM  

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

<sub>2s</sub>

### `grep`

**abbreviate**

`"abbreviate" (src/main)`

<details>
<summary>98 matches</summary>

```
[grep content: 95 matches across 3 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

StringUtils.java (71 match(es)):
  90:  *      - abbreviates a string using ellipses or another given String</li>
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

CharUtils.java:56:      * {@code \u0000} null control character ('\0'), abbreviated NUL.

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
```

</details>


---

<sub>4s</sub>

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 350-460)`

<details>
<summary>108 lines</summary>

```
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


---

<sub>4s</sub>

### `grep`

**ELLIPSIS3|^import|EMPTY =|INDEX\_NOT\_FOUND =**

`"ELLIPSIS3|^import|EMPTY =|INDEX_NOT_FOUND =" (src/main/java/org/apache/commons/lang3/StringUtils.java)`

<details>
<summary>24 matches</summary>

```
[grep content: 22 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3; delimited groups]

StringUtils.java (22 match(es)):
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
  188:     public static final int INDEX_NOT_FOUND = -1;
  237:         return abbreviate(str, ELLIPSIS3, 0, maxWidth);
  276:         return abbreviate(str, ELLIPSIS3, offset, maxWidth);
```

</details>


---

<sub>8s</sub>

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


---

<sub>8s</sub>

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


---

<sub>8s</sub>

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 230-240)`

<details>
<summary>10 lines</summary>

```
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


---

<sub>9s</sub>

### Copilot

Create the new class.

---

<sub>20s</sub>

### `create`

**create a new file at /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java`

```
Created file /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java with 6020 characters
```


---

<sub>21s</sub>

### Copilot

Now the delegations in StringUtils (bottom-up so line numbers hold).

---

<sub>29s</sub>

### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java updated with changes.
```


---

<sub>29s</sub>

### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java updated with changes.
```


---

<sub>29s</sub>

### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java updated with changes.
```


---

<sub>29s</sub>

### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java updated with changes.
```


---

<sub>29s</sub>

### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java updated with changes.
```


---

<sub>29s</sub>

### `edit`

**edit the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java`

```
File /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java updated with changes.
```


---

<sub>58s</sub>

### `bash`

**cd /workspace \&\& mvn -q -o test -Dtest='StringUtils\*Test,StringUtilsAbbreviateTest' -Dsurefire.failIfNoSpecifiedTests=false 2>\&1 | tail -30; git status --short**

`$ cd /workspace && mvn -q -o test -Dtest='StringUtils*Test,StringUtilsAbbreviateTest' -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -30; git status --short`

```
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
<shellId: 0 completed with exit code 0>
```


---

<sub>1m 3s</sub>

### `bash`

**cd /workspace \&\& mvn -q -o checkstyle:check 2>\&1 | tail -15; git --no-pager diff --stat**

`$ cd /workspace && mvn -q -o checkstyle:check 2>&1 | tail -15; git --no-pager diff --stat`

<details>
<summary>13 lines</summary>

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
 .../java/org/apache/commons/lang3/StringUtils.java | 53 ++--------------------
 1 file changed, 5 insertions(+), 48 deletions(-)
<shellId: 1 completed with exit code 0>
```

</details>


---

<sub>1m 6s</sub>

### Copilot

I moved the abbreviation logic into a new package-private `StringAbbreviator`. I ran the `StringUtils*` tests and they passed. I couldn't run checkstyle because its plugin isn't available offline.

- **New class:** `StringAbbreviator` is `final` with a private constructor. It holds all four `abbreviate` overloads and `abbreviateMiddle`, with the bodies copied unchanged. It calls `StringUtils.isNotEmpty`, `isAnyEmpty`, `substring` and `EMPTY` directly.
- **`StringUtils`:** The public methods keep their signatures and Javadoc. Each is now a one-line `return StringAbbreviator.xxx(...);`.
- **`ELLIPSIS3`:** I removed the private `ELLIPSIS3` constant from `StringUtils` because nothing else there used it. It now lives in `StringAbbreviator`.
- **Tests:** I changed no existing tests.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
