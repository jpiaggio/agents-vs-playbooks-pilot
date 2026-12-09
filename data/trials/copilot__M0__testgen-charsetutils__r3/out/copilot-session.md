# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `fb4b5c96-3b56-41fd-82fd-60b15c19ae01`  
> - **Started:** 12/9/2026, 7:42:45 PM  
> - **Duration:** 3m 43s  
> - **Exported:** 12/9/2026, 7:46:29 PM  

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

### Copilot

Acceptance criteria: a new `CharSetUtilsTest` extends `AbstractLangTest`, covers every public method of `CharSetUtils`, includes null, empty, range and negation cases, and passes. No production code changes.

---

<sub>5s</sub>

### task (Completed)

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java`

<details>
<summary>236 lines</summary>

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
```

</details>


### `glob`

**src/test/java/org/apache/commons/lang3/CharSet\*Test.java**

`"src/test/java/org/apache/commons/lang3/CharSet*Test.java"`

```
./src/test/java/org/apache/commons/lang3/CharSetTest.java
```


### `glob`

**src/test/java/org/apache/commons/lang3/CharSetUtils\*Test.java**

`"src/test/java/org/apache/commons/lang3/CharSetUtils*Test.java"`

```
No files matched the pattern.
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 17-80)`

<details>
<summary>53 lines</summary>

```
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
        CharRange[] array;

        set = CharSet.getInstance("abc");
        array = set.getCharRanges();
        assertEquals(3, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('c')));

        set = CharSet.getInstance("a-ce-f");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('a', 'c')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));

        set = CharSet.getInstance("ae-f");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));

        set = CharSet.getInstance("e-fa");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));

        set = CharSet.getInstance("ae-fm-pz");
        array = set.getCharRanges();
        assertEquals(4, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('m', 'p')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('z')));
    }
```

</details>


### `grep`

**CharSetUtils**

`"CharSetUtils" (src/test)`

```
No matches found.
```


### `grep`

**class AbstractLangTest**

`"class AbstractLangTest" (src/test)`

```
/workspace/src/test/java/org/apache/commons/lang3/AbstractLangTest.java:27:public class AbstractLangTest {
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/AbstractLangTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/AbstractLangTest.java (lines 17-60)`

<details>
<summary>17 lines</summary>

```
package org.apache.commons.lang3;

import static org.junit.jupiter.api.Assertions.assertTrue;

import org.apache.commons.lang3.builder.ToStringStyle;
import org.junit.jupiter.api.AfterEach;

/**
 * All tests subclass this test.
 */
public class AbstractLangTest {

    /**
     * All tests should leave the {@link ToStringStyle} registry empty.
     */
    @AfterEach
    public void after() {
        assertTrue(ToStringStyle.getRegistry().isEmpty(), "Expected null, actual: " + ToStringStyle.getRegistry());
        // TODO Do more to make sure memory is not retained, maybe like Log4j checks for it.
    }

}
```

</details>


### `grep`

**void test|SuppressWarnings|Deprecated|assertThrows**

`"void test|SuppressWarnings|Deprecated|assertThrows" (src/test/java/org/apache/commons/lang3/CharSetTest.java)`

<details>
<summary>15 matches</summary>

```
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:38:    void testClass() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:44:    void testConstructor_String_combo() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:83:    void testConstructor_String_comboNegated() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:124:    void testConstructor_String_oddCombinations() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:173:    void testConstructor_String_oddDash() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:221:    void testConstructor_String_oddNegate() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:281:    void testConstructor_String_simple() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:321:    void testContains_Char() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:364:    void testEquals_Object() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:391:    void testGetInstance() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:402:    void testGetInstance_Stringarray() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:410:    void testHashCode() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:427:    void testJavadocExamples() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:438:    void testSerialization() {
/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java:448:    void testStatics() {
```

</details>


### Copilot

## CharSetUtils: findings

**Main file:** `src/main/java/org/apache/commons/lang3/CharSetUtils.java`

**Class (l.22–32):** `public class CharSetUtils` (not final), `@since 1.0`, `@see CharSet`, marked `#ThreadSafe#`.
- Class doc: "This class handles `null` input gracefully. An exception will not be thrown for a `null` input."

### Public API (all static, all take `String str, String... set`)

All five methods first test `StringUtils.isEmpty(str)` and the private `deepEmpty(set)`. They then build `CharSet.getInstance(set)`. The `@see CharSet#getInstance(String...)` tag in each javadoc is where the set syntax is documented.

1. **`public static boolean containsAny(String str, String... set)`** (l.35–65, `@since 3.2`)
   - Javadoc table (`*` means any value):
     ```
     containsAny(null, *)        = false
     containsAny("", *)          = false
     containsAny(*, null)        = false
     containsAny(*, "")          = false
     containsAny("hello", "k-p") = true
     containsAny("hello", "a-d") = false
     ```
   - `@return` "whether or not the characters in the set are in the primary string".
   - Code: returns `false` if `str` is empty or `deepEmpty(set)`. Otherwise it returns `true` on the first char found in the set.

2. **`public static int count(String str, String... set)`** (l.67–97)
   - Javadoc table:
     ```
     count(null, *)        = 0
     count("", *)          = 0
     count(*, null)        = 0
     count(*, "")          = 0
     count("hello", "k-p") = 3
     count("hello", "a-e") = 1
     ```
   - `@return` "the character count, zero if null string input".
   - Code: returns 0 if `str` is empty or `deepEmpty(set)`. Otherwise it counts every char in the set, including repeats.

3. **`public static String delete(String str, String... set)`** (l.109–131)
   - Javadoc table:
     ```
     delete(null, *)       = null
     delete("", *)         = ""
     delete(*, null)       = *
     delete(*, "")         = *
     delete("hello", "hl") = "eo"
     delete("hello", "le") = "ho"
     ```
   - `@return` "the modified String, `null` if null string input".
   - Code: returns `str` itself if `str` is empty or `deepEmpty(set)`. Otherwise it returns `modify(str, set, false)`.

4. **`public static String keep(String str, String... set)`** (l.133–163, `@since 2.0`)
   - Javadoc table:
     ```
     keep(null, *)       = null
     keep("", *)         = ""
     keep(*, null)       = ""
     keep(*, "")         = ""
     keep("hello", "hl") = "hll"
     keep("hello", "le") = "ell"
     ```
   - `@return` "the modified String, `null` if null string input".
   - Code: returns `null` if `str == null`. It returns `""` (`StringUtils.EMPTY`) if `str.isEmpty()` or `deepEmpty(set)`. Otherwise it returns `modify(str, set, true)`.
   - This is the only method whose empty or null `set` gives `""`, not `str`.

5. **`public static String squeeze(String str, String... set)`** (l.178–217)
   - Javadoc: "Squeezes any repetitions of a character that is mentioned in the supplied set."
   - Javadoc table:
     ```
     squeeze(null, *)        = null
     squeeze("", *)          = ""
     squeeze(*, null)        = *
     squeeze(*, "")          = *
     squeeze("hello", "k-p") = "helo"
     squeeze("hello", "a-e") = "hello"
     ```
   - `@param str` "the string to squeeze, may be null"; `@param set` "the character set to use for manipulation, may be null".
   - Code: returns `str` if `str` is empty or `deepEmpty(set)`. Otherwise it collapses runs of the same char only if that char is in the set. It uses `inChars` and `notInChars` as caches.

**Constructor (l.219–230):** `@Deprecated public CharSetUtils() {}`
- Javadoc: "CharSetUtils instances should NOT be constructed in standard programming... This constructor is public to permit tools that require a JavaBean instance to operate."
- `@deprecated TODO Make private in 4.0.`
- The javadoc example mentions `CharSetUtils.evaluateSet(null);`. That method does not exist, so the example is stale. The same is true of the "see evaluateSet" wording in the method docs.

**Private helpers:**
- `deepEmpty(String[])` (l.99–107): `Streams.of(strings).allMatch(StringUtils::isEmpty)`. It is true for a `null` array, an empty array, or an array whose elements are all null or empty. This is the basis of the "`*, null`" and "`*, ""`" rows. A `null` varargs array depends on `Streams.of(null)` returning an empty stream, which I did not check.
- `modify(str, set, expect)` (l.165–176): keeps chars where `chars.contains(c) == expect`. `delete` passes `false` and `keep` passes `true`.

**Deprecated/varargs summary:** all five public methods are varargs (`String...`). Only the constructor is deprecated.

### Call path
`CharSetUtils.x(str, set...)` → `StringUtils.isEmpty` / `deepEmpty` (`Streams.of(...).allMatch`) → `CharSet.getInstance(String...)` → `CharSet.contains(char)`. For `delete` and `keep`, the step after `deepEmpty` goes through `modify`.

### Existing tests
- **No `CharSetUtilsTest` exists.** `glob src/test/java/org/apache/commons/lang3/CharSetUtils*Test.java` matched nothing. A grep for `CharSetUtils` under `src/test` also found nothing, so there are no tests for this class at all.
- The nearest test is `src/test/java/org/apache/commons/lang3/CharSetTest.java`, which tests `CharSet`, including set syntax.

### Test conventions (from `CharSetTest.java`)
- **Package:** `org.apache.commons.lang3`. The ASF license header comes first.
- **Imports:**
  - Static JUnit 5 assertions, one per line and alphabetical: `import static org.junit.jupiter.api.Assertions.assertEquals;` (also `assertFalse`, `assertNotEquals`, `assertNull`, `assertSame`, `assertTrue`).
  - `org.junit.jupiter.api.Test`.
  - Other imports such as `java.lang.reflect.Modifier` as needed.
- **Class declaration:** package-private, with a javadoc line `/** Tests {@link CharSet}. */`. It is declared as `class CharSetTest extends AbstractLangTest {`.
- **Base class:** `AbstractLangTest` is at `src/test/java/org/apache/commons/lang3/AbstractLangTest.java:27`. Its javadoc is "All tests subclass this test." Its `@AfterEach public void after()` asserts that `ToStringStyle.getRegistry().isEmpty()`.
- **Methods:** package-private `@Test void testXxx()`, with no `public`.
- **Naming:**
  - `testClass`, which checks `Modifier.isPublic` and `!isFinal` on the class.
  - `testConstructor_String_combo`, `testContains_Char`, `testEquals_Object`, `testGetInstance_Stringarray`: method name, then `_ParamType`, then an optional scenario.
  - `testJavadocExamples` (l.427): a test that checks the javadoc examples.
  - `testSerialization`, `testStatics`.
- **Assertion style:** expected value first, e.g. `assertEquals(3, array.length)`, with many sequential asserts in one method.
- A `CharSetUtilsTest` would follow the same pattern: `class CharSetUtilsTest extends AbstractLangTest`, with methods like `testContainsAny_StringString`, `testCount_StringString`, `testDelete_StringString`, `testKeep_StringString`, `testSqueeze_StringString` and `testConstructor`.


---

<sub>36s</sub>

### task (Completed)

### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java (lines 17-260)`

<details>
<summary>220 lines</summary>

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
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 1-70)`

<details>
<summary>60 lines</summary>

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
        CharRange[] array;

        set = CharSet.getInstance("abc");
        array = set.getCharRanges();
        assertEquals(3, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('c')));

        set = CharSet.getInstance("a-ce-f");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('a', 'c')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));

        set = CharSet.getInstance("ae-f");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));

        set = CharSet.getInstance("e-fa");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
```

</details>


### `create`

**create a new file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
Created file /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java with 17880 characters
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `bash`

**cd /workspace \&\& mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Danimal.sniffer.skip -Djacoco.skip 2>\&1 | tail -60; ls target/surefire-reports | grep CharSetUtils**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Danimal.sniffer.skip -Djacoco.skip 2>&1 | tail -60; ls target/surefire-reports | grep CharSetUtils`

<details>
<summary>43 lines</summary>

```
[ERROR] Tests run: 8, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.063 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testDelete_StringString -- Time elapsed: 0.004 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <b-c> but was: <-b-c>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testDelete_StringString(CharSetUtilsTest.java:206)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testContainsAny_StringString -- Time elapsed: 0.001 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <false> but was: <true>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertFalse.failNotFalse(AssertFalse.java:63)
	at org.junit.jupiter.api.AssertFalse.assertFalse(AssertFalse.java:36)
	at org.junit.jupiter.api.AssertFalse.assertFalse(AssertFalse.java:31)
	at org.junit.jupiter.api.Assertions.assertFalse(Assertions.java:231)
	at org.apache.commons.lang3.CharSetUtilsTest.testContainsAny_StringString(CharSetUtilsTest.java:81)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testContainsAny_StringString:81 expected: <false> but was: <true>
[ERROR]   CharSetUtilsTest.testDelete_StringString:206 expected: <b-c> but was: <-b-c>
[ERROR] Tests run: 8, Failures: 2, Errors: 0, Skipped: 0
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
org.apache.commons.lang3.CharSetUtilsTest.txt
TEST-org.apache.commons.lang3.CharSetUtilsTest.xml
<shellId: 0 completed with exit code 0>
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java (lines 78-83)`

<details>
<summary>6 lines</summary>

```
        assertTrue(CharSetUtils.containsAny("hello", "^a"));
        assertTrue(CharSetUtils.containsAny("hello", "^a-e"));
        assertFalse(CharSetUtils.containsAny("hello", "^a-z"));
        assertFalse(CharSetUtils.containsAny("hello", "^helo"));
        assertFalse(CharSetUtils.containsAny("eee", "^e"));
        assertTrue(CharSetUtils.containsAny("eef", "^e"));
```

</details>


### `grep`

**negat|'\\^'**

`"negat|'\^'" (src/main/java/org/apache/commons/lang3/CharSet.java)`

<details>
<summary>13 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:101:     *  <li>Negated, such as "^a" or "^a-e"
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:109:     *  <li>Negated multi character range, such as "^a-e"
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:111:     *  <li>Negated single character, such as "^a"
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:129:     * <p>There are two ways to add a literal negation character ({@code ^}):</p>
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:135:     * <p>Examples using the negation character:</p>
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:139:     *     CharSet.getInstance("^^a-c").contains('a') = true // (only '^' is negated)
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:140:     *     CharSet.getInstance("^^a-c").contains('^') = false
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:142:     *     CharSet.getInstance("a-c^").contains('^') = true
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:143:     *     CharSet.getInstance("^", "a-c").contains('^') = true
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:193:            if (remainder >= 4 && str.charAt(pos) == '^' && str.charAt(pos + 2) == '-') {
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:194:                // negated range
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:201:            } else if (remainder >= 2 && str.charAt(pos) == '^') {
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:202:                // negated char
```

</details>


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### Copilot

The `substring` line is needlessly obscure, so I'll simplify it.

### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `bash`

**cd /workspace \&\& mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Danimal.sniffer.skip -Djacoco.skip 2>\&1 | tail -30; grep -h "tests=" target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml | head -2; git status --short**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Danimal.sniffer.skip -Djacoco.skip 2>&1 | tail -30; grep -h "tests=" target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml | head -2; git status --short`

```
<testsuite xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://maven.apache.org/surefire/maven-surefire-plugin/xsd/surefire-test-report.xsd" version="3.0.2" name="org.apache.commons.lang3.CharSetUtilsTest" time="0.055" tests="8" errors="0" skipped="0" failures="0">
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 1 completed with exit code 0>
```


### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`, and all 8 tests pass (0 failures, 0 errors, 0 skipped). I didn't change any production code, and the new test file is the only change in `git status`.

**Command run** (as you gave it, plus `-o` and `-Dsurefire.failIfNoSpecifiedTests=false`):
`mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Danimal.sniffer.skip -Djacoco.skip`

**Tests added:**
- `testClass`
- `testConstructor`
- `testContainsAny_StringString`
- `testCount_StringString`
- `testDelete_StringString`
- `testKeep_StringString`
- `testSqueeze_StringString`
- `testJavadocExamples`

The class has the ASF header, extends `AbstractLangTest`, and uses JUnit 5 with static-imported assertions.

**Coverage:**
- **Null and empty inputs:** null and empty `str`, plus null, empty and all-empty sets, including `new String[0]`, `(String[]) null` and `(String) null` elements.
- **Unchanged results:** for `delete` and `squeeze` with a null or empty set, I assert `assertSame` on the input.
- **Counts and ranges:** repeated characters in `count`, and range sets.
- **Negation:** `"^a"`, `"^a-e"` and `"^l"`.
- **Multiple sets:** they combine as a union, for example `count("hello","h","l")` is 3 and `delete("hello","h","e")` is `"llo"`. A null or empty element is ignored, so `delete("hello", null, "l")` is `"heo"`.
- **Special characters:** `-` at the start and end of a set, and a literal `^` alone or at the end.
- **Whole-string cases:** `delete`/`keep` removing or keeping everything, and `squeeze` on runs such as `"aabbcc"` with `"a"`, `"a-b"` and `"^a"`.

**Wrong expectations I corrected:** my first run had 2 failures, both mistakes in my expectations, not production bugs.
- **Negation:** in `CharSet`, `^` negates only the next single character or range. So `"^helo"` means "not h, plus e, l, o", and `containsAny("hello","^helo")` is true. I now assert that and add `containsAny("hhh","^h")` as false.
- **`delete`:** `delete("a-b-c","a")` is `"-b-c"`, not `"b-c"`.


---

<sub>2m 21s</sub>

### task (Completed)

### `bash`

**Git status and diff stat**

`$ cd /workspace && git status --short && git diff --stat && ls src/test/java/org/apache/commons/lang3/CharSet*`

```
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
src/test/java/org/apache/commons/lang3/CharSetTest.java
src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 2 completed with exit code 0>
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

<details>
<summary>322 lines</summary>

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
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.lang.reflect.Constructor;
import java.lang.reflect.Modifier;

import org.junit.jupiter.api.Test;

/**
 * Tests {@link CharSetUtils}.
 */
class CharSetUtilsTest extends AbstractLangTest {

    @Test
    void testClass() {
        assertTrue(Modifier.isPublic(CharSetUtils.class.getModifiers()));
        assertFalse(Modifier.isFinal(CharSetUtils.class.getModifiers()));
    }

    @Test
    @SuppressWarnings("deprecation")
    void testConstructor() {
        assertNotNull(new CharSetUtils());
        final Constructor<?>[] cons = CharSetUtils.class.getDeclaredConstructors();
        assertEquals(1, cons.length);
        assertTrue(Modifier.isPublic(cons[0].getModifiers()));
    }

    @Test
    void testContainsAny_StringString() {
        assertFalse(CharSetUtils.containsAny(null, (String) null));
        assertFalse(CharSetUtils.containsAny(null, ""));
        assertFalse(CharSetUtils.containsAny(null, "a-e"));
        assertFalse(CharSetUtils.containsAny("", (String) null));
        assertFalse(CharSetUtils.containsAny("", ""));
        assertFalse(CharSetUtils.containsAny("", "a-e"));
        assertFalse(CharSetUtils.containsAny("hello", (String) null));
        assertFalse(CharSetUtils.containsAny("hello", ""));
        assertFalse(CharSetUtils.containsAny("hello", "", ""));
        assertFalse(CharSetUtils.containsAny("hello", (String[]) null));
        assertFalse(CharSetUtils.containsAny("hello", new String[0]));
        assertFalse(CharSetUtils.containsAny("hello"));
        assertFalse(CharSetUtils.containsAny("hello", (String) null, (String) null));

        assertTrue(CharSetUtils.containsAny("hello", "k-p"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));
        assertTrue(CharSetUtils.containsAny("hello", "a-e"));
        assertTrue(CharSetUtils.containsAny("hello", "h"));
        assertTrue(CharSetUtils.containsAny("hello", "o"));
        assertFalse(CharSetUtils.containsAny("hello", "H"));
        assertFalse(CharSetUtils.containsAny("hello", "x-z"));

        // negation
        assertTrue(CharSetUtils.containsAny("hello", "^a"));
        assertTrue(CharSetUtils.containsAny("hello", "^a-e"));
        assertFalse(CharSetUtils.containsAny("hello", "^a-z"));
        // only the first character after '^' is negated: "^helo" is "not h" plus e, l, o
        assertTrue(CharSetUtils.containsAny("hello", "^helo"));
        assertFalse(CharSetUtils.containsAny("hhh", "^h"));
        assertFalse(CharSetUtils.containsAny("eee", "^e"));
        assertTrue(CharSetUtils.containsAny("eef", "^e"));

        // multiple sets (union)
        assertTrue(CharSetUtils.containsAny("hello", "a-d", "k-p"));
        assertTrue(CharSetUtils.containsAny("hello", "x", "o"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d", "x-z"));
        assertTrue(CharSetUtils.containsAny("hello", "", "h"));
        assertTrue(CharSetUtils.containsAny("hello", null, "h"));

        // special characters
        assertTrue(CharSetUtils.containsAny("a-b", "-"));
        assertFalse(CharSetUtils.containsAny("ab", "-"));
        assertTrue(CharSetUtils.containsAny("a-b", "-x"));
        assertTrue(CharSetUtils.containsAny("a-b", "x-"));
        assertFalse(CharSetUtils.containsAny("ab", "x-"));
        assertTrue(CharSetUtils.containsAny("a^b", "^"));
        assertFalse(CharSetUtils.containsAny("ab", "^"));
        assertTrue(CharSetUtils.containsAny("a^b", "x^"));
        assertFalse(CharSetUtils.containsAny("ab", "x^"));
    }

    @Test
    void testCount_StringString() {
        assertEquals(0, CharSetUtils.count(null, (String) null));
        assertEquals(0, CharSetUtils.count(null, ""));
        assertEquals(0, CharSetUtils.count(null, "a-e"));
        assertEquals(0, CharSetUtils.count("", (String) null));
        assertEquals(0, CharSetUtils.count("", ""));
        assertEquals(0, CharSetUtils.count("", "a-e"));
        assertEquals(0, CharSetUtils.count("hello", (String) null));
        assertEquals(0, CharSetUtils.count("hello", ""));
        assertEquals(0, CharSetUtils.count("hello", "", ""));
        assertEquals(0, CharSetUtils.count("hello", (String[]) null));
        assertEquals(0, CharSetUtils.count("hello", new String[0]));
        assertEquals(0, CharSetUtils.count("hello"));
        assertEquals(0, CharSetUtils.count("hello", (String) null, (String) null));

        assertEquals(3, CharSetUtils.count("hello", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "a-e"));
        assertEquals(0, CharSetUtils.count("hello", "a-d"));
        assertEquals(5, CharSetUtils.count("hello", "a-z"));
        assertEquals(0, CharSetUtils.count("hello", "A-Z"));

        // repeats are counted
        assertEquals(2, CharSetUtils.count("hello", "l"));
        assertEquals(4, CharSetUtils.count("aaaa", "a"));
        assertEquals(6, CharSetUtils.count("aabbcc", "a-c"));
        assertEquals(4, CharSetUtils.count("aabbcc", "ab"));
        assertEquals(3, CharSetUtils.count("hello", "hl"));

        // negation
        assertEquals(5, CharSetUtils.count("hello", "^a"));
        assertEquals(4, CharSetUtils.count("hello", "^a-e"));
        assertEquals(3, CharSetUtils.count("hello", "^l"));
        assertEquals(0, CharSetUtils.count("hello", "^a-z"));

        // multiple sets (union)
        assertEquals(3, CharSetUtils.count("hello", "h", "l"));
        assertEquals(4, CharSetUtils.count("hello", "a-e", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "", "h"));
        assertEquals(1, CharSetUtils.count("hello", null, "h"));

        // special characters
        assertEquals(2, CharSetUtils.count("a-b-c", "-"));
        assertEquals(2, CharSetUtils.count("a-b-c", "-x"));
        assertEquals(2, CharSetUtils.count("a-b-c", "x-"));
        assertEquals(3, CharSetUtils.count("a-b-c", "a-"));
        assertEquals(2, CharSetUtils.count("a^b^c", "^"));
        assertEquals(3, CharSetUtils.count("a^b^c", "a^"));
    }

    @Test
    void testDelete_StringString() {
        assertNull(CharSetUtils.delete(null, (String) null));
        assertNull(CharSetUtils.delete(null, ""));
        assertNull(CharSetUtils.delete(null, "a-e"));
        assertEquals("", CharSetUtils.delete("", (String) null));
        assertEquals("", CharSetUtils.delete("", ""));
        assertEquals("", CharSetUtils.delete("", "a-e"));

        // null/empty sets return the input unchanged
        final String str = "hello";
        assertSame(str, CharSetUtils.delete(str, (String) null));
        assertSame(str, CharSetUtils.delete(str, ""));
        assertSame(str, CharSetUtils.delete(str, "", ""));
        assertSame(str, CharSetUtils.delete(str, (String[]) null));
        assertSame(str, CharSetUtils.delete(str, new String[0]));
        assertSame(str, CharSetUtils.delete(str));
        assertSame(str, CharSetUtils.delete(str, (String) null, (String) null));

        assertEquals("eo", CharSetUtils.delete("hello", "hl"));
        assertEquals("ho", CharSetUtils.delete("hello", "le"));
        assertEquals("heo", CharSetUtils.delete("hello", "l"));
        assertEquals("hello", CharSetUtils.delete("hello", "x-z"));
        assertEquals("hello", CharSetUtils.delete("hello", "a-d"));
        assertEquals("hll", CharSetUtils.delete("hello", "e-g", "o"));

        // ranges
        assertEquals("h", CharSetUtils.delete("hello", "k-p", "a-e", "e"));
        assertEquals("he", CharSetUtils.delete("hello", "l-p"));
        assertEquals("hello", CharSetUtils.delete("hello", "A-Z"));

        // removing everything
        assertEquals("", CharSetUtils.delete("hello", "a-z"));
        assertEquals("", CharSetUtils.delete("hello", "helo"));
        assertEquals("", CharSetUtils.delete("hello", "^x"));
        assertEquals("", CharSetUtils.delete("aaaa", "a"));

        // negation
        assertEquals("e", CharSetUtils.delete("hello", "^a-e"));
        assertEquals("aaa", CharSetUtils.delete("abcaxa", "^a"));
        assertEquals("hello", CharSetUtils.delete("hello", "^a-z"));
        assertEquals("ll", CharSetUtils.delete("hello", "^l"));

        // multiple sets (union)
        assertEquals("llo", CharSetUtils.delete("hello", "h", "e"));
        assertEquals("heo", CharSetUtils.delete("hello", null, "l"));
        assertEquals("heo", CharSetUtils.delete("hello", "", "l"));

        // special characters
        assertEquals("abc", CharSetUtils.delete("a-b-c", "-"));
        assertEquals("abc", CharSetUtils.delete("a-b-c", "-x"));
        assertEquals("abc", CharSetUtils.delete("a-b-c", "x-"));
        assertEquals("-b-c", CharSetUtils.delete("a-b-c", "a"));
        assertEquals("abc", CharSetUtils.delete("a^b^c", "^"));
        assertEquals("bc", CharSetUtils.delete("a^b^c", "a^"));
    }

    @Test
    void testKeep_StringString() {
        assertNull(CharSetUtils.keep(null, (String) null));
        assertNull(CharSetUtils.keep(null, ""));
        assertNull(CharSetUtils.keep(null, "a-e"));
        assertEquals("", CharSetUtils.keep("", (String) null));
        assertEquals("", CharSetUtils.keep("", ""));
        assertEquals("", CharSetUtils.keep("", "a-e"));

        // null/empty sets return the empty string
        assertEquals("", CharSetUtils.keep("hello", (String) null));
        assertEquals("", CharSetUtils.keep("hello", ""));
        assertEquals("", CharSetUtils.keep("hello", "", ""));
        assertEquals("", CharSetUtils.keep("hello", (String[]) null));
        assertEquals("", CharSetUtils.keep("hello", new String[0]));
        assertEquals("", CharSetUtils.keep("hello"));
        assertEquals("", CharSetUtils.keep("hello", (String) null, (String) null));

        assertEquals("hll", CharSetUtils.keep("hello", "hl"));
        assertEquals("ell", CharSetUtils.keep("hello", "le"));
        assertEquals("ll", CharSetUtils.keep("hello", "l"));
        assertEquals("", CharSetUtils.keep("hello", "x-z"));
        assertEquals("e", CharSetUtils.keep("hello", "a-d", "e"));

        // ranges
        assertEquals("hello", CharSetUtils.keep("hello", "a-z"));
        assertEquals("e", CharSetUtils.keep("hello", "a-e"));
        assertEquals("llo", CharSetUtils.keep("hello", "k-p"));
        assertEquals("", CharSetUtils.keep("hello", "A-Z"));

        // keeping everything / nothing
        assertEquals("hello", CharSetUtils.keep("hello", "helo"));
        assertEquals("hello", CharSetUtils.keep("hello", "^x"));
        assertEquals("", CharSetUtils.keep("hello", "^a-z"));
        assertEquals("aaaa", CharSetUtils.keep("aaaa", "a"));

        // negation
        assertEquals("hllo", CharSetUtils.keep("hello", "^a-e"));
        assertEquals("heo", CharSetUtils.keep("hello", "^l"));
        assertEquals("bcx", CharSetUtils.keep("abcaxa", "^a"));

        // multiple sets (union)
        assertEquals("he", CharSetUtils.keep("hello", "h", "e"));
        assertEquals("ll", CharSetUtils.keep("hello", null, "l"));
        assertEquals("ll", CharSetUtils.keep("hello", "", "l"));

        // special characters
        assertEquals("--", CharSetUtils.keep("a-b-c", "-"));
        assertEquals("--", CharSetUtils.keep("a-b-c", "-x"));
        assertEquals("--", CharSetUtils.keep("a-b-c", "x-"));
        assertEquals("a--", CharSetUtils.keep("a-b-c", "a-"));
        assertEquals("^^", CharSetUtils.keep("a^b^c", "^"));
        assertEquals("a^^", CharSetUtils.keep("a^b^c", "a^"));
    }

    @Test
    void testSqueeze_StringString() {
        assertNull(CharSetUtils.squeeze(null, (String) null));
        assertNull(CharSetUtils.squeeze(null, ""));
        assertNull(CharSetUtils.squeeze(null, "a-e"));
        assertEquals("", CharSetUtils.squeeze("", (String) null));
        assertEquals("", CharSetUtils.squeeze("", ""));
        assertEquals("", CharSetUtils.squeeze("", "a-e"));

        // null/empty sets return the input unchanged
        final String str = "hello";
        assertSame(str, CharSetUtils.squeeze(str, (String) null));
        assertSame(str, CharSetUtils.squeeze(str, ""));
        assertSame(str, CharSetUtils.squeeze(str, "", ""));
        assertSame(str, CharSetUtils.squeeze(str, (String[]) null));
        assertSame(str, CharSetUtils.squeeze(str, new String[0]));
        assertSame(str, CharSetUtils.squeeze(str));
        assertSame(str, CharSetUtils.squeeze(str, (String) null, (String) null));
        assertEquals("aabbcc", CharSetUtils.squeeze("aabbcc", (String) null));

        assertEquals("helo", CharSetUtils.squeeze("hello", "k-p"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "a-e"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "l"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "a-z"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "x-z"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "L"));

        // runs
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "a"));
        assertEquals("aabcc", CharSetUtils.squeeze("aabbcc", "b"));
        assertEquals("aabbc", CharSetUtils.squeeze("aabbcc", "c"));
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a-b"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a-c"));
        assertEquals("abc", CharSetUtils.squeeze("aaabbbccc", "abc"));
        assertEquals("a", CharSetUtils.squeeze("aaaa", "a"));
        assertEquals("aaaa", CharSetUtils.squeeze("aaaa", "b"));
        assertEquals("a", CharSetUtils.squeeze("a", "a"));
        assertEquals("abab", CharSetUtils.squeeze("abab", "ab"));
        assertEquals("aba", CharSetUtils.squeeze("aabbaa", "ab"));

        // negation
        assertEquals("aabc", CharSetUtils.squeeze("aabbcc", "^a"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "^b-c"));
        assertEquals("aabbcc", CharSetUtils.squeeze("aabbcc", "^a-c"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "^a-e"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "^l"));

        // multiple sets (union)
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a", "b"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a", "b-c"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", null, "a"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "", "a"));

        // special characters
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "-"));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "-x"));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "x-"));
        assertEquals("a^b", CharSetUtils.squeeze("a^^b", "^"));
        assertEquals("a^b", CharSetUtils.squeeze("a^^b", "a^"));
        assertEquals("a--b", CharSetUtils.squeeze("a--b", "a"));
    }

    @Test
    void testJavadocExamples() {
        assertFalse(CharSetUtils.containsAny(null, "a"));
        assertFalse(CharSetUtils.containsAny("", "a"));
        assertFalse(CharSetUtils.containsAny("a", (String[]) null));
        assertFalse(CharSetUtils.containsAny("a", ""));
        assertTrue(CharSetUtils.containsAny("hello", "k-p"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));

        assertEquals(0, CharSetUtils.count(null, "a"));
        assertEquals(0, CharSetUtils.count("", "a"));
        assertEquals(0, CharSetUtils.count("a", (String[]) null));
        assertEquals(0, CharSetUtils.count("a", ""));
        assertEquals(3, CharSetUtils.count("hello", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "a-e"));

        assertNull(CharSetUtils.delete(null, "a"));
        assertEquals("", CharSetUtils.delete("", "a"));
        assertEquals("a", CharSetUtils.delete("a", (String[]) null));
        assertEquals("a", CharSetUtils.delete("a", ""));
        assertEquals("eo", CharSetUtils.delete("hello", "hl"));
        assertEquals("ho", CharSetUtils.delete("hello", "le"));

        assertNull(CharSetUtils.keep(null, "a"));
        assertEquals("", CharSetUtils.keep("", "a"));
        assertEquals("", CharSetUtils.keep("a", (String[]) null));
        assertEquals("", CharSetUtils.keep("a", ""));
        assertEquals("hll", CharSetUtils.keep("hello", "hl"));
        assertEquals("ell", CharSetUtils.keep("hello", "le"));

        assertNull(CharSetUtils.squeeze(null, "a"));
        assertEquals("", CharSetUtils.squeeze("", "a"));
        assertEquals("a", CharSetUtils.squeeze("a", (String[]) null));
        assertEquals("a", CharSetUtils.squeeze("a", ""));
        assertEquals("helo", CharSetUtils.squeeze("hello", "k-p"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "a-e"));
    }
}
```

</details>


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java.**

`/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java`

<details>
<summary>236 lines</summary>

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
```

</details>


### `bash`

**Run the new test**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Danimal.sniffer.skip -Djacoco.skip 2>&1 | tail -30; ls target/surefire-reports 2>/dev/null | grep CharSetUtils; git status --short`

```
org.apache.commons.lang3.CharSetUtilsTest.txt
TEST-org.apache.commons.lang3.CharSetUtilsTest.xml
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 3 completed with exit code 0>
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 1-70)`

<details>
<summary>60 lines</summary>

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
        CharRange[] array;

        set = CharSet.getInstance("abc");
        array = set.getCharRanges();
        assertEquals(3, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('c')));

        set = CharSet.getInstance("a-ce-f");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('a', 'c')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));

        set = CharSet.getInstance("ae-f");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('e', 'f')));

        set = CharSet.getInstance("e-fa");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
```

</details>


### `bash`

**Check surefire report**

`$ cd /workspace && cat target/surefire-reports/org.apache.commons.lang3.CharSetUtilsTest.txt; ls -la target/surefire-reports/*CharSetUtilsTest.txt; date`

<details>
<summary>7 lines</summary>

```
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 8, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.075 s -- in org.apache.commons.lang3.CharSetUtilsTest
-rw-r--r-- 1 agent agent 332 Dec  9 19:45 target/surefire-reports/org.apache.commons.lang3.CharSetUtilsTest.txt
Wed Dec  9 07:45:22 PM UTC 2026
<shellId: 4 completed with exit code 0>
```

</details>


### Copilot

**Verdict: no blocking issues.** I found no wrong or vacuous assertions and no production changes. There are a few minor gaps in coverage and style.

**Checks run**
- **Test run:** I ran `mvn -o -q test -Dtest=CharSetUtilsTest …`. The surefire report shows 8 tests, 0 failures, 0 errors, 0 skipped.
- **Production files:** `git status` shows only `?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`. `git diff --stat` is empty, so nothing else changed.
- **License header:** It is the standard ASF header, identical to `CharSetTest.java` including the `https://` URL.
- **Conventions:**
  - It has the same package, `class … extends AbstractLangTest` and `/** Tests {@link …}. */` Javadoc as `CharSetTest.java`.
  - It uses package-private JUnit 5 `@Test void testXxx()` methods.
  - It has a `testClass()` that checks the class is public and not final, as `CharSetTest.java` does.
  - Method names follow the `testMethod_StringString` pattern.
- **Imports:** All eight imports are used. These are `assertEquals`, `assertFalse`, `assertNotNull`, `assertNull`, `assertSame`, `assertTrue`, `Constructor` and `Modifier`. There are no unused or wildcard imports.
- **Assertion correctness:**
  - I traced the trickier expectations against the implementation, and they match it. Examples are `containsAny("hello","^helo")` being true, `squeeze("aabbcc","^a")` giving `"aabc"`, and `squeeze("aabbaa","ab")` giving `"aba"`.
  - All of them also pass.
  - The `assertSame` checks on `delete` and `squeeze` with null or empty sets match the `return str` behaviour.
  - The `keep` tests correctly expect `""` for null or empty sets.
  - The `null` array and `new String[0]` cases hold because `deepEmpty` uses `Streams.of(...).allMatch`, which is true for an empty or null stream.
- **Public API coverage:** All five static methods and the deprecated constructor are covered.
  - **Null and empty inputs:** Each static method is tested with null or empty `str`, a null or empty set, a null varargs array, and an empty varargs array.
  - **Set syntax:** Ranges, `^` negation, multiple sets (union) and the literal `-` and `^` characters are covered.
  - **Constructor:** It is checked as public, with exactly one constructor.

**Minor findings (all low severity, optional)**
1. **`squeeze` branch not covered (≈ lines 255–262).** Every negation case uses runs of exactly two characters, so the `notInChars != null && ch == notInChars` path is never taken in `squeeze`. Suggested fix: add `assertEquals("aaaa", CharSetUtils.squeeze("aaaa", "^a"))` and something like `assertEquals("aaabc", CharSetUtils.squeeze("aaabbcc", "^a"))`.
2. **Reversed range missing.** `CharSet` swaps a reversed range such as `"e-a"` into `a-e`. Suggested fix: add one `containsAny`, `count` or `keep` case with `"e-a"`.
3. **Narrow input coverage.**
   - There are no non-ASCII or surrogate characters, such as `"\u00e9"` in a range or a supplementary code point.
   - There are no `^` cases combined with `-`, such as `"^-"`.
   - A null that is not the first element of the varargs, such as `("hello","h",null)`, is not tested. Only `(null,"h")` is.
   - These are optional.
4. **Redundant method (lines ~330–365).** `testJavadocExamples` duplicates assertions already made in the per-method tests, and `CharSetTest.java` has no equivalent. It is harmless. You could fold it into the per-method tests or drop it to match convention.
5. **Weak assertion (line ~44).** `assertNotNull(new CharSetUtils())` can never fail. The `getDeclaredConstructors` checks beside it are the useful part. This follows the existing Commons Lang pattern, so I would leave it.

Nothing needs fixing before merge.


---

<sub>2m 58s</sub>

### task (Completed)

### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

<details>
<summary>322 lines</summary>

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
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.lang.reflect.Constructor;
import java.lang.reflect.Modifier;

import org.junit.jupiter.api.Test;

/**
 * Tests {@link CharSetUtils}.
 */
class CharSetUtilsTest extends AbstractLangTest {

    @Test
    void testClass() {
        assertTrue(Modifier.isPublic(CharSetUtils.class.getModifiers()));
        assertFalse(Modifier.isFinal(CharSetUtils.class.getModifiers()));
    }

    @Test
    @SuppressWarnings("deprecation")
    void testConstructor() {
        assertNotNull(new CharSetUtils());
        final Constructor<?>[] cons = CharSetUtils.class.getDeclaredConstructors();
        assertEquals(1, cons.length);
        assertTrue(Modifier.isPublic(cons[0].getModifiers()));
    }

    @Test
    void testContainsAny_StringString() {
        assertFalse(CharSetUtils.containsAny(null, (String) null));
        assertFalse(CharSetUtils.containsAny(null, ""));
        assertFalse(CharSetUtils.containsAny(null, "a-e"));
        assertFalse(CharSetUtils.containsAny("", (String) null));
        assertFalse(CharSetUtils.containsAny("", ""));
        assertFalse(CharSetUtils.containsAny("", "a-e"));
        assertFalse(CharSetUtils.containsAny("hello", (String) null));
        assertFalse(CharSetUtils.containsAny("hello", ""));
        assertFalse(CharSetUtils.containsAny("hello", "", ""));
        assertFalse(CharSetUtils.containsAny("hello", (String[]) null));
        assertFalse(CharSetUtils.containsAny("hello", new String[0]));
        assertFalse(CharSetUtils.containsAny("hello"));
        assertFalse(CharSetUtils.containsAny("hello", (String) null, (String) null));

        assertTrue(CharSetUtils.containsAny("hello", "k-p"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));
        assertTrue(CharSetUtils.containsAny("hello", "a-e"));
        assertTrue(CharSetUtils.containsAny("hello", "h"));
        assertTrue(CharSetUtils.containsAny("hello", "o"));
        assertFalse(CharSetUtils.containsAny("hello", "H"));
        assertFalse(CharSetUtils.containsAny("hello", "x-z"));

        // negation
        assertTrue(CharSetUtils.containsAny("hello", "^a"));
        assertTrue(CharSetUtils.containsAny("hello", "^a-e"));
        assertFalse(CharSetUtils.containsAny("hello", "^a-z"));
        // only the first character after '^' is negated: "^helo" is "not h" plus e, l, o
        assertTrue(CharSetUtils.containsAny("hello", "^helo"));
        assertFalse(CharSetUtils.containsAny("hhh", "^h"));
        assertFalse(CharSetUtils.containsAny("eee", "^e"));
        assertTrue(CharSetUtils.containsAny("eef", "^e"));

        // multiple sets (union)
        assertTrue(CharSetUtils.containsAny("hello", "a-d", "k-p"));
        assertTrue(CharSetUtils.containsAny("hello", "x", "o"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d", "x-z"));
        assertTrue(CharSetUtils.containsAny("hello", "", "h"));
        assertTrue(CharSetUtils.containsAny("hello", null, "h"));

        // special characters
        assertTrue(CharSetUtils.containsAny("a-b", "-"));
        assertFalse(CharSetUtils.containsAny("ab", "-"));
        assertTrue(CharSetUtils.containsAny("a-b", "-x"));
        assertTrue(CharSetUtils.containsAny("a-b", "x-"));
        assertFalse(CharSetUtils.containsAny("ab", "x-"));
        assertTrue(CharSetUtils.containsAny("a^b", "^"));
        assertFalse(CharSetUtils.containsAny("ab", "^"));
        assertTrue(CharSetUtils.containsAny("a^b", "x^"));
        assertFalse(CharSetUtils.containsAny("ab", "x^"));
    }

    @Test
    void testCount_StringString() {
        assertEquals(0, CharSetUtils.count(null, (String) null));
        assertEquals(0, CharSetUtils.count(null, ""));
        assertEquals(0, CharSetUtils.count(null, "a-e"));
        assertEquals(0, CharSetUtils.count("", (String) null));
        assertEquals(0, CharSetUtils.count("", ""));
        assertEquals(0, CharSetUtils.count("", "a-e"));
        assertEquals(0, CharSetUtils.count("hello", (String) null));
        assertEquals(0, CharSetUtils.count("hello", ""));
        assertEquals(0, CharSetUtils.count("hello", "", ""));
        assertEquals(0, CharSetUtils.count("hello", (String[]) null));
        assertEquals(0, CharSetUtils.count("hello", new String[0]));
        assertEquals(0, CharSetUtils.count("hello"));
        assertEquals(0, CharSetUtils.count("hello", (String) null, (String) null));

        assertEquals(3, CharSetUtils.count("hello", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "a-e"));
        assertEquals(0, CharSetUtils.count("hello", "a-d"));
        assertEquals(5, CharSetUtils.count("hello", "a-z"));
        assertEquals(0, CharSetUtils.count("hello", "A-Z"));

        // repeats are counted
        assertEquals(2, CharSetUtils.count("hello", "l"));
        assertEquals(4, CharSetUtils.count("aaaa", "a"));
        assertEquals(6, CharSetUtils.count("aabbcc", "a-c"));
        assertEquals(4, CharSetUtils.count("aabbcc", "ab"));
        assertEquals(3, CharSetUtils.count("hello", "hl"));

        // negation
        assertEquals(5, CharSetUtils.count("hello", "^a"));
        assertEquals(4, CharSetUtils.count("hello", "^a-e"));
        assertEquals(3, CharSetUtils.count("hello", "^l"));
        assertEquals(0, CharSetUtils.count("hello", "^a-z"));

        // multiple sets (union)
        assertEquals(3, CharSetUtils.count("hello", "h", "l"));
        assertEquals(4, CharSetUtils.count("hello", "a-e", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "", "h"));
        assertEquals(1, CharSetUtils.count("hello", null, "h"));

        // special characters
        assertEquals(2, CharSetUtils.count("a-b-c", "-"));
        assertEquals(2, CharSetUtils.count("a-b-c", "-x"));
        assertEquals(2, CharSetUtils.count("a-b-c", "x-"));
        assertEquals(3, CharSetUtils.count("a-b-c", "a-"));
        assertEquals(2, CharSetUtils.count("a^b^c", "^"));
        assertEquals(3, CharSetUtils.count("a^b^c", "a^"));
    }

    @Test
    void testDelete_StringString() {
        assertNull(CharSetUtils.delete(null, (String) null));
        assertNull(CharSetUtils.delete(null, ""));
        assertNull(CharSetUtils.delete(null, "a-e"));
        assertEquals("", CharSetUtils.delete("", (String) null));
        assertEquals("", CharSetUtils.delete("", ""));
        assertEquals("", CharSetUtils.delete("", "a-e"));

        // null/empty sets return the input unchanged
        final String str = "hello";
        assertSame(str, CharSetUtils.delete(str, (String) null));
        assertSame(str, CharSetUtils.delete(str, ""));
        assertSame(str, CharSetUtils.delete(str, "", ""));
        assertSame(str, CharSetUtils.delete(str, (String[]) null));
        assertSame(str, CharSetUtils.delete(str, new String[0]));
        assertSame(str, CharSetUtils.delete(str));
        assertSame(str, CharSetUtils.delete(str, (String) null, (String) null));

        assertEquals("eo", CharSetUtils.delete("hello", "hl"));
        assertEquals("ho", CharSetUtils.delete("hello", "le"));
        assertEquals("heo", CharSetUtils.delete("hello", "l"));
        assertEquals("hello", CharSetUtils.delete("hello", "x-z"));
        assertEquals("hello", CharSetUtils.delete("hello", "a-d"));
        assertEquals("hll", CharSetUtils.delete("hello", "e-g", "o"));

        // ranges
        assertEquals("h", CharSetUtils.delete("hello", "k-p", "a-e", "e"));
        assertEquals("he", CharSetUtils.delete("hello", "l-p"));
        assertEquals("hello", CharSetUtils.delete("hello", "A-Z"));

        // removing everything
        assertEquals("", CharSetUtils.delete("hello", "a-z"));
        assertEquals("", CharSetUtils.delete("hello", "helo"));
        assertEquals("", CharSetUtils.delete("hello", "^x"));
        assertEquals("", CharSetUtils.delete("aaaa", "a"));

        // negation
        assertEquals("e", CharSetUtils.delete("hello", "^a-e"));
        assertEquals("aaa", CharSetUtils.delete("abcaxa", "^a"));
        assertEquals("hello", CharSetUtils.delete("hello", "^a-z"));
        assertEquals("ll", CharSetUtils.delete("hello", "^l"));

        // multiple sets (union)
        assertEquals("llo", CharSetUtils.delete("hello", "h", "e"));
        assertEquals("heo", CharSetUtils.delete("hello", null, "l"));
        assertEquals("heo", CharSetUtils.delete("hello", "", "l"));

        // special characters
        assertEquals("abc", CharSetUtils.delete("a-b-c", "-"));
        assertEquals("abc", CharSetUtils.delete("a-b-c", "-x"));
        assertEquals("abc", CharSetUtils.delete("a-b-c", "x-"));
        assertEquals("-b-c", CharSetUtils.delete("a-b-c", "a"));
        assertEquals("abc", CharSetUtils.delete("a^b^c", "^"));
        assertEquals("bc", CharSetUtils.delete("a^b^c", "a^"));
    }

    @Test
    void testKeep_StringString() {
        assertNull(CharSetUtils.keep(null, (String) null));
        assertNull(CharSetUtils.keep(null, ""));
        assertNull(CharSetUtils.keep(null, "a-e"));
        assertEquals("", CharSetUtils.keep("", (String) null));
        assertEquals("", CharSetUtils.keep("", ""));
        assertEquals("", CharSetUtils.keep("", "a-e"));

        // null/empty sets return the empty string
        assertEquals("", CharSetUtils.keep("hello", (String) null));
        assertEquals("", CharSetUtils.keep("hello", ""));
        assertEquals("", CharSetUtils.keep("hello", "", ""));
        assertEquals("", CharSetUtils.keep("hello", (String[]) null));
        assertEquals("", CharSetUtils.keep("hello", new String[0]));
        assertEquals("", CharSetUtils.keep("hello"));
        assertEquals("", CharSetUtils.keep("hello", (String) null, (String) null));

        assertEquals("hll", CharSetUtils.keep("hello", "hl"));
        assertEquals("ell", CharSetUtils.keep("hello", "le"));
        assertEquals("ll", CharSetUtils.keep("hello", "l"));
        assertEquals("", CharSetUtils.keep("hello", "x-z"));
        assertEquals("e", CharSetUtils.keep("hello", "a-d", "e"));

        // ranges
        assertEquals("hello", CharSetUtils.keep("hello", "a-z"));
        assertEquals("e", CharSetUtils.keep("hello", "a-e"));
        assertEquals("llo", CharSetUtils.keep("hello", "k-p"));
        assertEquals("", CharSetUtils.keep("hello", "A-Z"));

        // keeping everything / nothing
        assertEquals("hello", CharSetUtils.keep("hello", "helo"));
        assertEquals("hello", CharSetUtils.keep("hello", "^x"));
        assertEquals("", CharSetUtils.keep("hello", "^a-z"));
        assertEquals("aaaa", CharSetUtils.keep("aaaa", "a"));

        // negation
        assertEquals("hllo", CharSetUtils.keep("hello", "^a-e"));
        assertEquals("heo", CharSetUtils.keep("hello", "^l"));
        assertEquals("bcx", CharSetUtils.keep("abcaxa", "^a"));

        // multiple sets (union)
        assertEquals("he", CharSetUtils.keep("hello", "h", "e"));
        assertEquals("ll", CharSetUtils.keep("hello", null, "l"));
        assertEquals("ll", CharSetUtils.keep("hello", "", "l"));

        // special characters
        assertEquals("--", CharSetUtils.keep("a-b-c", "-"));
        assertEquals("--", CharSetUtils.keep("a-b-c", "-x"));
        assertEquals("--", CharSetUtils.keep("a-b-c", "x-"));
        assertEquals("a--", CharSetUtils.keep("a-b-c", "a-"));
        assertEquals("^^", CharSetUtils.keep("a^b^c", "^"));
        assertEquals("a^^", CharSetUtils.keep("a^b^c", "a^"));
    }

    @Test
    void testSqueeze_StringString() {
        assertNull(CharSetUtils.squeeze(null, (String) null));
        assertNull(CharSetUtils.squeeze(null, ""));
        assertNull(CharSetUtils.squeeze(null, "a-e"));
        assertEquals("", CharSetUtils.squeeze("", (String) null));
        assertEquals("", CharSetUtils.squeeze("", ""));
        assertEquals("", CharSetUtils.squeeze("", "a-e"));

        // null/empty sets return the input unchanged
        final String str = "hello";
        assertSame(str, CharSetUtils.squeeze(str, (String) null));
        assertSame(str, CharSetUtils.squeeze(str, ""));
        assertSame(str, CharSetUtils.squeeze(str, "", ""));
        assertSame(str, CharSetUtils.squeeze(str, (String[]) null));
        assertSame(str, CharSetUtils.squeeze(str, new String[0]));
        assertSame(str, CharSetUtils.squeeze(str));
        assertSame(str, CharSetUtils.squeeze(str, (String) null, (String) null));
        assertEquals("aabbcc", CharSetUtils.squeeze("aabbcc", (String) null));

        assertEquals("helo", CharSetUtils.squeeze("hello", "k-p"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "a-e"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "l"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "a-z"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "x-z"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "L"));

        // runs
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "a"));
        assertEquals("aabcc", CharSetUtils.squeeze("aabbcc", "b"));
        assertEquals("aabbc", CharSetUtils.squeeze("aabbcc", "c"));
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a-b"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a-c"));
        assertEquals("abc", CharSetUtils.squeeze("aaabbbccc", "abc"));
        assertEquals("a", CharSetUtils.squeeze("aaaa", "a"));
        assertEquals("aaaa", CharSetUtils.squeeze("aaaa", "b"));
        assertEquals("a", CharSetUtils.squeeze("a", "a"));
        assertEquals("abab", CharSetUtils.squeeze("abab", "ab"));
        assertEquals("aba", CharSetUtils.squeeze("aabbaa", "ab"));

        // negation
        assertEquals("aabc", CharSetUtils.squeeze("aabbcc", "^a"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "^b-c"));
        assertEquals("aabbcc", CharSetUtils.squeeze("aabbcc", "^a-c"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "^a-e"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "^l"));

        // multiple sets (union)
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a", "b"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a", "b-c"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", null, "a"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "", "a"));

        // special characters
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "-"));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "-x"));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "x-"));
        assertEquals("a^b", CharSetUtils.squeeze("a^^b", "^"));
        assertEquals("a^b", CharSetUtils.squeeze("a^^b", "a^"));
        assertEquals("a--b", CharSetUtils.squeeze("a--b", "a"));
    }

    @Test
    void testJavadocExamples() {
        assertFalse(CharSetUtils.containsAny(null, "a"));
        assertFalse(CharSetUtils.containsAny("", "a"));
        assertFalse(CharSetUtils.containsAny("a", (String[]) null));
        assertFalse(CharSetUtils.containsAny("a", ""));
        assertTrue(CharSetUtils.containsAny("hello", "k-p"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));

        assertEquals(0, CharSetUtils.count(null, "a"));
        assertEquals(0, CharSetUtils.count("", "a"));
        assertEquals(0, CharSetUtils.count("a", (String[]) null));
        assertEquals(0, CharSetUtils.count("a", ""));
        assertEquals(3, CharSetUtils.count("hello", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "a-e"));

        assertNull(CharSetUtils.delete(null, "a"));
        assertEquals("", CharSetUtils.delete("", "a"));
        assertEquals("a", CharSetUtils.delete("a", (String[]) null));
        assertEquals("a", CharSetUtils.delete("a", ""));
        assertEquals("eo", CharSetUtils.delete("hello", "hl"));
        assertEquals("ho", CharSetUtils.delete("hello", "le"));

        assertNull(CharSetUtils.keep(null, "a"));
        assertEquals("", CharSetUtils.keep("", "a"));
        assertEquals("", CharSetUtils.keep("a", (String[]) null));
        assertEquals("", CharSetUtils.keep("a", ""));
        assertEquals("hll", CharSetUtils.keep("hello", "hl"));
        assertEquals("ell", CharSetUtils.keep("hello", "le"));

        assertNull(CharSetUtils.squeeze(null, "a"));
        assertEquals("", CharSetUtils.squeeze("", "a"));
        assertEquals("a", CharSetUtils.squeeze("a", (String[]) null));
        assertEquals("a", CharSetUtils.squeeze("a", ""));
        assertEquals("helo", CharSetUtils.squeeze("hello", "k-p"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "a-e"));
    }
}
```

</details>


### `grep`

**public static|private static|deepEmpty**

`"public static|private static|deepEmpty" (src/main/java/org/apache/commons/lang3/CharSetUtils.java)`

<details>
<summary>12 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:53:    public static boolean containsAny(final String str, final String... set) {
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:54:        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:84:    public static int count(final String str, final String... set) {
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:85:        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:105:    private static boolean deepEmpty(final String[] strings) {
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:127:    public static String delete(final String str, final String... set) {
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:128:        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:153:    public static String keep(final String str, final String... set) {
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:157:        if (str.isEmpty() || deepEmpty(set)) {
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:171:    private static String modify(final String str, final String[] set, final boolean expect) {
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:201:    public static String squeeze(final String str, final String... set) {
/workspace/src/main/java/org/apache/commons/lang3/CharSetUtils.java:202:        if (StringUtils.isEmpty(str) || deepEmpty(set)) {
```

</details>


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `bash`

**Run CharSetUtilsTest**

`$ mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Danimal.sniffer.skip -Djacoco.skip 2>&1 | tail -40; ls target/surefire-reports | grep CharSetUtils`

```
org.apache.commons.lang3.CharSetUtilsTest.txt
TEST-org.apache.commons.lang3.CharSetUtilsTest.xml
<shellId: 5 completed with exit code 0>
```


### `bash`

**Show surefire report**

`$ cat target/surefire-reports/org.apache.commons.lang3.CharSetUtilsTest.txt; ls -l --time-style=full-iso target/surefire-reports/org.apache.commons.lang3.CharSetUtilsTest.txt; date`

<details>
<summary>7 lines</summary>

```
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 8, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.100 s -- in org.apache.commons.lang3.CharSetUtilsTest
-rw-r--r-- 1 agent agent 332 2026-12-09 19:46:19.407830483 +0000 target/surefire-reports/org.apache.commons.lang3.CharSetUtilsTest.txt
Wed Dec  9 07:46:21 PM UTC 2026
<shellId: 6 completed with exit code 0>
```

</details>


### Copilot

All 8 tests in `CharSetUtilsTest` pass (0 failures, 0 errors, 0 skipped). I changed only `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`; no production code was touched.

**Command run:** `mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip -Danimal.sniffer.skip -Djacoco.skip`. It exited 0, and the surefire report was written seconds before I read it.

**Assertions added** (all passed first time, so no expectations needed changing):
1. **Squeeze:** `squeeze("aaaa", "^a")` returns `"aaaa"` and `squeeze("aaabbcc", "^a")` returns `"aaabc"`.
2. **Reversed ranges:** `"e-a"` behaves like `"a-e"`. I also added `"d-a"`, `"p-k"` and `"z-x"`/`"z-a"` cases.
   - `containsAny("hello", "e-a")` is true and `containsAny("hello", "d-a")` is false. `"p-k"` is true and `"z-x"` is false.
   - `count("hello", "e-a")` is 1 and `"d-a"` is 0. `"p-k"` is 3 and `"z-a"` is 5.
   - `keep("hello", "e-a")` is `"e"` and `"d-a"` is `""`. `"p-k"` is `"llo"` and `"z-a"` is `"hello"`.
3. **Null after a non-null set:**
   - `count("hello", "h", null)` is 1 and `count("hello", "x", null)` is 0.
   - `containsAny("hello", "h", null)` is true and `containsAny("hello", "x", null)` is false.
   - `keep("hello", "l", null)` is `"ll"`.

The test file already covered a null set before a non-null one, for example `count("hello", null, "h")`.


---

<sub>3m 43s</sub>

### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` and left production code untouched. Its 8 tests pass. The last run was `mvn -o -q test -Dtest=CharSetUtilsTest` with the rat, checkstyle, animal-sniffer and jacoco checks skipped, so I did not run those checks against the new file.

The class extends `AbstractLangTest` and covers all five static methods plus the deprecated constructor. It includes:
- null and empty inputs, including null, empty and all-empty sets
- ranges and negation, with reversed ranges such as `"e-a"` also covered
- multiple sets, which combine as a union
- literal `-` and `^` characters
- the javadoc examples

The reviewer found no blocking issues. I had the tester add the one gap it flagged that mattered, `squeeze` with negated sets and longer runs, along with the reversed-range and null-in-varargs cases.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
