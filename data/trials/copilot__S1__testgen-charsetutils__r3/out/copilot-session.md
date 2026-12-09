# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `0701a96a-1334-4f97-ac9a-34d3c223bf30`  
> - **Started:** 12/9/2026, 7:31:16 PM  
> - **Duration:** 2m 34s  
> - **Exported:** 12/9/2026, 7:33:50 PM  

---

<sub>1s</sub>

### User

## Write unit tests for `CharSetUtils`

`org.apache.commons.lang3.CharSetUtils` has no unit tests. Write a thorough JUnit 5 test class
`src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` covering every public method,
including null/empty inputs, set syntax (ranges such as `"a-e"`, negation such as `"^a"`),
and edge cases. Follow the conventions of the existing tests (e.g. extend `AbstractLangTest`).

Do not modify production code. All tests must pass.


---
You are working autonomously in a sandboxed checkout of this repository. Nobody will answer questions: make reasonable decisions, complete the task end-to-end, and finish with a short summary of what you changed and how you verified it. Maven runs in quiet mode: it prints only warnings, errors and test failures, so a build with no output and exit code 0 succeeded.

---

<sub>3s</sub>

### `skill`

**test-writing**

<details>
<summary>Arguments</summary>

```json
{
  "skill": "test-writing"
}
```

</details>

```
Skill "test-writing" loaded successfully. Follow the instructions in the skill context.
```


---

<sub>3s</sub>

### `bash`

**Read CharSetUtils source**

`$ cd /workspace && cat src/main/java/org/apache/commons/lang3/CharSetUtils.java | sed -n 17,400p; ls src/test/java/org/apache/commons/lang3/CharSet*`

<details>
<summary>222 lines</summary>

```
package org.apache.commons.lang3;

import org.apache.commons.lang3.stream.Streams;

/**
 * Operations on {@link CharSet} instances.
 *
 * <p>This class handles {@code null} input gracefully.
 * An exception will not be thrown for a {@code null} input.
 * Each method documents its behavior in more detail.</p>
 *
 * <p>#ThreadSafe#</p>
 * @see CharSet
 * @since 1.0
 */
public class CharSetUtils {

    /**
     * Takes an argument in set-syntax, see evaluateSet,
     * and identifies whether any of the characters are present in the specified string.
     *
     * <pre>
     * CharSetUtils.containsAny(null, *)        = false
     * CharSetUtils.containsAny("", *)          = false
     * CharSetUtils.containsAny(*, null)        = false
     * CharSetUtils.containsAny(*, "")          = false
     * CharSetUtils.containsAny("hello", "k-p") = true
     * CharSetUtils.containsAny("hello", "a-d") = false
     * </pre>
     *
     * @see CharSet#getInstance(String...) for set-syntax.
     * @param str  String to look for characters in, may be null
     * @param set  String[] set of characters to identify, may be null
     * @return whether or not the characters in the set are in the primary string
     * @since 3.2
     */
    public static boolean containsAny(final String str, final String... set) {
        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
            return false;
        }
        final CharSet chars = CharSet.getInstance(set);
        for (final char c : str.toCharArray()) {
            if (chars.contains(c)) {
                return true;
            }
        }
        return false;
    }

    /**
     * Takes an argument in set-syntax, see evaluateSet,
     * and returns the number of characters present in the specified string.
     *
     * <pre>
     * CharSetUtils.count(null, *)        = 0
     * CharSetUtils.count("", *)          = 0
     * CharSetUtils.count(*, null)        = 0
     * CharSetUtils.count(*, "")          = 0
     * CharSetUtils.count("hello", "k-p") = 3
     * CharSetUtils.count("hello", "a-e") = 1
     * </pre>
     *
     * @see CharSet#getInstance(String...) for set-syntax.
     * @param str  String to count characters in, may be null
     * @param set  String[] set of characters to count, may be null
     * @return the character count, zero if null string input
     */
    public static int count(final String str, final String... set) {
        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
            return 0;
        }
        final CharSet chars = CharSet.getInstance(set);
        int count = 0;
        for (final char c : str.toCharArray()) {
            if (chars.contains(c)) {
                count++;
            }
        }
        return count;
    }

    /**
     * Determines whether or not all the Strings in an array are
     * empty or not.
     *
     * @param strings String[] whose elements are being checked for emptiness
     * @return whether or not the String is empty
     */
    private static boolean deepEmpty(final String[] strings) {
        return Streams.of(strings).allMatch(StringUtils::isEmpty);
    }

    /**
     * Takes an argument in set-syntax, see evaluateSet,
     * and deletes any of characters present in the specified string.
     *
     * <pre>
     * CharSetUtils.delete(null, *)        = null
     * CharSetUtils.delete("", *)          = ""
     * CharSetUtils.delete(*, null)        = *
     * CharSetUtils.delete(*, "")          = *
     * CharSetUtils.delete("hello", "hl")  = "eo"
     * CharSetUtils.delete("hello", "le")  = "ho"
     * </pre>
     *
     * @see CharSet#getInstance(String...) for set-syntax.
     * @param str  String to delete characters from, may be null
     * @param set  String[] set of characters to delete, may be null
     * @return the modified String, {@code null} if null string input
     */
    public static String delete(final String str, final String... set) {
        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
            return str;
        }
        return modify(str, set, false);
    }

    /**
     * Takes an argument in set-syntax, see evaluateSet,
     * and keeps any of characters present in the specified string.
     *
     * <pre>
     * CharSetUtils.keep(null, *)        = null
     * CharSetUtils.keep("", *)          = ""
     * CharSetUtils.keep(*, null)        = ""
     * CharSetUtils.keep(*, "")          = ""
     * CharSetUtils.keep("hello", "hl")  = "hll"
     * CharSetUtils.keep("hello", "le")  = "ell"
     * </pre>
     *
     * @see CharSet#getInstance(String...) for set-syntax.
     * @param str  String to keep characters from, may be null
     * @param set  String[] set of characters to keep, may be null
     * @return the modified String, {@code null} if null string input
     * @since 2.0
     */
    public static String keep(final String str, final String... set) {
        if (str == null) {
            return null;
        }
        if (str.isEmpty() || deepEmpty(set)) {
            return StringUtils.EMPTY;
        }
        return modify(str, set, true);
    }

    /**
     * Implements delete and keep.
     *
     * @param str String to modify characters within
     * @param set String[] set of characters to modify
     * @param expect whether to evaluate on match, or non-match
     * @return the modified String, not null
     */
    private static String modify(final String str, final String[] set, final boolean expect) {
        final CharSet chars = CharSet.getInstance(set);
        final StringBuilder buffer = new StringBuilder(str.length());
        final char[] chrs = str.toCharArray();
        for (final char chr : chrs) {
            if (chars.contains(chr) == expect) {
                buffer.append(chr);
            }
        }
        return buffer.toString();
    }

    /**
     * Squeezes any repetitions of a character that is mentioned in the
     * supplied set.
     *
     * <pre>
     * CharSetUtils.squeeze(null, *)        = null
     * CharSetUtils.squeeze("", *)          = ""
     * CharSetUtils.squeeze(*, null)        = *
     * CharSetUtils.squeeze(*, "")          = *
     * CharSetUtils.squeeze("hello", "k-p") = "helo"
     * CharSetUtils.squeeze("hello", "a-e") = "hello"
     * </pre>
     *
     * @see CharSet#getInstance(String...) for set-syntax.
     * @param str  the string to squeeze, may be null
     * @param set  the character set to use for manipulation, may be null
     * @return the modified String, {@code null} if null string input
     */
    public static String squeeze(final String str, final String... set) {
        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
            return str;
        }
        final CharSet chars = CharSet.getInstance(set);
        final StringBuilder buffer = new StringBuilder(str.length());
        final char[] chrs = str.toCharArray();
        final int sz = chrs.length;
        char lastChar = chrs[0];
        char ch;
        Character inChars = null;
        Character notInChars = null;
        buffer.append(lastChar);
        for (int i = 1; i < sz; i++) {
            ch = chrs[i];
            if (ch == lastChar) {
                if (inChars != null && ch == inChars) {
                    continue;
                }
                if (notInChars == null || ch != notInChars) {
                    if (chars.contains(ch)) {
                        inChars = ch;
                        continue;
                    }
                    notInChars = ch;
                }
            }
            buffer.append(ch);
            lastChar = ch;
        }
        return buffer.toString();
    }

    /**
     * CharSetUtils instances should NOT be constructed in standard programming.
     * Instead, the class should be used as {@code CharSetUtils.evaluateSet(null);}.
     *
     * <p>This constructor is public to permit tools that require a JavaBean instance
     * to operate.</p>
     *
     * @deprecated TODO Make private in 4.0.
     */
    @Deprecated
    public CharSetUtils() {
    }
}
src/test/java/org/apache/commons/lang3/CharSetTest.java
<shellId: 0 completed with exit code 0>
```

</details>


---

<sub>8s</sub>

### `bash`

**View test conventions**

`$ cd /workspace && sed -n 1,45p src/test/java/org/apache/commons/lang3/CharSetTest.java`

<details>
<summary>40 lines</summary>

```
/*
 * Licensed to the Apache Software Foundation (ASF) under one
 * or more contributor license agreements.  See the NOTICE file
 * distributed with this work for additional information
 * regarding copyright ownership.  The ASF licenses this file
 * to you under the Apache License, Version 2.0 (the
 * "License"); you may not use this file except in compliance
 * with the License.  You may obtain a copy of the License at
 *
 * https://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing,
 * software distributed under the License is distributed on an
 * "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
 * KIND, either express or implied.  See the License for the
 * specific language governing permissions and limitations
 * under the License.
 */
package org.apache.commons.lang3;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.lang.reflect.Modifier;

import org.junit.jupiter.api.Test;

/**
 * Tests {@link CharSet}.
 */
class CharSetTest extends AbstractLangTest {

    @Test
    void testClass() {
        assertTrue(Modifier.isPublic(CharSet.class.getModifiers()));
        assertFalse(Modifier.isFinal(CharSet.class.getModifiers()));
    }

    @Test
    void testConstructor_String_combo() {
        CharSet set;
<shellId: 1 completed with exit code 0>
```

</details>


---

<sub>35s</sub>

### `create`

**create a new file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
Created file /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java with 11671 characters
```


---

<sub>49s</sub>

### `bash`

**Run the new tests**

`$ cd /workspace && sed -i 's|assertEquals("abaaba", CharSetUtils.squeeze("aabaaaba", "b"));|assertEquals("aabaaaba", CharSetUtils.squeeze("aabaaaba", "b"));|' src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java && mvn -o -q test -Dtest=CharSetUtilsTest 2>&1 | tail -30; cat target/surefire-reports/*CharSetUtilsTest.txt`

<details>
<summary>9 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 6 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
cat: 'target/surefire-reports/*CharSetUtilsTest.txt': No such file or directory
<shellId: 2 completed with exit code 1>
```

</details>


---

<sub>51s</sub>

### `bash`

**Inspect RAT failures**

`$ cd /workspace && grep -B1 -A1 "!?????" target/rat.txt | head -20; git status --short`

<details>
<summary>11 lines</summary>

```
  AL    .github/pull_request_template.md
 !????? .github/skills/code-review/SKILL.md
 !????? .github/skills/test-writing/SKILL.md
 !????? .github/skills/feature/SKILL.md
 !????? .github/skills/bugfix/SKILL.md
 !????? .github/skills/refactor/SKILL.md
  AL    .github/dependabot.yml
 !????? AGENTS.md
  N     LICENSE.txt
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 3 completed with exit code 0>
```

</details>


---

<sub>51s</sub>

### Copilot

Pre-existing RAT failures unrelated to my file (agent docs). Skip the RAT check for the run.

---

<sub>1m 17s</sub>

### `bash`

**Run tests skipping RAT**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Drat.skip=true 2>&1 | tail -30; cat target/surefire-reports/*CharSetUtilsTest.txt`

<details>
<summary>69 lines</summary>

```
[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testContainsAny -- Time elapsed: 0.002 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <true> but was: <false>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertTrue.failNotTrue(AssertTrue.java:63)
	at org.junit.jupiter.api.AssertTrue.assertTrue(AssertTrue.java:36)
	at org.junit.jupiter.api.AssertTrue.assertTrue(AssertTrue.java:31)
	at org.junit.jupiter.api.Assertions.assertTrue(Assertions.java:183)
	at org.apache.commons.lang3.CharSetUtilsTest.testContainsAny(CharSetUtilsTest.java:72)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testContainsAny:72 expected: <true> but was: <false>
[ERROR]   CharSetUtilsTest.testCount:107 expected: <3> but was: <2>
[ERROR]   CharSetUtilsTest.testKeep:179 expected: <eo> but was: <ello>
[ERROR] Tests run: 7, Failures: 3, Errors: 0, Skipped: 0
[ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:3.5.3:test (default-test) on project commons-lang3: There are test failures.
[ERROR] 
[ERROR] See /workspace/target/surefire-reports for the individual test results.
[ERROR] See dump files (if any exist) [date].dump, [date]-jvmRun[N].dump and [date].dumpstream.
[ERROR] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 7, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 0.156 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
org.apache.commons.lang3.CharSetUtilsTest.testCount -- Time elapsed: 0.031 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <3> but was: <2>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:150)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:145)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:531)
	at org.apache.commons.lang3.CharSetUtilsTest.testCount(CharSetUtilsTest.java:107)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

org.apache.commons.lang3.CharSetUtilsTest.testKeep -- Time elapsed: 0.005 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <eo> but was: <ello>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testKeep(CharSetUtilsTest.java:179)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

org.apache.commons.lang3.CharSetUtilsTest.testContainsAny -- Time elapsed: 0.002 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <true> but was: <false>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertTrue.failNotTrue(AssertTrue.java:63)
	at org.junit.jupiter.api.AssertTrue.assertTrue(AssertTrue.java:36)
	at org.junit.jupiter.api.AssertTrue.assertTrue(AssertTrue.java:31)
	at org.junit.jupiter.api.Assertions.assertTrue(Assertions.java:183)
	at org.apache.commons.lang3.CharSetUtilsTest.testContainsAny(CharSetUtilsTest.java:72)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
<shellId: 4 completed with exit code 0>
```

</details>


---

<sub>1m 19s</sub>

### `bash`

**Inspect failing lines and CharSet parsing**

`$ cd /workspace && sed -n '72p;107p;179p' src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java; sed -n '/getInstance(final String... setStrs)/,/^    }/p;/private void add/,/^    }/p' src/main/java/org/apache/commons/lang3/CharSet.java | head -80`

<details>
<summary>16 lines</summary>

```
        assertTrue(CharSetUtils.containsAny("hello", "^a-z"));
        assertEquals(3, CharSetUtils.count("hello", "^l-z"));
        assertEquals(CharSetUtils.delete("hello", "hl"), CharSetUtils.keep("hello", "^hl"));
    public static CharSet getInstance(final String... setStrs) {
        if (setStrs == null) {
            return null;
        }
        if (setStrs.length == 1) {
            final CharSet common = COMMON.get(setStrs[0]);
            if (common != null) {
                return common;
            }
        }
        return new CharSet(setStrs);
    }
<shellId: 5 completed with exit code 0>
```

</details>


---

<sub>1m 47s</sub>

### `bash`

**Fix wrong expectations and rerun**

`$ cd /workspace && f=src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java && sed -i '72s/assertTrue/assertFalse/;107s/assertEquals(3,/assertEquals(2,/;179s/.*/        assertEquals(CharSetUtils.delete("hello", "l"), CharSetUtils.keep("hello", "^l"));/' $f && sed -i '179a\        // negation only applies to the first character following the caret\n        assertEquals("ello", CharSetUtils.keep("hello", "^hl"));' $f && mvn -o -q test -Dtest=CharSetUtilsTest -Drat.skip=true 2>&1 | grep -E "ERROR\]  |Tests run" ; cat target/surefire-reports/*CharSetUtilsTest.txt | head -5`

<details>
<summary>10 lines</summary>

```
[ERROR] Tests run: 7, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.213 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
[ERROR]   CharSetUtilsTest.testCount:108 expected: <4> but was: <3>
[ERROR]   CharSetUtilsTest.testKeep:182 expected: <a-b> but was: <ab>
[ERROR] Tests run: 7, Failures: 2, Errors: 0, Skipped: 0
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 7, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.213 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
org.apache.commons.lang3.CharSetUtilsTest.testCount -- Time elapsed: 0.058 s <<< FAILURE!
<shellId: 6 completed with exit code 0>
```

</details>


---

<sub>2m 13s</sub>

### `bash`

**Fix and rerun**

`$ cd /workspace && f=src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java && sed -i '108s/assertEquals(4,/assertEquals(3,/;182s/.*/        assertEquals("ab", CharSetUtils.keep("a-b", "a-b"));\n        assertEquals("-", CharSetUtils.keep("a-b", "-"));/' $f && mvn -o -q test -Dtest=CharSetUtilsTest -Drat.skip=true 2>&1 | grep -E "ERROR\]  |Tests run" ; head -5 target/surefire-reports/*CharSetUtilsTest.txt; git status --short`

<details>
<summary>10 lines</summary>

```
[ERROR] Tests run: 7, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.101 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
[ERROR]   CharSetUtilsTest.testCount:113 expected: <2> but was: <3>
[ERROR] Tests run: 7, Failures: 1, Errors: 0, Skipped: 0
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 7, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.101 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
org.apache.commons.lang3.CharSetUtilsTest.testCount -- Time elapsed: 0.024 s <<< FAILURE!
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 7 completed with exit code 0>
```

</details>


---

<sub>2m 29s</sub>

### `bash`

**Fix last expectation and rerun**

`$ cd /workspace && f=src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java && sed -n 113p $f && sed -i '113s/assertEquals(2,/assertEquals(3,/' $f && mvn -o -q test -Dtest=CharSetUtilsTest -Drat.skip=true 2>&1 | grep -E "ERROR\]  |Tests run"; head -5 target/surefire-reports/*CharSetUtilsTest.txt`

<details>
<summary>6 lines</summary>

```
        assertEquals(2, CharSetUtils.count("aeaf", "a-e"));
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 7, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.172 s -- in org.apache.commons.lang3.CharSetUtilsTest
<shellId: 8 completed with exit code 0>
```

</details>


---

<sub>2m 33s</sub>

### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`, and all 7 tests in it pass. It covers `containsAny`, `count`, `delete`, `keep`, `squeeze` and the public constructor. No production code changed.

The tests extend `AbstractLangTest` and turn every Javadoc `<pre>` example into an assertion. They also cover:
- null, empty and multi-argument sets
- ranges and their boundary characters
- negation
- case sensitivity
- squeezing repeated and non-adjacent characters

My first draft had several wrong expectations. These two surprised me:
- **Negation:** `^` applies only to the character right after it. `"^hl"` means "not h, plus l", so `keep("hello", "^hl")` returns `"ello"`. I added an assertion documenting this.
- **Ranges:** `"a-b"` is a range, so it doesn't include `-`. A leading `-` is literal.

`mvn -o test` fails the `apache-rat-plugin` check because of unlicensed files that were already there: `AGENTS.md` and `.github/skills/*/SKILL.md`. I ran the tests with `-Drat.skip=true` to get past it.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
