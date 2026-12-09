# Copilot CLI Session

> [!NOTE]
> - **Session ID:** `7acd68f9-ad99-4be8-a641-a66c6969de1d`  
> - **Started:** 12/9/2026, 7:36:11 PM  
> - **Duration:** 3m 41s  
> - **Exported:** 12/9/2026, 7:39:53 PM  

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

Starting with the explorer to gather contracts and test conventions.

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


### `glob`

**src/test/java/org/apache/commons/lang3/CharSet\*Test.java**

`"src/test/java/org/apache/commons/lang3/CharSet*Test.java"`

```
./src/test/java/org/apache/commons/lang3/CharSetTest.java
```


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java`

<details>
<summary>398 lines</summary>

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

    @Test
    void testConstructor_String_comboNegated() {
        CharSet set;
        CharRange[] array;

        set = CharSet.getInstance("^abc");
        array = set.getCharRanges();
        assertEquals(3, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('c')));

        set = CharSet.getInstance("b^ac");
        array = set.getCharRanges();
        assertEquals(3, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('c')));

        set = CharSet.getInstance("db^ac");
        array = set.getCharRanges();
        assertEquals(4, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.is('d')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('a')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('c')));

        set = CharSet.getInstance("^b^a");
        array = set.getCharRanges();
        assertEquals(2, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('b')));
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('a')));

        set = CharSet.getInstance("b^a-c^z");
        array = set.getCharRanges();
        assertEquals(3, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isNotIn('a', 'c')));
        assertTrue(ArrayUtils.contains(array, CharRange.isNot('z')));
        assertTrue(ArrayUtils.contains(array, CharRange.is('b')));
    }

    @Test
    void testConstructor_String_oddCombinations() {
        CharSet set;
        CharRange[] array;

        set = CharSet.getInstance("a-^c");
        array = set.getCharRanges();
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('a', '^'))); // "a-^"
        assertTrue(ArrayUtils.contains(array, CharRange.is('c'))); // "c"
        assertFalse(set.contains('b'));
        assertTrue(set.contains('^'));
        assertTrue(set.contains('_')); // between ^ and a
        assertTrue(set.contains('c'));

        set = CharSet.getInstance("^a-^c");
        array = set.getCharRanges();
        assertTrue(ArrayUtils.contains(array, CharRange.isNotIn('a', '^'))); // "^a-^"
        assertTrue(ArrayUtils.contains(array, CharRange.is('c'))); // "c"
        assertTrue(set.contains('b'));
        assertFalse(set.contains('^'));
        assertFalse(set.contains('_')); // between ^ and a

        set = CharSet.getInstance("a- ^-- "); //contains everything
        array = set.getCharRanges();
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('a', ' '))); // "a- "
        assertTrue(ArrayUtils.contains(array, CharRange.isNotIn('-', ' '))); // "^-- "
        assertTrue(set.contains('#'));
        assertTrue(set.contains('^'));
        assertTrue(set.contains('a'));
        assertTrue(set.contains('*'));
        assertTrue(set.contains('A'));

        set = CharSet.getInstance("^-b");
        array = set.getCharRanges();
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('^', 'b'))); // "^-b"
        assertTrue(set.contains('b'));
        assertTrue(set.contains('_')); // between ^ and a
        assertFalse(set.contains('A'));
        assertTrue(set.contains('^'));

        set = CharSet.getInstance("b-^");
        array = set.getCharRanges();
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('^', 'b'))); // "b-^"
        assertTrue(set.contains('b'));
        assertTrue(set.contains('^'));
        assertTrue(set.contains('a')); // between ^ and b
        assertFalse(set.contains('c'));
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
        array = set.getCharRanges();
        assertEquals("[]", set.toString());
        assertEquals(0, array.length);

        set = CharSet.getInstance("");
        array = set.getCharRanges();
        assertEquals("[]", set.toString());
        assertEquals(0, array.length);

        set = CharSet.getInstance("a");
        array = set.getCharRanges();
        assertEquals("[a]", set.toString());
        assertEquals(1, array.length);
        assertEquals("a", array[0].toString());

        set = CharSet.getInstance("^a");
        array = set.getCharRanges();
        assertEquals("[^a]", set.toString());
        assertEquals(1, array.length);
        assertEquals("^a", array[0].toString());

        set = CharSet.getInstance("a-e");
        array = set.getCharRanges();
        assertEquals("[a-e]", set.toString());
        assertEquals(1, array.length);
        assertEquals("a-e", array[0].toString());

        set = CharSet.getInstance("^a-e");
        array = set.getCharRanges();
        assertEquals("[^a-e]", set.toString());
        assertEquals(1, array.length);
        assertEquals("^a-e", array[0].toString());
    }

    @Test
    void testContains_Char() {
        final CharSet btod = CharSet.getInstance("b-d");
        final CharSet dtob = CharSet.getInstance("d-b");
        final CharSet bcd = CharSet.getInstance("bcd");
        final CharSet bd = CharSet.getInstance("bd");
        final CharSet notbtod = CharSet.getInstance("^b-d");

        assertFalse(btod.contains('a'));
        assertTrue(btod.contains('b'));
        assertTrue(btod.contains('c'));
        assertTrue(btod.contains('d'));
        assertFalse(btod.contains('e'));

        assertFalse(bcd.contains('a'));
        assertTrue(bcd.contains('b'));
        assertTrue(bcd.contains('c'));
        assertTrue(bcd.contains('d'));
        assertFalse(bcd.contains('e'));

        assertFalse(bd.contains('a'));
        assertTrue(bd.contains('b'));
        assertFalse(bd.contains('c'));
        assertTrue(bd.contains('d'));
        assertFalse(bd.contains('e'));

        assertTrue(notbtod.contains('a'));
        assertFalse(notbtod.contains('b'));
        assertFalse(notbtod.contains('c'));
        assertFalse(notbtod.contains('d'));
        assertTrue(notbtod.contains('e'));

        assertFalse(dtob.contains('a'));
        assertTrue(dtob.contains('b'));
        assertTrue(dtob.contains('c'));
        assertTrue(dtob.contains('d'));
        assertFalse(dtob.contains('e'));

        final CharRange[] array = dtob.getCharRanges();
        assertEquals("[b-d]", dtob.toString());
        assertEquals(1, array.length);
    }

    @Test
    void testEquals_Object() {
        final CharSet abc = CharSet.getInstance("abc");
        final CharSet abc2 = CharSet.getInstance("abc");
        final CharSet atoc = CharSet.getInstance("a-c");
        final CharSet atoc2 = CharSet.getInstance("a-c");
        final CharSet notatoc = CharSet.getInstance("^a-c");
        final CharSet notatoc2 = CharSet.getInstance("^a-c");

        assertNotEquals(null, abc);

        assertEquals(abc, abc);
        assertEquals(abc, abc2);
        assertNotEquals(abc, atoc);
        assertNotEquals(abc, notatoc);

        assertNotEquals(atoc, abc);
        assertEquals(atoc, atoc);
        assertEquals(atoc, atoc2);
        assertNotEquals(atoc, notatoc);

        assertNotEquals(notatoc, abc);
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
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('a', 'z')));

        array = CharSet.ASCII_ALPHA_UPPER.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('A', 'Z')));

        array = CharSet.ASCII_NUMERIC.getCharRanges();
        assertEquals(1, array.length);
        assertTrue(ArrayUtils.contains(array, CharRange.isIn('0', '9')));
    }
}
```

</details>


### `glob`

**src/test/java/org/apache/commons/lang3/CharSetUtils\*Test.java**

`"src/test/java/org/apache/commons/lang3/CharSetUtils*Test.java"`

```
No files matched the pattern.
```


### `grep`

**CharSetUtils**

`"CharSetUtils" (src/test)`

```
No matches found.
```


### `grep`

**new (StringUtils|ArrayUtils|ObjectUtils)\\(\\)|SuppressWarnings\\("deprecation"\\)**

`"new (StringUtils|ArrayUtils|ObjectUtils)\(\)|SuppressWarnings\("deprecation"\)" in {StringUtilsTest,ArrayUtilsTest,CharUtilsTest,BooleanUtilsTest}.java (src/test/java/org/apache/commons/lang3)`

<details>
<summary>54 matches</summary>

```
[grep content: 5 matches across 3 file(s) under src/test/java/org/apache/commons/lang3; delimited groups]

StringUtilsTest.java (2 match(es)):
  58-  * Tests for methods of {@link StringUtils}
  59-  * which been moved to their own test classes.
  60-  */
  61: @SuppressWarnings("deprecation") // deliberate use of deprecated code
  62- class StringUtilsTest extends AbstractLangTest {
  63- 
  64-     static final String WHITESPACE;
  65-     static final String NON_WHITESPACE;
  66-     static final String HARD_SPACE;
  67-     static final String TRIMMABLE;
  409- 
  410-     @Test
  411-     void testConstructor() {
  412:         assertNotNull(new StringUtils());
  413-         final Constructor<?>[] cons = StringUtils.class.getDeclaredConstructors();
  414-         assertEquals(1, cons.length);
  415-         assertTrue(Modifier.isPublic(cons[0].getModifiers()));
  416-         assertTrue(Modifier.isPublic(StringUtils.class.getModifiers()));
  417-         assertFalse(Modifier.isFinal(StringUtils.class.getModifiers()));
  418-     }

CharUtilsTest.java (1 match(es)):
  227-         assertEquals('X', CharUtils.toChar((String) null, 'X'));
  228-     }
  229- 
  230:     @SuppressWarnings("deprecation") // intentional test of deprecated method
  231-     @Test
  232-     void testToCharacterObject_char() {
  233-         assertEquals(Character.valueOf('a'), CharUtils.toCharacterObject('a'));
  234-         assertSame(CharUtils.toCharacterObject('a'), CharUtils.toCharacterObject('a'));
  235- 
  236-         for (int i = 0; i < 128; i++) {

ArrayUtilsTest.java (2 match(es)):
  51- /**
  52-  * Tests {@link ArrayUtils}.
  53-  */
  54: @SuppressWarnings("deprecation") // deliberate use of deprecated code
  55- class ArrayUtilsTest extends AbstractLangTest {
  56- 
  57-     private static final class TestClass {
  58-         // empty
  59-     }
  60- 
  220- 
  221-     @Test
  222-     void testConstructor() {
  223:         assertNotNull(new ArrayUtils());
  224-         final Constructor<?>[] cons = ArrayUtils.class.getDeclaredConstructors();
  225-         assertEquals(1, cons.length);
  226-         assertTrue(Modifier.isPublic(cons[0].getModifiers()));
  227-         assertTrue(Modifier.isPublic(ArrayUtils.class.getModifiers()));
  228-         assertFalse(Modifier.isFinal(ArrayUtils.class.getModifiers()));
  229-     }
```

</details>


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

**^ (public|protected|private|/\\\*public\\\*/|@Deprecated)\[^;\]\*\[({\]\\s\*\$**

`"^    (public|protected|private|/\*public\*/|@Deprecated)[^;]*[({]\s*$" (src/main/java/org/apache/commons/lang3/CharSetUtils.java, src/main/java/org/apache/commons/lang3/CharSet.java)`

<details>
<summary>16 matches</summary>

```
src/main/java/org/apache/commons/lang3/CharSet.java:152:    public static CharSet getInstance(final String... setStrs) {
src/main/java/org/apache/commons/lang3/CharSet.java:175:    protected CharSet(final String... set) {
src/main/java/org/apache/commons/lang3/CharSet.java:184:    protected void add(final String str) {
src/main/java/org/apache/commons/lang3/CharSet.java:220:    public boolean contains(final char ch) {
src/main/java/org/apache/commons/lang3/CharSet.java:239:    public boolean equals(final Object obj) {
src/main/java/org/apache/commons/lang3/CharSet.java:258:    /*public*/ CharRange[] getCharRanges() {
src/main/java/org/apache/commons/lang3/CharSet.java:269:    public int hashCode() {
src/main/java/org/apache/commons/lang3/CharSet.java:279:    public String toString() {
src/main/java/org/apache/commons/lang3/CharSetUtils.java:53:    public static boolean containsAny(final String str, final String... set) {
src/main/java/org/apache/commons/lang3/CharSetUtils.java:84:    public static int count(final String str, final String... set) {
src/main/java/org/apache/commons/lang3/CharSetUtils.java:105:    private static boolean deepEmpty(final String[] strings) {
src/main/java/org/apache/commons/lang3/CharSetUtils.java:127:    public static String delete(final String str, final String... set) {
src/main/java/org/apache/commons/lang3/CharSetUtils.java:153:    public static String keep(final String str, final String... set) {
src/main/java/org/apache/commons/lang3/CharSetUtils.java:171:    private static String modify(final String str, final String[] set, final boolean expect) {
src/main/java/org/apache/commons/lang3/CharSetUtils.java:201:    public static String squeeze(final String str, final String... set) {
src/main/java/org/apache/commons/lang3/CharSetUtils.java:244:    public CharSetUtils() {
```

</details>


### Copilot

## `CharSetUtils.java`

Path: `src/main/java/org/apache/commons/lang3/CharSetUtils.java`. The class is `public class CharSetUtils`, `@since 1.0`, tagged `#ThreadSafe#`. The class Javadoc says it "handles `null` input gracefully. An exception will not be thrown for a `null` input."

All public methods are static and take `(String str, String... set)`. They share one call path: a null/empty guard, then `CharSet.getInstance(set)`, then per-character `CharSet.contains(char)`.

The private helper `deepEmpty(String[])` (L105) returns `Streams.of(strings).allMatch(StringUtils::isEmpty)`. It is true when `set` is null, has length 0, or contains only null/"" elements. `Streams.of(null array)` is assumed to yield an empty stream, so `allMatch` returns true. I did not open `Streams` to confirm that.

| Method (line) | Javadoc contract and examples | Code behaviour |
|---|---|---|
| `boolean containsAny(String, String...)` (L53), `@since 3.2` | Returns whether any character of the set is present in `str`. `(null,*)=false`, `("",*)=false`, `(*,null)=false`, `(*,"")=false`, `("hello","k-p")=true`, `("hello","a-d")=false`. | Returns false if `str` is empty or `deepEmpty(set)`. Otherwise it loops over the chars and returns true on the first match. |
| `int count(String, String...)` (L84) | Number of characters in `str` that are in the set. `(null,*)=0`, `("",*)=0`, `(*,null)=0`, `(*,"")=0`, `("hello","k-p")=3`, `("hello","a-e")=1`. Returns "zero if null string input". | Returns 0 on the same guards. Otherwise it counts every occurrence, so duplicates count (`l`, `l`, `o` give 3). |
| `String delete(String, String...)` (L127) | Deletes the set's characters. `(null,*)=null`, `("",*)=""`, `(*,null)=*`, `(*,"")=*`, `("hello","hl")="eo"`, `("hello","le")="ho"`. Returns `null` if the input is null. | If `str` is empty or `deepEmpty(set)`, it returns `str` itself (null stays null). Otherwise it calls `modify(str, set, false)`. |
| `String keep(String, String...)` (L153), `@since 2.0` | Keeps only the set's characters. `(null,*)=null`, `("",*)=""`, `(*,null)=""`, `(*,"")=""`, `("hello","hl")="hll"`, `("hello","le")="ell"`. | Returns null if `str` is null. If `str` is empty or `deepEmpty(set)`, it returns `""`. Otherwise it calls `modify(str, set, true)`. |
| `String squeeze(String, String...)` (L201) | Squeezes repeated characters that are in the set. `(null,*)=null`, `("",*)=""`, `(*,null)=*`, `(*,"")=*`, `("hello","k-p")="helo"`, `("hello","a-e")="hello"`. Returns `null` if the input is null. | Returns `str` itself on the null/empty guards. Otherwise it appends the first char, then drops a char equal to the previous char when the set contains it. `inChars` and `notInChars` cache the last decision to avoid repeated lookups. |

- **`modify` (L171, private):** it implements delete and keep. It appends a char when `chars.contains(chr) == expect`. `delete` is therefore the complement of `keep` once the guards are passed.
- **Deprecated constructor (L244):** `@Deprecated public CharSetUtils() {}`.
  - Javadoc: "CharSetUtils instances should NOT be constructed in standard programming. Instead, the class should be used as `CharSetUtils.evaluateSet(null);`."
  - It adds: "This constructor is public to permit tools that require a JavaBean instance to operate."
  - The tag is `@deprecated TODO Make private in 4.0.`
  - The Javadoc references a non-existent `evaluateSet`. The method Javadocs also say "see evaluateSet" and then point to `@see CharSet#getInstance(String...)` for set syntax.

**Edge cases and quirks**
- `delete` and `squeeze` with a null or empty set return the original string, but `keep` with a null or empty set returns `""`.
- `keep(null, …)` returns null. `keep("", …)` returns `""`.
- `delete` and `squeeze` return the same reference when nothing needs doing.
- Negation works through `CharSet` syntax: `delete("hello", "^l")` removes everything except `l`.
- Squeeze only collapses consecutive identical chars that are in the set. `squeeze("hello","l")` gives `"helo"`, and `squeeze("hello","a-e")` leaves `ll` alone because `l` is not in the set.
- A multi-element `set` array is merged into one CharSet (a union). Null or empty elements inside it are ignored. If all elements are empty, `deepEmpty` short-circuits.
- `containsAny` and `count` take the `char` code-unit path (`toCharArray`), so supplementary characters are treated as surrogate pairs.

## `CharSet.java`

Path: `src/main/java/org/apache/commons/lang3/CharSet.java`. The class is `public class CharSet implements Serializable`, `@since 1.0`, tagged `#ThreadSafe#`. Javadoc: "A set of characters. Instances are immutable, but instances of subclasses may not be."

- **Constants (all `@since 2.0`):**
  - `EMPTY` is `new CharSet((String) null)`.
  - `ASCII_ALPHA` is "a-zA-Z".
  - `ASCII_ALPHA_LOWER` is "a-z".
  - `ASCII_ALPHA_UPPER` is "A-Z".
  - `ASCII_NUMERIC` is "0-9".
  - `protected static final Map\<String,CharSet> COMMON` is a synchronized map. A static block puts in null→EMPTY, ""→EMPTY, "a-zA-Z" and "A-Za-z"→ASCII_ALPHA, "a-z", "A-Z" and "0-9".
- **`public static CharSet getInstance(String... setStrs)` (L152, `@since 2.4`):**
  - Parameter: `setStrs` "Strings to merge into the set, may be null".
  - It returns `null` if the array is null.
  - If `length == 1` and `COMMON` has the string, it returns the shared instance. Otherwise it returns `new CharSet(setStrs)`.
  - The Javadoc syntax rules are:
    - null or "" gives an empty set.
    - A single char such as "a" gives that character.
    - A range such as "a-e" gives the characters from one to the other.
    - A negation such as "^a" or "^a-e" gives all characters except those defined.
    - A combination such as "abe-g" gives the union.
    - The matching order is negated range, then range, then negated single char, then single char. Matching works left to right and restarts after each match.
    - Duplicate ranges are kept once, so "a-ca-c" gives one range.
    - Reversed ranges are normalised, so "a-e" equals "e-a", and "a-ee-a" gives one range.
    - A literal `^` is written either as the last character ("a-z^") or as a separate element (`getInstance("^", "a-z")`).
  - The Javadoc negation examples are:
    ```
    getInstance("^a-c").contains('a') = false
    getInstance("^a-c").contains('d') = true
    getInstance("^^a-c").contains('a') = true   // only '^' is negated
    getInstance("^^a-c").contains('^') = false
    getInstance("^a-cd-f").contains('d') = true
    getInstance("a-c^").contains('^') = true
    getInstance("^", "a-c").contains('^') = true
    ```
  - It also states: "All CharSet objects returned by this method will be immutable."
- **`protected CharSet(String... set)` (L175):** it merges each string via `add`. It `@throws NullPointerException if set is null`, because `Stream.of(set)` is used. It is not deprecated. The only deprecated constructor in these two files is `CharSetUtils()`.
- **`protected void add(String str)` (L184):**
  - A null `str` is ignored.
  - The parser tries these in order:
    1. `remainder>=4`, `^` at pos and `-` at pos+2: negated range (`CharRange.isNotIn`).
    2. `remainder>=3` with `-` at pos+1: range (`isIn`).
    3. `remainder>=2` with `^` at pos: negated char (`isNot`).
    4. Otherwise a single char (`is`).
  - So a trailing `^` or `-` is literal.
- **`public boolean contains(char ch)` (L220):** true if the set contains `ch`. It is synchronized on the set and uses `anyMatch(range -> range.contains(ch))`.
- **`equals(Object)` (L239, `@since 2.0`):** true only if the sets are "defined in the same way". "abc" and "a-c" are not equal. It compares the internal `Set<CharRange>`.
- **`hashCode()` (L269, `@since 2.0`):** `89 + set.hashCode()`.
- **`toString()` (L279):** `set.toString()`, for example `"[a-e]"` or `"[^a]"`.
- **`getCharRanges()` (L258, `@since 2.0`):** package-private (`/*public*/`). It returns a `CharRange[]`, and tests use it.

## Existing tests

- **`CharSetUtils` has no test.** There is no `CharSetUtilsTest` in `src/test`, and grepping `src/test` for `CharSetUtils` finds nothing. A new test would have to be written from scratch.
- **`CharSet` is covered by** `src/test/java/org/apache/commons/lang3/CharSetTest.java`. Its tests are:
  - `testClass`
  - `testConstructor_String_combo`
  - `testConstructor_String_comboNegated`
  - `testConstructor_String_oddCombinations`
  - `testConstructor_String_oddDash`
  - `testConstructor_String_oddNegate`
  - `testConstructor_String_simple`
  - `testContains_Char`
  - `testEquals_Object`
  - `testGetInstance`
  - `testGetInstance_Stringarray`
  - `testHashCode`
  - `testJavadocExamples`
  - `testSerialization`
  - `testStatics`

## Test conventions

- **License header:** the standard ASF block comment, in the "Licensed to the Apache Software Foundation (ASF) under one or more…" form. It is followed by `package org.apache.commons.lang3;` and a blank line. The test files use a slightly different wording from the main sources: "under one\n * or more" and "https://www.apache.org/licenses/LICENSE-2.0".
- **Imports:**
  - All JUnit 5. Individual `import static org.junit.jupiter.api.Assertions.assertEquals;` (and `assertFalse`, `assertNotEquals`, `assertNull`, `assertSame`, `assertTrue`), with no wildcards.
  - `import org.junit.jupiter.api.Test;`
  - Static imports come first, then a blank line, then `java.*`, then `org.junit`.
- **Class declaration:** package-private, `class CharSetTest extends AbstractLangTest`. It has a Javadoc line `/** Tests {@link CharSet}. */`. Methods are package-private `@Test void testXxx()`, with no `public`.
- **`AbstractLangTest`** is a `public class` with an `@AfterEach public void after()`. It asserts `ToStringStyle.getRegistry().isEmpty()`. Every test class extends it.
- **Naming:** `testMethodName` or `testMethodName_ParamTypes[_scenario]`. Examples are `testContains_Char`, `testEquals_Object`, `testGetInstance_Stringarray` and `testConstructor_String_oddDash`. There are also `testClass`, `testStatics`, `testJavadocExamples` and `testSerialization`.
- **Javadoc example tests:** `testJavadocExamples` repeats the Javadoc examples as assertions.
- **Style:** locals are declared `final` where possible. In the older CharSetTest tests a local is reused (`CharSet set; CharRange[] array;`) with inline `//` comments.
- **Constructor tests:**
  - `StringUtilsTest.testConstructor()` (L410) and `ArrayUtilsTest.testConstructor()` (L222) both do the following:
    ```java
    assertNotNull(new StringUtils());
    final Constructor\<?>[] cons = StringUtils.class.getDeclaredConstructors();
    assertEquals(1, cons.length);
    assertTrue(Modifier.isPublic(cons[0].getModifiers()));
    assertTrue(Modifier.isPublic(StringUtils.class.getModifiers()));
    assertFalse(Modifier.isFinal(StringUtils.class.getModifiers()));
    ```
  - Both classes carry `@SuppressWarnings("deprecation") // deliberate use of deprecated code` at class level, because they call the deprecated constructor. At method level the same comment appears in a different wording, for example `CharUtilsTest` L230 has `// intentional test of deprecated method`.
  - A `CharSetUtilsTest` would follow this pattern with `new CharSetUtils()`. `CharSetUtils` has exactly one declared constructor, a public deprecated one, and the class is public and non-final.
  - `CharSetTest.testClass()` is the shorter variant. It only checks `Modifier.isPublic` and `!isFinal` on the class.


---

<sub>45s</sub>

### Copilot

Now delegating test writing.

---

<sub>52s</sub>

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

`/workspace/src/test/java/org/apache/commons/lang3/CharSetTest.java (lines 1-50)`

<details>
<summary>43 lines</summary>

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
```

</details>


### `grep`

**void testConstructor\\(**

`"void testConstructor\(" (src/test/java/org/apache/commons/lang3/StringUtilsTest.java)`

<details>
<summary>15 matches</summary>

```
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-    @Test
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java:    void testConstructor() {
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-        assertNotNull(new StringUtils());
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-        final Constructor<?>[] cons = StringUtils.class.getDeclaredConstructors();
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-        assertEquals(1, cons.length);
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-        assertTrue(Modifier.isPublic(cons[0].getModifiers()));
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-        assertTrue(Modifier.isPublic(StringUtils.class.getModifiers()));
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-        assertFalse(Modifier.isFinal(StringUtils.class.getModifiers()));
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-    }
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-    @Test
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-    void testDefault_String() {
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-        assertEquals("", StringUtils.defaultString(null));
/workspace/src/test/java/org/apache/commons/lang3/StringUtilsTest.java-        assertEquals("", StringUtils.defaultString(""));
```

</details>


### `glob`

**src/test/java/org/apache/commons/lang3/CharSetUtils\***

`"src/test/java/org/apache/commons/lang3/CharSetUtils*"`

```
No files matched the pattern.
```


### `create`

**create a new file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
Created file /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java with 17411 characters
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

**cd /workspace \&\& mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip 2>\&1 | tail -40; ls target/surefire-reports | grep CharSetUtils; grep -h "tests=" target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml | head -2**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip 2>&1 | tail -40; ls target/surefire-reports | grep CharSetUtils; grep -h "tests=" target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml | head -2`

<details>
<summary>31 lines</summary>

```
[ERROR] Tests run: 34, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.396 s <<< FAILURE! -- in org.apache.commons.lang3.CharSetUtilsTest
[ERROR] org.apache.commons.lang3.CharSetUtilsTest.testContainsAny_WhitespaceDigitsCaseUnicode -- Time elapsed: 0.021 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <false> but was: <true>
	at org.junit.jupiter.api.AssertionFailureBuilder.build(AssertionFailureBuilder.java:151)
	at org.junit.jupiter.api.AssertionFailureBuilder.buildAndThrow(AssertionFailureBuilder.java:132)
	at org.junit.jupiter.api.AssertFalse.failNotFalse(AssertFalse.java:63)
	at org.junit.jupiter.api.AssertFalse.assertFalse(AssertFalse.java:36)
	at org.junit.jupiter.api.AssertFalse.assertFalse(AssertFalse.java:31)
	at org.junit.jupiter.api.Assertions.assertFalse(Assertions.java:231)
	at org.apache.commons.lang3.CharSetUtilsTest.testContainsAny_WhitespaceDigitsCaseUnicode(CharSetUtilsTest.java:119)
	at java.base/java.lang.reflect.Method.invoke(Method.java:569)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)
	at java.base/java.util.ArrayList.forEach(ArrayList.java:1511)

[ERROR] Failures: 
[ERROR]   CharSetUtilsTest.testContainsAny_WhitespaceDigitsCaseUnicode:119 expected: <false> but was: <true>
[ERROR] Tests run: 34, Failures: 1, Errors: 0, Skipped: 0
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
<testsuite xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://maven.apache.org/surefire/maven-surefire-plugin/xsd/surefire-test-report.xsd" version="3.0.2" name="org.apache.commons.lang3.CharSetUtilsTest" time="0.396" tests="34" errors="0" skipped="0" failures="1">
<shellId: 0 completed with exit code 0>
```

</details>


### `view`

**view the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java (lines 117-121)`

```
        assertTrue(CharSetUtils.containsAny("caf\u00e9", "\u00e9"));
        assertFalse(CharSetUtils.containsAny("cafe", "\u00e9"));
        assertFalse(CharSetUtils.containsAny("caf\u00e9", "a-z"));
        assertTrue(CharSetUtils.containsAny("caf\u00e9", "\u00e0-\u00ff"));
    }
```


### Copilot

My mistake: "café" contains c, a and f, which are in a-z, so `true` is correct. I'll test the string "é" alone.

### `edit`

**edit the file at /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java.**

`/workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
File /workspace/src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java updated with changes.
```


### `bash`

**cd /workspace \&\& mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip 2>\&1 | tail -20; grep -o 'tests="\[0-9\]\*" errors="\[0-9\]\*" skipped="\[0-9\]\*" failures="\[0-9\]\*"' target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml; git status --short**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip 2>&1 | tail -20; grep -o 'tests="[0-9]*" errors="[0-9]*" skipped="[0-9]*" failures="[0-9]*"' target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml; git status --short`

```
tests="34" errors="0" skipped="0" failures="0"
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 1 completed with exit code 0>
```


### Copilot

Checkstyle is a cheap check, so I'll run it.

### `bash`

**cd /workspace \&\& mvn -o -q checkstyle:check 2>\&1 | tail -15; echo exit=\$?**

`$ cd /workspace && mvn -o -q checkstyle:check 2>&1 | tail -15; echo exit=$?`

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
exit=0
<shellId: 2 completed with exit code 0>
```

</details>


### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` with 34 tests, and all 34 pass. I did not change any production code, and git shows only the new test file.

**Command:** `mvn -o -q test -Dtest=CharSetUtilsTest -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip -Dcheckstyle.skip`

**Result:** The surefire report shows `tests="34" errors="0" skipped="0" failures="0"`.

**Failed first run:** The first run had 1 failure, and it was a bug in my test, not in `CharSetUtils`. I asserted `containsAny("café", "a-z")` was false, but "café" contains c, a and f, so true is correct. I changed it to assert `containsAny("é", "a-z")` is false and `containsAny("café", "a-z")` is true.

**Checkstyle:** I could not run it. `mvn -o checkstyle:check` fails offline because `com.puppycrawl.tools:checkstyle:10.25.0` isn't in the local repository, so the style rules are unchecked. The file uses individual static imports, no wildcards, and the ASF header copied from `CharSetTest.java`.

**What the file covers:** The class is package-private, extends `AbstractLangTest`, and uses `@Test void testXxx()` methods. Each method has tests for null or empty `str`, null or empty set, Javadoc examples, set syntax, multiple set args, whitespace/digits/case/unicode, and one or more method-specific cases.

- **Constructor:** Follows the `StringUtilsTest.testConstructor` pattern with `@SuppressWarnings("deprecation")`. It checks one public constructor, a public class and a non-final class.
- **Null and empty `str`:** Results are false, 0, null, null, null for null, and false, 0, "", "", "" for empty.
- **Null and empty set:** This covers null, `(String) null`, `""`, an empty array, and an array of only null/"" elements.
  - `delete` and `squeeze` return the same reference, checked with `assertSame` on a `new String(...)`.
  - `keep` returns `""`.
- **Set syntax:** Covers ranges, reversed ranges, `^a` and `^a-e`, a literal trailing `^` and combos like `abe-g`. Multiple set args are unioned, and null/empty elements among them are ignored.
- **`count`:** Duplicates are counted, for example `count("aabbcc", "a-c")` is 6.
- **`delete` and `keep`:** Edge cases are everything deleted (giving `""`) and `keep` with no match (giving `""`).
- **`squeeze`:** Only consecutive runs collapse.
  - `squeeze("aabbaa", "a")` gives `"abba"`.
  - `squeeze("aabbcc", "^a")` gives `"aabc"`, not the `"aabcc"` your note guessed. I worked this out by tracing the source, and the run agrees. `a` is outside the set so `aa` is kept, while `bb` and `cc` each collapse to one character.
- **Other inputs:** Whitespace (` `, `\t`, `\n`), a `0-9` range, mixed case, a single-character string, and non-ASCII BMP characters (`\u00e9`, `\u00f6`, and the range `\u00e0-\u00ff`).


---

<sub>3m 12s</sub>

### Copilot

Now the review.

---

<sub>3m 14s</sub>

### task (Completed)

### `bash`

**Git status and file length**

`$ cd /workspace && git status --short && wc -l src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`

```
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
389 src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 3 completed with exit code 0>
```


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

<details>
<summary>350 lines</summary>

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

    private static final String[] NO_SET = {};
    private static final String[] EMPTY_ELEMENTS = {null, "", null};

    @Test
    @SuppressWarnings("deprecation")
    void testConstructor() {
        assertNotNull(new CharSetUtils());
        final Constructor<?>[] cons = CharSetUtils.class.getDeclaredConstructors();
        assertEquals(1, cons.length);
        assertTrue(Modifier.isPublic(cons[0].getModifiers()));
        assertTrue(Modifier.isPublic(CharSetUtils.class.getModifiers()));
        assertFalse(Modifier.isFinal(CharSetUtils.class.getModifiers()));
    }

    @Test
    void testContainsAny_Javadoc() {
        assertTrue(CharSetUtils.containsAny("hello", "k-p"));
        assertFalse(CharSetUtils.containsAny("hello", "a-d"));
    }

    @Test
    void testContainsAny_NullAndEmptyString() {
        assertFalse(CharSetUtils.containsAny(null, "a-z"));
        assertFalse(CharSetUtils.containsAny(null, (String[]) null));
        assertFalse(CharSetUtils.containsAny("", "a-z"));
        assertFalse(CharSetUtils.containsAny("", (String[]) null));
    }

    @Test
    void testContainsAny_NullAndEmptySet() {
        assertFalse(CharSetUtils.containsAny("hello", (String[]) null));
        assertFalse(CharSetUtils.containsAny("hello", (String) null));
        assertFalse(CharSetUtils.containsAny("hello", ""));
        assertFalse(CharSetUtils.containsAny("hello", NO_SET));
        assertFalse(CharSetUtils.containsAny("hello", EMPTY_ELEMENTS));
    }

    @Test
    void testContainsAny_SetSyntax() {
        // literal
        assertTrue(CharSetUtils.containsAny("hello", "h"));
        assertTrue(CharSetUtils.containsAny("hello", "o"));
        assertFalse(CharSetUtils.containsAny("hello", "z"));
        // range boundaries
        assertTrue(CharSetUtils.containsAny("hello", "a-e"));
        assertTrue(CharSetUtils.containsAny("hello", "o-z"));
        assertFalse(CharSetUtils.containsAny("hello", "p-z"));
        // reversed range
        assertTrue(CharSetUtils.containsAny("hello", "e-a"));
        assertFalse(CharSetUtils.containsAny("hello", "d-a"));
        // negation
        assertTrue(CharSetUtils.containsAny("hello", "^l"));
        assertFalse(CharSetUtils.containsAny("lll", "^l"));
        assertFalse(CharSetUtils.containsAny("hello", "^a-z"));
        assertTrue(CharSetUtils.containsAny("hello1", "^a-z"));
        // literal trailing caret
        assertTrue(CharSetUtils.containsAny("a^b", "z^"));
        assertFalse(CharSetUtils.containsAny("ab", "z^"));
        // combo
        assertTrue(CharSetUtils.containsAny("xyzg", "abe-g"));
        assertFalse(CharSetUtils.containsAny("xyzh", "abe-g"));
    }

    @Test
    void testContainsAny_MultipleSetsAndEmptyElements() {
        assertTrue(CharSetUtils.containsAny("hello", "x", "o"));
        assertFalse(CharSetUtils.containsAny("hello", "x", "y"));
        assertTrue(CharSetUtils.containsAny("hello", null, "", "h"));
        assertFalse(CharSetUtils.containsAny("hello", null, "", "z"));
    }

    @Test
    void testContainsAny_WhitespaceDigitsCaseUnicode() {
        assertTrue(CharSetUtils.containsAny("a b", " "));
        assertFalse(CharSetUtils.containsAny("ab", " "));
        assertTrue(CharSetUtils.containsAny("ab3", "0-9"));
        assertFalse(CharSetUtils.containsAny("abc", "0-9"));
        assertFalse(CharSetUtils.containsAny("hello", "A-Z"));
        assertTrue(CharSetUtils.containsAny("Hello", "A-Z"));
        assertTrue(CharSetUtils.containsAny("caf\u00e9", "\u00e9"));
        assertFalse(CharSetUtils.containsAny("cafe", "\u00e9"));
        assertFalse(CharSetUtils.containsAny("\u00e9", "a-z"));
        assertTrue(CharSetUtils.containsAny("caf\u00e9", "a-z"));
        assertTrue(CharSetUtils.containsAny("caf\u00e9", "\u00e0-\u00ff"));
    }

    @Test
    void testCount_Javadoc() {
        assertEquals(3, CharSetUtils.count("hello", "k-p"));
        assertEquals(1, CharSetUtils.count("hello", "a-e"));
    }

    @Test
    void testCount_NullAndEmptyString() {
        assertEquals(0, CharSetUtils.count(null, "a-z"));
        assertEquals(0, CharSetUtils.count(null, (String[]) null));
        assertEquals(0, CharSetUtils.count("", "a-z"));
        assertEquals(0, CharSetUtils.count("", (String[]) null));
    }

    @Test
    void testCount_NullAndEmptySet() {
        assertEquals(0, CharSetUtils.count("hello", (String[]) null));
        assertEquals(0, CharSetUtils.count("hello", (String) null));
        assertEquals(0, CharSetUtils.count("hello", ""));
        assertEquals(0, CharSetUtils.count("hello", NO_SET));
        assertEquals(0, CharSetUtils.count("hello", EMPTY_ELEMENTS));
    }

    @Test
    void testCount_SetSyntax() {
        assertEquals(2, CharSetUtils.count("hello", "l"));
        assertEquals(0, CharSetUtils.count("hello", "z"));
        assertEquals(5, CharSetUtils.count("hello", "a-z"));
        // reversed range is the same as the forward range
        assertEquals(1, CharSetUtils.count("hello", "e-a"));
        // negation
        assertEquals(3, CharSetUtils.count("hello", "^l"));
        assertEquals(4, CharSetUtils.count("hello", "^a-e"));
        assertEquals(0, CharSetUtils.count("hello", "^a-z"));
        // literal trailing caret
        assertEquals(2, CharSetUtils.count("a^b^c", "z^"));
        assertEquals(5, CharSetUtils.count("a^b^c", "a-c^"));
        // combo
        assertEquals(5, CharSetUtils.count("abcdefgh", "abe-g"));
    }

    @Test
    void testCount_DuplicatesAndMultipleSets() {
        assertEquals(6, CharSetUtils.count("aabbcc", "a-c"));
        assertEquals(4, CharSetUtils.count("aabbcc", "a", "b"));
        assertEquals(4, CharSetUtils.count("aabbcc", "a-b", "a"));
        assertEquals(2, CharSetUtils.count("aabbcc", null, "", "c"));
        assertEquals(3, CharSetUtils.count("lll", "l", "l", "l"));
    }

    @Test
    void testCount_WhitespaceDigitsCaseUnicode() {
        assertEquals(3, CharSetUtils.count("a b\tc\n", " \t\n"));
        assertEquals(6, CharSetUtils.count("a1b22c333", "0-9"));
        assertEquals(3, CharSetUtils.count("a1b22c333", "a-c"));
        assertEquals(0, CharSetUtils.count("HeLLo", "l"));
        assertEquals(3, CharSetUtils.count("HeLLo", "A-Z"));
        assertEquals(3, CharSetUtils.count("HeLLo", "HL"));
        assertEquals(3, CharSetUtils.count("h\u00e9llo w\u00f6rld \u00e9", "\u00e9\u00f6"));
        assertEquals(1, CharSetUtils.count("a", "a"));
    }

    @Test
    void testDelete_Javadoc() {
        assertEquals("eo", CharSetUtils.delete("hello", "hl"));
        assertEquals("ho", CharSetUtils.delete("hello", "le"));
    }

    @Test
    void testDelete_NullAndEmptyString() {
        assertNull(CharSetUtils.delete(null, "a-z"));
        assertNull(CharSetUtils.delete(null, (String[]) null));
        assertEquals("", CharSetUtils.delete("", "a-z"));
        assertEquals("", CharSetUtils.delete("", (String[]) null));
    }

    @Test
    void testDelete_NullAndEmptySetReturnsSameInstance() {
        final String str = new String("hello");
        assertSame(str, CharSetUtils.delete(str, (String[]) null));
        assertSame(str, CharSetUtils.delete(str, (String) null));
        assertSame(str, CharSetUtils.delete(str, ""));
        assertSame(str, CharSetUtils.delete(str, NO_SET));
        assertSame(str, CharSetUtils.delete(str, EMPTY_ELEMENTS));
    }

    @Test
    void testDelete_SetSyntax() {
        assertEquals("heo", CharSetUtils.delete("hello", "l"));
        assertEquals("hello", CharSetUtils.delete("hello", "z"));
        assertEquals("hllo", CharSetUtils.delete("hello", "a-e"));
        assertEquals("hllo", CharSetUtils.delete("hello", "e-a"));
        // negation deletes everything except the given chars
        assertEquals("ll", CharSetUtils.delete("hello", "^l"));
        assertEquals("e", CharSetUtils.delete("hello", "^a-e"));
        // literal trailing caret
        assertEquals("", CharSetUtils.delete("a^b", "a-z^"));
        assertEquals("ab", CharSetUtils.delete("a^b", "z^"));
        // combo
        assertEquals("cdh", CharSetUtils.delete("abcdefgh", "abe-g"));
    }

    @Test
    void testDelete_MultipleSetsAndEmptyElements() {
        assertEquals("eo", CharSetUtils.delete("hello", "h", "l"));
        assertEquals("heo", CharSetUtils.delete("hello", null, "l", ""));
        assertEquals("o", CharSetUtils.delete("hello", "h", "a-e", "l"));
        assertEquals("o", CharSetUtils.delete("hello", "h", "l", "e"));
    }

    @Test
    void testDelete_AllCharsDeleted() {
        assertEquals("", CharSetUtils.delete("aaa", "a"));
        assertEquals("", CharSetUtils.delete("hello", "a-z"));
        assertEquals("", CharSetUtils.delete("a", "a"));
        assertEquals("", CharSetUtils.delete("hello", "^z"));
    }

    @Test
    void testDelete_WhitespaceDigitsCaseUnicode() {
        assertEquals("abc", CharSetUtils.delete("a b\tc\n", " \t\n"));
        assertEquals("abc", CharSetUtils.delete("a1b22c333", "0-9"));
        assertEquals("123", CharSetUtils.delete("a1b2c3", "a-z"));
        assertEquals("eo", CharSetUtils.delete("HeLLo", "A-Z"));
        assertEquals("HLL", CharSetUtils.delete("HeLLo", "a-z"));
        assertEquals("hllo", CharSetUtils.delete("h\u00e9llo", "\u00e9"));
        assertEquals("\u00e9", CharSetUtils.delete("h\u00e9llo", "a-z"));
    }

    @Test
    void testKeep_Javadoc() {
        assertEquals("hll", CharSetUtils.keep("hello", "hl"));
        assertEquals("ell", CharSetUtils.keep("hello", "le"));
    }

    @Test
    void testKeep_NullAndEmptyString() {
        assertNull(CharSetUtils.keep(null, "a-z"));
        assertNull(CharSetUtils.keep(null, (String[]) null));
        assertEquals("", CharSetUtils.keep("", "a-z"));
        assertEquals("", CharSetUtils.keep("", (String[]) null));
    }

    @Test
    void testKeep_NullAndEmptySetReturnsEmpty() {
        assertEquals("", CharSetUtils.keep("hello", (String[]) null));
        assertEquals("", CharSetUtils.keep("hello", (String) null));
        assertEquals("", CharSetUtils.keep("hello", ""));
        assertEquals("", CharSetUtils.keep("hello", NO_SET));
        assertEquals("", CharSetUtils.keep("hello", EMPTY_ELEMENTS));
    }

    @Test
    void testKeep_SetSyntax() {
        assertEquals("ll", CharSetUtils.keep("hello", "l"));
        assertEquals("e", CharSetUtils.keep("hello", "a-e"));
        assertEquals("e", CharSetUtils.keep("hello", "e-a"));
        // negation
        assertEquals("heo", CharSetUtils.keep("hello", "^l"));
        assertEquals("hllo", CharSetUtils.keep("hello", "^a-e"));
        assertEquals("", CharSetUtils.keep("hello", "^a-z"));
        // literal trailing caret
        assertEquals("a^b", CharSetUtils.keep("a^b", "a-z^"));
        assertEquals("^", CharSetUtils.keep("a^b", "z^"));
        // combo
        assertEquals("abefg", CharSetUtils.keep("abcdefgh", "abe-g"));
        assertEquals("hello", CharSetUtils.keep("hello", "a-z"));
    }

    @Test
    void testKeep_MultipleSetsAndEmptyElements() {
        assertEquals("hll", CharSetUtils.keep("hello", "h", "l"));
        assertEquals("ll", CharSetUtils.keep("hello", null, "l", ""));
        assertEquals("hllo", CharSetUtils.keep("hello", "h", "l", "o"));
    }

    @Test
    void testKeep_NoMatch() {
        assertEquals("", CharSetUtils.keep("hello", "z"));
        assertEquals("", CharSetUtils.keep("hello", "0-9"));
        assertEquals("", CharSetUtils.keep("hello", "A-Z"));
        assertEquals("", CharSetUtils.keep("hello", "^a-z"));
    }

    @Test
    void testKeep_WhitespaceDigitsCaseUnicode() {
        assertEquals(" \t\n", CharSetUtils.keep("a b\tc\n", " \t\n"));
        assertEquals("122333", CharSetUtils.keep("a1b22c333", "0-9"));
        assertEquals("HLL", CharSetUtils.keep("HeLLo", "A-Z"));
        assertEquals("eo", CharSetUtils.keep("HeLLo", "a-z"));
        assertEquals("\u00e9", CharSetUtils.keep("h\u00e9llo", "\u00e9"));
        assertEquals("a", CharSetUtils.keep("a", "a"));
        assertEquals("", CharSetUtils.keep("a", "b"));
    }

    @Test
    void testSqueeze_Javadoc() {
        assertEquals("helo", CharSetUtils.squeeze("hello", "k-p"));
        assertEquals("hello", CharSetUtils.squeeze("hello", "a-e"));
    }

    @Test
    void testSqueeze_NullAndEmptyString() {
        assertNull(CharSetUtils.squeeze(null, "a-z"));
        assertNull(CharSetUtils.squeeze(null, (String[]) null));
        assertEquals("", CharSetUtils.squeeze("", "a-z"));
        assertEquals("", CharSetUtils.squeeze("", (String[]) null));
    }

    @Test
    void testSqueeze_NullAndEmptySetReturnsSameInstance() {
        final String str = new String("aabbcc");
        assertSame(str, CharSetUtils.squeeze(str, (String[]) null));
        assertSame(str, CharSetUtils.squeeze(str, (String) null));
        assertSame(str, CharSetUtils.squeeze(str, ""));
        assertSame(str, CharSetUtils.squeeze(str, NO_SET));
        assertSame(str, CharSetUtils.squeeze(str, EMPTY_ELEMENTS));
    }

    @Test
    void testSqueeze_SetSyntax() {
        assertEquals("helo", CharSetUtils.squeeze("hello", "l"));
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a-b"));
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "b-a"));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a-c"));
        assertEquals("abbcc", CharSetUtils.squeeze("aabbcc", "a"));
        // negation: a is not in the set, so "aa" is retained
        assertEquals("aabc", CharSetUtils.squeeze("aabbcc", "^a"));
        assertEquals("aabbcc", CharSetUtils.squeeze("aabbcc", "^a-c"));
        // literal trailing caret
        assertEquals("a^b", CharSetUtils.squeeze("a^^b", "z^"));
        assertEquals("a^^b", CharSetUtils.squeeze("a^^b", "z"));
        // combo
        assertEquals("abefgh", CharSetUtils.squeeze("aabeeffggh", "abe-g"));
    }

    @Test
    void testSqueeze_MultipleSetsAndEmptyElements() {
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", "a", "b"));
        assertEquals("abcc", CharSetUtils.squeeze("aabbcc", null, "a-b", ""));
        assertEquals("abc", CharSetUtils.squeeze("aabbcc", "a", "b", "c"));
    }

    @Test
    void testSqueeze_OnlyConsecutiveRunsCollapse() {
        // non-consecutive repeats are not touched
        assertEquals("abab", CharSetUtils.squeeze("abab", "a-b"));
        assertEquals("abba", CharSetUtils.squeeze("aabbaa", "a"));
        assertEquals("abcabc", CharSetUtils.squeeze("aaabbbcccaabbcc", "a-c"));
        assertEquals("a", CharSetUtils.squeeze("aaaaa", "a"));
        assertEquals("aaaaa", CharSetUtils.squeeze("aaaaa", "b"));
    }

    @Test
    void testSqueeze_WhitespaceDigitsCaseUnicode() {
        assertEquals("a b", CharSetUtils.squeeze("a   b", " "));
        assertEquals("a   b", CharSetUtils.squeeze("a   b", "x"));
        assertEquals("a\n\tb", CharSetUtils.squeeze("a\n\n\t\tb", " \t\n"));
        assertEquals("a1b2c3", CharSetUtils.squeeze("a11b22c333", "0-9"));
        assertEquals("aAAa", CharSetUtils.squeeze("aAAaa", "a"));
        assertEquals("\u00e9x", CharSetUtils.squeeze("\u00e9\u00e9x", "\u00e9"));
        assertEquals("\u00e9\u00e9x", CharSetUtils.squeeze("\u00e9\u00e9x", "a-z"));
        assertEquals("a", CharSetUtils.squeeze("a", "a"));
        assertEquals("a", CharSetUtils.squeeze("a", "b"));
    }
}
```

</details>


### `bash`

**Run the new test class offline**

`$ cd /workspace && mvn -o -q test -Dtest=CharSetUtilsTest -Drat.skip -Dcheckstyle.skip -Dpmd.skip -Djacoco.skip=true 2>&1 | tail -30; git status --short`

```
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
<shellId: 4 completed with exit code 0>
```


### `bash`

**Confirm tests ran and conventions**

`$ cd /workspace && ls target/surefire-reports | grep CharSetUtils; grep -h "tests=" target/surefire-reports/TEST-org.apache.commons.lang3.CharSetUtilsTest.xml | head -2; git status --short --ignored | head; grep -n "^class\|^public class" src/test/java/org/apache/commons/lang3/CharSetTest.java; grep -c "" src/test/java/org/apache/commons/lang3/AbstractLangTest.java`

<details>
<summary>8 lines</summary>

```
org.apache.commons.lang3.CharSetUtilsTest.txt
TEST-org.apache.commons.lang3.CharSetUtilsTest.xml
<testsuite xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://maven.apache.org/surefire/maven-surefire-plugin/xsd/surefire-test-report.xsd" version="3.0.2" name="org.apache.commons.lang3.CharSetUtilsTest" time="0.178" tests="34" errors="0" skipped="0" failures="0">
?? src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java
!! target/
35:class CharSetTest extends AbstractLangTest {
38
<shellId: 5 completed with exit code 0>
```

</details>


### Copilot

I found no concrete problems in `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java`.

**Verification**
- **Tests:** `mvn -o test -Dtest=CharSetUtilsTest` passes with 34 tests and 0 failures, errors or skips. I ran it with the rat, checkstyle, pmd and jacoco checks skipped, so those plugins' verdicts on the new file are not covered.
- **Production changes:** `git status` shows only the new untracked test file, so there are no production changes.

**Acceptance criteria**
- **Structure:** The class extends `AbstractLangTest`, uses JUnit 5 (`org.junit.jupiter.api.Test`, `Assertions`), is package-private like `CharSetTest`, and has an ASF license header. All imports are used.
- **Method coverage:**
  - `testConstructor` covers the deprecated public constructor.
  - `containsAny`, `count`, `delete`, `keep` and `squeeze` each have tests for the Javadoc examples, null/empty string, and null/empty/`{null,"",null}` sets.
  - Each also has tests for ranges, reversed ranges, negation, a literal trailing `^`, multiple sets and Unicode.
  - The `delete` and `squeeze` tests assert `assertSame` for the unchanged-input path, using `new String(...)` so the check isn't passing by accident.
- **Expected values:** I traced the tricky `squeeze` cases against the implementation and they match. Examples are `"aabbcc"` with `^a` giving `"aabc"`, `"aabbaa"` with `a` giving `"abba"`, and `"aAAaa"` with `a` giving `"aAAa"`. The `count`, `delete` and `keep` expectations for `^`, reversed ranges and the trailing-caret `z^` also agree with the implementation.
- **Flakiness and tautologies:** There is no randomness, time dependence or shared mutable state. Every assertion checks a literal expected value against an independent call, so none is tautological.

**Minor, optional**
- `testConstructor` and the `new String("...")` calls (`testDelete_NullAndEmptySetReturnsSameInstance`, `testSqueeze_NullAndEmptySetReturnsSameInstance`) could draw lint warnings if the build's static-analysis plugins flag them. The `new String(...)` is deliberate for the identity checks, so I would not change it.


---

<sub>3m 41s</sub>

### Copilot

I added `src/test/java/org/apache/commons/lang3/CharSetUtilsTest.java` with 34 tests, all passing. Production code is untouched; `git status` shows only the new file.

- **Coverage:** the test class covers the deprecated constructor, `containsAny`, `count`, `delete`, `keep` and `squeeze`. It tests null and empty inputs, null and empty sets, the Javadoc examples, ranges (including reversed ones), negation, a literal trailing `^`, multiple set arguments and non-ASCII characters.
- **Conventions:** it extends `AbstractLangTest`, uses JUnit 5 and the ASF license header, and follows the existing constructor-test pattern.
- **Verification:** `mvn -o -q test -Dtest=CharSetUtilsTest` ran 34 tests with 0 failures. That run skipped rat and checkstyle, and checkstyle can't run offline here, so style rules are unchecked. An independent review found no problems.

---

<sub>Generated by [GitHub Copilot CLI](https://github.com/features/copilot/cli)</sub>
