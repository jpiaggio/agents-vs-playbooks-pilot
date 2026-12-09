# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `dee4d18d-98bb-49fd-a332-1e8ae9a39e1a`  
> - **Started:** 12/9/2026, 6:45:27 PM  
> - **Duration:** 2m 54s  
> - **Exported:** 12/9/2026, 6:48:21 PM  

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

### `skill`

**refactor**

<details>
<summary>Arguments</summary>

```json
{
  "skill": "refactor"
}
```

</details>

```
Skill "refactor" loaded successfully. Follow the instructions in the skill context.
```


---

<sub>4s</sub>

### `grep`

**abbreviate|ELLIPSIS|private static .\*Abbrev**

`"abbreviate|ELLIPSIS|private static .*Abbrev" in *.java (src/main/java/org/apache/commons/lang3/StringUtils.java)`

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


---

<sub>6s</sub>

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 352-445)`

<details>
<summary>91 lines</summary>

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
```

</details>


---

<sub>6s</sub>

### `grep`

**ELLIPSIS3**

`"ELLIPSIS3" (src)`

```
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:146:    private static final String ELLIPSIS3 = "...";
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:237:        return abbreviate(str, ELLIPSIS3, 0, maxWidth);
/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java:276:        return abbreviate(str, ELLIPSIS3, offset, maxWidth);
```


---

<sub>17s</sub>

### `bash`

**Baseline StringUtils tests**

`$ cd /workspace && git status --short | head; mvn -o -q test -Dtest='StringUtils*Test' -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -15; echo exit=$?; head -20 src/main/java/org/apache/commons/lang3/StringUtils.java | head -18`

<details>
<summary>26 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 11 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
exit=0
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
<shellId: 0 completed with exit code 0>
```

</details>


---

<sub>19s</sub>

### `bash`

**Inspect RAT failure**

`$ cd /workspace && grep -B1 -A0 "!?????" target/rat.txt | head -20; git status --short`

<details>
<summary>14 lines</summary>

```
  AL    .github/pull_request_template.md
 !????? .github/agents/tester.agent.md
 !????? .github/agents/reviewer.agent.md
 !????? .github/agents/implementer.agent.md
 !????? .github/agents/explorer.agent.md
 !????? .github/agents/orchestrator.agent.md
 !????? .github/skills/code-review/SKILL.md
 !????? .github/skills/test-writing/SKILL.md
 !????? .github/skills/feature/SKILL.md
 !????? .github/skills/bugfix/SKILL.md
 !????? .github/skills/refactor/SKILL.md
  AL    .github/dependabot.yml
 !????? AGENTS.md
<shellId: 1 completed with exit code 0>
```

</details>


---

<sub>20s</sub>

### Copilot

Pre-existing RAT failure unrelated to my change; skip it with `-Drat.skip`.

---

<sub>46s</sub>

### `bash`

**Baseline tests skipping RAT**

`$ cd /workspace && mvn -o -q test -Drat.skip=true -Dtest='StringUtils*Test' -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -15; echo done; grep -h "Tests run" target/surefire-reports/*.txt | awk '{r+=$3; f+=$5; e+=$7} END{print r,f,e}'`

```
done
325 0 0
<shellId: 2 completed with exit code 0>
```


---

<sub>52s</sub>

### task (Completed)

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 1-60)`

<details>
<summary>57 lines</summary>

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

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 200-440)`

<details>
<summary>235 lines</summary>

```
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


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/StringUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringUtils.java (lines 136-152)`

<details>
<summary>15 lines</summary>

```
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
```

</details>


### `bash`

**Git status and version**

`$ cd /workspace && git status --short | head; grep -n "since" pom.xml | head -2; grep -m1 -n "<version>" pom.xml`

```
25:    <version>85</version>
<shellId: 3 completed with exit code 0>
```


### Copilot

Create the new file first.

### `create`

**create a new file at /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java.**

`/workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java`

```
Created file /workspace/src/main/java/org/apache/commons/lang3/StringAbbreviator.java with 6381 characters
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

**Compile and show diff stat**

`$ cd /workspace && mvn -o -q compile -Drat.skip=true 2>&1 | tail -20; echo exit=$?; git --no-pager diff --stat; git status --short`

<details>
<summary>6 lines</summary>

```
exit=0
 .../java/org/apache/commons/lang3/StringUtils.java | 53 ++--------------------
 1 file changed, 5 insertions(+), 48 deletions(-)
 M src/main/java/org/apache/commons/lang3/StringUtils.java
?? src/main/java/org/apache/commons/lang3/StringAbbreviator.java
<shellId: 4 completed with exit code 0>
```

</details>


### Copilot

The refactor is done and `mvn -o -q compile -Drat.skip=true` compiled cleanly with no output. I didn't run any tests.

**New file: `src/main/java/org/apache/commons/lang3/StringAbbreviator.java`**
- It has the Apache license header, class Javadoc with `@since 3.19.0`, a package-private `final class` and a private constructor.
- `ELLIPSIS3` is moved here, private, with its original Javadoc.
- It holds the five package-private static methods: the four `abbreviate` overloads and `abbreviateMiddle`.
- Each method has brief Javadoc with a `@see StringUtils#...` link.
- The bodies are copied verbatim. Only the references changed to `StringUtils.isNotEmpty`, `StringUtils.isAnyEmpty`, `StringUtils.substring` and `StringUtils.EMPTY`.
- The recursive call in the 4-arg overload now goes to `StringAbbreviator`'s own 3-arg `abbreviate`.
- The `offset` parameter is still non-final and reassigned, as in the original.

**`StringUtils.java`: 5 insertions, 48 deletions**
- I removed the private `ELLIPSIS3` constant and its Javadoc from near the top of the file.
- All five public methods keep their signatures and Javadoc. Each body is now a single `return StringAbbreviator.xxx(...);`.
- The 4-arg `abbreviate` still takes `int offset` non-final, so its signature matches the original.

Two points in the brief were ambiguous:
- **Javadoc style:** it didn't say how detailed the new class's Javadoc should be. I kept it short and linked to the public methods with `@see` rather than duplicating their examples.
- **Constructor Javadoc:** I added a one-line Javadoc and an `// no instances` comment on the private constructor.

No tests or other files were touched.


---

<sub>1m 37s</sub>

### `bash`

**Review diff**

`$ cd /workspace && git status --short && git diff && cat src/main/java/org/apache/commons/lang3/StringAbbreviator.java | sed -n 17,200p`

<details>
<summary>216 lines</summary>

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
package org.apache.commons.lang3;

/**
 * Abbreviation operations on {@link String} that are {@code null} safe, used by {@link StringUtils}.
 *
 * @since 3.19.0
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
     * Abbreviates a String using ellipses, starting from a "left edge" offset.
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
     * Abbreviates a String using a given replacement marker, starting from a "left edge" offset.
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
     * @return the abbreviated String if the criteria are met, or the original String supplied for abbreviation.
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
<shellId: 5 completed with exit code 0>
```

</details>


---

<sub>1m 37s</sub>

### task (Completed)

### `bash`

**Run focused StringUtils tests**

`$ cd /workspace && mvn -o -q test -Drat.skip=true -Dtest='StringUtils*Test,StringAbbreviator*Test' -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -40; echo EXIT=${PIPESTATUS[0]}`

```
EXIT=0
<shellId: 6 completed with exit code 0>
```


### `bash`

**Show surefire report summaries**

`$ cd /workspace/target/surefire-reports && ls -l --time-style=full-iso *.txt | head -30; grep -h "Tests run" *.txt; ls /workspace/src/test/java/org/apache/commons/lang3 | grep -i abbrev`

<details>
<summary>22 lines</summary>

```
-rw-r--r-- 1 agent agent 350 2026-12-09 18:47:11.394380976 +0000 org.apache.commons.lang3.StringUtilsAbbreviateTest.txt
-rw-r--r-- 1 agent agent 347 2026-12-09 18:47:11.358713825 +0000 org.apache.commons.lang3.StringUtilsContainsTest.txt
-rw-r--r-- 1 agent agent 351 2026-12-09 18:47:11.313073899 +0000 org.apache.commons.lang3.StringUtilsEmptyBlankTest.txt
-rw-r--r-- 1 agent agent 357 2026-12-09 18:47:10.951755380 +0000 org.apache.commons.lang3.StringUtilsEqualsIndexOfTest.txt
-rw-r--r-- 1 agent agent 334 2026-12-09 18:47:10.727220894 +0000 org.apache.commons.lang3.StringUtilsIsTest.txt
-rw-r--r-- 1 agent agent 358 2026-12-09 18:47:10.851354167 +0000 org.apache.commons.lang3.StringUtilsStartsEndsWithTest.txt
-rw-r--r-- 1 agent agent 349 2026-12-09 18:47:11.079659083 +0000 org.apache.commons.lang3.StringUtilsSubstringTest.txt
-rw-r--r-- 1 agent agent 332 2026-12-09 18:47:11.189918700 +0000 org.apache.commons.lang3.StringUtilsTest.txt
-rw-r--r-- 1 agent agent 349 2026-12-09 18:47:11.292486050 +0000 org.apache.commons.lang3.StringUtilsTrimStripTest.txt
-rw-r--r-- 1 agent agent 344 2026-12-09 18:47:11.333160358 +0000 org.apache.commons.lang3.StringUtilsValueOfTest.txt
Tests run: 7, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.014 s -- in org.apache.commons.lang3.StringUtilsAbbreviateTest
Tests run: 23, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.034 s -- in org.apache.commons.lang3.StringUtilsContainsTest
Tests run: 12, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.010 s -- in org.apache.commons.lang3.StringUtilsEmptyBlankTest
Tests run: 69, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.154 s -- in org.apache.commons.lang3.StringUtilsEqualsIndexOfTest
Tests run: 8, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.086 s -- in org.apache.commons.lang3.StringUtilsIsTest
Tests run: 6, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.028 s -- in org.apache.commons.lang3.StringUtilsStartsEndsWithTest
Tests run: 17, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.019 s -- in org.apache.commons.lang3.StringUtilsSubstringTest
Tests run: 164, Failures: 0, Errors: 0, Skipped: 1, Time elapsed: 0.191 s -- in org.apache.commons.lang3.StringUtilsTest
Tests run: 16, Failures: 0, Errors: 0, Skipped: 1, Time elapsed: 0.026 s -- in org.apache.commons.lang3.StringUtilsTrimStripTest
Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.001 s -- in org.apache.commons.lang3.StringUtilsValueOfTest
StringUtilsAbbreviateTest.java
<shellId: 7 completed with exit code 0>
```

</details>


### Copilot

The focused run passed. The reports are fresh and total 325 tests. There is no `StringAbbreviator*Test` class, so that pattern matched nothing. Next is the broader run.

### `bash`

**Run broad lang3 test suite**

`$ cd /workspace && mvn -o -q test -Drat.skip=true -Dtest='org.apache.commons.lang3.*Test' -Dsurefire.failIfNoSpecifiedTests=false > /tmp/full.log 2>&1; echo EXIT=$?; tail -30 /tmp/full.log`

```
EXIT=0
<shellId: 8 completed with exit code 0>
```


### `bash`

**Aggregate surefire results**

`$ cd /workspace/target/surefire-reports && ls *.txt | wc -l; grep -h "Tests run" *.txt | awk -F'[:,]' '{r+=$2;f+=$4;e+=$6;s+=$8} END{print "run="r" fail="f" err="e" skip="s}'; grep -l -E "FAIL|Failures: [1-9]|Errors: [1-9]" *.txt | head; grep -h "Tests run" org.apache.commons.lang3.StringUtils*.txt`

<details>
<summary>13 lines</summary>

```
141
run=4148 fail=0 err=0 skip=3
Tests run: 7, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.009 s -- in org.apache.commons.lang3.StringUtilsAbbreviateTest
Tests run: 23, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.012 s -- in org.apache.commons.lang3.StringUtilsContainsTest
Tests run: 12, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.011 s -- in org.apache.commons.lang3.StringUtilsEmptyBlankTest
Tests run: 69, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.033 s -- in org.apache.commons.lang3.StringUtilsEqualsIndexOfTest
Tests run: 8, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.019 s -- in org.apache.commons.lang3.StringUtilsIsTest
Tests run: 6, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.004 s -- in org.apache.commons.lang3.StringUtilsStartsEndsWithTest
Tests run: 17, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.006 s -- in org.apache.commons.lang3.StringUtilsSubstringTest
Tests run: 164, Failures: 0, Errors: 0, Skipped: 1, Time elapsed: 0.201 s -- in org.apache.commons.lang3.StringUtilsTest
Tests run: 16, Failures: 0, Errors: 0, Skipped: 1, Time elapsed: 0.021 s -- in org.apache.commons.lang3.StringUtilsTrimStripTest
Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0 s -- in org.apache.commons.lang3.StringUtilsValueOfTest
<shellId: 9 completed with exit code 0>
```

</details>


### Copilot

Both runs passed with no failures or errors, and I edited no files.

**Run 1: `-Dtest='StringUtils*Test,StringAbbreviator*Test'`**
- Maven exited 0, and the output was empty because of `-q`.
- No `StringAbbreviator*Test` class exists in `src/test`, so that pattern matched nothing. The abbreviate and abbreviateMiddle logic is covered only through `StringUtilsAbbreviateTest`, which has 7 tests.
- The 10 `StringUtils*Test` classes ran 325 tests with 0 failures, 0 errors and 2 skipped. Per `target/surefire-reports/*.txt`:

| Class | Tests run | Skipped |
|---|---|---|
| StringUtilsAbbreviateTest | 7 | 0 |
| StringUtilsContainsTest | 23 | 0 |
| StringUtilsEmptyBlankTest | 12 | 0 |
| StringUtilsEqualsIndexOfTest | 69 | 0 |
| StringUtilsIsTest | 8 | 0 |
| StringUtilsStartsEndsWithTest | 6 | 0 |
| StringUtilsSubstringTest | 17 | 0 |
| StringUtilsTest | 164 | 1 |
| StringUtilsTrimStripTest | 16 | 1 |
| StringUtilsValueOfTest | 3 | 0 |

**Run 2: `-Dtest='org.apache.commons.lang3.*Test'`**
- Maven exited 0.
- It produced 141 report files. Summing the "Tests run" lines gives 4148 tests, 0 failures, 0 errors and 3 skipped.
- Grepping the reports for `FAIL`, `Failures: [1-9]` and `Errors: [1-9]` matched nothing.

The two skips are in `StringUtilsTest` and `StringUtilsTrimStripTest`, and I didn't check why they are skipped. The refactor shows no regressions in these runs. Because there is no `StringAbbreviator*Test`, the new class has no direct unit tests of its own. I can add one if you want.


---

<sub>2m 20s</sub>

### Copilot

Diff is clean; now the independent review.

---

<sub>2m 23s</sub>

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
 * Abbreviation operations on {@link String} that are {@code null} safe, used by {@link StringUtils}.
 *
 * @since 3.19.0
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
     * Abbreviates a String using ellipses, starting from a "left edge" offset.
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
     * Abbreviates a String using a given replacement marker, starting from a "left edge" offset.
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
     * @return the abbreviated String if the criteria are met, or the original String supplied for abbreviation.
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
<shellId: 10 completed with exit code 0>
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

**Check version and compile/checkstyle**

`$ cd /workspace && grep -m3 -n "<version>" pom.xml; git --no-pager diff --stat; (mvn -o -q compile checkstyle:check 2>&1 | tail -15)`

<details>
<summary>13 lines</summary>

```
25:    <version>85</version>
29:  <version>3.18.0</version>
74:      <version>5.6.0</version>
 .../java/org/apache/commons/lang3/StringUtils.java | 53 ++--------------------
 1 file changed, 5 insertions(+), 48 deletions(-)
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 11 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
<shellId: 11 completed with exit code 0>
```

</details>


### `bash`

**Inspect RAT report and compile**

`$ cd /workspace && grep -n "!?????\|^ *!" target/rat.txt | head -20; grep -c StringAbbreviator target/rat.txt; grep -m1 -n "<version>3.18.0" pom.xml; grep -rn "@since 3.19" src/main | head -3; mvn -o -q compile -Drat.skip -Dcheckstyle.skip 2>&1 | tail -5`

<details>
<summary>15 lines</summary>

```
55: !????? .github/agents/tester.agent.md
56: !????? .github/agents/reviewer.agent.md
57: !????? .github/agents/implementer.agent.md
58: !????? .github/agents/explorer.agent.md
59: !????? .github/agents/orchestrator.agent.md
60: !????? .github/skills/code-review/SKILL.md
61: !????? .github/skills/test-writing/SKILL.md
62: !????? .github/skills/feature/SKILL.md
63: !????? .github/skills/bugfix/SKILL.md
64: !????? .github/skills/refactor/SKILL.md
66: !????? AGENTS.md
1
29:  <version>3.18.0</version>
src/main/java/org/apache/commons/lang3/StringAbbreviator.java:22: * @since 3.19.0
<shellId: 12 completed with exit code 0>
```

</details>


### `bash`

**Check @since conventions**

`$ cd /workspace && grep -rn "@since 3.18.1\|@since 3.19\|@since 3.18.0" src/main | head -5; git tag | tail -3; head -20 RELEASE-NOTES.txt | head -5`

<details>
<summary>12 lines</summary>

```
src/main/java/org/apache/commons/lang3/SystemUtils.java:1108:     * @since 3.18.0
src/main/java/org/apache/commons/lang3/SystemUtils.java:1124:     * @since 3.18.0
src/main/java/org/apache/commons/lang3/SystemUtils.java:1591:     * @since 3.18.0
src/main/java/org/apache/commons/lang3/SystemUtils.java:2088:     * @since 3.18.0
src/main/java/org/apache/commons/lang3/SystemUtils.java:2112:     * @since 3.18.0
bench-base
bench-start

Licensed to the Apache Software Foundation (ASF) under one or more
contributor license agreements.  See the NOTICE file distributed with
this work for additional information regarding copyright ownership.
The ASF licenses this file to You under the Apache License, Version 2.0
<shellId: 13 completed with exit code 0>
```

</details>


### Copilot

I found no real problems. This is a review only, and I changed no files.

- **Bodies identical to the original:**
  - The 4-arg `abbreviate` and `abbreviateMiddle` bodies match `HEAD` line for line.
  - The only differences are the qualifiers `StringUtils.isNotEmpty`, `StringUtils.EMPTY`, `StringUtils.substring` and `StringUtils.isAnyEmpty`.
  - All four members are public in `StringUtils`, so the calls resolve.
  - The exception messages, the `final` modifiers on the parameters and the non-final `offset` parameter are unchanged.
- **Recursion and delegation:**
  - The recursive call inside the 4-arg method now goes to `StringAbbreviator.abbreviate(String, String, int)`, which calls the 4-arg method with offset 0. Before, it went through `StringUtils.abbreviate`, which did the same thing, so behaviour is unchanged.
  - The overload resolution for the 2-arg, 3-arg and 4-arg forms is the same as before.
  - Each of the four `StringUtils.abbreviate` overloads and `abbreviateMiddle` now delegates with one line, and their signatures and Javadoc are untouched.
- **`ELLIPSIS3`:** a search of `src` finds it only in `StringAbbreviator`, where it is private. Nothing else used the removed `StringUtils` constant, including tests.
- **Conventions:**
  - The class is `final`, package-private and has a private constructor. The Apache license header is present, params are `final`, and the code is Java 8 compatible.
  - `mvn -o compile` succeeds with RAT and checkstyle skipped. Full `mvn compile checkstyle:check` fails in the RAT check on 11 files (`.github/agents/*`, `.github/skills/*`, `AGENTS.md`). Those files are unrelated to this change, and `StringAbbreviator.java` is not among them.
- **Tests:** the diff touches only `StringUtils.java` plus the new file, so no existing tests changed. I did not run the test suite.

**Nit (low severity):** `StringAbbreviator.java:22` has `@since 3.19.0`, but `pom.xml:29` says `3.18.0`. Other `@since` tags in `src/main` use 3.18.0, and I found none using 3.19.x. The class is package-private, so it doesn't affect the public API. Consider matching the next release version the maintainers actually use, or dropping the tag.


---

<sub>2m 54s</sub>

### Copilot

The abbreviation logic now lives in a new package-private class, `StringAbbreviator`, and `StringUtils` delegates to it.

- **New class:** `StringAbbreviator` is `final`, has a private constructor and an Apache license header. It holds all four `abbreviate` overloads, `abbreviateMiddle` and the `ELLIPSIS3` constant. The bodies are copied verbatim, with only the `StringUtils.` qualifiers added. The recursive call in the 4-arg `abbreviate` now goes to the new class's own 3-arg overload.
- **`StringUtils`:** the five public methods keep their signatures and Javadoc, and each is now a one-line `return StringAbbreviator.xxx(...);`. I removed the private `ELLIPSIS3` from `StringUtils`; nothing else in `src` used it.
- **Tests:**
  - **Existing suite:** `StringUtils*Test` passes (325 tests, 0 failures, 2 skipped). The wider `org.apache.commons.lang3.*Test` run also passes (about 4,148 tests, 0 failures, 3 skipped).
  - **No new tests:** I added no tests and changed none; `StringUtilsAbbreviateTest` still covers this logic through `StringUtils`.
- **Build:** the RAT license check already fails on unrelated `.github/*` and `AGENTS.md` files, so I ran Maven with `-Drat.skip=true`.
- **Review:** an independent review found no problems.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
