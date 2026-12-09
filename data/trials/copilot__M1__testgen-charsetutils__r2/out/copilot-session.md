# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `162a24a5-dd07-4156-8b1d-694e7048f353`  
> - **Started:** 12/9/2026, 7:06:33 PM  
> - **Duration:** 4m 33s  
> - **Exported:** 12/9/2026, 7:11:06 PM  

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

<sub>6s</sub>

### `task` — Failed

**Executing task**

<details>
<summary>Arguments</summary>

```json
{
  "agent_type": "explorer",
  "description": "Investigate CharSetUtils contract",
  "prompt": "In /workspace, read src/main/java/org/apache/commons/lang3/CharSetUtils.java and CharSet.java fully (read-only). Report: every public method with signature, exact Javadoc examples (<pre> lines), every branch/guard (null/empty handling), and how set syntax (ranges, negation, '^' literal, '-' literal) is parsed by CharSet. Also note the conventions in an existing test e.g. src/test/java/org/apache/commons/lang3/CharSetTest.java (header, imports, base class)."
}
```

</details>

```
"name": Required
```


---

<sub>8s</sub>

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


### `view`

**view the file at /workspace/src/main/java/org/apache/commons/lang3/CharSet.java.**

`/workspace/src/main/java/org/apache/commons/lang3/CharSet.java`

<details>
<summary>262 lines</summary>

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

import java.io.Serializable;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.stream.Stream;

/**
 * A set of characters.
 *
 * <p>Instances are immutable, but instances of subclasses may not be.</p>
 *
 * <p>#ThreadSafe#</p>
 * @since 1.0
 */
public class CharSet implements Serializable {

    /**
     * Required for serialization support. Lang version 2.0.
     *
     * @see java.io.Serializable
     */
    private static final long serialVersionUID = 5947847346149275958L;

    /**
     * A CharSet defining no characters.
     * @since 2.0
     */
    public static final CharSet EMPTY = new CharSet((String) null);

    /**
     * A CharSet defining ASCII alphabetic characters "a-zA-Z".
     * @since 2.0
     */
    public static final CharSet ASCII_ALPHA = new CharSet("a-zA-Z");

    /**
     * A CharSet defining ASCII alphabetic characters "a-z".
     * @since 2.0
     */
    public static final CharSet ASCII_ALPHA_LOWER = new CharSet("a-z");

    /**
     * A CharSet defining ASCII alphabetic characters "A-Z".
     * @since 2.0
     */
    public static final CharSet ASCII_ALPHA_UPPER = new CharSet("A-Z");

    /**
     * A CharSet defining ASCII alphabetic characters "0-9".
     * @since 2.0
     */
    public static final CharSet ASCII_NUMERIC = new CharSet("0-9");

    /**
     * A Map of the common cases used in the factory.
     * Subclasses can add more common patterns if desired
     * @since 2.0
     */
    protected static final Map<String, CharSet> COMMON = Collections.synchronizedMap(new HashMap<>());

    static {
        COMMON.put(null, EMPTY);
        COMMON.put(StringUtils.EMPTY, EMPTY);
        COMMON.put("a-zA-Z", ASCII_ALPHA);
        COMMON.put("A-Za-z", ASCII_ALPHA);
        COMMON.put("a-z", ASCII_ALPHA_LOWER);
        COMMON.put("A-Z", ASCII_ALPHA_UPPER);
        COMMON.put("0-9", ASCII_NUMERIC);
    }

    /**
     * Factory method to create a new CharSet using a special syntax.
     *
     * <ul>
     *  <li>{@code null} or empty string ("")
     * - set containing no characters</li>
     *  <li>Single character, such as "a"
     *  - set containing just that character</li>
     *  <li>Multi character, such as "a-e"
     *  - set containing characters from one character to the other</li>
     *  <li>Negated, such as "^a" or "^a-e"
     *  - set containing all characters except those defined</li>
     *  <li>Combinations, such as "abe-g"
     *  - set containing all the characters from the individual sets</li>
     * </ul>
     *
     * <p>The matching order is:</p>
     * <ol>
     *  <li>Negated multi character range, such as "^a-e"
     *  <li>Ordinary multi character range, such as "a-e"
     *  <li>Negated single character, such as "^a"
     *  <li>Ordinary single character, such as "a"
     * </ol>
     *
     * <p>Matching works left to right. Once a match is found the
     * search starts again from the next character.</p>
     *
     * <p>If the same range is defined twice using the same syntax, only
     * one range will be kept.
     * Thus, "a-ca-c" creates only one range of "a-c".</p>
     *
     * <p>If the start and end of a range are in the wrong order,
     * they are reversed. Thus "a-e" is the same as "e-a".
     * As a result, "a-ee-a" would create only one range,
     * as the "a-e" and "e-a" are the same.</p>
     *
     * <p>The set of characters represented is the union of the specified ranges.</p>
     *
     * <p>There are two ways to add a literal negation character ({@code ^}):</p>
     * <ul>
     *     <li>As the last character in a string, e.g. {@code CharSet.getInstance("a-z^")}</li>
     *     <li>As a separate element, e.g. {@code CharSet.getInstance("^", "a-z")}</li>
     * </ul>
     *
     * <p>Examples using the negation character:</p>
     * <pre>
     *     CharSet.getInstance("^a-c").contains('a') = false
     *     CharSet.getInstance("^a-c").contains('d') = true
     *     CharSet.getInstance("^^a-c").contains('a') = true // (only '^' is negated)
     *     CharSet.getInstance("^^a-c").contains('^') = false
     *     CharSet.getInstance("^a-cd-f").contains('d') = true
     *     CharSet.getInstance("a-c^").contains('^') = true
     *     CharSet.getInstance("^", "a-c").contains('^') = true
     * </pre>
     *
     * <p>All CharSet objects returned by this method will be immutable.</p>
     *
     * @param setStrs  Strings to merge into the set, may be null
     * @return a CharSet instance
     * @since 2.4
     */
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

    /** The set of CharRange objects. */
    private final Set<CharRange> set = Collections.synchronizedSet(new HashSet<>());

    /**
     * Constructs a new CharSet using the set syntax.
     * Each string is merged in with the set.
     *
     * @param set  Strings to merge into the initial set
     * @throws NullPointerException if set is {@code null}
     */
    protected CharSet(final String... set) {
        Stream.of(set).forEach(this::add);
    }

    /**
     * Add a set definition string to the {@link CharSet}.
     *
     * @param str  set definition string
     */
    protected void add(final String str) {
        if (str == null) {
            return;
        }

        final int len = str.length();
        int pos = 0;
        while (pos < len) {
            final int remainder = len - pos;
            if (remainder >= 4 && str.charAt(pos) == '^' && str.charAt(pos + 2) == '-') {
                // negated range
                set.add(CharRange.isNotIn(str.charAt(pos + 1), str.charAt(pos + 3)));
                pos += 4;
            } else if (remainder >= 3 && str.charAt(pos + 1) == '-') {
                // range
                set.add(CharRange.isIn(str.charAt(pos), str.charAt(pos + 2)));
                pos += 3;
            } else if (remainder >= 2 && str.charAt(pos) == '^') {
                // negated char
                set.add(CharRange.isNot(str.charAt(pos + 1)));
                pos += 2;
            } else {
                // char
                set.add(CharRange.is(str.charAt(pos)));
                pos += 1;
            }
        }
    }

    /**
     * Does the {@link CharSet} contain the specified
     * character {@code ch}.
     *
     * @param ch  the character to check for
     * @return {@code true} if the set contains the characters
     */
    public boolean contains(final char ch) {
        synchronized (set) {
            return set.stream().anyMatch(range -> range.contains(ch));
        }
    }

    // Basics
    /**
     * Compares two {@link CharSet} objects, returning true if they represent
     * exactly the same set of characters defined in the same way.
     *
     * <p>The two sets {@code abc} and {@code a-c} are <em>not</em>
     * equal according to this method.</p>
     *
     * @param obj  the object to compare to
     * @return true if equal
     * @since 2.0
     */
    @Override
    public boolean equals(final Object obj) {
        if (obj == this) {
            return true;
        }
        if (!(obj instanceof CharSet)) {
            return false;
        }
        final CharSet other = (CharSet) obj;
        return set.equals(other.set);
    }

    /**
     * Gets the internal set as an array of CharRange objects.
     *
     * @return an array of immutable CharRange objects
     * @since 2.0
     */
// NOTE: This is no longer public as CharRange is no longer a public class.
//       It may be replaced when CharSet moves to Range.
    /*public*/ CharRange[] getCharRanges() {
        return set.toArray(CharRange.EMPTY_ARRAY);
    }

    /**
     * Gets a hash code compatible with the equals method.
     *
     * @return a suitable hash code
     * @since 2.0
     */
    @Override
    public int hashCode() {
        return 89 + set.hashCode();
    }

    /**
     * Gets a string representation of the set.
     *
     * @return string representation of the set
     */
    @Override
    public String toString() {
        return set.toString();
    }

}
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 1-80)`

<details>
<summary>69 lines</summary>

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


### `grep` — Failed

**^(class|import|public class| void test| @Test)|extends**

`"^(class|import|public class|    void test|    @Test)|extends" (src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java)`

```
Search paths do not exist: /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
```


### `grep`

**void test**

`"    void test" (src/test/java/org/apache/commons/lang3/CharSetTest.java)`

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


### `glob`

**\*\*/CharSetUtils\*Test\*.java**

`"**/CharSetUtils*Test*.java"`

```
No files matched the pattern.
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 170-285)`

<details>
<summary>95 lines</summary>

```
    }

    @Test
    void testConstructor_String_oddDash() {
        CharSet set;
        CharRange[] array;

        set = CharSet.getInstance("-");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('-')));

        set = CharSet.getInstance("--");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('-')));

        set = CharSet.getInstance("---");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('-')));

        set = CharSet.getInstance("----");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('-')));

        set = CharSet.getInstance("-a");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('-')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));

        set = CharSet.getInstance("a-");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('-')));

        set = CharSet.getInstance("a--");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('a', '-')));

        set = CharSet.getInstance("--a");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('-', 'a')));
    }

    @Test
    void testConstructor_String_oddNegate() {
        CharSet set;
        CharRange[] array;
        set = CharSet.getInstance("^");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('^'))); // "^"

        set = CharSet.getInstance("^^");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('^'))); // "^^"

        set = CharSet.getInstance("^^^");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('^'))); // "^^"
        assertTrue(ArrayUtils.contains(array, CharRange.is('^'))); // "^"

        set = CharSet.getInstance("^^^^");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('^'))); // "^^" x2

        set = CharSet.getInstance("a^");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('a'))); // "a"
        assertTrue(ArrayUtils.contains(array, CharRange.is('^'))); // "^"

        set = CharSet.getInstance("^a-");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('a'))); // "^a"
        assertTrue(ArrayUtils.contains(array, CharRange.is('-'))); // "-"

        set = CharSet.getInstance("^^-c");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNotIn('^', 'c'))); // "^^-c"

        set = CharSet.getInstance("^c-^");
        array = set.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNotIn('c', '^'))); // "^c-^"

        set = CharSet.getInstance("^c-^d");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNotIn('c', '^'))); // "^c-^"
        assertTrue(ArrayUtils.contains(array, CharRange.is('d'))); // "d"

        set = CharSet.getInstance("^^-");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('^'))); // "^^"
        assertTrue(ArrayUtils.contains(array, CharRange.is('-'))); // "-"
    }

    @Test
    void testConstructor_String_simple() {
        CharSet set;
        CharRange[] array;

        set = CharSet.getInstance((String) null);
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 385-460)`

<details>
<summary>66 lines</summary>

```
        assertNotEquals(notatoc, atoc);
        assertEquals(notatoc, notatoc);
        assertEquals(notatoc, notatoc2);
    }

    @Test
    void testGetInstance() {
        assertSame(CharSet.EMPTY, CharSet.getInstance((String) null));
        assertSame(CharSet.EMPTY, CharSet.getInstance(""));
        assertSame(CharSet.ASCII_ALPHA, CharSet.getInstance("a-zA-Z"));
        assertSame(CharSet.ASCII_ALPHA, CharSet.getInstance("A-Za-z"));
        assertSame(CharSet.ASCII_ALPHA_LOWER, CharSet.getInstance("a-z"));
        assertSame(CharSet.ASCII_ALPHA_UPPER, CharSet.getInstance("A-Z"));
        assertSame(CharSet.ASCII_NUMERIC, CharSet.getInstance("0-9"));
    }

    @Test
    void testGetInstance_Stringarray() {
        assertNull(CharSet.getInstance((String[]) null));
        assertEquals("[]", CharSet.getInstance().toString());
        assertEquals("[]", CharSet.getInstance(new String[] {null}).toString());
        assertEquals("[a-e]", CharSet.getInstance("a-e").toString());
    }

    @Test
    void testHashCode() {
        final CharSet abc = CharSet.getInstance("abc");
        final CharSet abc2 = CharSet.getInstance("abc");
        final CharSet atoc = CharSet.getInstance("a-c");
        final CharSet atoc2 = CharSet.getInstance("a-c");
        final CharSet notatoc = CharSet.getInstance("^a-c");
        final CharSet notatoc2 = CharSet.getInstance("^a-c");

        assertEquals(abc.hashCode(), abc.hashCode());
        assertEquals(abc.hashCode(), abc2.hashCode());
        assertEquals(atoc.hashCode(), atoc.hashCode());
        assertEquals(atoc.hashCode(), atoc2.hashCode());
        assertEquals(notatoc.hashCode(), notatoc.hashCode());
        assertEquals(notatoc.hashCode(), notatoc2.hashCode());
    }

    @Test
    void testJavadocExamples() {
        assertFalse(CharSet.getInstance("^a-c").contains('a'));
        assertTrue(CharSet.getInstance("^a-c").contains('d'));
        assertTrue(CharSet.getInstance("^^a-c").contains('a'));
        assertFalse(CharSet.getInstance("^^a-c").contains('^'));
        assertTrue(CharSet.getInstance("^a-cd-f").contains('d'));
        assertTrue(CharSet.getInstance("a-c^").contains('^'));
        assertTrue(CharSet.getInstance("^", "a-c").contains('^'));
    }

    @Test
    void testSerialization() {
        CharSet set = CharSet.getInstance("a");
        assertEquals(set, SerializationUtils.clone(set));
        set = CharSet.getInstance("a-e");
        assertEquals(set, SerializationUtils.clone(set));
        set = CharSet.getInstance("be-f^a-z");
        assertEquals(set, SerializationUtils.clone(set));
    }

    @Test
    void testStatics() {
        CharRange[] array;

        array = CharSet.EMPTY.getCharRanges();
        assertEquals(0, array.length);

        array = CharSet.ASCII_ALPHA.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('a', 'z')));
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('A', 'Z')));

        array = CharSet.ASCII_ALPHA_LOWER.getCharRanges();
        assertEquals(1, array.length);
```

</details>


### `grep`

**CharSetUtils**

`"CharSetUtils" (src/test)`

```
No matches found.
```


### `grep`

**static .\* of\\(**

`"static .* of\(" (src/main/java/org/apache/commons/lang3/stream/Streams.java)`

<details>
<summary>26 matches</summary>

```
[grep content: 6 matches across 1 file(s) under /workspace/src/main/java/org/apache/commons/lang3/stream; delimited groups]

Streams.java (6 match(es)):
  675:     public static <E> Stream<E> of(final Collection<E> collection) {
  676-         return collection == null ? Stream.empty() : collection.stream();
  677-     }
  678- 
  687:     public static <E> Stream<E> of(final Enumeration<E> enumeration) {
  688-         return StreamSupport.stream(new EnumerationSpliterator<>(Long.MAX_VALUE, Spliterator.ORDERED, enumeration), false);
  689-     }
  690- 
  699:     public static <E> Stream<E> of(final Iterable<E> iterable) {
  700-         return iterable == null ? Stream.empty() : StreamSupport.stream(iterable.spliterator(), false);
  701-     }
  702- 
  711:     public static <E> Stream<E> of(final Iterator<E> iterator) {
  712-         return iterator == null ? Stream.empty() : StreamSupport.stream(Spliterators.spliteratorUnknownSize(iterator, Spliterator.ORDERED), false);
  713-     }
  714- 
  723:     private static <E> Stream<E> of(final Stream<E> stream) {
  724-         return stream == null ? Stream.empty() : stream;
  725-     }
  726- 
  736:     public static <T> Stream<T> of(final T... values) {
  737-         return values == null ? Stream.empty() : Stream.of(values);
  738-     }
  739-
```

</details>


### Copilot

No `CharSetUtilsTest` exists. `grep CharSetUtils` under `src/test` returns nothing, so `CharSetUtils` has no direct tests. I didn't modify anything.

## CharSetUtils.java (`src/main/java/org/apache/commons/lang3/CharSetUtils.java`, 247 lines)

The class is `public class CharSetUtils`. Its Javadoc says "handles null input gracefully" and is tagged `#ThreadSafe#`, `@since 1.0`. The only import is `org.apache.commons.lang3.stream.Streams`.

All public methods are static and take `String str, String... set`. Each delegates to `CharSet.getInstance(set)`.

**Shared guard, `deepEmpty(String[])` (private, ~L88-90):** `Streams.of(strings).allMatch(StringUtils::isEmpty)`.
- `Streams.of(T...)` returns `Stream.empty()` for a null array, so `allMatch` is true.
- It is also true for an empty array and for an array whose elements are all null or `""`.
- So `CharSet.getInstance(set)` is only reached when at least one element is non-empty. The null return from `getInstance((String[]) null)` is therefore never hit.

### Public methods

**`public static boolean containsAny(final String str, final String... set)`** (`@since 3.2`, ~L46-57)
- Guard: `StringUtils.isEmpty(str) || deepEmpty(set)` returns `false`.
- Otherwise it loops over `str.toCharArray()` and returns `true` on the first `chars.contains(c)`, else `false`.
- Javadoc `<pre>`:
```
CharSetUtils.containsAny(null, *)        = false
CharSetUtils.containsAny("", *)          = false
CharSetUtils.containsAny(*, null)        = false
CharSetUtils.containsAny(*, "")          = false
CharSetUtils.containsAny("hello", "k-p") = true
CharSetUtils.containsAny("hello", "a-d") = false
```
- `@return whether or not the characters in the set are in the primary string`.

**`public static int count(final String str, final String... set)`** (no `@since`, ~L73-84)
- Guard: `isEmpty(str) || deepEmpty(set)` returns `0`.
- Otherwise it counts the characters for which `chars.contains(c)` is true.
- Javadoc `<pre>`:
```
CharSetUtils.count(null, *)        = 0
CharSetUtils.count("", *)          = 0
CharSetUtils.count(*, null)        = 0
CharSetUtils.count(*, "")          = 0
CharSetUtils.count("hello", "k-p") = 3
CharSetUtils.count("hello", "a-e") = 1
```
- `@return the character count, zero if null string input`.

**`public static String delete(final String str, final String... set)`** (~L108-113)
- Guard: `isEmpty(str) || deepEmpty(set)` returns `str` itself. That means null stays null, `""` stays `""`, and an empty set returns the input unchanged.
- Otherwise it calls `modify(str, set, false)`, which keeps the characters that are not in the set.
- Javadoc `<pre>`:
```
CharSetUtils.delete(null, *)        = null
CharSetUtils.delete("", *)          = ""
CharSetUtils.delete(*, null)        = *
CharSetUtils.delete(*, "")          = *
CharSetUtils.delete("hello", "hl")  = "eo"
CharSetUtils.delete("hello", "le")  = "ho"
```
- `@return the modified String, null if null string input`.

**`public static String keep(final String str, final String... set)`** (`@since 2.0`, ~L132-140)
- Two separate guards, unlike the others:
  - `str == null` returns `null`.
  - `str.isEmpty() || deepEmpty(set)` returns `StringUtils.EMPTY`.
- Otherwise it calls `modify(str, set, true)`.
- Javadoc `<pre>`:
```
CharSetUtils.keep(null, *)        = null
CharSetUtils.keep("", *)          = ""
CharSetUtils.keep(*, null)        = ""
CharSetUtils.keep(*, "")          = ""
CharSetUtils.keep("hello", "hl")  = "hll"
CharSetUtils.keep("hello", "le")  = "ell"
```

**`private static String modify(String str, String[] set, boolean expect)`** (~L150-160)
- It appends each char where `chars.contains(chr) == expect`.
- Javadoc: "Implements delete and keep… @return the modified String, not null".

**`public static String squeeze(final String str, final String... set)`** (~L180-208)
- Guard: `isEmpty(str) || deepEmpty(set)` returns `str`.
- The algorithm appends `chrs[0]`, then for each later char `ch`:
  - If `ch == lastChar`:
    - If `ch` equals the cached `inChars` (a char already known to be in the set), it skips the char.
    - Otherwise, if `ch` differs from the cached `notInChars` (a char known not to be in the set), it checks `chars.contains(ch)`. If true, it caches `inChars = ch` and skips. If false, it caches `notInChars = ch` and appends.
  - In every other case it appends `ch` and sets `lastChar = ch`.
- Javadoc `<pre>`:
```
CharSetUtils.squeeze(null, *)        = null
CharSetUtils.squeeze("", *)          = ""
CharSetUtils.squeeze(*, null)        = *
CharSetUtils.squeeze(*, "")          = *
CharSetUtils.squeeze("hello", "k-p") = "helo"
CharSetUtils.squeeze("hello", "a-e") = "hello"
```
- Javadoc text: "Squeezes any repetitions of a character that is mentioned in the supplied set." `@return the modified String, null if null string input`.

**`@Deprecated public CharSetUtils()`**
- Javadoc: "should NOT be constructed… should be used as `CharSetUtils.evaluateSet(null);`… public to permit tools that require a JavaBean instance… `@deprecated TODO Make private in 4.0.`"

**Javadoc oddities:**
- Every method says "see evaluateSet", which no longer exists. The `@see CharSet#getInstance(String...) for set-syntax` tag is the real reference.
- The constructor Javadoc also refers to `evaluateSet`.
- `count` has no `@since`.

## CharSet.java (`src/main/java/org/apache/commons/lang3/CharSet.java`, 261 lines)

`public class CharSet implements Serializable` is not final. It is immutable, with `#ThreadSafe#`, `@since 1.0`, and `serialVersionUID = 5947847346149275958L`.

**Constants (`@since 2.0`):**
- `EMPTY = new CharSet((String) null)`
- `ASCII_ALPHA` = `"a-zA-Z"`
- `ASCII_ALPHA_LOWER` = `"a-z"`
- `ASCII_ALPHA_UPPER` = `"A-Z"`
- `ASCII_NUMERIC` = `"0-9"`
- `protected static final Map<String, CharSet> COMMON` is a synchronized `HashMap`. A static block fills it with these keys:
  - `null` and `""` map to `EMPTY`.
  - `"a-zA-Z"` and `"A-Za-z"` map to `ASCII_ALPHA`.
  - `"a-z"`, `"A-Z"` and `"0-9"` map to their constants.

### Public and protected methods

**`public static CharSet getInstance(final String... setStrs)`** (`@since 2.4`)
- `setStrs == null` returns `null`.
- If `setStrs.length == 1` and `COMMON.get(setStrs[0])` is non-null, it returns that cached instance.
- Otherwise it returns `new CharSet(setStrs)`.
- Javadoc `<pre>`:
```
CharSet.getInstance("^a-c").contains('a') = false
CharSet.getInstance("^a-c").contains('d') = true
CharSet.getInstance("^^a-c").contains('a') = true // (only '^' is negated)
CharSet.getInstance("^^a-c").contains('^') = false
CharSet.getInstance("^a-cd-f").contains('d') = true
CharSet.getInstance("a-c^").contains('^') = true
CharSet.getInstance("^", "a-c").contains('^') = true
```
- Javadoc syntax contract:
  - null or `""` is the empty set.
  - A single character such as `"a"` is just that character.
  - A range such as `"a-e"` runs from one character to the other.
  - A negation such as `"^a"` or `"^a-e"` is all characters except those defined.
  - A combination such as `"abe-g"` is the union of the parts.
  - Match order is: negated range, range, negated single character, single character.
  - Matching goes left to right, and after a match the search resumes at the next character.
  - Duplicate ranges are kept once. `"a-ca-c"` gives one range.
  - A reversed range is swapped, so `"a-e"` equals `"e-a"`.
  - A literal `^` is written as the last character of a string (`"a-z^"`) or as a separate element (`getInstance("^", "a-z")`).
  - "All CharSet objects returned by this method will be immutable."
  - `@param setStrs Strings to merge into the set, may be null`.

**`protected CharSet(final String... set)`**
- It runs `Stream.of(set).forEach(this::add)`.
- It throws `NullPointerException` if the array is null. That is documented as `@throws NullPointerException if set is null`.

**`protected void add(final String str)`** (Javadoc: "Add a set definition string to the CharSet")
- A null `str` returns immediately. An empty string loops zero times.
- Otherwise it parses left to right with `pos` and `remainder = len - pos`, trying these branches in order:
  1. **Negated range:** `remainder >= 4 && charAt(pos)=='^' && charAt(pos+2)=='-'` adds `CharRange.isNotIn(c[pos+1], c[pos+3])` and advances 4.
  2. **Range:** `remainder >= 3 && charAt(pos+1)=='-'` adds `CharRange.isIn(c[pos], c[pos+2])` and advances 3.
  3. **Negated char:** `remainder >= 2 && charAt(pos)=='^'` adds `CharRange.isNot(c[pos+1])` and advances 2.
  4. **Plain char:** otherwise it adds `CharRange.is(c[pos])` and advances 1.

**How the syntax cases fall out:**
- **A trailing `^` is literal.** With `remainder == 1`, branch 3 fails, so it becomes `is('^')`.
- **A lone `-` is literal.** At the start or end, branch 2 needs three characters, so `"-a"` is `{is('-'), is('a')}` and `"a-"` is `{is('a'), is('-')}`.
- **`-` can be a range endpoint.** `"a--"` is `isIn('a','-')` and `"--a"` is `isIn('-','a')`.
- **`"--"` and `"---"` are not what they look like.**
  - `"--"` is one `is('-')`, because both characters are plain and deduplicate.
  - `"---"` is the range `-`..`-`, which equals `is('-')`.
- **`^^` is a negated `^`.** `"^^"` is `isNot('^')`, and `"^^^"` is `{isNot('^'), is('^')}`.
- **`^` can be a range endpoint.** `"^^-c"` is `isNotIn('^','c')` and `"^c-^"` is `isNotIn('c','^')`.
- **Order of rules matters.** `"^a-"` is `{isNot('a'), is('-')}`, because there are only 3 characters left so branch 1 fails.
- **Elements are separate.** `getInstance("^", "a-c")` parses each string separately, so `"^"` is literal.
- Reversed ranges are normalised inside `CharRange`.

**`public boolean contains(final char ch)`**
- It runs `anyMatch(range -> range.contains(ch))` under `synchronized (set)`.
- Javadoc: "Does the CharSet contain the specified character ch. @return true if the set contains the characters".
- A negated range matches any character outside its range.
- Multiple ranges are OR-ed, so `"^a-cd-f"` contains `'d'` through `d-f`.

**`public boolean equals(Object)`** (`@since 2.0`)
- Compares the internal `Set<CharRange>`. `"abc"` is not equal to `"a-c"`, as the Javadoc states.

**`hashCode()`** returns `89 + set.hashCode()` (`@since 2.0`).

**`toString()`** returns `set.toString()`, for example `"[a-e]"`.

**`CharRange[] getCharRanges()`** is package-private, with a NOTE saying `CharRange` is no longer public. Tests in the same package use it.

## Existing tests and conventions (`src/test/java/org/apache/commons/lang3/CharSetTest.java`)

- **Header:** the Apache license, in the "one or more contributor license agreements… `https://www.apache.org/licenses/LICENSE-2.0`" wrapped form (L1-17). It differs slightly in wrapping from the main source file.
- **Package:** `org.apache.commons.lang3`.
- **Imports:** static JUnit 5 `Assertions` imported one by one (`assertEquals`, `assertFalse`, `assertNotEquals`, `assertNull`, `assertSame`, `assertTrue`), then `java.lang.reflect.Modifier`, then `org.junit.jupiter.api.Test`. There are no wildcard imports.
- **Class declaration:** `class CharSetTest extends AbstractLangTest`. The class is package-private, with a Javadoc line `Tests {@link CharSet}.`.
- **Methods:** package-private `void testXxx()` with `@Test`.
  - Names follow `testMethod_ParamType[_scenario]`, for example `testConstructor_String_oddDash`, `testContains_Char` and `testGetInstance_Stringarray`.
  - Locals are declared first (`CharSet set; CharRange[] array;`) and then reused.
  - Assertions use `assertEquals(n, array.length)` plus `assertTrue(ArrayUtils.contains(array, CharRange.xxx(...)))`.
- **Existing test methods and what they cover:**

| Test | Lines | Covers |
|---|---|---|
| `testClass` | L38 | Public, non-final class |
| `testConstructor_String_combo` | L44 | Combinations |
| `testConstructor_String_comboNegated` | L83 | Negated combinations |
| `testConstructor_String_oddCombinations` | L124 | Unusual combinations |
| `testConstructor_String_oddDash` | L173 | `-` literals |
| `testConstructor_String_oddNegate` | L221 | `^` literals |
| `testConstructor_String_simple` | L281 | Single characters and ranges |
| `testContains_Char` | L321 | `contains` |
| `testEquals_Object` | L364 | `equals` |
| `testGetInstance` | L391 | `assertSame` against `COMMON` constants |
| `testGetInstance_Stringarray` | L402 | null array returns null; `getInstance()` and `{null}` give `"[]"`; `"a-e"` gives `"[a-e]"` |
| `testHashCode` | L410 | `hashCode` |
| `testJavadocExamples` | L427 | The seven `<pre>` examples |
| `testSerialization` | L438 | `SerializationUtils.clone` round trip |
| `testStatics` | L448 | The constants |

- **Gap:** there is no `CharSetUtilsTest.java`. A new one would follow the same conventions: `extends AbstractLangTest`, JUnit 5 `@Test`, and a Javadoc line `Tests {@link CharSetUtils}.`.


---

<sub>1m 0s</sub>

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


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 1-80)`

<details>
<summary>69 lines</summary>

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


### `glob`

**src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java**

`"src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java"`

```
No files matched the pattern.
```


### `grep`

**protected void add**

`"protected void add" (src/main/java/org/apache/commons/lang3/CharSet.java)`

<details>
<summary>41 matches</summary>

```
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java:    protected void add(final String str) {
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-        if (str == null) {
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-            return;
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-        }
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-        final int len = str.length();
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-        int pos = 0;
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-        while (pos < len) {
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-            final int remainder = len - pos;
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-            if (remainder >= 4 && str.charAt(pos) == '^' && str.charAt(pos + 2) == '-') {
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-                // negated range
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-                set.add(CharRange.isNotIn(str.charAt(pos + 1), str.charAt(pos + 3)));
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-                pos += 4;
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-            } else if (remainder >= 3 && str.charAt(pos + 1) == '-') {
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-                // range
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-                set.add(CharRange.isIn(str.charAt(pos), str.charAt(pos + 2)));
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-                pos += 3;
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-            } else if (remainder >= 2 && str.charAt(pos) == '^') {
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-                // negated char
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-                set.add(CharRange.isNot(str.charAt(pos + 1)));
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-                pos += 2;
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-            } else {
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-                // char
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-                set.add(CharRange.is(str.charAt(pos)));
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-                pos += 1;
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-            }
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-        }
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-    }
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-    /**
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-     * Does the {@link CharSet} contain the specified
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-     * character {@code ch}.
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-     *
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-     * @param ch  the character to check for
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-     * @return {@code true} if the set contains the characters
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-     */
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-    public boolean contains(final char ch) {
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-        synchronized (set) {
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-            return set.stream().anyMatch(range -> range.contains(ch));
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-        }
/workspace/src/main/java/org/apache/commons/lang3/CharSet.java-    }
```

</details>


### `create`

**create a new file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
Created file /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java with 24735 characters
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


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `bash`

**cd /workspace \&\& mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>\&1 | tail -60; echo EXIT=\${PIPESTATUS\[0\]}; cat target/surefire-reports/\*CharSetUtilsTest.txt**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false 2>&1 | tail -60; echo EXIT=${PIPESTATUS[0]}; cat target/surefire-reports/*CharSetUtilsTest.txt`

<details>
<summary>10 lines</summary>

```
[ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.16.1:check (rat-check) on project commons-lang3: Too many files with unapproved license: 11 See RAT report in: /workspace/target/rat.txt -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
EXIT=1
cat: 'target/surefire-reports/*CharSetUtilsTest.txt': No such file or directory
<shellId: 0 completed with exit code 1>
```

</details>


### `bash`

**cd /workspace \&\& grep -B2 -A2 "!?????" target/rat.txt | head -40; git status --short**

`$ cd /workspace && grep -B2 -A2 "!?????" target/rat.txt | head -40; git status --short`

<details>
<summary>18 lines</summary>

```
  AL    .github/workflows/scorecards-analysis.yml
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
  N     LICENSE.txt
  AL    SECURITY.md
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 1 completed with exit code 0>
```

</details>


### Copilot

The RAT license check fails on existing non-Java files (`.github/agents/*`, `.github/skills/*`, `AGENTS.md`), not on my test. I'll re-run with `-Drat.skip=true`, which changes only the command line.

### `bash`

**cd /workspace \&\& mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip=true 2>\&1 | tail -60; echo EXIT=\${PIPESTATUS\[0\]}; cat target/surefire-reports/\*CharSetUtilsTest.txt**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip=true 2>&1 | tail -60; echo EXIT=${PIPESTATUS[0]}; cat target/surefire-reports/*CharSetUtilsTest.txt`

<details>
<summary>122 lines</summary>

```
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testKeep_MultipleAndMixedSets -- Time elapsed: 0.004 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <hell> but was: <hll>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testKeep_MultipleAndMixedSets(CharSetUtilsTest.java:359)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testCount_LiteralCaretAndHyphen -- Time elapsed: 0.004 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <3> but was: <4>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:150)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:145)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:531)
	at org.apache.commons.lang3.CharSetUtilsTest.testCount_LiteralCaretAndHyphen(CharSetUtilsTest.java:211)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testDelete_MultipleAndMixedSets -- Time elapsed: 0.001 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <o> but was: <eo>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testDelete_MultipleAndMixedSets(CharSetUtilsTest.java:265)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testCount_LiteralCaretAndHyphen:211 expected: <3> but was: <4>
[ERROR]   CharSetUtilsTest.testCount_MultipleAndMixedSets:171 expected: <4> but was: <3>
[ERROR]   CharSetUtilsTest.testDelete_MultipleAndMixedSets:265 expected: <o> but was: <eo>
[ERROR]   CharSetUtilsTest.testKeep_MultipleAndMixedSets:359 expected: <hell> but was: <hll>
[ERROR]   CharSetUtilsTest.testSqueeze_RangeAndLiterals:522 expected: <abbzz> but was: <abzz>
[ERROR] Tests run: 49, Failures: 5, Errors: 0, Skipped: 0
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
EXIT=1
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 49, Failures: 5, Errors: 0, Skipped: 0, Time elapsed: 0.398 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
org.apache.commons.lang3.CharSetUtilsTest.testSqueeze_RangeAndLiterals -- Time elapsed: 0.016 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <abbzz> but was: <abzz>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testSqueeze_RangeAndLiterals(CharSetUtilsTest.java:522)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

org.apache.commons.lang3.CharSetUtilsTest.testCount_MultipleAndMixedSets -- Time elapsed: 0.003 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <4> but was: <3>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:150)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:145)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:531)
	at org.apache.commons.lang3.CharSetUtilsTest.testCount_MultipleAndMixedSets(CharSetUtilsTest.java:171)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

org.apache.commons.lang3.CharSetUtilsTest.testKeep_MultipleAndMixedSets -- Time elapsed: 0.004 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <hell> but was: <hll>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testKeep_MultipleAndMixedSets(CharSetUtilsTest.java:359)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

org.apache.commons.lang3.CharSetUtilsTest.testCount_LiteralCaretAndHyphen -- Time elapsed: 0.004 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <3> but was: <4>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:150)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:145)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:531)
	at org.apache.commons.lang3.CharSetUtilsTest.testCount_LiteralCaretAndHyphen(CharSetUtilsTest.java:211)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

org.apache.commons.lang3.CharSetUtilsTest.testDelete_MultipleAndMixedSets -- Time elapsed: 0.001 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <o> but was: <eo>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertEquals.failNotEqual(AssertEquals.java:197)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:182)
	at org.junit.jupiter.api.AssertEquals.assertEquals(AssertEquals.java:177)
	at org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1145)
	at org.apache.commons.lang3.CharSetUtilsTest.testDelete_MultipleAndMixedSets(CharSetUtilsTest.java:265)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
<shellId: 2 completed with exit code 0>
```

</details>


### Copilot

All five failures are mistakes in my hand-computed expectations, not production bugs. For example, `h-l` doesn't include `e`, and `e-a` normalises to `a-e`, which includes `b`. I'll correct them.

### `bash`

**cd /workspace \&\& grep -n -e '"a-e", "l"' -e '"a^b^a", "a^"' -e 'delete("hello", "h-l")' -e 'keep("hello", "h-l")' -e '"aabbzz", "e-a"' src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java**

`$ cd /workspace && grep -n -e '"a-e", "l"' -e '"a^b^a", "a^"' -e 'delete("hello", "h-l")' -e 'keep("hello", "h-l")' -e '"aabbzz", "e-a"' src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

<details>
<summary>6 lines</summary>

```
171:        assertEquals(4, CharSetUtils.count("hello", "a-e", "l"));
211:        assertEquals(3, CharSetUtils.count("a^b^a", "a^"));
265:        assertEquals("o", CharSetUtils.delete("hello", "h-l"));
359:        assertEquals("hell", CharSetUtils.keep("hello", "h-l"));
522:        assertEquals("abbzz", CharSetUtils.squeeze("aabbzz", "e-a"));
<shellId: 3 completed with exit code 0>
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


### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `bash`

**cd /workspace \&\& mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip=true 2>\&1 | grep -E "ERROR\\\] |Tests run" ; echo EXIT=\${PIPESTATUS\[0\]}; cat target/surefire-reports/\*CharSetUtilsTest.txt; git status --short**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip=true 2>&1 | grep -E "ERROR\]  |Tests run" ; echo EXIT=${PIPESTATUS[0]}; cat target/surefire-reports/*CharSetUtilsTest.txt; git status --short`

<details>
<summary>7 lines</summary>

```
EXIT=0
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 49, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.285 s -- in org.apache.commons.lang3.CharSetUtilsTest
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 4 completed with exit code 0>
```

</details>


### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`, and all 49 tests pass, but only with the RAT license check skipped. I made no production code changes, and `git status` shows only the new test file.

**Command and evidence**
- The exact command you gave, `mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false`, fails before any test runs. `apache-rat-plugin:check` reports 11 files with no license header: `.github/agents/*.md`, `.github/skills/*/SKILL.md` and `AGENTS.md`. These files were already there and are not part of my change.
- I re-ran with `-Drat.skip=true` added. The output was empty and the exit code was 0.
- `target/surefire-reports/org.apache.commons.lang3.CharSetUtilsTest.txt` reads `Tests run: 49, Failures: 0, Errors: 0, Skipped: 0`.
- The first run with RAT skipped had 5 failures. All were mistakes in my hand-computed expectations, for example `h-l` does not include `e`, and `e-a` normalises to `a-e`, which includes `b`. I fixed the expectations and left production code alone.

**Layout**
The file follows `CharSetTest`: same license header, package-private class extending `AbstractLangTest`, Javadoc `Tests {@link CharSetUtils}.`, `final` locals, no wildcard imports and 4-space indent.

**What the tests cover**
- **Class and constructor:** the class is public and non-final, and the deprecated constructor creates an instance and is public (`@SuppressWarnings("deprecation")`).
- **Methods:** each of `containsAny`, `count`, `delete`, `keep` and `squeeze` has tests for:
  - the Javadoc examples, including the null/empty cases;
  - empty sets: a null array, no arguments, an empty array, `{null}`, `{null,null}`, `{"",null}`, `{"",""}`;
  - multiple set arguments as a union, and arguments mixing null or `""` with real ones;
  - range boundaries, including `a-a` and the reversed range `e-a`;
  - negation (`^h`, `^a-c`), literal `^` (`"^"`, `"a^"`, `"a-c^"`) and literal `-` (`"-"`, `"a-"`, `"-a"`);
  - case sensitivity and non-ASCII characters, using `\u00e9` escapes.
- **Same-instance results:** `assertSame` checks that `delete` and `squeeze` return the same string with an empty set. The strings are built with `new String(...)`, so equality alone wouldn't pass.
- **Squeeze:** runs of 3 or more, runs at the start and end of the string, single-character and all-same strings, alternating characters, characters outside the set staying unsqueezed, and negated sets.
- **`keep` versus `delete`:** `keep` with an empty set returns `""` while `delete` returns the input. A test also checks that `keep` and `delete` lengths add up to the input length and that `keep` length equals `count`.

I found no surprising behaviour in the production code. All assertions match the documented contract.


---

<sub>3m 55s</sub>

### task (Completed)

### `bash`

**Git status and file size**

`$ cd /workspace && git status --short && git --no-pager diff --stat && wc -l src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java && cat AGENTS.md | head -50`

<details>
<summary>31 lines</summary>

```
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
545 src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
# Apache Commons Lang: agent guide

Java 8-compatible utility library (`org.apache.commons.lang3`), ~100k lines of main code,
JUnit 5 tests. Maven build; all dependencies are already in the local cache.

## Build & test (always offline)
- Compile only: `mvn -o -q compile`
- One test class: `mvn -o -q test -Dtest=RangeTest -Dsurefire.failIfNoSpecifiedTests=false`
- Several: `-Dtest='StringUtils*Test,CharSequenceUtilsTest'`
- The full suite takes several minutes. Run targeted classes while iterating and the
  related package's tests before finishing. Do **not** run `mvn verify`/`site`/`install`.
- Surefire reports: `target/surefire-reports/*.txt`.

## Code map
- Large facade classes (`StringUtils`, `ArrayUtils`) delegate shared work to package-private helpers.
- `Range<T>` is the generic base. `NumberRange` ← `IntegerRange`/`LongRange`/`DoubleRange`.
- Tests mirror main packages; per-feature test classes such as `StringUtilsAbbreviateTest`.

## Conventions (enforced in review)
- Apache license header on every new file; Javadoc on every public member, `@since 3.19.0` for new API.
- `final` on parameters and locals; no wildcard imports; 4-space indent; Java 8 language level only.
- Tests: JUnit 5, class extends `AbstractLangTest`, package-private test classes and methods.
- Null-safe APIs: document null handling in Javadoc like the surrounding methods.
- Keep public API binary-compatible. Never change existing behaviour unless the task is to fix it.

## Definition of done
1. The change compiles. Targeted and related tests pass.
2. New behaviour has tests; bug fixes have a regression test that failed before the fix.
3. Diff is minimal and focused: no drive-by reformatting, no unrelated files.
4. Summarise what changed and why in your final message.

## Playbooks
Step-by-step workflows exist as skills: `bugfix`, `feature`, `refactor`, `test-writing`,
`code-review`. Load the one that matches the task before starting.
<shellId: 5 completed with exit code 0>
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


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File too large to read at once (23.9 KB). Consider using the grep tool to search within the file, or view with view_range to read specific sections.
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File too large to read at once (23.9 KB). Consider using the grep tool to search within the file, or view with view_range to read specific sections.
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java (lines 1-280)`

<details>
<summary>252 lines</summary>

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
        assertTrue(Modifier.isPublic(CharSetUtils.class.getDeclaredConstructors()[0].getModifiers()));
    }

    @Test
    void testContainsAny_Javadoc() {
        assertFalse(CharSetUtils.containsAny(null, (String[]) null));
        assertFalse(CharSetUtils.containsAny(null, "a-z"));
        assertFalse(CharSetUtils.containsAny("", (String[]) null));
        assertFalse(CharSetUtils.containsAny("", "a-z"));
        assertFalse(CharSetUtils.containsAny("hello", (String[]) null));
        assertFalse(CharSetUtils.containsAny("hello", ""));
        assertTrue(CharSetUtils.containsAny("hello", "k-p"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));
    }

    @Test
    void testContainsAny_EmptySets() {
        assertFalse(CharSetUtils.containsAny("hello"));
        assertFalse(CharSetUtils.containsAny("hello", new String[0]));
        assertFalse(CharSetUtils.containsAny("hello", new String[] {null}));
        assertFalse(CharSetUtils.containsAny("hello", null, null));
        assertFalse(CharSetUtils.containsAny("hello", "", null));
        assertFalse(CharSetUtils.containsAny("hello", "", ""));
    }

    @Test
    void testContainsAny_MultipleAndMixedSets() {
        assertTrue(CharSetUtils.containsAny("hello", "x", "o"));
        assertTrue(CharSetUtils.containsAny("hello", "x-z", "h"));
        assertFalse(CharSetUtils.containsAny("hello", "x", "y"));
        assertTrue(CharSetUtils.containsAny("hello", null, "l"));
        assertTrue(CharSetUtils.containsAny("hello", "", "l"));
        assertTrue(CharSetUtils.containsAny("hello", "l", null));
        assertTrue(CharSetUtils.containsAny("hello", "l", ""));
        assertFalse(CharSetUtils.containsAny("hello", null, "z"));
    }

    @Test
    void testContainsAny_RangeBoundaries() {
        assertTrue(CharSetUtils.containsAny("a", "a-c"));
        assertTrue(CharSetUtils.containsAny("c", "a-c"));
        assertTrue(CharSetUtils.containsAny("b", "a-c"));
        assertFalse(CharSetUtils.containsAny("d", "a-c"));
        assertFalse(CharSetUtils.containsAny("`", "a-c"));
        assertTrue(CharSetUtils.containsAny("hello", "e-a"));
        assertFalse(CharSetUtils.containsAny("hello", "d-a"));
        assertTrue(CharSetUtils.containsAny("hello", "o-o"));
    }

    @Test
    void testContainsAny_Negation() {
        assertTrue(CharSetUtils.containsAny("hello", "^h"));
        assertFalse(CharSetUtils.containsAny("hhh", "^h"));
        assertTrue(CharSetUtils.containsAny("hhhx", "^h"));
        assertFalse(CharSetUtils.containsAny("hello", "^a-z"));
        assertTrue(CharSetUtils.containsAny("hello", "^a-g"));
        assertFalse(CharSetUtils.containsAny("abc", "^a-c"));
        assertTrue(CharSetUtils.containsAny("abcd", "^a-c"));
    }

    @Test
    void testContainsAny_LiteralCaret() {
        assertFalse(CharSetUtils.containsAny("abc", "^"));
        assertTrue(CharSetUtils.containsAny("a^c", "^"));
        assertFalse(CharSetUtils.containsAny("bc", "a^"));
        assertTrue(CharSetUtils.containsAny("b^", "a^"));
        assertTrue(CharSetUtils.containsAny("xa", "a^"));
    }

    @Test
    void testContainsAny_LiteralHyphen() {
        assertFalse(CharSetUtils.containsAny("abc", "-"));
        assertTrue(CharSetUtils.containsAny("a-c", "-"));
        assertTrue(CharSetUtils.containsAny("x-", "a-"));
        assertTrue(CharSetUtils.containsAny("xa", "a-"));
        assertFalse(CharSetUtils.containsAny("xb", "a-"));
        assertTrue(CharSetUtils.containsAny("x-", "-a"));
        assertTrue(CharSetUtils.containsAny("xa", "-a"));
        assertFalse(CharSetUtils.containsAny("xb", "-a"));
    }

    @Test
    void testContainsAny_CaseSensitivity() {
        assertFalse(CharSetUtils.containsAny("hello", "H"));
        assertTrue(CharSetUtils.containsAny("Hello", "H"));
        assertFalse(CharSetUtils.containsAny("hello", "A-Z"));
        assertTrue(CharSetUtils.containsAny("hello", "a-z"));
    }

    @Test
    void testContainsAny_NonAscii() {
        assertTrue(CharSetUtils.containsAny("caf\u00e9", "\u00e9"));
        assertFalse(CharSetUtils.containsAny("cafe", "\u00e9"));
        assertTrue(CharSetUtils.containsAny("caf\u00e9", "\u00e0-\u00fc"));
        assertFalse(CharSetUtils.containsAny("cafe", "\u00e0-\u00fc"));
    }

    @Test
    void testCount_Javadoc() {
        assertEquals(0, CharSetUtils.count(null, (String[]) null));
        assertEquals(0, CharSetUtils.count(null, "a-z"));
        assertEquals(0, CharSetUtils.count("", (String[]) null));
        assertEquals(0, CharSetUtils.count("", "a-z"));
        assertEquals(0, CharSetUtils.count("hello", (String[]) null));
        assertEquals(0, CharSetUtils.count("hello", ""));
        assertEquals(3, CharSetUtils.count("hello", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "a-e"));
    }

    @Test
    void testCount_EmptySets() {
        assertEquals(0, CharSetUtils.count("hello"));
        assertEquals(0, CharSetUtils.count("hello", new String[0]));
        assertEquals(0, CharSetUtils.count("hello", new String[] {null}));
        assertEquals(0, CharSetUtils.count("hello", null, null));
        assertEquals(0, CharSetUtils.count("hello", "", null));
        assertEquals(0, CharSetUtils.count("hello", "", ""));
    }

    @Test
    void testCount_MultipleAndMixedSets() {
        assertEquals(3, CharSetUtils.count("hello", "h", "l"));
        assertEquals(3, CharSetUtils.count("hello", "h", "l", "h"));
        assertEquals(2, CharSetUtils.count("hello", "l", "l"));
        assertEquals(3, CharSetUtils.count("hello", "a-e", "l"));
        assertEquals(2, CharSetUtils.count("hello", null, "l"));
        assertEquals(2, CharSetUtils.count("hello", "", "l"));
        assertEquals(2, CharSetUtils.count("hello", "l", null));
        assertEquals(2, CharSetUtils.count("hello", "l", ""));
        assertEquals(0, CharSetUtils.count("hello", null, "z"));
    }

    @Test
    void testCount_RangeBoundaries() {
        assertEquals(3, CharSetUtils.count("abcde", "b-d"));
        assertEquals(1, CharSetUtils.count("abcde", "a-a"));
        assertEquals(5, CharSetUtils.count("abcde", "a-e"));
        assertEquals(5, CharSetUtils.count("abcde", "e-a"));
        assertEquals(0, CharSetUtils.count("abcde", "f-z"));
        assertEquals(0, CharSetUtils.count("abcde", "z-f"));
        assertEquals(4, CharSetUtils.count("aabbc", "a-b", "a-b", "x"));
    }

    @Test
    void testCount_RepeatedChars() {
        assertEquals(2, CharSetUtils.count("hello", "l"));
        assertEquals(4, CharSetUtils.count("aaaa", "a"));
        assertEquals(0, CharSetUtils.count("aaaa", "b"));
    }

    @Test
    void testCount_Negation() {
        assertEquals(4, CharSetUtils.count("hello", "^h"));
        assertEquals(3, CharSetUtils.count("hello", "^l"));
        assertEquals(0, CharSetUtils.count("hhh", "^h"));
        assertEquals(3, CharSetUtils.count("abcdef", "^a-c"));
        assertEquals(0, CharSetUtils.count("abc", "^a-c"));
        assertEquals(5, CharSetUtils.count("hello", "^z"));
    }

    @Test
    void testCount_LiteralCaretAndHyphen() {
        assertEquals(0, CharSetUtils.count("abc", "^"));
        assertEquals(2, CharSetUtils.count("a^b^", "^"));
        assertEquals(4, CharSetUtils.count("a^b^a", "a^"));
        assertEquals(1, CharSetUtils.count("b^", "a^"));
        assertEquals(0, CharSetUtils.count("abc", "-"));
        assertEquals(2, CharSetUtils.count("a-b-", "-"));
        assertEquals(2, CharSetUtils.count("a-b", "a-"));
        assertEquals(1, CharSetUtils.count("b-", "a-"));
        assertEquals(2, CharSetUtils.count("a-b", "-a"));
        assertEquals(0, CharSetUtils.count("b", "-a"));
    }

    @Test
    void testCount_CaseSensitivity() {
        assertEquals(0, CharSetUtils.count("Hello HELLO", "h"));
        assertEquals(2, CharSetUtils.count("Hello HELLO", "H"));
        assertEquals(4, CharSetUtils.count("Hello", "a-z"));
        assertEquals(1, CharSetUtils.count("Hello", "A-Z"));
    }

    @Test
    void testCount_NonAscii() {
        assertEquals(2, CharSetUtils.count("\u00e9\u00e9 a", "\u00e9"));
        assertEquals(0, CharSetUtils.count("ee a", "\u00e9"));
        assertEquals(1, CharSetUtils.count("caf\u00e9", "\u00e0-\u00fc"));
    }

    @Test
    void testDelete_Javadoc() {
        assertNull(CharSetUtils.delete(null, (String[]) null));
        assertNull(CharSetUtils.delete(null, "a-z"));
        assertEquals("", CharSetUtils.delete("", (String[]) null));
        assertEquals("", CharSetUtils.delete("", "a-z"));
        assertEquals("hello", CharSetUtils.delete("hello", (String[]) null));
        assertEquals("hello", CharSetUtils.delete("hello", ""));
        assertEquals("eo", CharSetUtils.delete("hello", "hl"));
        assertEquals("ho", CharSetUtils.delete("hello", "le"));
    }

    @Test
    void testDelete_EmptySetReturnsSameInstance() {
        final String str = new String("hello");
        assertSame(str, CharSetUtils.delete(str, (String[]) null));
        assertSame(str, CharSetUtils.delete(str));
        assertSame(str, CharSetUtils.delete(str, new String[0]));
        assertSame(str, CharSetUtils.delete(str, ""));
        assertSame(str, CharSetUtils.delete(str, new String[] {null}));
        assertSame(str, CharSetUtils.delete(str, null, null));
        assertSame(str, CharSetUtils.delete(str, "", null));
        final String empty = new String();
        assertSame(empty, CharSetUtils.delete(empty, "a"));
    }

    @Test
    void testDelete_MultipleAndMixedSets() {
        assertEquals("eo", CharSetUtils.delete("hello", "h", "l"));
        assertEquals("eo", CharSetUtils.delete("hello", "h-l"));
        assertEquals("", CharSetUtils.delete("hello", "h", "e", "l", "o"));
        assertEquals("heo", CharSetUtils.delete("hello", null, "l"));
        assertEquals("heo", CharSetUtils.delete("hello", "", "l"));
        assertEquals("heo", CharSetUtils.delete("hello", "l", null));
        assertEquals("heo", CharSetUtils.delete("hello", "l", ""));
        assertEquals("hello", CharSetUtils.delete("hello", null, "z"));
        assertEquals("eo", CharSetUtils.delete("hello", "h", "a-c", "l"));
    }

    @Test
    void testDelete_RangesAndBoundaries() {
        assertEquals("ae", CharSetUtils.delete("abcde", "b-d"));
        assertEquals("b", CharSetUtils.delete("aab", "a-a"));
        assertEquals("", CharSetUtils.delete("abcde", "a-e"));
        assertEquals("", CharSetUtils.delete("abcde", "e-a"));
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java (lines 280-545)`

<details>
<summary>241 lines</summary>

```
        assertEquals("", CharSetUtils.delete("abcde", "e-a"));
        assertEquals("ae", CharSetUtils.delete("abcde", "d-b"));
        assertEquals("abcde", CharSetUtils.delete("abcde", "f-z"));
        assertEquals("bcde", CharSetUtils.delete("abcde", "a"));
        assertEquals("abcd", CharSetUtils.delete("abcde", "e"));
    }

    @Test
    void testDelete_Negation() {
        assertEquals("h", CharSetUtils.delete("hello", "^h"));
        assertEquals("ll", CharSetUtils.delete("hello", "^l"));
        assertEquals("abc", CharSetUtils.delete("abcdef", "^a-c"));
        assertEquals("", CharSetUtils.delete("hello", "^z"));
        assertEquals("hello", CharSetUtils.delete("hello", "^a-z"));
    }

    @Test
    void testDelete_LiteralCaretAndHyphen() {
        assertEquals("abc", CharSetUtils.delete("abc", "^"));
        assertEquals("ab", CharSetUtils.delete("a^b^", "^"));
        assertEquals("bc", CharSetUtils.delete("a^bc", "a^"));
        assertEquals("b", CharSetUtils.delete("a^b^", "a^"));
        assertEquals("d", CharSetUtils.delete("ab^d", "a-c^"));
        assertEquals("abc", CharSetUtils.delete("a-b-c", "-"));
        assertEquals("bc", CharSetUtils.delete("a-b-c", "a-"));
        assertEquals("bc", CharSetUtils.delete("a-b-c", "-a"));
    }

    @Test
    void testDelete_EverythingAndNothing() {
        assertEquals("", CharSetUtils.delete("hello", "a-z"));
        assertEquals("hello", CharSetUtils.delete("hello", "x-z"));
        assertEquals("", CharSetUtils.delete("aaaa", "a"));
        assertEquals("hello", CharSetUtils.delete("hello", "H"));
    }

    @Test
    void testDelete_CaseSensitivity() {
        assertEquals("ello", CharSetUtils.delete("Hello", "H"));
        assertEquals("Hello", CharSetUtils.delete("Hello", "h"));
        assertEquals("H", CharSetUtils.delete("Hello", "a-z"));
        assertEquals("ello", CharSetUtils.delete("Hello", "A-Z"));
    }

    @Test
    void testDelete_NonAscii() {
        assertEquals("caf", CharSetUtils.delete("caf\u00e9", "\u00e9"));
        assertEquals("cafe", CharSetUtils.delete("cafe", "\u00e9"));
        assertEquals("caf", CharSetUtils.delete("caf\u00e9\u00e9", "\u00e0-\u00fc"));
        assertEquals("\u00e9\u00e9", CharSetUtils.delete("c\u00e9af\u00e9", "a-z"));
    }

    @Test
    void testKeep_Javadoc() {
        assertNull(CharSetUtils.keep(null, (String[]) null));
        assertNull(CharSetUtils.keep(null, "a-z"));
        assertEquals("", CharSetUtils.keep("", (String[]) null));
        assertEquals("", CharSetUtils.keep("", "a-z"));
        assertEquals("", CharSetUtils.keep("hello", (String[]) null));
        assertEquals("", CharSetUtils.keep("hello", ""));
        assertEquals("hll", CharSetUtils.keep("hello", "hl"));
        assertEquals("ell", CharSetUtils.keep("hello", "le"));
    }

    @Test
    void testKeep_EmptySets() {
        assertEquals("", CharSetUtils.keep("hello"));
        assertEquals("", CharSetUtils.keep("hello", new String[0]));
        assertEquals("", CharSetUtils.keep("hello", new String[] {null}));
        assertEquals("", CharSetUtils.keep("hello", null, null));
        assertEquals("", CharSetUtils.keep("hello", "", null));
        assertEquals("", CharSetUtils.keep("hello", "", ""));
        assertNull(CharSetUtils.keep(null));
        assertNull(CharSetUtils.keep(null, "", null));
    }

    @Test
    void testKeep_MultipleAndMixedSets() {
        assertEquals("hll", CharSetUtils.keep("hello", "h", "l"));
        assertEquals("hll", CharSetUtils.keep("hello", "h-l"));
        assertEquals("hello", CharSetUtils.keep("hello", "h", "e", "l", "o"));
        assertEquals("ll", CharSetUtils.keep("hello", null, "l"));
        assertEquals("ll", CharSetUtils.keep("hello", "", "l"));
        assertEquals("ll", CharSetUtils.keep("hello", "l", null));
        assertEquals("ll", CharSetUtils.keep("hello", "l", ""));
        assertEquals("h", CharSetUtils.keep("hello", "", "h"));
        assertEquals("", CharSetUtils.keep("hello", null, "z"));
        assertEquals("ell", CharSetUtils.keep("hello", "e", "l", "x-z"));
    }

    @Test
    void testKeep_RangesAndBoundaries() {
        assertEquals("bcd", CharSetUtils.keep("abcde", "b-d"));
        assertEquals("aa", CharSetUtils.keep("aab", "a-a"));
        assertEquals("abcde", CharSetUtils.keep("abcde", "a-e"));
        assertEquals("abcde", CharSetUtils.keep("abcde", "e-a"));
        assertEquals("bcd", CharSetUtils.keep("abcde", "d-b"));
        assertEquals("", CharSetUtils.keep("abcde", "f-z"));
        assertEquals("a", CharSetUtils.keep("abcde", "a"));
        assertEquals("e", CharSetUtils.keep("abcde", "e"));
    }

    @Test
    void testKeep_Negation() {
        assertEquals("ello", CharSetUtils.keep("hello", "^h"));
        assertEquals("heo", CharSetUtils.keep("hello", "^l"));
        assertEquals("def", CharSetUtils.keep("abcdef", "^a-c"));
        assertEquals("hello", CharSetUtils.keep("hello", "^z"));
        assertEquals("", CharSetUtils.keep("hello", "^a-z"));
    }

    @Test
    void testKeep_LiteralCaretAndHyphen() {
        assertEquals("", CharSetUtils.keep("abc", "^"));
        assertEquals("^^", CharSetUtils.keep("a^b^", "^"));
        assertEquals("a^", CharSetUtils.keep("a^bc", "a^"));
        assertEquals("a^^", CharSetUtils.keep("a^b^", "a^"));
        assertEquals("ab^", CharSetUtils.keep("ab^d", "a-c^"));
        assertEquals("--", CharSetUtils.keep("a-b-c", "-"));
        assertEquals("a--", CharSetUtils.keep("a-b-c", "a-"));
        assertEquals("a--", CharSetUtils.keep("a-b-c", "-a"));
    }

    @Test
    void testKeep_EverythingAndNothing() {
        assertEquals("hello", CharSetUtils.keep("hello", "a-z"));
        assertEquals("", CharSetUtils.keep("hello", "x-z"));
        assertEquals("aaaa", CharSetUtils.keep("aaaa", "a"));
        assertEquals("", CharSetUtils.keep("hello", "H"));
    }

    @Test
    void testKeep_CaseSensitivity() {
        assertEquals("H", CharSetUtils.keep("Hello", "H"));
        assertEquals("", CharSetUtils.keep("Hello", "h"));
        assertEquals("ello", CharSetUtils.keep("Hello", "a-z"));
        assertEquals("H", CharSetUtils.keep("Hello", "A-Z"));
    }

    @Test
    void testKeep_NonAscii() {
        assertEquals("\u00e9", CharSetUtils.keep("caf\u00e9", "\u00e9"));
        assertEquals("", CharSetUtils.keep("cafe", "\u00e9"));
        assertEquals("\u00e9\u00e9", CharSetUtils.keep("c\u00e9af\u00e9", "\u00e0-\u00fc"));
        assertEquals("caf", CharSetUtils.keep("caf\u00e9", "a-z"));
    }

    @Test
    void testKeepAndDelete_Complementary() {
        final String str = "Hello, w\u00f6rld-^!";
        for (final String set : new String[] {"a-z", "^a-z", "lo", "^l", "-", "^", "e-a"}) {
            assertEquals(str.length(), CharSetUtils.keep(str, set).length() + CharSetUtils.delete(str, set).length());
            assertEquals(CharSetUtils.count(str, set), CharSetUtils.keep(str, set).length());
        }
    }

    @Test
    void testSqueeze_Javadoc() {
        assertNull(CharSetUtils.squeeze(null, (String[]) null));
        assertNull(CharSetUtils.squeeze(null, "a-z"));
        assertEquals("", CharSetUtils.squeeze("", (String[]) null));
        assertEquals("", CharSetUtils.squeeze("", "a-z"));
        assertEquals("hello", CharSetUtils.squeeze("hello", (String[]) null));
        assertEquals("hello", CharSetUtils.squeeze("hello", ""));
        assertEquals("helo", CharSetUtils.squeeze("hello", "k-p"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "a-e"));
    }

    @Test
    void testSqueeze_EmptySetReturnsSameInstance() {
        final String str = new String("heello");
        assertSame(str, CharSetUtils.squeeze(str, (String[]) null));
        assertSame(str, CharSetUtils.squeeze(str));
        assertSame(str, CharSetUtils.squeeze(str, new String[0]));
        assertSame(str, CharSetUtils.squeeze(str, ""));
        assertSame(str, CharSetUtils.squeeze(str, new String[] {null}));
        assertSame(str, CharSetUtils.squeeze(str, null, null));
        assertSame(str, CharSetUtils.squeeze(str, "", null));
        final String empty = new String();
        assertSame(empty, CharSetUtils.squeeze(empty, "a"));
    }

    @Test
    void testSqueeze_MultipleAndMixedSets() {
        assertEquals("helo", CharSetUtils.squeeze("hello", "l", "x"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a", "b", "c"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "a", "x"));
        assertEquals("aabbc", CharSetUtils.squeeze("aabbcc", "c", "x"));
        assertEquals("helo", CharSetUtils.squeeze("hello", null, "l"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "", "l"));
        assertEquals("helo", CharSetUtils.squeeze("hello", "l", null));
        assertEquals("helo", CharSetUtils.squeeze("hello", "l", ""));
        assertEquals("hello", CharSetUtils.squeeze("hello", null, "z"));
    }

    @Test
    void testSqueeze_RepeatedCharacters() {
        assertEquals("helo world", CharSetUtils.squeeze("helloo wwworld", "a-z"));
        assertEquals("hello wwworld", CharSetUtils.squeeze("helloo wwworld", "o"));
        assertEquals("helloo world", CharSetUtils.squeeze("helloo wwworld", "w"));
        assertEquals("helloo wwworld", CharSetUtils.squeeze("helloo wwworld", "x"));
        assertEquals("helloo wwworld", CharSetUtils.squeeze("helloo wwworld", " "));
        assertEquals("a", CharSetUtils.squeeze("aaa", "a"));
        assertEquals("a", CharSetUtils.squeeze("aaaaaaaaaa", "a"));
        assertEquals("aaaa", CharSetUtils.squeeze("aaaa", "b"));
        assertEquals("a", CharSetUtils.squeeze("aa", "a"));
        assertEquals("aabbaa", CharSetUtils.squeeze("aabbaa", "c"));
    }

    @Test
    void testSqueeze_PositionsInString() {
        assertEquals("abc", CharSetUtils.squeeze("aaabc", "a"));
        assertEquals("abc", CharSetUtils.squeeze("abccc", "c"));
        assertEquals("abc", CharSetUtils.squeeze("abbbc", "b"));
        assertEquals("abc", CharSetUtils.squeeze("aaabbbccc", "a-c"));
        assertEquals("aba", CharSetUtils.squeeze("aabaa", "a"));
        assertEquals("abba", CharSetUtils.squeeze("aabbaa", "a"));
        assertEquals("bbbabbb", CharSetUtils.squeeze("bbbaaabbb", "a"));
        assertEquals("abab", CharSetUtils.squeeze("aabbaabb", "a-b"));
    }

    @Test
    void testSqueeze_SingleCharAndAlternating() {
        assertEquals("a", CharSetUtils.squeeze("a", "a"));
        assertEquals("a", CharSetUtils.squeeze("a", "b"));
        assertEquals("ababab", CharSetUtils.squeeze("ababab", "ab"));
        assertEquals("ababab", CharSetUtils.squeeze("ababab", "a-b"));
        assertEquals("abab", CharSetUtils.squeeze("aabbaabb", "ab"));
    }

    @Test
    void testSqueeze_Negation() {
        assertEquals("aabc", CharSetUtils.squeeze("aabbcc", "^a"));
        assertEquals("aabbc", CharSetUtils.squeeze("aabbcc", "^a-b"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "^z"));
        assertEquals("aabbcc", CharSetUtils.squeeze("aabbcc", "^a-c"));
        assertEquals("aaaa", CharSetUtils.squeeze("aaaa", "^a"));
        assertEquals("a", CharSetUtils.squeeze("aaaa", "^b"));
    }

    @Test
    void testSqueeze_RangeAndLiterals() {
        assertEquals("abzz", CharSetUtils.squeeze("aabbzz", "e-a"));
        assertEquals("a-b", CharSetUtils.squeeze("a--b", "-"));
        assertEquals("a^b", CharSetUtils.squeeze("a^^b", "^"));
        assertEquals("a^^b", CharSetUtils.squeeze("a^^b", "a-"));
        assertEquals("a-b", CharSetUtils.squeeze("aa--b", "a-"));
        assertEquals("a^b", CharSetUtils.squeeze("aa^^b", "a^"));
    }

    @Test
    void testSqueeze_CaseSensitivity() {
        assertEquals("aAAa", CharSetUtils.squeeze("aAAa", "b"));
        assertEquals("aAAa", CharSetUtils.squeeze("aAAa", "a"));
        assertEquals("aAa", CharSetUtils.squeeze("aAAa", "A"));
        assertEquals("aAa", CharSetUtils.squeeze("aAAa", "A-Z"));
    }

    @Test
    void testSqueeze_NonAscii() {
        assertEquals("caf\u00e9", CharSetUtils.squeeze("caf\u00e9\u00e9\u00e9", "\u00e9"));
        assertEquals("caf\u00e9\u00e9", CharSetUtils.squeeze("caf\u00e9\u00e9", "e"));
        assertEquals("caf\u00e9", CharSetUtils.squeeze("caf\u00e9\u00e9", "\u00e0-\u00fc"));
        assertEquals("\u00e9a\u00e9", CharSetUtils.squeeze("\u00e9\u00e9a\u00e9\u00e9", "\u00e9"));
    }
}
```

</details>


### `bash`

**Run the new test class**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip 2>&1 | tail -40; cat target/surefire-reports/*CharSetUtilsTest.txt; git status --short`

<details>
<summary>6 lines</summary>

```
-------------------------------------------------------------------------------
Test set: org.apache.commons.lang3.CharSetUtilsTest
-------------------------------------------------------------------------------
Tests run: 49, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.205 s -- in org.apache.commons.lang3.CharSetUtilsTest
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 6 completed with exit code 0>
```

</details>


### `bash`

**Compare header and find other CharSetUtils tests**

`$ cd /workspace && ls src/test/java/org/apache/commons/lang3/CharSetTest.java && head -20 src/test/java/org/apache/commons/lang3/CharSetTest.java; grep -n "CharSetUtils" -r src/test --include=*.java -l; grep -n "pitest\|jacoco" pom.xml | head`

<details>
<summary>29 lines</summary>

```
src/test/java/org/apache/commons/lang3/CharSetTest.java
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

src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
165:    <commons.jacoco.haltOnFailure>true</commons.jacoco.haltOnFailure>
166:    <commons.jacoco.classRatio>0.99</commons.jacoco.classRatio>
167:    <commons.jacoco.instructionRatio>0.96</commons.jacoco.instructionRatio>
168:    <commons.jacoco.methodRatio>0.96</commons.jacoco.methodRatio>
169:    <commons.jacoco.branchRatio>0.92</commons.jacoco.branchRatio>
170:    <commons.jacoco.lineRatio>0.96</commons.jacoco.lineRatio>
171:    <commons.jacoco.complexityRatio>0.91</commons.jacoco.complexityRatio>
<shellId: 7 completed with exit code 0>
```

</details>


### `bash`

**Check line length, whitespace, style precedent**

`$ cd /workspace && awk 'length>120{print FILENAME":"NR": "length}' src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java; grep -nP "\t| +$" src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java | head; grep -rn "new String(" src/test/java/org/apache/commons/lang3/StringUtilsTest.java | head -3; ls src/main/resources/ src/conf 2>/dev/null | head; git log --oneline -1`

<details>
<summary>10 lines</summary>

```
1871:        final String str = new String(new char[]{'o', 'o', 'f', 'o', 'o'});
2028:        final String str = new String(new char[] { 'o', 'o', 'f', 'o', 'o' });
2846:        final String s = new String(codePoints, 0, codePoints.length);
src/conf:
checkstyle
pmd-exclude.properties
pmd-ruleset.xml
spotbugs-exclude-filter.xml
da699f0 Initial import
<shellId: 8 completed with exit code 0>
```

</details>


### Copilot

**No blocking problems found.** The new test file `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` is sound, and I have only minor, optional notes.

**Verification**
- `git status --short` shows only `?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`. There is no tracked diff, so no production code was modified.
- `mvn -o -q test -Dtest=CharSetUtilsTest` ran 49 tests with 0 failures, 0 errors and 0 skipped.
- I did not run a mutation tool. I judged mutation resistance by reading the assertions against the code.

**Coverage of public methods**
- `containsAny`, `count`, `delete`, `keep` and `squeeze` each have `_Javadoc`, `_EmptySets`, multi-set, range-boundary, negation, literal `^`/`-`, case-sensitivity and non-ASCII tests.
- The deprecated public constructor is covered at lines 38-43. It has `@SuppressWarnings("deprecation")`, calls `new CharSetUtils()` and checks the constructor is public. `testClass` checks the class is public and non-final.
- Every Javadoc `<pre>` line is asserted in the `_Javadoc` tests. The `*` wildcard rows are covered with representative inputs:
  - `(String[]) null`
  - `""`
  - `new String[0]`
  - `new String[] {null}`
  - `null, null`
  - `"", null`
- Null and empty `str` are covered for all five methods, including `keep(null)` and `keep(null, "", null)`.

**Assertion quality**
- All assertions are exact, using `assertEquals`, `assertSame`, `assertNull`, `assertTrue` and `assertFalse`. None use loose or tautological checks.
- The `assertSame` tests with `new String(...)` pin down the early-return contract in `delete` and `squeeze`.
- The squeeze tests exercise the start, middle and end of the string, alternating runs, and the `inChars`/`notInChars` state. Some mutations of the `notInChars` caching are equivalent, because `contains` is deterministic, so no test can kill them.
- `testKeepAndDelete_Complementary` adds a cross-method invariant over several sets.

**Conventions**
- The Apache license header matches `CharSetTest.java`.
- The class is package-private, extends `AbstractLangTest`, and its test methods are package-private.
- Imports are explicit with no wildcards, and all of them are used.
- There are no tabs, trailing whitespace or lines over 120 characters.
- There are no `final` violations and nothing beyond Java 8.

**Optional nits (not blocking)**
1. Lines 297, 298, 326 and 327 use `new String("...")` and `new String()` to get distinct instances for `assertSame`. This is deliberate and has precedent in `StringUtilsTest`. Static analysis (SpotBugs `DM_STRING_CTOR`, PMD `StringInstantiation`) may flag it. If it does, add a short comment or a `@SuppressWarnings`, or build the string with `new String(new char[] {...})`.
2. `testClass` at line 31 asserts the class is non-final. This pins current behaviour, which is a deliberate binary-compatibility choice, but it would fail if the class is made final in 4.0. That fits the TODO in the constructor Javadoc, so it is fine.


---

<sub>4m 33s</sub>

### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` with 49 tests, and no production code changed.

- **Coverage:** `containsAny`, `count`, `delete`, `keep` and `squeeze`, plus the deprecated constructor.
- **What each method is tested on:** every Javadoc example, null and empty inputs, empty set variants, multiple set arguments, ranges, negation, literal `^` and `-`, case sensitivity and non-ASCII characters.
- **Squeeze and same-instance cases:** squeeze has run-based cases at the start, middle and end of strings. `assertSame` checks that `delete` and `squeeze` return the same string when the set is empty.
- **Style:** it follows the `CharSetTest` conventions, including `extends AbstractLangTest` and the license header.

**Verification:** `mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false` fails before any test runs, because the RAT license check flags 11 files that were already in the repo (`AGENTS.md` and the `.github` agent and skill markdown files). With `-Drat.skip=true` added, all 49 tests pass: 0 failures, 0 errors, 0 skipped. The reviewer found no blocking problems.

The `assertSame` tests build strings with `new String(...)`, which static analysis tools such as SpotBugs may flag.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
